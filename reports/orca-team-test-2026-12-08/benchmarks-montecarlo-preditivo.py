"""Monte Carlo preditivo dos hops da equipe Orca (2026-12-12).

Amostragem sintetica sobre os logs do Aeris (34 hops S5+S6+S7 com prev/real
e o corpus v2.1 de paredes derivadas):
- media aritmetica x ponderada por confiabilidade da fonte
  (consolidado Ars S5+S6 w=1,0; Sprint7 medido Virtus w=0,9; parede
  derivada v2.1 w=0,7) x mediana, por bucket de tipo de hop;
- outliers Tukey nomeados e tratados em tres variantes (incluidos,
  excluidos, winsorizados) — nunca deletados do historico;
- bootstrap nao-parametrico (re-amostragem com reposicao) e lognormal
  parametrico lado a lado: quantis preditivos do proximo hop;
- simulacao de sprint futura (10 hops, mistura observada de tipos):
  distribuicao do vies mediano e da contagem de anomalias sob a regra
  sigma antiga (mediana/2) vs sigma nova por tipo (medicao-profunda
  sigma=mediana) — a nova vale das proximas previsoes (design §5);
- decisao minimax-regret (CFR) do compromisso pontual entre candidatas
  {mediana, media aritmetica, media ponderada, minimax sobre cenarios}.

Saidas: JSONL de hops sinteticos nao gravado (so estatisticas); relatorio MD
ao lado do dataset. Sementes fixas: reproduzivel bit a bit.
"""

from collections import defaultdict
import json
import math
from pathlib import Path
import random
import statistics

BASE = (
    Path(__file__).resolve().parent
    if "__file__" in dir()
    else Path(r"C:\Users\rapha\.gemini\Site\reports\orca-team-test-2026-12-08")
)
HERE = Path(r"C:\Users\rapha\.gemini\Site\reports\orca-team-test-2026-12-08")
OUT_MD = HERE / "benchmarks-montecarlo-preditivo-2026-12-12.md"
rng = random.Random(20261212)  # noqa: S311 — simulacao Monte Carlo semeada, sem uso criptografico  # Record-Id: registro-2026-12-12-monte-carlo-s311

# (rotulo, classe, executor, tipo, prev, sigma_aeris, real, peso_fonte)
HOPS = [
    ("S5-F1", "inventario", "Argus", "operacao", 176, 88, 102, 1.0),
    ("S5-F2", "consolidacao", "Aeris", "operacao", 137, 75, 113, 1.0),
    ("S5-F3", "validacao", "Artifex", "operacao", 93, 47, 153, 1.0),
    ("S5-F4", "validacao", "Sentinela", "operacao", 93, 47, 83, 1.0),
    ("S5-F5", "gate", "Ars", "operacao", 64, 32, 56, 1.0),
    ("S5-F6", "drill", "Artifex", "medicao-profunda", 180, 90, 60, 1.0),
    ("S6-F1", "inventario", "Argus", "operacao", 93, 47, 218, 1.0),
    ("S6-F2", "consolidacao", "Aeris", "medicao-profunda", 137, 75, 234, 1.0),
    ("S6-F3", "reprodutibilidade", "Artifex", "medicao-profunda", 240, 150, 1846, 1.0),
    ("S6-F4", "consolidacao", "Aeris", "operacao", 89, 45, 73, 1.0),
    ("S6-F5", "gate", "Ars", "operacao", 64, 32, 97, 1.0),
    ("A1", "inventario", "Argus", "medicao-profunda", 102, 51, 194, 0.9),
    ("A2", "inventario", "Argus", "medicao-profunda", 102, 51, 107, 0.9),
    ("A3", "validacao", "Sentinela", "operacao", 93, 47, 187, 0.9),
    ("A4", "inventario", "Artifex", "medicao-profunda", 102, 51, 211, 0.9),
    ("B1", "gate", "Ars", "operacao", 64, 19, 81, 0.9),
    ("C1", "correcao-disjunta", "Artifex", "execucao", 99, 50, 83, 0.9),
    ("C2", "inventario", "Argus", "medicao-profunda", 107, 82, 80, 0.9),
    ("C3", "correcao-disjunta", "Artifex", "execucao", 99, 50, 110, 0.9),
    ("C4", "validacao", "Sentinela", "medicao-profunda", 102, 51, 424, 0.9),
    ("C5", "gate", "Ars", "operacao", 64, 19, 52, 0.9),
    ("A1'", "inventario", "Argus", "medicao-profunda", 105, 82, 135, 0.9),
    ("A2'", "inventario", "Argus", "medicao-profunda", 105, 82, 578, 0.9),
    ("A3'", "validacao", "Sentinela", "medicao-profunda", 110, 84, 282, 0.9),
    ("A4'", "inventario", "Artifex", "operacao", 146, 97, 178, 0.9),
    ("A5'", "consolidacao", "Kunstwollen", "operacao", 146, 97, 189, 0.9),
    ("B2", "gate", "Ars", "operacao", 64, 19, 88, 0.9),
    ("C2-1", "inventario", "Argus", "medicao-profunda", 121, None, 128, 0.9),
    ("C2-2", "consolidacao", "Kunstwollen", "operacao", 182, None, 117, 0.9),
    ("C2-G", "gate", "Ars", "operacao", 64, None, 69, 0.9),
    ("EX-1", "correcao-disjunta", "Artifex", "execucao", 99, 30, 287, 0.9),
    ("EX-2", "correcao-disjunta", "Artifex", "execucao", 99, 30, 151, 0.9),
    ("EX-3", "validacao", "Sentinela", "medicao-profunda", 144, 123, 128, 0.9),
    ("EX-4", "gate", "Ars", "operacao", 64, 19, 108, 0.9),
]


