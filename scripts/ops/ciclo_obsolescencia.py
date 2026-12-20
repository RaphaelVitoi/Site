"""Ciclo automatizado de obsolescencia, retencao 7d e reclassificacao (Site).

Implementa:
1. Retencao de 7 dias para registros `OBSOLETO` antes de arquivamento automatico
   no cofre isolado e blindado `archive/obsoletos/YYYY-MM/`.
2. Triagem e reclassificacao de arquivos `sem frontmatter`:
   - Nivel 0 (deterministico, 0 tokens): docs vivos, registros recentes e dailies
     recebem frontmatter YAML minimo canonico; suites encerradas e relatorios
     legados sem ancora vao para `archive/obsoletos/`.
   - Nivel 1 opcional (`--triar-s1`): consulta `core.decision_roi_engine`
     (Laya S1 -> Cascata v2 -> `gemini-decision-2`) para casos ambiguos.
3. Registro conciso e idempotente de 1 linha em
   `docs/governanca/LAPIDE_OBSOLESCENCIA.md` para qualquer arquivo, registro ou
   componente aposentado/arquivado/purgado.
"""

from __future__ import annotations

import argparse
from datetime import UTC, date, datetime
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from typing import Any

import yaml

RAIZ: Path = Path(__file__).resolve().parents[2]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from scripts.ops import record_index  # noqa: E402

RETENCAO_OBSOLETO_DIAS = 7
LAPIDE_REL = "docs/governanca/LAPIDE_OBSOLESCENCIA.md"
COFRE_REL = "archive/obsoletos"

_RE_DATA = re.compile(r"(20\d\d-\d\d-\d\d)")
_RE_DATA_COMPACTA = re.compile(r"(20\d\d)(\d\d)(\d\d)")
_RE_LINHA_LAPIDE = re.compile(r"^\|\s*`[^`]+`\s*\|\s*`([^`]+)`\s*\|")
_PREFIXO_SUITE_ENCERRADA = "reports/orca-team-test-2026-12-08/"
_PREFIXO_DAILY = "reports/agent-calibration/daily/"
_DATA_CORTE_ATIVO = date(2026, 12, 1)


def _agora_iso() -> str:
    return datetime.now(UTC).astimezone().isoformat(timespec="seconds")


def _sanitizar_celula(texto: str) -> str:
    return re.sub(r"\s+", " ", texto.replace("|", "/")).strip()


def _extrair_data_nome(rel: str) -> date | None:
    m = _RE_DATA.search(rel)
    if m:
        try:
            return date.fromisoformat(m.group(1))
        except ValueError:
            return None
    mc = _RE_DATA_COMPACTA.search(rel)
    if mc:
        try:
            return date(int(mc.group(1)), int(mc.group(2)), int(mc.group(3)))
        except ValueError:
            return None
    return None


def _slug_id(rel: str) -> str:
    base = rel.removesuffix(".md").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", base).strip("-")
    return slug[:96] or "registro-sem-id"


def _itens_ja_na_lapide(lapide_path: Path) -> set[str]:
    if not lapide_path.is_file():
        return set()
    itens: set[str] = set()
    for linha in lapide_path.read_text(encoding="utf-8-sig").splitlines():
        m = _RE_LINHA_LAPIDE.match(linha.strip())
        if m:
            itens.add(m.group(1).strip().replace("\\", "/"))
    return itens


def registrar_na_lapide(
    item: str,
    motivo: str,
    destino: str,
    *,
    motor: str = "deterministico-n0",
    lapide_path: Path | None = None,
    ts_iso: str | None = None,
) -> bool:
    """Anexa 1 linha concisa na lapide canonica (idempotente por item). Retorna True se gravou."""
    alvo = lapide_path or (RAIZ / LAPIDE_REL)
    norm_item = item.replace("\\", "/").strip()
    if norm_item in _itens_ja_na_lapide(alvo):
        return False
    ts = ts_iso or _agora_iso()
    linha = (
        f"| `{ts}` | `{norm_item}` | {_sanitizar_celula(motivo)} | "
        f"{_sanitizar_celula(destino)} | {_sanitizar_celula(motor)} |\n"
    )
    conteudo = alvo.read_text(encoding="utf-8-sig") if alvo.is_file() else ""
    if conteudo and not conteudo.endswith("\n"):
        conteudo += "\n"
    alvo.write_text(conteudo + linha, encoding="utf-8", newline="\n")
    return True


