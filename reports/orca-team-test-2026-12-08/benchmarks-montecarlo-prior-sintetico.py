"""Camada 0 do Monte Carlo integrado — base sintetica (prior) e pooling parcial.

Resolve as tres ressalvas carregadas desde a rodada de buckets:

1. Cauda como convencao de modelo: o p99 deixa de ser ponto bootstrap
   (teto observado) ou lognormal (forma assumida) e vira estimativa com
   incerteza de hiperparametro (MC sobre mu/sigma posteriores) + cross-check
   GPD (peaks-over-threshold) com intervalo bootstrap. Decisao de cauda
   passa a citar o intervalo, nao um ponto.
2. Execucao n=4: pooling parcial hierarquico — prior sintetico de alta
   probabilidade (pseudo-contagem n0=8 centrada no nivel global ponderado,
   deslocado pelo fator de tendencia TimesFM 2.5 neural) com desvio
   declarado. O posterior preditivo t e sugestao COM peso declarado
   (67% prior), nao estatistica seca de 4 pontos.
3. Proveniencia S5+S6 disputada (Aeris, anomalia nº5): tres cenarios
   declarados — A como apresentado, B disputados com peso 0,5, C disputados
   excluidos — com SD de sensibilidade entre cenarios. O pooled 0,784 vira
   faixa entre cenarios, nao ponto herdado em silencio.

Os hiperparametros da base (n0, mu0, sigma0) sao a v1 arbitrada desta
rodada: calibracao continua por arbitragem do Tier 0, handoff/relatorio
do Tier 1, monitoramento sobre a equipe e automacoes diarias (coleta
23:30 do Aeris) e reforco §13 — ver skill montecarlo-integrado, camada 0.

Execucao: cwd = raiz do Site, .venv/Scripts/python.exe explicito.
Semente fixa (numpy PCG64 20261212); saidas deterministicas.
"""

from collections import defaultdict
from datetime import datetime
import json
import math
from pathlib import Path
import statistics

import numpy as np
from scipy import stats

from engine.timesfm_engine import ExecutionMode, TimesFMEngine

try:
    import vl_convert as vlc
except ImportError:  # pragma: no cover - dependencia opcional de renderizacao
    vlc = None

HERE = Path(r"C:\Users\rapha\.gemini\Site\reports\orca-team-test-2026-12-08")
OUT_MD = HERE / "benchmarks-montecarlo-prior-sintetico-2026-12-12.md"
OUT_SPEC = HERE / "benchmarks-vegalite-prior-preditivo.json"
OUT_PRIOR = HERE / "benchmarks-prior-posterior.json"
N0 = 8  # pseudo-contagem da base sintetica (v1 arbitrada, calibrável)
HYPER_DRAWS = 50_000
rng = np.random.default_rng(20261212)

# (rotulo, tipo, prev, real, peso_base) — subconjunto dos hops S5+S6+S7
HOPS = [
    ("S5-F1", "operacao", 176, 102, 1.0),
    ("S5-F2", "operacao", 137, 113, 1.0),
    ("S5-F3", "operacao", 93, 153, 1.0),
    ("S5-F4", "operacao", 93, 83, 1.0),
    ("S5-F5", "operacao", 64, 56, 1.0),
    ("S5-F6", "medicao-profunda", 180, 60, 1.0),
    ("S6-F1", "operacao", 93, 218, 1.0),
    ("S6-F2", "medicao-profunda", 137, 234, 1.0),
    ("S6-F3", "medicao-profunda", 240, 1846, 1.0),
    ("S6-F4", "operacao", 89, 73, 1.0),
    ("S6-F5", "operacao", 64, 97, 1.0),
    ("A1", "medicao-profunda", 102, 194, 0.9),
    ("A2", "medicao-profunda", 102, 107, 0.9),
    ("A3", "operacao", 93, 187, 0.9),
    ("A4", "medicao-profunda", 102, 211, 0.9),
    ("B1", "operacao", 64, 81, 0.9),
    ("C1", "execucao", 99, 83, 0.9),
    ("C2", "medicao-profunda", 107, 80, 0.9),
    ("C3", "execucao", 99, 110, 0.9),
    ("C4", "medicao-profunda", 102, 424, 0.9),
    ("C5", "operacao", 64, 52, 0.9),
    ("A1'", "medicao-profunda", 105, 135, 0.9),
    ("A2'", "medicao-profunda", 105, 578, 0.9),
    ("A3'", "medicao-profunda", 110, 282, 0.9),
    ("A4'", "operacao", 146, 178, 0.9),
    ("A5'", "operacao", 146, 189, 0.9),
    ("B2", "operacao", 64, 88, 0.9),
    ("C2-1", "medicao-profunda", 121, 128, 0.9),
    ("C2-2", "operacao", 182, 117, 0.9),
    ("C2-G", "operacao", 64, 69, 0.9),
    ("EX-1", "execucao", 99, 287, 0.9),
    ("EX-2", "execucao", 99, 151, 0.9),
    ("EX-3", "medicao-profunda", 144, 128, 0.9),
    ("EX-4", "operacao", 64, 108, 0.9),
]
TIPOS = ("operacao", "execucao", "medicao-profunda")
DISPUTED = {rot for rot, *_ in HOPS if rot.startswith("S5-") or rot == "S6-F3"}


