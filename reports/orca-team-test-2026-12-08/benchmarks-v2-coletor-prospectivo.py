"""Coletor prospectivo R2: 3 carimbos/hop a partir dos registros do run.

Le task-list/dispatch-show do(s) run(s) da missao via CLI orca, monta 1 linha/hop
com t_dispatch/t_start/t_reply + ids estruturados, fila/exec so com 3 carimbos
(identidade tolerancia <=1s), e escreve o dataset prospectivo JSONL + relatorio MD.
t_start: started_at (ausente hoje) -> brief_fetched_at nao-null (fonte-2); sem fonte,
null declarado com codigo sem-started_at. Nunca deduz inicio de checkpoint.
Config por missao (classes/prophecy/executors) via --config <missao.json> ou o
padrao benchmarks-v2-prospectivo-config.json ao lado deste arquivo (ausente =
mapas vazios, prev null declarado). Schema emitido e SUPERSET unificado
retroativo+prospectivo (campos do v2 + t_*/ids/sigma_s/proveniencia).
Uso: python benchmarks-v2-coletor-prospectivo.py --config <missao.json>
     [--runs run_x,run_y] [--out-jsonl PATH] [--out-md PATH]
"""

import argparse
from collections import Counter
from datetime import UTC, datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
NOW = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")

_parser = argparse.ArgumentParser(description=__doc__)
_parser.add_argument("--config", default=str(HERE / "benchmarks-v2-prospectivo-config.json"))
_parser.add_argument("--runs", default=None, help="runs separados por virgula (sobrepoe o config)")
_parser.add_argument("--out-jsonl", default=None)
_parser.add_argument("--out-md", default=None)
_args = _parser.parse_args()

_config_path = Path(_args.config)
CONFIG = json.loads(_config_path.read_text(encoding="utf-8")) if _config_path.is_file() else {}
RUNS = _args.runs.split(",") if _args.runs else CONFIG.get("runs") or []
MISSAO = CONFIG.get("missao") or "prospectivo"
OUT_JSONL = Path(_args.out_jsonl) if _args.out_jsonl else HERE / "benchmarks-v2-prospectivo-2026-12-10.jsonl"
OUT_MD = Path(_args.out_md) if _args.out_md else HERE / "benchmarks-v2-prospectivo-2026-12-10.md"

# classe por task (declarada na config da missao)
CLASS_BY_TASK = CONFIG.get("classes") or {}
# prev/compromisso registrados por hop (fonte: replies prev_aeris + guias do coordinator)
PROPHECY = CONFIG.get("prophecies") or {}
EXECUTOR_BY_TASK = CONFIG.get("executors") or {}


def orca_json(args):
    for cmd in (["orca"] + args, ["cmd", "/c", "orca"] + args):
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip():
            return json.loads(p.stdout)
    raise RuntimeError(f"orca {' '.join(args)} falhou: {p.stderr[-300:]}")


def parse_ts(s):
    if not s:
        return None
    s = str(s).strip()
    s2 = s.replace(" ", "T", 1) if "T" not in s else s
    if not s2.endswith("Z"):
        s2 += "Z"
    return datetime.fromisoformat(s2.replace("Z", "+00:00"))


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ") if dt else None


def executor_of(task):
    title = task.get("task_title", "")
    m = re.findall(r"\((Argus|Artifex|Sentinela|Ars|Aeris)\)", title)
    if m:
        return m[-1]
    return task.get("assignee_handle") or "desconhecido"