def wmean(xs, ws):
    return sum(x * w for x, w in zip(xs, ws, strict=True)) / sum(ws)


def tukey_bounds(xs):
    s = sorted(xs)
    q1 = s[round(0.25 * (len(s) - 1))]
    q3 = s[round(0.75 * (len(s) - 1))]
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr


def pct(sorted_xs, q):
    return sorted_xs[min(len(sorted_xs) - 1, int(q * len(sorted_xs)))]


def describe(name, xs, ws):
    med = statistics.median(xs)
    lo, hi = tukey_bounds(xs)
    outliers = [x for x in xs if x < lo or x > hi]
    clean = [x for x in xs if lo <= x <= hi]
    wins = [min(max(x, lo), hi) for x in xs]
    lines = [
        f"### {name} (n={len(xs)})",
        "",
        f"- media aritmetica: {statistics.fmean(xs):.1f}s | media ponderada (confiabilidade): {wmean(xs, ws):.1f}s | mediana: {med:.0f}s",
        f"- desvio padrao (pop.): {statistics.pstdev(xs) if len(xs) > 1 else 0:.1f}s | MAD: {statistics.median([abs(x - med) for x in xs]):.0f}s",
        f"- outliers Tukey [cercas {lo:.0f}, {hi:.0f}]: {outliers if outliers else 'nenhum'}",
        f"- media sem outliers: {statistics.fmean(clean):.1f}s (n={len(clean)}) | winsorizada: {statistics.fmean(wins):.1f}s",
        "",
    ]
    return lines, clean, wins


def bootstrap_quantiles(xs, draws=60000):
    sims = sorted(rng.choice(xs) for _ in range(draws))
    return (pct(sims, 0.1), pct(sims, 0.5), pct(sims, 0.9), pct(sims, 0.95), pct(sims, 0.99))


def lognormal_quantiles(xs, draws=60000):
    logs = [math.log(x) for x in xs]
    mu = statistics.fmean(logs)
    sigma = statistics.pstdev(logs) if len(logs) > 1 else 0.3
    sims = sorted(rng.lognormvariate(mu, sigma) for _ in range(draws))
    return (pct(sims, 0.1), pct(sims, 0.5), pct(sims, 0.9), pct(sims, 0.95), pct(sims, 0.99))


report = [
    "# Monte Carlo preditivo — buckets isomorficos (2026-12-12)",
    "",
    "Gerado por `benchmarks-montecarlo-preditivo.py` sobre os 34 hops S5+S6+S7 e o corpus v2.1. "
    "Amostragem sintetica: bootstrap empirico com reposicao (semente 20261212) + lognormal parametrico, "
    "lado a lado. Outliers Tukey nomeados e mantidos nas variantes explicitas (incluidos/excluidos/winsorizados) — "
    "nunca deletados do historico. Medias: aritmetica, ponderada por confiabilidade da fonte "
    "(consolidado Ars w=1,0; Sprint7 w=0,9; parede derivada v2.1 w=0,7) e mediana.",
    "",
]

by_type = defaultdict(list)
by_type_w = defaultdict(list)
for _, _, _, tipo, _, _, real, w in HOPS:
    by_type[tipo].append(real)
    by_type_w[tipo].append(w)

bucket_info = {}
for tipo in ("operacao", "execucao", "medicao-profunda"):
    xs, ws = by_type[tipo], by_type_w[tipo]
    lines, clean, wins = describe(tipo, xs, ws)
    report += lines
    boot = bootstrap_quantiles(xs)
    boot_clean = bootstrap_quantiles(clean)
    logn = lognormal_quantiles(xs)
    report += [
        f"- bootstrap (todos): p10={boot[0]:.0f} p50={boot[1]:.0f} p90={boot[2]:.0f} p95={boot[3]:.0f} p99={boot[4]:.0f}",
        f"- bootstrap (sem outliers): p10={boot_clean[0]:.0f} p50={boot_clean[1]:.0f} p90={boot_clean[2]:.0f} p95={boot_clean[3]:.0f} p99={boot_clean[4]:.0f}",
        f"- lognormal (todos): p10={logn[0]:.0f} p50={logn[1]:.0f} p90={logn[2]:.0f} p95={logn[3]:.0f} p99={logn[4]:.0f}",
        "",
    ]
    bucket_info[tipo] = {
        "xs": xs,
        "clean": clean,
        "boot": boot,
        "prevs": [p for _, _, _, t, p, _, _, _ in HOPS if t == tipo],
    }