def scenario_weights(name):
    if name == "A":
        return {rot: w for rot, _, _, _, w in HOPS}
    if name == "B":
        return {rot: (w * 0.5 if rot in DISPUTED else w) for rot, _, _, _, w in HOPS}
    return {rot: (0.0 if rot in DISPUTED else w) for rot, _, _, _, w in HOPS}  # C


def timesfm_trend_factors():
    """Fator de tendencia neural por tipo (contrato L1, engine.timesfm_engine)."""
    by_type = defaultdict(list)
    for _, tipo, _, real, _ in HOPS:
        by_type[tipo].append(float(real))
    factors, notes = {}, {}
    for tipo in TIPOS:
        series = by_type[tipo]
        eng = TimesFMEngine(mode=ExecutionMode.COMMERCIAL_PRODUCTION, preferred_model_key="timesfm-2.5-200m")
        note = "neural timesfm-2.5-200m"
        try:
            eng.load_pretrained_weights(local_files_only=True)
            res = eng.forecast_univariate(series=series, horizon=10, target_name=f"hop_{tipo}")
            spread = max(res.mean_prediction) - min(res.mean_prediction)
            if not res.weights_loaded or spread <= 1e-6:
                raise ValueError(f"neural degenerado (spread {spread:.2e})")
            mean_pred = res.mean_prediction
        except Exception as exc:  # pylint: disable=broad-except
            eng2 = TimesFMEngine(mode=ExecutionMode.COMMERCIAL_PRODUCTION, preferred_model_key="timesfm-2.5-200m")
            res = eng2.forecast_univariate(series=series, horizon=10, target_name=f"hop_{tipo}")
            mean_pred = res.mean_prediction
            note = f"analitico (neural indisponivel: {type(exc).__name__})"
        med = statistics.median(series)
        raw = statistics.fmean(mean_pred[:3]) / med
        capped = min(1.25, max(0.8, raw))
        weight = len(series) / (len(series) + 20)
        factors[tipo] = 1.0 + weight * (capped - 1.0)
        notes[tipo] = f"{note}; bruto {raw:.2f} limitado {capped:.2f} peso {weight:.2f}"
    return factors, notes


def posterior(tipo_rows, weights, mu0, sigma0):
    """Pooling parcial log-normal: posterior (mu, sigma, df) por bucket."""
    ys = np.array([math.log(real) for _, _, _, real, _ in tipo_rows])
    ws = np.array([weights[rot] for rot, *_ in tipo_rows])
    keep = ws > 0
    ys, ws = ys[keep], ws[keep]
    neff = float(ws.sum())
    ybar = float((ws * ys).sum() / neff) if neff > 0 else mu0
    mu_post = (N0 * mu0 + ws.sum() * ybar) / (N0 + neff)
    ss_data = float((ws * (ys - ybar) ** 2).sum())
    ss_prior = (N0 - 1) * sigma0**2 + (N0 * neff / (N0 + neff)) * (mu0 - ybar) ** 2
    df = max(2, round(N0 + neff - 1))
    sigma_post = math.sqrt((ss_data + ss_prior) / df)
    return mu_post, sigma_post, df, neff


def predictive_quantiles(mu_post, sigma_post, df, neff):
    scale = sigma_post * math.sqrt(1.0 + 1.0 / (N0 + neff))
    qs = (0.1, 0.5, 0.9, 0.95, 0.99)
    return tuple(float(np.exp(stats.t.ppf(q, df, loc=mu_post, scale=scale))) for q in qs)