rows = []
skipped = []
total_tasks_seen = 0
for run_id in RUNS:
    tl = orca_json(["orchestration", "task-list", "--run", run_id, "--full", "--json"])["result"]["tasks"]
    for t in tl:
        total_tasks_seen += 1
        tid = t["id"]
        if tid not in CLASS_BY_TASK:
            skipped.append(tid)
            continue  # fora do escopo prospectivo desta missao (ex.: probe T14 sem dispatch)
        disp_id = t.get("dispatch_id")
        dshow = None
        if tid:
            try:
                dshow = orca_json(["orchestration", "dispatch-show", "--task", tid, "--full", "--json"])["result"][
                    "dispatch"
                ]
            except Exception:
                dshow = None
        t_dispatch = parse_ts((dshow or {}).get("dispatched_at") or (dshow or {}).get("created_at"))
        brief = (dshow or {}).get("brief_fetched_at")
        t_start = parse_ts(brief) if brief else None
        res = t.get("result") or {}
        if isinstance(res, str):
            try:
                res = json.loads(res)
            except Exception:
                res = {}
        t_reply = parse_ts(res.get("completedAt")) if res else parse_ts((dshow or {}).get("completed_at"))
        parede = fila = execucao = None
        unknown = {}
        if t_dispatch and t_start and t_reply:
            fila = int(round((t_start - t_dispatch).total_seconds()))
            execucao = int(round((t_reply - t_start).total_seconds()))
            parede = int(round((t_reply - t_dispatch).total_seconds()))
            rec = "3carimbos"
        elif t_dispatch and t_reply:
            parede = int(round((t_reply - t_dispatch).total_seconds()))
            rec = "parede"
            unknown["t_start"] = {
                "codigo": "sem-started_at",
                "motivo": "started_at ausente no registro; brief_fetched_at null; progress_updated_at nao prova primeiro evento",
                "fonte_tentada": "dispatch-show --full " + tid,
            }
            unknown["fila_execucao"] = {
                "codigo": "carimbo-ausente",
                "motivo": "sem t_start nao-null (3 carimbos exigidos; nunca deduzidos)",
                "fonte_tentada": "dispatch-show --full " + tid,
            }
        elif t_dispatch:
            rec = "parcial"
            unknown["t_start"] = {
                "codigo": "sem-started_at",
                "motivo": "started_at ausente no registro; brief_fetched_at null",
                "fonte_tentada": "dispatch-show --full " + tid,
            }
            unknown["fila_execucao"] = {
                "codigo": "carimbo-ausente",
                "motivo": "sem t_start nao-null (3 carimbos exigidos; nunca deduzidos)",
                "fonte_tentada": "dispatch-show --full " + tid,
            }
            unknown["parede"] = {
                "codigo": "carimbo-ausente",
                "motivo": "reply/worker_done ainda nao pousou nesta leitura",
                "fonte_tentada": "task-list --full " + tid,
            }
        else:
            rec = "nao"
            unknown["t_start"] = {
                "codigo": "sem-started_at",
                "motivo": "sem dispatch registrado",
                "fonte_tentada": "dispatch-show --full " + tid,
            }
            unknown["fila_execucao"] = {
                "codigo": "carimbo-ausente",
                "motivo": "sem dispatch",
                "fonte_tentada": "dispatch-show --full " + tid,
            }
            unknown["parede"] = {
                "codigo": "carimbo-ausente",
                "motivo": "sem dispatch/reply",
                "fonte_tentada": "task-list --full " + tid,
            }
        if "eta_executor" not in unknown:
            unknown["eta_executor"] = {
                "codigo": "carimbo-ausente",
                "motivo": "sem eta literal declarado nas fontes desta linha (dispatch/guia nao lidos alem dos carimbos nesta passada)",
                "fonte_tentada": "dispatch-show --full " + tid,
            }
        prop = PROPHECY.get(tid, {})
        anomalia = bool(
            parede is not None and prop.get("prev") is not None and parede > prop["prev"] + 2 * prop.get("sigma", 0)
        )
        fonte_hash = (
            "hashfonte "
            + hashlib.sha256(
                (
                    json.dumps(t, sort_keys=True, ensure_ascii=False)
                    + json.dumps(dshow or {}, sort_keys=True, ensure_ascii=False)
                ).encode()
            )
            .hexdigest()[:12]
            .upper()
        )
        rows.append(
            {
                "hop_ref": res.get("messageId") or tid,
                "run_id": run_id,
                "missao": MISSAO,
                "classe": CLASS_BY_TASK[tid],
                "executor": EXECUTOR_BY_TASK.get(tid) or executor_of(t),
                "servidor": "desconhecido",
                "t_dispatch": iso(t_dispatch),
                "t_start": iso(t_start),
                "t_reply": iso(t_reply),
                "ids": {"dispatch_id": disp_id, "task_id": tid, "reply_msg_id": res.get("messageId")},
                "msg_id": res.get("messageId") or tid,
                "task_id": tid,
                "dispatch_id": disp_id,
                "recuperabilidade_f1": {"3carimbos": "parede", "parede": "parede", "parcial": "parcial", "nao": "nao"}[
                    rec
                ],
                "fonte_hash": fonte_hash,
                "fila_s": fila,
                "execucao_s": execucao,
                "parede_s": parede,
                "recuperabilidade": rec,
                "prev_aeris_s": prop.get("prev"),
                "faixa_s": prop.get("faixa"),
                "sigma_s": prop.get("sigma"),
                "metodo": "cascata v1 por celula/classe/global (ver previsoes citadas)",
                "eta_executor_s": None,
                "eta_executor_fonte": None,
                "compromisso_virtus_s": prop.get("compromisso"),
                "motivo_divergencia": prop.get("motivo", ""),
                "fallback_usado": False,
                "ood": True,  # recomputado por celula abaixo (n_parede<5)
                "previsto_antes": tid in PROPHECY,
                "anomalia": anomalia,
                "arquivos_declarados": t.get("result", {}).get("filesModified", [])
                if isinstance(t.get("result"), dict)
                else [],
                "bloqueia": [],
                "desbloqueia": t.get("deps") or [],
                "janela_ate": None,
                "atualizado_em": NOW,
                "unknown_motivos": unknown,
                "proveniencia": {
                    "sistema": "run/task registry + dispatch-show",
                    "fonte_ids": [tid, disp_id],
                    "metodo": "coletor prospectivo R2 (brief_fetched_at como t_start fonte-2; schema unificado retro+prospectivo desde 2026-12-12)",
                },
            }
        )