def _destino_cofre(rel: str, ref_date: date) -> str:
    ym = ref_date.strftime("%Y-%m")
    rel_norm = rel.replace("\\", "/").lstrip("/")
    return f"{COFRE_REL}/{ym}/{rel_norm}"


def _supersede_map(registros: list[dict[str, Any]]) -> dict[str, list[str]]:
    mapa: dict[str, list[str]] = {}
    for reg in registros:
        sup = reg.get("supersede")
        if not sup:
            continue
        itens = sup if isinstance(sup, list) else [sup]
        for item in itens:
            if item and str(item).lower() not in {"null", "none"}:
                mapa.setdefault(str(item).strip(), []).append(str(reg["arquivo"]))
    return mapa


def _data_obsolescencia(reg: dict[str, Any], sup_map: dict[str, list[str]], fallback: date) -> date:
    datas: list[date] = []
    for sup_rel in sup_map.get(str(reg.get("id", "")), ()):
        d = _extrair_data_nome(sup_rel)
        if d:
            datas.append(d)
    if datas:
        return min(datas)
    d_prop = _extrair_data_nome(str(reg.get("arquivo", "")))
    return d_prop or fallback


def _avaliar_s1(rel: str, motivo_base: str, *, prefer_cloud: bool = False) -> tuple[str, str]:
    """Consulta core.decision_roi_engine (Laya S1 -> Cascata v2 -> Gemini Decision 2)."""
    try:
        from core.decision_roi_engine import RoiCandidate, evaluate_roi_decision  # noqa: PLC0415

        cand = RoiCandidate(
            id=rel,
            kind="artifact",
            description=f"{rel} ({motivo_base})",
            active_consumers=0,
            capability_score=2.0,
        )
        verdict = evaluate_roi_decision(cand, use_s1=True, prefer_cloud=prefer_cloud)
        return verdict.action, verdict.provenance_engine
    except Exception:  # noqa: BLE001 -- fallback deterministico em runtime isolado
        return "ARCHIVE", "deterministico-fallback"


def _classificar_sem_frontmatter(
    rel: str,
    *,
    triar_s1: bool = False,
    prefer_cloud: bool = False,
) -> tuple[str, str, str]:
    """Devolve (acao, motivo, motor) para arquivo sem frontmatter."""
    rel_norm = rel.replace("\\", "/")
    if rel_norm.startswith("docs/"):
        return "RECLASSIFICAR_VIGENTE", "doc vivo em docs/ sem frontmatter", "deterministico-n0"
    if rel_norm.startswith(_PREFIXO_DAILY):
        return "RECLASSIFICAR_VIGENTE", "evidencia diaria de calibracao ativa", "deterministico-n0"
    if rel_norm.startswith(_PREFIXO_SUITE_ENCERRADA):
        return "ARQUIVAR", "suite de teste encerrada (2026-12-08) sem frontmatter", "deterministico-n0"
    data_doc = _extrair_data_nome(rel_norm)
    if data_doc and data_doc >= _DATA_CORTE_ATIVO:
        return "RECLASSIFICAR_VIGENTE", f"registro recente ({data_doc}) sem frontmatter", "deterministico-n0"
    if triar_s1:
        action, engine = _avaliar_s1(rel_norm, "sem frontmatter legado", prefer_cloud=prefer_cloud)
        if action in {"KEEP", "IMPROVE"}:
            return "RECLASSIFICAR_VIGENTE", f"triado ativo via {engine}", engine
        return "ARQUIVAR", f"legado sem frontmatter triado como {action}", engine
    if data_doc:
        return "ARQUIVAR", f"relatorio legado ({data_doc}) sem frontmatter", "deterministico-n0"
    return "ARQUIVAR", "relatorio legado v7/v8 sem data/frontmatter", "deterministico-n0"