def hyper_p99_interval(mu_post, sigma_post, df, neff):
    """Distribuicao do p99 sob incerteza de hiperparametros (MC semeado)."""
    total_n = N0 + neff
    mu_star = rng.normal(mu_post, sigma_post / math.sqrt(total_n), HYPER_DRAWS)
    chi = rng.chisquare(df, HYPER_DRAWS)
    sig_star = np.sqrt(sigma_post**2 * df / np.maximum(chi, 1e-9))
    t99 = float(stats.t.ppf(0.99, df))
    p99_star = np.exp(mu_star + t99 * sig_star * math.sqrt(1.0 + 1.0 / total_n))
    return tuple(float(np.percentile(p99_star, q)) for q in (10, 50, 90))


def gpd_p99(xs):
    """Peaks-over-threshold (limiar p80) com IC bootstrap das excedencias."""
    arr = np.asarray(xs, dtype=float)
    u = float(np.percentile(arr, 80))
    exc = arr[arr > u] - u
    if len(exc) < 4:
        return None

    def p99_from(sample):
        try:
            shape, _, scale = stats.genpareto.fit(sample, floc=0)
        except Exception:  # pylint: disable=broad-except
            return None
        pu = len(sample) / len(arr)
        if shape > 1e-6:
            return float(u + (scale / shape) * (((1 - 0.99) / pu) ** (-shape) - 1))
        return float(u - scale * math.log((1 - 0.99) / pu))

    base = p99_from(exc)
    if base is None:
        return None
    boots = []
    for _ in range(200):
        b = p99_from(rng.choice(exc, size=len(exc), replace=True))
        if b is not None and np.isfinite(b):
            boots.append(b)
    if not boots:
        return (base, base, base)
    return (float(np.percentile(boots, 10)), base, float(np.percentile(boots, 90)))


