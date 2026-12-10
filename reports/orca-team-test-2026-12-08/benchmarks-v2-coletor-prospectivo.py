"""Coletor prospectivo R2 (S6-F2): 3 carimbos/hop a partir dos registros do run.

Le task-list/dispatch-show do(s) run(s) da missao via CLI orca, monta 1 linha/hop
com t_dispatch/t_start/t_reply + ids estruturados, fila/exec so com 3 carimbos
(identidade tolerancia <=1s), e escreve o dataset prospectivo JSONL + relatorio MD.
t_start: started_at (ausente hoje) -> brief_fetched_at nao-null (fonte-2); sem fonte,
null declarado com codigo sem-started_at. Nunca deduz inicio de checkpoint.
Uso: python benchmarks-v2-coletor-prospectivo.py [--runs run_a1d74d387766,run_0807ed12c04b]
"""

import json, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSONL = HERE / "benchmarks-v2-prospectivo-2026-12-10.jsonl"
OUT_MD = HERE / "benchmarks-v2-prospectivo-2026-12-10.md"
RUNS = ["run_7d4f2e28b308"]
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# classe por task (declarada no coletor; F0/F1-F4 da Sprint 6 + espelho S5 via titulos)
CLASS_BY_TASK = {
    "task_dc332f291a2e": "inventario",
    "task_828060c64c9e": "consolidacao",
}
# prev/compromisso registrados por hop (fonte: replies prev_aeris + guias do coordinator)
PROPHECY = {
    "task_dc332f291a2e": {
        "prev": 93,
        "faixa": [42, 166],
        "sigma": 42,
        "compromisso": 93,
        "motivo": "",
        "fonte": "msg_40c7c0ef4398",
    },
    "task_828060c64c9e": {
        "prev": 137,
        "faixa": [98, 200],
        "sigma": 75,
        "compromisso": 137,
        "motivo": "",
        "fonte": "msg_fc5706f0cb57",
    },
}
OOD_BY_TASK = {
    "task_dc332f291a2e": False,
    "task_828060c64c9e": True,
}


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
            except Exception as e:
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
        rows.append(
            {
                "hop_ref": res.get("messageId") or tid,
                "run_id": run_id,
                "missao": "Sprint6",
                "classe": CLASS_BY_TASK[tid],
                "executor": {"task_dc332f291a2e": "Argus", "task_828060c64c9e": "Aeris"}.get(tid, executor_of(t)),
                "servidor": "desconhecido",
                "t_dispatch": iso(t_dispatch),
                "t_start": iso(t_start),
                "t_reply": iso(t_reply),
                "ids": {"dispatch_id": disp_id, "task_id": tid, "reply_msg_id": res.get("messageId")},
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
                "ood": OOD_BY_TASK.get(tid, True),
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
                    "metodo": "coletor prospectivo R2 (brief_fetched_at como t_start fonte-2)",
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

from collections import Counter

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