# OOD recomputado por celula (classe x executor) deste dataset: n_parede<5 ou classe fora da taxonomia v1
TAXONOMY = {"inventario", "correcao-disjunta", "validacao", "gate", "consolidacao", "telemetria", "integracao"}
_cell_counts = {}
for _r in rows:
    _k = (_r["classe"], _r["executor"])
    _cell_counts.setdefault(_k, 0)
    if _r["parede_s"] is not None:
        _cell_counts[_k] += 1
for _r in rows:
    _r["ood"] = (_cell_counts[(_r["classe"], _r["executor"])] < 5) or (_r["classe"] not in TAXONOMY)

rows.sort(key=lambda r: r["t_dispatch"] or "")
with open(OUT_JSONL, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

rec_counts = Counter(r["recuperabilidade"] for r in rows)
lines = []
lines.append("# Coletor prospectivo R2 — hops da missao (gerado pelo coletor, nao editar a mao)")
lines.append("")
lines.append(f"- Gerado em {NOW} por benchmarks-v2-coletor-prospectivo.py sobre os runs {', '.join(RUNS)}.")
lines.append(
    f"- Denominador: tasks vistas nos runs = {total_tasks_seen}; linhas prospectivas emitidas = {len(rows)}; fora do escopo/sem dispatch nesta coleta = {len(skipped)}: {', '.join(skipped)}"
)
lines.append("- Recuperabilidade por hop (denominador = hops despachados nestes runs com dispatch registrado):")
for r in rows:
    lines.append(
        f"- `{r['hop_ref']}` task={r['ids']['task_id']} dispatch={r['ids']['dispatch_id']} recuperabilidade={r['recuperabilidade']} parede_s={r['parede_s']} fila_s={r['fila_s']} execucao_s={r['execucao_s']}"
    )
lines.append(f"- Totais: linhas={len(rows)} por classe-recuperabilidade: {dict(rec_counts)}")
lines.append(
    "- Identidade fila+execucao=parede (tol<=1s) conferivel nas linhas 3carimbos; demais linhas com null declarados em unknown_motivos."
)
lines.append("")
OUT_MD.write_text("\n".join(lines), encoding="utf-8", newline="\n")
print(
    json.dumps(
        {"rows": len(rows), "recuperabilidade": dict(rec_counts), "out_jsonl": str(OUT_JSONL), "out_md": str(OUT_MD)},
        ensure_ascii=False,
    )
)