def main():
    factors, fnote = timesfm_trend_factors()
    scen = {name: scenario_weights(name) for name in ("A", "B", "C")}

    # Nivel global do cenario A (base do prior): media/dp log ponderados
    ys_all = np.array([math.log(real) for _, _, _, real, _ in HOPS])
    ws_all = np.array([scen["A"][rot] for rot, *_ in HOPS])
    mu_global = float((ws_all * ys_all).sum() / ws_all.sum())
    sigma_global = float(np.sqrt((ws_all * (ys_all - mu_global) ** 2).sum() / ws_all.sum()))

    by_type = {t: [h for h in HOPS if h[1] == t] for t in TIPOS}
    lines = [
        "---",
        "id: registro-2026-12-12-montecarlo-prior-sintetico",
        "tipo: registro",
        "escopo: Site",
        "ecossistema: nexus-sota",
        "autor: tinsel-alpha-free",
        f"criado_em: {datetime.now().astimezone().isoformat(timespec='seconds')}",
        "commit: 8c6f60d2",
        "classes: [interno, medido]",
        "config_medida:",
        "  raiz: C:/Users/rapha/.gemini/Site",
        "  branch: master",
        "  data_das_medicoes: 2026-12-12",
        "caminhos:",
        '  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-prior-sintetico.py"',
        '  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-prior-sintetico-2026-12-12.md"',
        "verificado:",
        '  - "base sintetica v1: prior log-normal por bucket com pseudo-contagem n0=8 (alta probabilidade declarada), centro = nivel global ponderado deslocado pelo fator de tendencia TimesFM 2.5 neural, sigma0 = dispersao log global; posterior preditivo t com incerteza de hiperparametro por MC semeado (50k)"',
        '  - "cenarios de proveniencia A/B/C sobre os disputados S5-F1..F6 + S6-F3 com SD de sensibilidade reportado por quantidade-chave"',
        '  - "cauda em 4 vias por bucket: bootstrap (teto observado), lognormal, preditiva t com intervalo de hiperparametro, GPD peaks-over-threshold com IC bootstrap"',
        '  - "sidecar benchmarks-prior-posterior.json (posterior cenario A) consumido pelo MC integrado como candidata prior_p50 no ensemble de compromisso"',
        '  - "renderizacao PNG/SVG da spec via vl-convert quando disponivel no venv (declarada na secao de saidas)"',
        "nao_verificado:",
        '  - "hiperparametros da base (n0=8, blend de centro) sao v1 arbitrada — calibracao por arbitragem/handoff/monitoramento diario/RL (skill montecarlo-integrado, camada 0); forma GPD instavel em excedencias pequenas (IC largo declarado)"',
        "---",
        "",
        "# Camada 0 — base sintetica, pooling parcial e cenarios de proveniencia (2026-12-12)",
        "",
        f"Gerado por `benchmarks-montecarlo-prior-sintetico.py` (skill `montecarlo-integrado`, camada 0; contrato temporal L1 `timesfm-forecasting`). Nivel global log: mu={mu_global:.3f} sigma={sigma_global:.3f} (ponderado, cenario A). Prior por bucket: mu0 = mu_global + log(fator_tendencia), sigma0 = sigma_global, n0={N0}.",
        "",
    ]
    spec_values = []
    scen_post = {}
    for scen_name in ("A", "B", "C"):
        scen_post[scen_name] = {}
        for tipo in TIPOS:
            mu0 = mu_global + math.log(factors[tipo])
            mu_post, sigma_post, df, neff = posterior(by_type[tipo], scen[scen_name], mu0, sigma_global)
            scen_post[scen_name][tipo] = (mu_post, sigma_post, df, neff, mu0)

    for tipo in TIPOS:
        rows = by_type[tipo]
        xs = [real for _, _, _, real, _ in rows]
        mu_post, sigma_post, df, neff, mu0 = scen_post["A"][tipo]
        prior_w = N0 / (N0 + neff)
        qs = predictive_quantiles(mu_post, sigma_post, df, neff)
        lo99, med99, hi99 = hyper_p99_interval(mu_post, sigma_post, df, neff)
        boot99 = max(xs)
        logs = [math.log(x) for x in xs]
        logn99 = float(np.exp(stats.norm.ppf(0.99, loc=statistics.fmean(logs), scale=statistics.pstdev(logs) or 0.3)))
        gpd = gpd_p99(xs)
        gpd_txt = f"GPD p99={gpd[1]:.0f} [{gpd[0]:.0f}; {gpd[2]:.0f}]" if gpd else "GPD indisponivel (excedencias <4)"
        lines += [
            f"## Bucket {tipo} (n={len(xs)}, peso prior {prior_w:.0%})",
            "",
            f"- tendencia TimesFM [{fnote[tipo]}]: fator={factors[tipo]:.3f}; mu0={mu0:.3f} (prior), posterior mu={mu_post:.3f} sigma={sigma_post:.3f} df={df} n_eff={neff:.1f}",
            f"- preditiva t: p10={qs[0]:.0f} p50={qs[1]:.0f} p90={qs[2]:.0f} p95={qs[3]:.0f} p99={qs[4]:.0f} (intervalo de hiperparametro do p99: [{lo99:.0f}; {hi99:.0f}], mediana {med99:.0f})",
            f"- cauda 4 vias (p99): bootstrap-teto={boot99:.0f} | lognormal={logn99:.0f} | t-preditiva={qs[4]:.0f} [{lo99:.0f}; {hi99:.0f}] | {gpd_txt}",
            "",
        ]
        for level, val in zip(("p50", "p90", "p99"), (qs[1], qs[2], qs[4]), strict=True):
            spec_values.append(
                {
                    "bucket": tipo,
                    "quantil": level,
                    "estimativa_s": round(val, 1),
                    "lo_s": round(qs[0] if level == "p50" else lo99 if level == "p99" else qs[1], 1),
                    "hi_s": round(qs[2] if level == "p50" else hi99 if level == "p99" else qs[4], 1),
                }
            )

    prior_sidecar = {}
    for tipo in TIPOS:
        mu_p, sig_p, df_p, neff_p, _ = scen_post["A"][tipo]
        q = predictive_quantiles(mu_p, sig_p, df_p, neff_p)
        prior_sidecar[tipo] = {
            "p10": round(q[0], 1),
            "p50": round(q[1], 1),
            "p90": round(q[2], 1),
            "p95": round(q[3], 1),
            "p99": round(q[4], 1),
            "df": df_p,
            "n_efetivo": round(neff_p, 1),
            "peso_prior": round(N0 / (N0 + neff_p), 3),
        }
    OUT_PRIOR.write_text(json.dumps(prior_sidecar, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

    lines += ["## Execucao (n=4) — antes/depois do pooling", ""]
    xs_e = [real for _, _, _, real, _ in by_type["execucao"]]
    mu_post, sigma_post, df, neff, _ = scen_post["A"]["execucao"]
    qs_e = predictive_quantiles(mu_post, sigma_post, df, neff)
    lines.append(
        f"- empirico puro (n=4): mediana {statistics.median(xs_e):.0f}s media {statistics.fmean(xs_e):.0f}s — sugestao sem denominador. "
        f"Com a base: prior pesa {N0 / (N0 + neff):.0%}, preditiva t p50={qs_e[1]:.0f} p90={qs_e[2]:.0f} p99={qs_e[4]:.0f} (df={df}) — "
        "o numero continua sugestao, mas agora com peso e dispersao declarados e encolhendo para o global na medida do prior."
    )
    lines.append("")

    lines += ["## Proveniencia S5+S6 disputada — cenarios A/B/C", ""]
    for scen_name in ("A", "B", "C"):
        keep = [h for h in HOPS if scen[scen_name][h[0]] > 0]
        bias = statistics.median([prev / real for _, _, prev, real, _ in keep])
        lines.append(f"- cenario {scen_name} (linhas={len(keep)}): vies mediano pooled prev/real={bias:.3f}")
    sens = []
    for tipo in TIPOS:
        p50s, p90s, p99s = [], [], []
        for scen_name in ("A", "B", "C"):
            mu_p, sig_p, df_p, neff_p, _ = scen_post[scen_name][tipo]
            q = predictive_quantiles(mu_p, sig_p, df_p, neff_p)
            p50s.append(q[1])
            p90s.append(q[2])
            p99s.append(q[4])
        sens.append(
            f"{tipo}: SD entre cenarios p50={statistics.pstdev(p50s):.0f}s p90={statistics.pstdev(p90s):.0f}s p99={statistics.pstdev(p99s):.0f}s"
        )
    lines += ["- sensibilidade (SD entre A/B/C): " + "; ".join(sens), ""]
    lines.append(
        "Leitura: o pooled deixa de ser um ponto herdado — vieses por cenario acima e SD de sensibilidade por bucket quantificam o custo da disputa. "
        "Se SD de sensibilidade do p50 superar ~10% da mediana do bucket, a proveniencia vira item de arbitragem (handoff), nao de ajuste silencioso."
    )
    lines.append("")

    lines += [
        "## Governanca de calibracao da base",
        "",
        "- **Arbitragem (Tier 0):** n0, centros e caps sao v1; mudanca de hiperparametro e decisao registrada, nao edicao silenciosa.",
        "- **Handoff/relatorio (Tier 1):** esta rodada e o relatorio de calibracao inicial; Aeris e Kunstwollen recebem a base pela skill (camada 0) e registram desvios no longitudinal.",
        "- **Monitoramento diario:** coleta 23:30 do Aeris + higiene do Tier 1 recalibram com denominadores vivos (backtest de quais quantis empiricos caem nos intervalos preditos).",
        "- **Reforco (§13):** sinal por hop (real dentro/fora da faixa preditiva) alimenta o posterior; prior que erra sistematicamente e revisto no no — linhas historicas nunca sao deletadas.",
        "",
    ]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    spec = {
        "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
        "title": "Preditiva t por bucket (camada 0) — estimativa e intervalo por quantil",
        "data": {"values": spec_values},
        "encoding": {
            "y": {"field": "bucket", "type": "nominal", "title": "tipo de hop"},
            "x": {"field": "estimativa_s", "type": "quantitative", "title": "duracao predita (s)"},
            "color": {"field": "quantil", "type": "nominal", "title": "quantil preditivo"},
            "tooltip": [
                {"field": "bucket", "type": "nominal"},
                {"field": "quantil", "type": "nominal"},
                {"field": "estimativa_s", "type": "quantitative"},
                {"field": "lo_s", "type": "quantitative"},
                {"field": "hi_s", "type": "quantitative"},
            ],
        },
        "layer": [
            {
                "mark": "errorbar",
                "encoding": {
                    "x": {"field": "lo_s", "type": "quantitative"},
                    "x2": {"field": "hi_s", "type": "quantitative"},
                },
            },
            {"mark": {"type": "point", "filled": True, "size": 90}},
        ],
        "width": 560,
        "height": 220,
    }
    OUT_SPEC.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    rendered = []
    if vlc is not None:
        png = vlc.vegalite_to_png(spec, scale=2)
        svg = vlc.vegalite_to_svg(spec)
        (HERE / "benchmarks-vegalite-prior-preditivo.png").write_bytes(png)
        (HERE / "benchmarks-vegalite-prior-preditivo.svg").write_text(svg, encoding="utf-8", newline="\n")
        rendered = [
            ("benchmarks-vegalite-prior-preditivo.png", len(png)),
            ("benchmarks-vegalite-prior-preditivo.svg", len(svg)),
        ]
    lines += ["## Saidas renderizadas (Vega-Lite via vl-convert)", ""]
    if rendered:
        lines += [f"- {name} ({size} bytes)" for name, size in rendered] + [""]
    else:
        lines += ["- vl-convert ausente no venv: spec JSON e o artefato (renderizacao declarada pendente)", ""]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lines))
    print(f"spec: {OUT_SPEC.name} ({len(spec_values)} valores)")


if __name__ == "__main__":
    main()
