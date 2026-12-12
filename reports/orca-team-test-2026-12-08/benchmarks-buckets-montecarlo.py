"""Isomorphic bucket analysis + Monte Carlo predictive layer (2026-12-12).

Unified record per hop: {rotulo, sprint, classe, executor, tipo, prev, sigma,
faixa, real}. tipo: medicao-profunda | operacao | execucao (derivado do papel
do hop, declarado por linha). Sources: consolidado S5+S6 (Ars-verified),
Sprint7 Fase1+Fase2 consolidado messages (Virtus). Outlier treatment: Tukey
IQR fences + MAD flags (flagged, never deleted); lognormal fit with and
without flagged outliers. Monte Carlo: seeded lognormal simulation per bucket
(classe x executor with fallback classe/global), reporting predictive
quantiles and P(real > prev+2sigma_aeris). CFR reading: minimax-regret
commitment over MC scenarios {p10,p50,p90,p99} among candidate commitments
{média do bucket, mediana do bucket, mediana dos prevs Aeris}.
"""

from collections import defaultdict
import math
import random
import statistics

# (rotulo, classe, executor, tipo, prev, sigma, real)
HOPS = [
    ("S5-F1", "inventario", "Argus", "operacao", 176, 88, 102),
    ("S5-F2", "consolidacao", "Aeris", "operacao", 137, 75, 113),
    ("S5-F3", "validacao", "Artifex", "operacao", 93, 47, 153),
    ("S5-F4", "validacao", "Sentinela", "operacao", 93, 47, 83),
    ("S5-F5", "gate", "Ars", "operacao", 64, 32, 56),
    ("S5-F6", "drill", "Artifex", "medicao-profunda", 180, 90, 60),
    ("S6-F1", "inventario", "Argus", "operacao", 93, 47, 218),
    ("S6-F2", "consolidacao", "Aeris", "medicao-profunda", 137, 75, 234),
    ("S6-F3", "reprodutibilidade", "Artifex", "medicao-profunda", 240, 150, 1846),
    ("S6-F4", "consolidacao", "Aeris", "operacao", 89, 45, 73),
    ("S6-F5", "gate", "Ars", "operacao", 64, 32, 97),
    ("A1", "inventario", "Argus", "medicao-profunda", 102, 51, 194),
    ("A2", "inventario", "Argus", "medicao-profunda", 102, 51, 107),
    ("A3", "validacao", "Sentinela", "operacao", 93, 47, 187),
    ("A4", "inventario", "Artifex", "medicao-profunda", 102, 51, 211),
    ("B1", "gate", "Ars", "operacao", 64, 19, 81),
    ("C1", "correcao-disjunta", "Artifex", "execucao", 99, 50, 83),
    ("C2", "inventario", "Argus", "medicao-profunda", 107, 82, 80),
    ("C3", "correcao-disjunta", "Artifex", "execucao", 99, 50, 110),
    ("C4", "validacao", "Sentinela", "medicao-profunda", 102, 51, 424),
    ("C5", "gate", "Ars", "operacao", 64, 19, 52),
    ("A1'", "inventario", "Argus", "medicao-profunda", 105, 82, 135),
    ("A2'", "inventario", "Argus", "medicao-profunda", 105, 82, 578),
    ("A3'", "validacao", "Sentinela", "medicao-profunda", 110, 84, 282),
    ("A4'", "inventario", "Artifex", "operacao", 146, 97, 178),
    ("A5'", "consolidacao", "Kunstwollen", "operacao", 146, 97, 189),
    ("B2", "gate", "Ars", "operacao", 64, 19, 88),
    ("C2-1", "inventario", "Argus", "medicao-profunda", 121, None, 128),
    ("C2-2", "consolidacao", "Kunstwollen", "operacao", 182, None, 117),
    ("C2-G", "gate", "Ars", "operacao", 64, None, 69),
    ("EX-1", "correcao-disjunta", "Artifex", "execucao", 99, 30, 287),
    ("EX-2", "correcao-disjunta", "Artifex", "execucao", 99, 30, 151),
    ("EX-3", "validacao", "Sentinela", "medicao-profunda", 144, 123, 128),
    ("EX-4", "gate", "Ars", "operacao", 64, 19, 108),
]


def quantiles(xs, qs=(0.1, 0.25, 0.5, 0.75, 0.9, 0.95, 0.99)):
    s = sorted(xs)
    out = []
    for q in qs:
        i = min(len(s) - 1, max(0, round(q * (len(s) - 1))))
        out.append(s[i])
    return out


def mad(xs, med):
    return statistics.median([abs(x - med) for x in xs])


def bucket_stats(xs):
    med = statistics.median(xs)
    mean = statistics.fmean(xs)
    sd = statistics.pstdev(xs) if len(xs) > 1 else 0.0
    m = mad(xs, med)
    q1, _, _, q3, *_ = quantiles(xs, (0.25, 0.5, 0.75, 0.9, 0.95, 0.99))
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    out = [x for x in xs if x < lo or x > hi]
    return {"n": len(xs), "mean": mean, "sd": sd, "med": med, "mad": m, "q1": q1, "q3": q3, "outliers": out}