def _inferir_tipo_e_escopo(rel: str) -> tuple[str, str]:
    rel_norm = rel.replace("\\", "/")
    if rel_norm.startswith(_PREFIXO_DAILY):
        return "evidencia-calibracao", "Evidencia diaria de calibracao agentica"
    if rel_norm.startswith("docs/"):
        return "guia", "Documentacao tecnica ativa do repositorio Site"
    return "registro", f"Registro reclassificado automaticamente ({Path(rel_norm).name})"


def _adicionar_frontmatter_minimo(caminho: Path, rel: str, hoje: date) -> None:
    texto = caminho.read_text(encoding="utf-8-sig")
    if texto.startswith("---"):
        return
    data_doc = _extrair_data_nome(rel) or hoje
    tipo, escopo = _inferir_tipo_e_escopo(rel)
    fm = {
        "id": _slug_id(rel),
        "tipo": tipo,
        "escopo": escopo,
        "ecossistema": "site",
        "autor": "Gemini 4 Neon <noreply@google.com>",
        "criado_em": f"{data_doc.isoformat()}T00:00:00-03:00",
        "atualizado_em": _agora_iso(),
        "classes": ["interno", "reclassificado"],
        "verificado": ["Reclassificado com frontmatter canonico por scripts/ops/ciclo_obsolescencia.py"],
        "nao_verificado": ["Revisao semantica integral do corpo historico"],
    }
    cabecalho = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=120)
    caminho.write_text(f"---\n{cabecalho}---\n\n{texto}", encoding="utf-8", newline="\n")


def _mover_para_cofre(rel: str, destino_rel: str, raiz: Path) -> None:
    origem = raiz / rel
    destino = raiz / destino_rel
    destino.parent.mkdir(parents=True, exist_ok=True)
    if subprocess.run(["git", "ls-files", "--error-unmatch", rel], cwd=raiz, capture_output=True).returncode == 0:
        r = subprocess.run(["git", "mv", rel, destino_rel], cwd=raiz, capture_output=True, text=True)
        if r.returncode == 0:
            return
    shutil.move(str(origem), str(destino))


