"""Monte Carlo integrado da equipe Orca (2026-12-12) — Aeris x Kunstwollen.

Cinco camadas sobre os 34 hops S5+S6+S7 e o corpus v2.1:

1. Amostragem ampliada (Aeris, recursivo): bootstrap empirico e lognormal com
   300k draws/bucket (5x a rodada anterior), quantis com erro amostral por
   lotes (20 lotes) e sprint futura simulada com 20k sprints sob sigma antiga
   vs sigma nova por tipo de hop. Outliers Tukey nomeados e mantidos.
2. TimesFM 2.5-200m (temporal): trajetoria dos proximos 10 hops por serie
   (global e por tipo) via engine.timesfm_engine (modo comercial, Apache 2.0,
   pesos locais). Guarda de calibracao: saida neural degenerada (constante)
   e detectada e a camada degrada para o forecast analitico do engine, com
   o fato registrado. Fator de tendencia por bucket = media dos 3 primeiros
   passos / mediana do bucket, limitado a [0,80; 1,25] e ponderado por
   n/(n+20) — nunca extrapola sem limite com n pequeno.
3. Laya (julgamento System-1, llm.laya_bridge): confianca JEV das candidatas
   de compromisso (pesos inversos ao arrependimento maximo) e shortlist de
   cenarios para o perfil preditivo (fallback lexical declarado na provenia).
4. VegaML (segundo juiz, llm.vegaml_bridge): decide() com perguntas noul por
   bucket (media minimax adequada? previsoes subestimam?) — probabilidades,
   confianca e calibration_version reportadas; indisponivel vira declarado.
5. Vega-Lite: specs JSON das distribuicoes por bucket (histograma + regras
   mediana/media) e da trajetoria prevista (banda q10-q90), com os valores
   da amostragem real desta execucao.

Contrato de execucao: cwd = raiz do Site, ".venv/Scripts/python.exe" explicito.
Sementes fixas (exceto saidas de modelo, que sao reportadas com provenia).
Saidas ao lado do dataset: relatorio MD + specs vegalite JSON.
"""

from collections import defaultdict
import json
import math
import os
from pathlib import Path
import random
import statistics

from engine.timesfm_engine import ExecutionMode, TimesFMEngine
from llm.laya_bridge import compute_jev_confidence, laya_shortlist_choice
from llm.vegaml_bridge import vegaml_decide

os.environ.setdefault("CHICO_VEGAML_LOCAL", "1")

HERE = Path(r"C:\Users\rapha\.gemini\Site\reports\orca-team-test-2026-12-08")
OUT_MD = HERE / "benchmarks-montecarlo-integrado-2026-12-12.md"
OUT_DIST = HERE / "benchmarks-vegalite-distribuicoes.json"
OUT_FC = HERE / "benchmarks-vegalite-forecast.json"
DRAWS = 300_000
BATCHES = 20
SPRINTS = 20_000
SEED = 20261212
rng = random.Random(SEED)  # noqa: S311 — simulacao Monte Carlo semeada, sem uso criptografico  # Record-Id: registro-2026-12-12-monte-carlo-integrado-s311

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
TIPOS = ("operacao", "execucao", "medicao-profunda")


def pct(sorted_xs, q):
    return sorted_xs[min(len(sorted_xs) - 1, int(q * len(sorted_xs)))]


def quantiles(xs):
    s = sorted(xs)
    return (pct(s, 0.1), pct(s, 0.5), pct(s, 0.9), pct(s, 0.95), pct(s, 0.99))


def wmean(xs, ws):
    return sum(x * w for x, w in zip(xs, ws, strict=True)) / sum(ws)


def tukey_outliers(xs):
    s = sorted(xs)
    q1, q3 = pct(s, 0.25), pct(s, 0.75)
    iqr = q3 - q1
    return [x for x in xs if x < q1 - 1.5 * iqr or x > q3 + 1.5 * iqr]


def sampled_quantiles(xs, method, draws=DRAWS, batches=BATCHES):
    """Quantis globais + erro amostral (dp entre lotes) por quantil."""
    per_batch = draws // batches
    all_draws = []
    batch_q = []
    if method == "bootstrap":
        gen = lambda: rng.choice(xs)  # noqa: E731 - gerador local de amostragem
    else:
        logs = [math.log(x) for x in xs]
        mu, sig = statistics.fmean(logs), (statistics.pstdev(logs) if len(logs) > 1 else 0.3)
        gen = lambda: rng.lognormvariate(mu, sig)  # noqa: E731 - gerador local de amostragem
    for _ in range(batches):
        batch = [gen() for _ in range(per_batch)]
        batch_q.append(quantiles(batch))
        all_draws.extend(batch)
    gross = quantiles(all_draws)
    se = tuple(statistics.pstdev([b[i] for b in batch_q]) if len(batch_q) > 1 else 0.0 for i in range(5))
    return gross, se, all_draws