def lognormal_mc(xs, seed=42, draws=60000):
    logs = [math.log(x) for x in xs]
    mu = statistics.fmean(logs)
    sigma = statistics.pstdev(logs) if len(logs) > 1 else 0.3
    rng = random.Random(seed)  # noqa: S311 — simulacao Monte Carlo semeada, sem uso criptografico  # Record-Id: registro-2026-12-12-monte-carlo-s311
    sims = sorted(rng.lognormvariate(mu, sigma) for _ in range(draws))

    def pct(q):
        return sims[min(len(sims) - 1, int(q * len(sims)))]

    return mu, sigma, (pct(0.1), pct(0.5), pct(0.9), pct(0.95), pct(0.99))


print("== POR TIPO DE HOP (bucket primario)")
by_type = defaultdict(list)
for _, _, _, tipo, _, _, real in HOPS:
    by_type[tipo].append(real)
for tipo in ("operacao", "execucao", "medicao-profunda"):
    xs = by_type[tipo]
    st = bucket_stats(xs)
    print(
        f"{tipo}: n={st['n']} media={st['mean']:.0f} dp={st['sd']:.0f} mediana={st['med']:.0f} MAD={st['mad']:.0f} "
        f"IQR[{st['q1']:.0f},{st['q3']:.0f}] outliers={st['outliers']}"
    )

print("\n== POR CELULA classe x executor (n>=3)")
cells = defaultdict(list)
for _, classe, executor, _, _, _, real in HOPS:
    cells[(classe, executor)].append(real)
for key in sorted(cells):
    xs = cells[key]
    if len(xs) < 3:
        continue
    st = bucket_stats(xs)
    print(
        f"{key}: n={st['n']} media={st['mean']:.0f} dp={st['sd']:.0f} mediana={st['med']:.0f} MAD={st['mad']:.0f} outliers={st['outliers']}"
    )

print("\n== MONTE CARLO lognormal por tipo (robusto: com e sem outliers Tukey)")
for tipo in ("operacao", "execucao", "medicao-profunda"):
    xs = by_type[tipo]
    st = bucket_stats(xs)
    lo, hi = st["q1"] - 1.5 * (st["q3"] - st["q1"]), st["q3"] + 1.5 * (st["q3"] - st["q1"])
    clean = [x for x in xs if lo <= x <= hi]
    for label, data in (("todos", xs), ("sem-outliers", clean)):
        mu, sigma, (p10, p50, p90, p95, p99) = lognormal_mc(data)
        print(
            f"{tipo}/{label}: mu={mu:.2f} sigma={sigma:.2f} p10={p10:.0f} p50={p50:.0f} p90={p90:.0f} p95={p95:.0f} p99={p99:.0f}"
        )

print("\n== CFR (minimax regret) por tipo: cenarios MC todos-os-dados")
for tipo in ("operacao", "execucao", "medicao-profunda"):
    xs = by_type[tipo]
    prevs = [p for _, _, _, t, p, _, _ in HOPS if t == tipo]
    _, _, (p10, p50, p90, p95, p99) = lognormal_mc(xs)
    scenarios = {"p10": p10, "p50": p50, "p90": p90, "p99": p99}
    candidates = {
        "mediana_bucket": statistics.median(xs),
        "media_bucket": statistics.fmean(xs),
        "mediana_prev_aeris": statistics.median(prevs),
    }
    print(f"{tipo}: cenarios={ {k: round(v) for k, v in scenarios.items()} }")
    for name, commit in candidates.items():
        regrets = {k: abs(v - commit) for k, v in scenarios.items()}
        print(
            f"  {name}={commit:.0f} max_regret={max(regrets.values()):.0f} ({max(regrets.items(), key=lambda kv: kv[1])[0]})"
        )

print("\n== P(anomalia) por tipo sob MC (real > prev_mediano + 2*sigma_mediano_aeris)")
for tipo in ("operacao", "execucao", "medicao-profunda"):
    xs = by_type[tipo]
    prevs = [p for _, _, _, t, p, _, _ in HOPS if t == tipo]
    sigmas = [s for _, _, _, t, _, s, _ in HOPS if t == tipo and s]
    prev_med = statistics.median(prevs)
    sig_med = statistics.median(sigmas) if sigmas else prev_med / 2
    mu, sigma, _ = lognormal_mc(xs)
    rng = random.Random(7)  # noqa: S311 — simulacao Monte Carlo semeada, sem uso criptografico  # Record-Id: registro-2026-12-12-monte-carlo-s311
    draws = 60000
    hits = sum(1 for _ in range(draws) if rng.lognormvariate(mu, sigma) > prev_med + 2 * sig_med)
    print(f"{tipo}: limiar={prev_med + 2 * sig_med:.0f}s P(anomalia)={hits / draws:.1%}")
