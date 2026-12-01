"""Spike TimesFM em CPU: latencia de carga/inferencia + acuracia vs baseline naive.

TimesFM 2.5 (``google/timesfm-2.5-200m-pytorch``, Apache-2.0, 200M, univariado)
e TimesFM 3.0 (``google/timesfm-3.0-pytorch``, Non-Commercial — uso restrito a
pesquisa, 330M, multivariado + covariaveis) sao checkpoints HF carregados pelo
pacote ``timesfm`` (ja no venv).

O spike responde tres perguntas praticas:
  1. quanto custa baixar/carregar o checkpoint neste host;
  2. quanto custa um forecast em CPU (contexto 512, horizonte 64);
  3. o forecast zero-shot bate um baseline naive (repete ultimo valor / media)
     em serie com sazonalidade conhecida — proxy de "vale a camada de forecast".

Uso:
    uv run python scripts/timesfm_spike.py --model 2.5
    uv run python scripts/timesfm_spike.py --model 3.0 --series synthetic:512:64
    uv run python scripts/timesfm_spike.py --model 2.5 --csv data/pmev_benchmark.csv --column x
"""

from __future__ import annotations

import argparse
import time

import numpy as np


def _synthetic_series(n: int = 512, period: float = 48.0) -> np.ndarray:
    """Sazonal semanal + tendencia + ruido — sazonalidade conhecida p/ medir erro."""
    t = np.arange(n, dtype=np.float64)
    return 100.0 + 0.05 * t + 15.0 * np.sin(2.0 * np.pi * t / period) + np.random.default_rng(7).normal(0, 1.5, n)