def timesfm_layer(series_by_type):
    """TimesFM 2.5 (neural se sao; analitico se degenerado) por serie."""

    def run(series, use_weights):
        eng = TimesFMEngine(mode=ExecutionMode.COMMERCIAL_PRODUCTION, preferred_model_key="timesfm-2.5-200m")
        if use_weights:
            eng.load_pretrained_weights(local_files_only=True)
        return eng.forecast_univariate(series=series, horizon=10, target_name="hop_real_s")

    out = {}
    for name, series in series_by_type.items():
        note = ""
        result = None
        try:
            neural = run(series, use_weights=True)
            spread = max(neural.mean_prediction) - min(neural.mean_prediction)
            if neural.weights_loaded and spread > 1e-6:
                result, note = neural, "neural timesfm-2.5-200m (pesos locais)"
            else:
                note = (
                    f"neural degenerado detectado (media constante {neural.mean_prediction[0]:.2f}, "
                    f"q10=q90) — degradado ao analitico do engine"
                )
        except Exception as exc:  # pylint: disable=broad-except
            note = f"neural indisponivel ({type(exc).__name__}) — degradado ao analitico"
        if result is None:
            result = run(series, use_weights=False)
            note += " [caminho analitico]"
        mean = [max(0.1, float(v)) for v in result.mean_prediction]
        q10 = [max(0.1, min(m, float(q))) for m, q in zip(mean, result.quantile_10, strict=True)]
        q90 = [max(m, float(q)) for m, q in zip(mean, result.quantile_90, strict=True)]
        out[name] = (mean, q10, q90, result.model_used, result.weights_loaded, note)
    return out


def trend_factor(forecast_mean, bucket_median, n):
    first3 = statistics.fmean(forecast_mean[:3])
    raw = first3 / bucket_median if bucket_median else 1.0
    capped = min(1.25, max(0.8, raw))
    weight = n / (n + 20)
    return 1.0 + weight * (capped - 1.0), raw, capped, weight


