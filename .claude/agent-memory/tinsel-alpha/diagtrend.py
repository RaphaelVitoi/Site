"""Captura snapshot de memoria do Orca (diagnostics memory) e anexa em memtrend.jsonl.

Uso: python diagtrend.py
Convencoes: append-only (nunca reescreve o log); dedup por minuto via leitura em
streaming da ultima linha nao-vazia (memoria O(1) em linhas); check-then-append
NAO e atomico — duplicidade eventual de minuto e tolerada pelo formato jsonl;
falhas de orca/parse/schema sao erros explicitos com exit code != 0 (nada anexado).
Valores null de memoria persistem como null no log (nunca viram 0.0).
"""

from datetime import datetime
import json
import math
from pathlib import Path
import statistics
import subprocess
import sys
from typing import NoReturn

LOGP = Path(__file__).resolve().with_name("memtrend.jsonl")
TIMEOUT_S = 60


def mb(n):
    return None if n is None else round(float(n) / 1048576, 1)


def fail(msg, code=3) -> NoReturn:
    print(f"diagtrend ERRO: {msg}", file=sys.stderr)
    raise SystemExit(code)


def run_orca():
    try:
        r = subprocess.run(
            ["orca", "diagnostics", "memory", "--json"], capture_output=True, text=True, timeout=TIMEOUT_S
        )
    except FileNotFoundError:
        fail("executavel 'orca' nao encontrado no PATH", 2)
    except subprocess.TimeoutExpired:
        fail(f"orca diagnostics memory estourou timeout de {TIMEOUT_S}s", 4)
    if r.returncode != 0:
        fail(f"orca retornou exit={r.returncode}: {(r.stderr or '')[:200]}")
    i = r.stdout.find("{")
    if i < 0:
        fail("stdout do orca sem JSON")
    try:
        return json.loads(r.stdout[i:])
    except json.JSONDecodeError as e:
        fail(f"stdout do orca nao e JSON valido: {e}")


def parse_history(raw):
    if raw is None:
        return []
    tokens = raw if isinstance(raw, list) else str(raw).replace(",", " ").split()
    vals = []
    for tok in tokens:
        try:
            v = float(tok)
        except (TypeError, ValueError):
            fail(f"valor de historico nao numerico: {tok!r} (schema do orca mudou?)", 5)
        if not math.isfinite(v):
            fail(f"valor de historico nao finito: {tok!r} (schema do orca mudou?)", 5)
        vals.append(v)
    return vals


def last_nonempty_line(path):
    last = ""
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                last = line
    return last


def build_stats(hist):
    return {
        "n": len(hist),
        "first_MB": mb(hist[0]) if hist else None,
        "last_MB": mb(hist[-1]) if hist else None,
        "min_MB": mb(min(hist)) if hist else None,
        "max_MB": mb(max(hist)) if hist else None,
        "mean_first10_MB": mb(statistics.mean(hist[:10])) if len(hist) >= 10 else None,
        "mean_last10_MB": mb(statistics.mean(hist[-10:])) if len(hist) >= 10 else None,
    }


def build_components(app):
    comps = {}
    for k in ("main", "renderer", "other"):
        v = app.get(k)
        if v is None:
            comps[k] = {"mem_MB": None, "priv_MB": None}
        elif not isinstance(v, dict):
            fail(f"componente {k} nao e dict — schema inesperado")
        else:
            comps[k] = {"mem_MB": mb(v.get("memory")), "priv_MB": mb(v.get("privateMemory"))}
    return comps


def append_if_new(rec, ts):
    if LOGP.exists():
        last = last_nonempty_line(LOGP)
        last_ts = ""
        if last:
            try:
                last_ts = json.loads(last).get("ts", "")
            except Exception:
                last_ts = ""
        if str(last_ts)[:16] == ts[:16]:
            print(json.dumps(rec, ensure_ascii=False))
            print("dedup: registro do mesmo minuto ja existe; nada anexado")
            return
    with LOGP.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False, indent=1))
    print("log:", LOGP)


def main():
    data = run_orca()
    if not isinstance(data, dict):
        fail("payload do orca nao e objeto JSON")
    result = data.get("result")
    app = None
    if isinstance(result, dict):
        app = result.get("app")
    if not isinstance(app, dict):
        fail("JSON sem result.app dict — schema inesperado")
    hist = parse_history(app.get("history"))
    stats = build_stats(hist)
    comps = build_components(app)
    now = datetime.now().astimezone()
    ts = now.strftime("%Y-%m-%dT%H:%M:%S%z")
    ts = ts[:-2] + ":" + ts[-2:]
    rec = {
        "ts": ts,
        "total_MB": mb(app.get("memory")),
        "private_MB": mb(app.get("privateMemory")),
        "components": comps,
        "history_stats": stats,
    }
    append_if_new(rec, ts)


if __name__ == "__main__":
    main()