def executar_ciclo(
    *,
    raiz: Path = RAIZ,
    hoje: date | None = None,
    aplicar: bool = False,
    triar_s1: bool = False,
    prefer_cloud: bool = False,
    lapide_path: Path | None = None,
) -> dict[str, Any]:
    """Avalia e (se `aplicar=True`) arquiva OBSOLETO>=7d e reclassifica sem_frontmatter."""
    hoje = hoje or date.today()
    lapide = lapide_path or (raiz / LAPIDE_REL)
    indice = record_index.construir(raiz, hoje=hoje)
    registros = indice["registros"]
    sup_map = _supersede_map(registros)

    plano: dict[str, Any] = {
        "hoje": hoje.isoformat(),
        "retencao_dias": RETENCAO_OBSOLETO_DIAS,
        "aplicado": aplicar,
        "obsoletos_retidos_7d": [],
        "obsoletos_arquivar": [],
        "sem_fm_reclassificar": [],
        "sem_fm_arquivar": [],
    }

    for reg in registros:
        if reg.get("estado") != record_index.OBSOLETO:
            continue
        rel = str(reg["arquivo"])
        obs_date = _data_obsolescencia(reg, sup_map, hoje)
        idade = (hoje - obs_date).days
        if idade >= RETENCAO_OBSOLETO_DIAS:
            destino = _destino_cofre(rel, obs_date)
            motivo = f"OBSOLETO ha {idade}d (desde {obs_date}, retencao 7d cumprida)"
            plano["obsoletos_arquivar"].append(
                {"item": rel, "destino": destino, "motivo": motivo, "motor": "deterministico-n0"}
            )
        else:
            plano["obsoletos_retidos_7d"].append({"item": rel, "obs_date": obs_date.isoformat(), "idade_dias": idade})

    for rel in indice.get("sem_frontmatter", []):
        acao, motivo, motor = _classificar_sem_frontmatter(rel, triar_s1=triar_s1, prefer_cloud=prefer_cloud)
        if acao == "RECLASSIFICAR_VIGENTE":
            plano["sem_fm_reclassificar"].append({"item": rel, "motivo": motivo, "motor": motor})
        else:
            ref_d = _extrair_data_nome(rel) or hoje
            destino = _destino_cofre(rel, ref_d)
            plano["sem_fm_arquivar"].append({"item": rel, "destino": destino, "motivo": motivo, "motor": motor})

    if aplicar:
        ts = _agora_iso()
        for entry in plano["obsoletos_arquivar"]:
            _mover_para_cofre(entry["item"], entry["destino"], raiz)
            registrar_na_lapide(
                entry["item"], entry["motivo"], entry["destino"], motor=entry["motor"], lapide_path=lapide, ts_iso=ts
            )
        for entry in plano["sem_fm_arquivar"]:
            _mover_para_cofre(entry["item"], entry["destino"], raiz)
            registrar_na_lapide(
                entry["item"], entry["motivo"], entry["destino"], motor=entry["motor"], lapide_path=lapide, ts_iso=ts
            )
        for entry in plano["sem_fm_reclassificar"]:
            _adicionar_frontmatter_minimo(raiz / entry["item"], entry["item"], hoje)

    return plano


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ciclo de obsolescencia (7d), reclassificacao e lapide canonica")
    parser.add_argument("--aplicar", action="store_true", help="executa movimentacoes, frontmatters e append na lapide")
    parser.add_argument("--triar-s1", action="store_true", help="usa Laya S1/Gemini Decision 2 em legados ambiguos")
    parser.add_argument("--prefer-cloud", action="store_true", help="prioriza gemini-decision-2 na cascata S1")
    parser.add_argument("--hoje", type=str, default=None, help="data de referencia ISO (YYYY-MM-DD)")
    parser.add_argument("--json", action="store_true", help="emite resumo JSON")
    parser.add_argument("--registrar-obsoleto", type=str, default=None, help="registra 1 item avulso na lapide")
    parser.add_argument("--motivo", type=str, default="", help="motivo conciso para --registrar-obsoleto")
    parser.add_argument("--destino", type=str, default="PURGADO", help="destino (archive/... ou PURGADO)")
    parser.add_argument("--motor", type=str, default="manual-tier0", help="motor/autor da decisao")
    args = parser.parse_args(argv)

    if args.registrar_obsoleto:
        if not args.motivo.strip():
            parser.error("--motivo e obrigatorio com --registrar-obsoleto")
        gravou = registrar_na_lapide(args.registrar_obsoleto, args.motivo, args.destino, motor=args.motor)
        print(f"[LAPIDE] {'registrado' if gravou else 'ja existente'}: {args.registrar_obsoleto}")
        return 0

    hoje = date.fromisoformat(args.hoje) if args.hoje else date.today()
    res = executar_ciclo(
        hoje=hoje,
        aplicar=args.aplicar,
        triar_s1=args.triar_s1,
        prefer_cloud=args.prefer_cloud,
    )
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    modo = "APLICADO" if res["aplicado"] else "DRY-RUN"
    print(
        f"[CICLO OBSOLESCENCIA — {modo}] "
        f"OBSOLETO arquivar (>=7d): {len(res['obsoletos_arquivar'])} | "
        f"retidos (<7d): {len(res['obsoletos_retidos_7d'])} | "
        f"sem_fm reclassificar: {len(res['sem_fm_reclassificar'])} | "
        f"sem_fm arquivar: {len(res['sem_fm_arquivar'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