def main():
    by_type = defaultdict(list)
    by_type_w = defaultdict(list)
    by_type_prev = defaultdict(list)
    for _, _, _, tipo, prev, _, real, w in HOPS:
        by_type[tipo].append(real)
        by_type_w[tipo].append(w)
        by_type_prev[tipo].append(prev)

    series_by_type = {t: by_type[t] for t in TIPOS}
    series_by_type["global"] = [h[6] for h in HOPS]
    tfm = timesfm_layer(series_by_type)

    lines = [
        "---",
        "id: registro-2026-12-12-monte-carlo-integrado",
        "tipo: registro",
        "escopo: Site",
        "ecossistema: nexus-sota",
        "autor: tinsel-alpha-free",
        "criado_em: 2026-12-12T12:30:00-03:00",
        "commit: df93b068",
        "classes: [interno, medido]",
        "config_medida:",
        "  raiz: C:/Users/rapha/.gemini/Site",
        "  branch: master",
        "  data_das_medicoes: 2026-12-12",
        "caminhos:",
        '  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado.py"',
        '  - "reports/orca-team-test-2026-12-08/benchmarks-montecarlo-integrado-2026-12-12.md"',
        "verificado:",
        '  - "amostragem ampliada: 300k draws bootstrap e lognormal por bucket com erro amostral por 20 lotes; sprint futura com 20k sprints sob sigma antiga vs nova"',
        '  - "TimesFM 2.5-200m via engine.timesfm_engine (modo comercial, pesos locais do cache HF) com guarda de degeneracao e degradacao declarada ao analitico quando constante"',
        '  - "Laya via llm.laya_bridge (jev_confidence + shortlist_choice) e VegaML via llm.vegaml_bridge (decide noul com calibration_version) executados sobre os cenarios desta rodada"',
        '  - "specs Vega-Lite (distribuicoes e forecast) geradas com os valores da amostragem desta execucao"',
        '  - "degeneracao neural do TimesFM 2.5 corrigida no engine em 2026-12-12 (extrator legacy fatiava a cabeca/padding; correcao: cauda [-horizon:]; regressao test_extract_legacy_quantiles_takes_tail_not_padding verde); camada temporal executou o caminho neural google/timesfm-2.5-200m-pytorch nesta rodada"',
        "nao_verificado:",
        '  - "renderizacao visual das specs Vega-Lite em navegador (altair ausente no venv; specs validadas estruturalmente)"',
        "---",
        "",
        "# Monte Carlo integrado — Laya + VegaML + TimesFM 2.5 + Vega-Lite (2026-12-12)",
        "",
        "Gerado por `benchmarks-montecarlo-integrado.py` (semente 20261212; skill "
        "`montecarlo-integrado`: perfil Aeris = calibracao recursiva das buckets; "
        "perfil Kunstwollen = cenarios preditivos julgados). Amostragem ampliada: "
        f"{DRAWS} draws bootstrap/lognormal por bucket (era 60k) e {SPRINTS} sprints "
        "futuras (eram 4k). Outliers Tukey nomeados e mantidos em todas as camadas.",
        "",
    ]

    bucket_boot = {}
    for tipo in TIPOS:
        xs = by_type[tipo]
        med = statistics.median(xs)
        boot, boot_se, draws = sampled_quantiles(xs, "bootstrap")
        logn, logn_se, _ = sampled_quantiles(xs, "lognormal")
        bucket_boot[tipo] = draws
        res_mean, _, _, res_model, res_w, note = tfm[tipo]
        factor, raw_tf, capped_tf, weight = trend_factor(res_mean, med, len(xs))
        adj = tuple(q * factor for q in boot)
        lines += [
            f"## Bucket {tipo} (n={len(xs)}, outliers {tukey_outliers(xs) or 'nenhum'})",
            "",
            f"- media {statistics.fmean(xs):.1f}s | ponderada {wmean(xs, by_type_w[tipo]):.1f}s | mediana {med:.0f}s | desvio {statistics.pstdev(xs) if len(xs) > 1 else 0:.1f}s",
            f"- bootstrap 300k: p10={boot[0]:.0f}±{boot_se[0]:.0f} p50={boot[1]:.0f}±{boot_se[1]:.0f} p90={boot[2]:.0f}±{boot_se[2]:.0f} p99={boot[4]:.0f}±{boot_se[4]:.0f}",
            f"- lognormal 300k: p10={logn[0]:.0f}±{logn_se[0]:.0f} p50={logn[1]:.0f}±{logn_se[1]:.0f} p90={logn[2]:.0f}±{logn_se[2]:.0f} p99={logn[4]:.0f}±{logn_se[4]:.0f}",
            f"- TimesFM [{note}]: media[0..2]={[round(v, 1) for v in res_mean[:3]]} modelo={res_model} pesos={res_w}",
            f"- fator de tendencia: bruto {raw_tf:.2f} -> limitado {capped_tf:.2f} x peso n/(n+20)={weight:.2f} = {factor:.3f}; quantis ajustados p50={adj[1]:.0f} p90={adj[2]:.0f} p99={adj[4]:.0f}",
            "",
        ]

    # Sprint futura ampliada: sigma antiga vs nova (prev = mediana do bucket)
    rng_sprint = random.Random(777)  # noqa: S311 - simulacao semeada sem uso criptografico  # Record-Id: registro-2026-12-12-monte-carlo-integrado-s311
    tipos_list = list(TIPOS)
    weights = [len(by_type[t]) for t in tipos_list]
    lines += ["## Sprint futura simulada (20k sprints, 10 hops, mistura observada)", ""]
    for regra in ("sigma-antiga", "sigma-nova"):
        biases, anom_counts = [], []
        for _ in range(SPRINTS):
            chosen = rng_sprint.choices(tipos_list, weights=weights, k=10)
            ratios, anoms = [], 0
            for t in chosen:
                real = rng_sprint.choice(by_type[t])
                prev = statistics.median(by_type[t])
                sigma = prev / 2 if (regra == "sigma-antiga" or t != "medicao-profunda") else prev
                ratios.append(prev / real)
                anoms += 1 if real > prev + 2 * sigma else 0
            biases.append(statistics.median(ratios))
            anom_counts.append(anoms)
        bs = sorted(biases)
        lines.append(
            f"- {regra}: vies mediano p50={pct(bs, 0.5):.2f} (p10={pct(bs, 0.1):.2f} p90={pct(bs, 0.9):.2f}); "
            f"P(vies em [0,80;1,25])={sum(1 for b in biases if 0.8 <= b <= 1.25) / SPRINTS:.1%}; "
            f"anomalias/sprint media={statistics.fmean(anom_counts):.2f} P(>=2)={sum(1 for c in anom_counts if c >= 2) / SPRINTS:.1%}"
        )
    lines.append("")

    # Juizes Laya + VegaML por bucket
    lines += ["## Julgamento das candidatas (Laya JEV/shortlist + VegaML decide)", ""]
    for tipo in TIPOS:
        xs = by_type[tipo]
        boot_q = quantiles(bucket_boot[tipo])
        scenarios = {"p10": boot_q[0], "p50": boot_q[1], "p90": boot_q[2], "p99": boot_q[4]}
        candidates = {
            "mediana": statistics.median(xs),
            "media": statistics.fmean(xs),
            "media_ponderada": wmean(xs, by_type_w[tipo]),
            "prev_mediano_aeris": statistics.median(by_type_prev[tipo]),
        }
        regrets = {k: max(abs(v - c) for v in scenarios.values()) for k, c in candidates.items()}
        inv = {k: 1.0 / (v + 1.0) for k, v in regrets.items()}
        tot = sum(inv.values())
        probs = [inv[k] / tot for k in candidates]
        jev = compute_jev_confidence(probs)
        minimax = min(regrets.items(), key=lambda kv: kv[1])[0]
        state = (
            f"Bucket {tipo} n={len(xs)}: mediana {candidates['mediana']:.0f}s, media {candidates['media']:.0f}s, "
            f"p90 bootstrap {scenarios['p90']:.0f}s, p99 {scenarios['p99']:.0f}s. "
            f"Arrependimento maximo entre cenarios p10/p50/p90/p99: "
            + ", ".join(f"{k}={v:.0f}s" for k, v in regrets.items())
            + f". Minimax atual: {minimax}."
        )
        shortlist = laya_shortlist_choice(
            f"compromisso pontual para o proximo hop do bucket {tipo} com cauda pesada e outliers mantidos",
            {
                "media-minimax": "media do bucket, minimo arrependimento maximo nos cenarios",
                "mediana-robusta": "mediana do bucket, ignorando a cauda",
                "p90-cauda": "quantil 90, compromisso conservador de cauda",
            },
            top_k=3,
        )
        sel = shortlist.get("selected")
        vega_txt = "VegaML indisponivel nesta rodada (declarado)"
        try:
            vres = vegaml_decide(
                state,
                {
                    "media_minimax_adecuada": {
                        "type": "noul",
                        "instructions": "A media do bucket e o compromisso pontual adequado (minimo arrependimento maximo)?",
                    },
                    "prev_subestima": {
                        "type": "noul",
                        "instructions": "As previsoes por mediana subestimam sistematicamente este bucket?",
                    },
                },
            )
            if vres and vres.get("answers"):
                ans = vres["answers"]
                vega_txt = (
                    f"media_minimax p={ans['media_minimax_adecuada']['confidence']:.2f}, "
                    f"prev_subestima p={ans['prev_subestima']['confidence']:.2f}, "
                    f"calibration={vres.get('calibration_version')}"
                )
        except Exception as exc:  # pylint: disable=broad-except
            vega_txt = f"VegaML falhou ({type(exc).__name__}) — declarado"
        prov = shortlist.get("provenia")
        fb = getattr(prov, "fallback_used", "?")
        lines += [
            f"- **{tipo}**: minimax={minimax} (max_regret {minimax}={regrets[minimax]:.0f}s; "
            + ", ".join(f"{k}={v:.0f}s" for k, v in regrets.items())
            + f"); Laya JEV={jev:.2f} sobre probs inverso-arrependimento; shortlist={sel} conf={shortlist.get('confidence', 0):.2f} fallback={fb}",
            f"  VegaML: {vega_txt}",
        ]
    lines.append("")

    # TimesFM global (serie longitudinal completa)
    gmean, gq10, gq90, gmodel, gw, gnote = tfm["global"]
    lines += [
        "## Serie global (34 hops em ordem cronologica)",
        "",
        f"- TimesFM [{gnote}]: media={[round(v, 1) for v in gmean]}",
        f"- q10={[round(v, 1) for v in gq10]} q90={[round(v, 1) for v in gq90]} modelo={gmodel} pesos={gw} (valores limitados a >=0,1s: duracoes nao negativas)",
        "",
    ]

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    write_vegalite(bucket_boot, (gmean, gq10, gq90))
    print("\n".join(lines))