def _load_series(spec: str | None, csv_path: str | None, column: str | None) -> np.ndarray:
    if csv_path:
        import csv  # noqa: PLC0415

        with open(csv_path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        key = column or rows[0].keys().__iter__().__next__()
        vals = [float(r[key]) for r in rows if r.get(key) not in (None, "")]
        return np.asarray(vals, dtype=np.float64)
    if spec:
        kind, _, rest = spec.partition(":")
        if kind == "synthetic":
            parts = rest.split(":") if rest else []
            n = int(parts[0]) if parts else 512
            return _synthetic_series(n)
    return _synthetic_series()


def _tournament_covariate_spike(model: object, ctx_len: int, horizon: int) -> None:
    """Smoke multivariado + covariavel futura do TimesFM 3.0 (caso ICM/torneio).

    Cenario sintetico: 2 variaveis-target (proxy de pressao ICM e de stack
    efetiva) + 1 covariavel past-future (nivel de blinds com saltos agendados,
    conhecido no passado E no futuro — como a estrutura de um torneio real).

    Verificacoes:
      1. mecanica: forecast retorna horizonte correto e finito;
      2. canal de covariavel ativo: prever com o schedule real de blinds vs.
         covariavel "flat" (sem saltos futuros) deve produzir forecasts
         diferentes — se identicos, o modelo ignorou a covariavel.
    """
    rng = np.random.default_rng(11)
    total = ctx_len + horizon
    t = np.arange(total, dtype=np.float64)

    # blinds: degraus a cada 32 periodos (antes/levels agendados, conhecidos)
    blinds = 10.0 * (1.0 + np.floor(t / 32.0) * 0.35)
    # pressao ICM ~ decai com blinds e ruído; stack efetiva ~ inverso
    icm_pressure = 100.0 - 0.35 * t - 1.8 * blinds + rng.normal(0, 1.2, total)
    eff_stack = 50.0 + 0.10 * t + 0.6 * blinds + rng.normal(0, 0.8, total)
    context = np.stack([icm_pressure[:ctx_len], eff_stack[:ctx_len]])

    pf_real = blinds.reshape(1, -1)  # (1 covariavel, ctx+horizon) — futuro conhecido
    pf_flat = pf_real.copy()
    pf_flat[:, ctx_len:] = pf_flat[:, ctx_len - 1]  # futuro sem saltos de blind

    def _predict(pf: np.ndarray) -> np.ndarray:
        out = model.predict(  # type: ignore[attr-defined]
            context,
            horizon=horizon,
            past_future_covariates=pf,
            return_quantiles=False,
        )
        forecast = getattr(out, "forecast", None)
        arr = np.asarray(forecast if forecast is not None else out, dtype=np.float64)
        return arr.reshape(arr.shape[0], -1)[:, :horizon] if arr.ndim == 2 else arr.ravel()[:horizon]

    pred_real = _predict(pf_real)
    pred_flat = _predict(pf_flat)
    diff = float(np.mean(np.abs(pred_real - pred_flat)))
    finite = bool(np.isfinite(pred_real).all())
    print(
        f"[3.0-cov] multivariate ctx={ctx_len} horizon={horizon} "
        f"targets={context.shape[0]} cov={pf_real.shape[0]}x{pf_real.shape[1]} "
        f"finite={finite} covariate_effect_mae={diff:.4f}"
    )
    if not finite:
        print("[3.0-cov] FALHA: forecast nao-finito")
    elif diff < 1e-6:
        print("[3.0-cov] ALERTA: covariavel ignorada (forecasts identicos)")
    else:
        print("[3.0-cov] OK: canal past_future_covariates ativo (forecasts divergem)")


def _metrics(series: np.ndarray, horizon: int) -> dict[str, float]:
    """MAE do forecast vs dois baselines naive no ultimo bloco sazonado."""
    ctx = series[:-horizon]
    actual = series[-horizon:]
    last = ctx[-1]
    # baseline seasonal-naive: repete o valor de um periodo atras se houver
    period = 48
    seasonal = (
        np.array([ctx[-period + (i % period)] for i in range(horizon)])
        if len(ctx) >= period
        else np.full(horizon, last)
    )
    naive = np.full(horizon, last)
    return {
        "mae_last": float(np.mean(np.abs(actual - naive))),
        "mae_seasonal_naive": float(np.mean(np.abs(actual - seasonal))),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", choices=["2.5", "3.0"], default="2.5")
    parser.add_argument("--series", help="ex.: synthetic:512 ou synthetic:512:64")
    parser.add_argument("--csv", help="CSV com serie univariada")
    parser.add_argument("--column", help="coluna do CSV (default: primeira)")
    parser.add_argument("--horizon", type=int, default=64)
    parser.add_argument("--context", type=int, default=512, help="trunca contexto se maior")
    parser.add_argument(
        "--covariates",
        action="store_true",
        help="smoke multivariado + past_future_covariates do 3.0 (cenario torneio/ICM sintetico)",
    )
    args = parser.parse_args()

    series = _load_series(args.series, args.csv, args.column)
    series = series[-args.context - args.horizon :] if len(series) > args.context + args.horizon else series
    print(f"[series] n={len(series)} mean={series.mean():.2f} std={series.std():.2f}")
    base = _metrics(series, args.horizon)
    print(f"[baseline] mae_last={base['mae_last']:.3f} mae_seasonal_naive={base['mae_seasonal_naive']:.3f}")

    t0 = time.perf_counter()
    if args.model == "2.5":
        import timesfm  # noqa: PLC0415

        model = timesfm.TimesFM_2p5_200M_torch.from_pretrained(timesfm.TimesFM_2p5_200M_torch.DEFAULT_REPO_ID)
        fc = timesfm.ForecastConfig(max_context=args.context, max_horizon=args.horizon)
        model.compile(fc)
        load_s = time.perf_counter() - t0
        print(f"[2.5] load+compile: {load_s:.1f}s")

        t1 = time.perf_counter()
        point, quantiles = model.forecast(horizon=args.horizon, inputs=[series[: -args.horizon]])
        infer_s = time.perf_counter() - t1
        pred = np.asarray(point[0] if isinstance(point, (list, tuple)) else point).ravel()[: args.horizon]
        actual = series[-args.horizon :]
        mae = float(np.mean(np.abs(pred - actual))) if len(pred) == args.horizon else float("nan")
        q_shape = getattr(quantiles, "shape", None)
        print(f"[2.5] forecast horizon={args.horizon}: {infer_s:.2f}s  mae={mae:.3f}  quantiles_shape={q_shape}")
    else:
        import importlib  # noqa: PLC0415

        timesfm3_cls = importlib.import_module("timesfm").TimesFM3Forecaster

        t0 = time.perf_counter()
        model = timesfm3_cls.from_pretrained("google/timesfm-3.0-pytorch")
        load_s = time.perf_counter() - t0
        print(f"[3.0] load: {load_s:.1f}s")
        t1 = time.perf_counter()
        out = model.predict(series[: -args.horizon], horizon=args.horizon, return_quantiles=True)
        infer_s = time.perf_counter() - t1
        forecast = getattr(out, "forecast", None)
        pred = np.asarray(forecast if forecast is not None else out).ravel()[: args.horizon]
        actual = series[-args.horizon :]
        mae = float(np.mean(np.abs(pred - actual))) if len(pred) == args.horizon else float("nan")
        print(f"[3.0] predict horizon={args.horizon}: {infer_s:.2f}s  mae={mae:.3f}  type={type(out).__name__}")

    if args.covariates:
        if args.model != "3.0":
            print("[cov] --covariates so existe no TimesFM 3.0 (2.5 e univariado)")
            return 2
        _tournament_covariate_spike(model, min(args.context, 256), min(args.horizon, 32))

    print("[veredito] comparar mae do modelo vs mae_seasonal_naive acima")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