# Corpus cru-mailbox do v2.1 (parede derivada, peso 0,7): distribuicao empirica propria.
v21 = HERE / "benchmarks-v2-1-2026-12-12.jsonl"
cru = []
if v21.is_file():
    for ln in v21.read_text(encoding="utf-8").splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        if str(r.get("classe", "")).startswith("cru:") and r.get("parede_s") is not None:
            cru.append(r["parede_s"])
if cru:
    lines, _, _ = describe("cru-mailbox (v2.1 derivado, peso 0,7)", cru, [0.7] * len(cru))
    report += lines
    boot = bootstrap_quantiles(cru)
    report += [
        f"- bootstrap: p10={boot[0]:.0f} p50={boot[1]:.0f} p90={boot[2]:.0f} p95={boot[3]:.0f} p99={boot[4]:.0f}",
        "",
    ]

# Sprint futura simulada: 10 hops na mistura observada de tipos; vies mediano e anomalias sob sigma antiga vs nova.
report += [
    "## Sprint futura simulada (10 hops, mistura observada de tipos)",
    "",
    "- prev por hop = mediana do bucket de tipo (calibrada); sigma antiga = mediana/2; sigma nova = mediana/2 em operacao/execucao e mediana em medicao-profunda.",
    "- anomalia = real sintetico > prev + 2*sigma_regra.",
    "",
]
tipos = list(by_type)
weights = [len(by_type[t]) for t in tipos]
sprints = 4000
for regra in ("sigma-antiga", "sigma-nova"):
    biases, anom_counts = [], []
    rng_sprint = random.Random(99 if regra == "sigma-antiga" else 100)  # noqa: S311 — simulacao Monte Carlo semeada, sem uso criptografico  # Record-Id: registro-2026-12-12-monte-carlo-s311
    for _ in range(sprints):
        chosen = rng_sprint.choices(tipos, weights=weights, k=10)
        ratios, anoms = [], 0
        for t in chosen:
            real = rng_sprint.choice(by_type[t])
            prev = statistics.median(by_type[t])
            sigma = prev / 2 if (regra == "sigma-antiga" or t != "medicao-profunda") else prev
            ratios.append(prev / real)
            anoms += 1 if real > prev + 2 * sigma else 0
        biases.append(statistics.median(ratios))
        anom_counts.append(anoms)
    biases_sorted = sorted(biases)
    report.append(
        f"- {regra}: vies mediano da sprint p10={pct(biases_sorted, 0.1):.2f} p50={pct(biases_sorted, 0.5):.2f} p90={pct(biases_sorted, 0.9):.2f}; "
        f"P(vies em [0,80;1,25])={sum(1 for b in biases if 0.8 <= b <= 1.25) / sprints:.1%}; "
        f"anomalias/sprint media={statistics.fmean(anom_counts):.1f} (P(>=2)={sum(1 for c in anom_counts if c >= 2) / sprints:.1%})"
    )
report.append("")

# CFR minimax-regret: cenarios bootstrap p10/p50/p90/p99 por tipo; candidatas mediana/media/ponderada/prev-aeris.
report += ["## Decisao minimax-regret (CFR) do compromisso pontual por tipo", ""]
for tipo in ("operacao", "execucao", "medicao-profunda"):
    xs = by_type[tipo]
    ws = by_type_w[tipo]
    boot = bootstrap_quantiles(xs)
    scenarios = {"p10": boot[0], "p50": boot[1], "p90": boot[2], "p99": boot[4]}
    candidates = {
        "mediana": statistics.median(xs),
        "media": statistics.fmean(xs),
        "media_ponderada": wmean(xs, ws),
        "prev_mediano_aeris": statistics.median(bucket_info[tipo]["prevs"]),
    }
    scored = {name: max(abs(v - c) for v in scenarios.values()) for name, c in candidates.items()}
    best = min(scored.items(), key=lambda kv: kv[1])[0]
    report.append(
        f"- {tipo}: cenarios={ {k: round(v) for k, v in scenarios.items()} } minimax={best} "
        f"(max_regret: " + ", ".join(f"{k}={v:.0f}" for k, v in scored.items()) + ")"
    )
report.append("")

OUT_MD.write_text("\n".join(report) + "\n", encoding="utf-8", newline="\n")
print("\n".join(report))