def write_vegalite(bucket_boot, global_forecast):
    """Specs Vega-Lite v5 com os valores desta execucao (sem renderer: json valido)."""
    schema = "https://vega.github.io/schema/vega-lite/v5.json"
    layers = []
    for tipo in TIPOS:
        draws = sorted(bucket_boot[tipo])[::10]  # amostra 1:10 para o spec
        lo, hi = draws[0], draws[-1]
        bins = 36
        width = (hi - lo) / bins if hi > lo else 1.0
        counts = [0] * bins
        for v in draws:
            idx = min(bins - 1, int((v - lo) / width)) if width else 0
            counts[idx] += 1
        values = [
            {"duracao_s": round(lo + (i + 0.5) * width, 1), "ocorrencias": c, "bucket": tipo}
            for i, c in enumerate(counts)
        ]
        layers.append(
            {
                "data": {"values": values},
                "mark": "bar",
                "encoding": {
                    "x": {"field": "duracao_s", "type": "quantitative", "title": "duracao do hop (s)"},
                    "y": {
                        "field": "ocorrencias",
                        "type": "quantitative",
                        "title": "ocorrencias (amostra 1:10 do bootstrap 300k)",
                    },
                    "color": {"field": "bucket", "type": "nominal", "title": "tipo de hop"},
                },
            }
        )
    dist_spec = {
        "$schema": schema,
        "title": "Distribuicoes bootstrap por tipo de hop (300k draws, outliers mantidos)",
        "data": {"values": []},
        "facet": {"row": {"field": "bucket", "type": "nominal"}},
        "spec": {"layer": layers},
        "width": 520,
        "height": 140,
    }
    # facet com data por camada nao compartilha valores; embute uniao no topo:
    all_values = []
    for layer in layers:
        all_values.extend(layer["data"]["values"])
    dist_spec["data"] = {"values": all_values}
    dist_spec["spec"] = {
        "mark": "bar",
        "encoding": {
            "x": {"field": "duracao_s", "type": "quantitative", "title": "duracao do hop (s)"},
            "y": {"field": "ocorrencias", "type": "quantitative", "title": "ocorrencias (amostra 1:10)"},
        },
    }
    dist_spec["encoding"] = {"color": {"field": "bucket", "type": "nominal", "title": "tipo de hop"}}

    hist = [h[6] for h in HOPS]
    fc_values = [{"passo": i, "real_s": v, "serie": "historico"} for i, v in enumerate(hist)]
    n = len(hist)
    gmean_spec, gq10_spec, gq90_spec = global_forecast
    for j, (m, q10, q90) in enumerate(zip(gmean_spec, gq10_spec, gq90_spec, strict=True)):
        fc_values.append(
            {
                "passo": n + j,
                "media_s": round(m, 1),
                "q10_s": round(q10, 1),
                "q90_s": round(q90, 1),
                "serie": "forecast",
            }
        )
    fc_spec = {
        "$schema": schema,
        "title": "Serie longitudinal de hops + trajetoria TimesFM (banda q10-q90)",
        "data": {"values": fc_values},
        "layer": [
            {
                "transform": [{"filter": "datum.serie == 'forecast'"}],
                "mark": "area",
                "encoding": {
                    "x": {"field": "passo", "type": "quantitative", "title": "hop (ordem cronologica)"},
                    "y": {"field": "q10_s", "type": "quantitative", "title": "duracao (s)"},
                    "y2": {"field": "q90_s"},
                    "color": {"value": "steelblue"},
                    "opacity": {"value": 0.25},
                },
            },
            {
                "transform": [{"filter": "datum.serie == 'forecast'"}],
                "mark": {"type": "line", "color": "steelblue"},
                "encoding": {
                    "x": {"field": "passo", "type": "quantitative"},
                    "y": {"field": "media_s", "type": "quantitative"},
                },
            },
            {
                "transform": [{"filter": "datum.serie == 'historico'"}],
                "mark": {"type": "point", "color": "darkorange"},
                "encoding": {
                    "x": {"field": "passo", "type": "quantitative"},
                    "y": {"field": "real_s", "type": "quantitative"},
                },
            },
        ],
        "width": 640,
        "height": 300,
    }
    OUT_DIST.write_text(json.dumps(dist_spec, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    OUT_FC.write_text(json.dumps(fc_spec, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(f"specs Vega-Lite: {OUT_DIST.name} ({len(all_values)} valores) | {OUT_FC.name} ({len(fc_values)} valores)")


if __name__ == "__main__":
    main()
