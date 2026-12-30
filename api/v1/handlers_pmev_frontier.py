"""HTTP handlers for PMev v2/v3 frontier solvers and Matrix-Free OGDA/PDHG."""

from __future__ import annotations

import asyncio
import hashlib
import json
from pathlib import Path
from typing import Any

from aiohttp import web
import numpy as np
from pydantic import ValidationError

from api.v1.handler_support import INVALID_JSON_BODY, _internal_error, _with_execution_provenance, read_json_object
from core.game_theory_schemas import (
    KktImplicitCalibrationRequest,
    KktImplicitCalibrationResponse,
    MatrixFreeEquilibriumRequest,
    MatrixFreeEquilibriumResponse,
    Mfg1DRequest,
    Mfg1DResponse,
    PmevEgraphOptimizeRequest,
    PmevEgraphOptimizeResponse,
    PmevFalsifyRequest,
    PmevFalsifyResponse,
    PmevLiveAuditRequest,
    PmevLiveAuditResponse,
    SolverPortfolioProbeRequest,
    SolverPortfolioProbeResponse,
)
from engine.matrix_free_equilibrium import solve_matrix_game_ogda, solve_matrix_game_pdhg
from engine.pmev_controlled_experiments import (
    ControlledExperimentSpec,
    ExperimentHypothesis,
    list_controlled_experiment_contracts,
    serialize_controlled_experiment_spec,
)
from engine.pmev_egraph import (
    EGRAPH_ASSUMPTIONS,
    EGRAPH_LIMITATIONS,
    Expr,
    add,
    const,
    evaluate_expr,
    mul,
    neg,
    optimize_pmev_expr,
    var,
)
from engine.pmev_falsification import (
    evaluate_bic_parsimony,
    evaluate_late_registration_utility,
    evaluate_river_defense_mdf,
    evaluate_spr_optionality,
)
from engine.pmev_hypotheses import EXPECTED_IDS, load_registry
from engine.pmev_hypothesis_solver_bridge import MIN_TOURNEYS_CELL
from engine.pmev_kkt_implicit import (
    OfflineEquilibriumObservation,
    calibrate_pmev_theta_offline,
)
from engine.pmev_late_registration import LateRegistrationScenario, evaluate_late_registration
from engine.pmev_live_auditor import ENGINE_VERSION as LIVE_AUDITOR_ENGINE_VERSION
from engine.pmev_live_auditor import audit_session
from engine.pmev_mfg_1d import Mfg1DConfig, solve_pmev_mfg_1d
from engine.pmev_operators import build_f4_absorption_expr
from engine.pmev_spec import InsufficientDataCalibrationError, TournamentState
from engine.solver_portfolio import (
    PORTFOLIO_ASSUMPTIONS,
    PORTFOLIO_LIMITATIONS,
    probe_solver_portfolio,
    select_solver_for_problem,
    solve_zero_sum_game_lp_highs,
)


async def handle_matrix_free_solve(request: web.Request) -> web.Response:
    """Resolve jogo soma-zero via iteracao Matrix-Free last-iterate (OGDA ou PDHG)."""
    data, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or data is None:
        return err_resp or web.json_response({"status": "ERROR", "error": INVALID_JSON_BODY}, status=400)

    try:
        req = MatrixFreeEquilibriumRequest.model_validate(data)
    except ValidationError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)

    def _run() -> MatrixFreeEquilibriumResponse:
        if req.algorithm == "ogda":
            res = solve_matrix_game_ogda(
                req.payoffs,
                req.rows,
                req.cols,
                max_iters=req.max_iters,
                tol=req.tol,
                step_scale=req.step_scale,
            )
        else:
            res = solve_matrix_game_pdhg(
                req.payoffs,
                req.rows,
                req.cols,
                max_iters=req.max_iters,
                tol=req.tol,
                theta=req.theta,
            )
        return MatrixFreeEquilibriumResponse(
            status="SUCCESS",
            algorithm=res.algorithm,
            game_value=float(res.game_value),
            duality_gap=float(res.duality_gap),
            converged=res.converged,
            iterations_run=res.iterations_run,
            spectral_norm=float(res.spectral_norm),
            hero_strategy=[float(v) for v in res.hero_strategy],
            villain_strategy=[float(v) for v in res.villain_strategy],
        )

    try:
        resp = await asyncio.to_thread(_run)
        return web.json_response(_with_execution_provenance(resp.model_dump(), "matrix-free-equilibrium-solver"))
    except ValueError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)
    except Exception as exc:
        return _internal_error(exc, "handle_matrix_free_solve", status="ERROR")


MIN_REGIME_ACTIONS_PRIOR: int = 1000
_BUNDLE_EXCLUDED_KEYS = ("bundle_sha256", "generated_at", "runtime_seconds")
_PRIOR_BUNDLE_CACHE_MAX = 16
_PRIOR_BUNDLE_CACHE: dict[str, tuple[dict[str, Any], str]] = {}


def _canonical_bundle_sha256(bundle: dict[str, Any]) -> str:
    payload = {k: v for k, v in bundle.items() if k not in _BUNDLE_EXCLUDED_KEYS}
    encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _load_bundle_for_prior(path: Path) -> tuple[dict[str, Any] | None, str | None, str | None]:
    """Leitura com cache content-addressed por SHA-256 bruto: (bundle, fingerprint, sha interno)."""
    if not path.is_file():
        return None, None, None
    raw = path.read_bytes()
    fingerprint = hashlib.sha256(raw).hexdigest()
    cached = _PRIOR_BUNDLE_CACHE.get(fingerprint)
    if cached is not None:
        return cached[0], fingerprint, cached[1]
    try:
        bundle = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None, fingerprint, None
    if not isinstance(bundle, dict):
        return None, fingerprint, None
    internal_sha = _canonical_bundle_sha256(bundle)
    if len(_PRIOR_BUNDLE_CACHE) >= _PRIOR_BUNDLE_CACHE_MAX:
        _PRIOR_BUNDLE_CACHE.pop(next(iter(_PRIOR_BUNDLE_CACHE)), None)
    _PRIOR_BUNDLE_CACHE[fingerprint] = (bundle, internal_sha)
    return bundle, fingerprint, internal_sha


def _base_prior_provenance(
    theta_explicit: bool,
    bundle_sha256: str | None,
    bundle_fingerprint_raw: str | None,
) -> dict[str, Any]:
    return {
        "prior_applied": False,
        "prior_reason": "not_requested",
        "regime": None,
        "cell": None,
        "mass_tourneys": None,
        "regime_actions": None,
        "bundle_sha256": bundle_sha256,
        "bundle_fingerprint_raw": bundle_fingerprint_raw,
        "theta_source": "global_h6_offline_kkt_oos" if theta_explicit else None,
        "theta_effect": "none_provenance_only" if theta_explicit else None,
    }


def _lookup_regime_and_cell(
    bundle: dict[str, Any],
    speed: str,
    fmt: str,
    field: str | None,
    prov: dict[str, Any],
) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    regime_key = f"{speed}|{fmt}"
    cell_key = f"{speed}|{fmt}|{field}" if field is not None else None
    kappa_map = bundle.get("kappa_by_regime")
    raw_regime = kappa_map.get(regime_key) if isinstance(kappa_map, dict) else None
    regime_entry = raw_regime if isinstance(raw_regime, dict) else None

    buckets = bundle.get("buckets_summary")
    cells_map = buckets.get("cells") if isinstance(buckets, dict) else None
    raw_cell = cells_map.get(cell_key) if cell_key is not None and isinstance(cells_map, dict) else None
    cell_entry = raw_cell if isinstance(raw_cell, dict) else None

    if regime_entry is not None:
        prov["regime"] = regime_key
        prov["regime_actions"] = (
            int(regime_entry.get("raises", 0)) + int(regime_entry.get("calls", 0)) + int(regime_entry.get("folds", 0))
        )
    if cell_entry is not None:
        prov["cell"] = cell_key
        prov["mass_tourneys"] = int(cell_entry.get("total_tourneys", 0))
    return regime_entry, cell_entry


def _prior_rejection_reason(
    effective_spr: float | None,
    regime_entry: dict[str, Any] | None,
    cell_entry: dict[str, Any] | None,
    prov: dict[str, Any],
) -> str | None:
    if effective_spr is None or not np.isfinite(effective_spr):
        return "river_spr_unknown"
    if effective_spr <= 1.5:
        return "river_spr_locked_h4"
    mass = prov["mass_tourneys"]
    if cell_entry is None or mass is None or mass < MIN_TOURNEYS_CELL:
        return "insufficient_cell_mass"
    actions = prov["regime_actions"]
    if regime_entry is None or actions is None or actions < MIN_REGIME_ACTIONS_PRIOR:
        return "insufficient_regime_actions"
    return None


def _valid_regime_kappa(regime_entry: dict[str, Any] | None) -> float | None:
    if not isinstance(regime_entry, dict):
        return None
    kappa_raw = regime_entry.get("kappa")
    if isinstance(kappa_raw, bool) or not isinstance(kappa_raw, (int, float)):
        return None
    kappa_value = float(kappa_raw)
    return kappa_value if np.isfinite(kappa_value) and 0.0 < kappa_value <= 1.0 else None


def _resolve_prior_provenance(
    bundle: dict[str, Any] | None,
    *,
    speed: str | None,
    format: str | None,
    field: str | None,
    theta_explicit: bool,
    effective_spr: float | None,
    bundle_sha256: str | None,
    bundle_fingerprint_raw: str | None,
) -> tuple[dict[str, Any], float | None]:
    """Resolve o prior regime-aware (Fase 7, ONDA 4 R1/R4).

    Dominio do kappa: (0, 1] finito nao-bool; fonte unica do dominio e o
    clamp [0.05, 1] do feeder (engine/pmev_empirical_feeder.py:548).
    Precedencia de motivos: bundle_unavailable (bundle None com pedido) ->
    not_requested (sem pedido) -> river_spr_unknown (pedido sem SPR ou SPR
    nao-finito: NaN/inf/-inf) -> river_spr_locked_h4 (SPR <= 1.5) ->
    insufficient_cell_mass -> insufficient_regime_actions ->
    regime_kappa_unavailable -> applied.
    Fail-closed: omitir effective_spr com pedido nunca injeta o prior; SPR
    nao-finito com pedido tambem nao injeta.
    """
    prov = _base_prior_provenance(theta_explicit, bundle_sha256, bundle_fingerprint_raw)
    if not speed or not format:
        return prov, None
    if bundle is None:
        prov["prior_reason"] = "bundle_unavailable"
        return prov, None
    regime_entry, cell_entry = _lookup_regime_and_cell(bundle, speed, format, field, prov)
    reason = _prior_rejection_reason(effective_spr, regime_entry, cell_entry, prov)
    if reason is not None:
        prov["prior_reason"] = reason
        return prov, None
    kappa_value = _valid_regime_kappa(regime_entry)
    if kappa_value is None:
        prov["prior_reason"] = "regime_kappa_unavailable"
        return prov, None
    prov["prior_applied"] = True
    prov["prior_reason"] = "applied"
    return prov, kappa_value


async def handle_pmev_mfg_1d_solve(request: web.Request) -> web.Response:
    """Resolve o sistema acoplado HJB + Fokker-Planck 1D PMev v2."""
    data, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or data is None:
        return err_resp or web.json_response({"status": "ERROR", "error": INVALID_JSON_BODY}, status=400)

    try:
        req = Mfg1DRequest.model_validate(data)
    except ValidationError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)

    def _run() -> Mfg1DResponse:
        bundle, fingerprint_raw, internal_sha = _load_bundle_for_prior(_EVIDENCE_BUNDLE_PATH)
        prov, kappa = _resolve_prior_provenance(
            bundle,
            speed=req.regime_speed,
            format=req.regime_format,
            field=req.regime_field,
            theta_explicit=req.prior_theta is not None,
            effective_spr=req.effective_spr,
            bundle_sha256=internal_sha,
            bundle_fingerprint_raw=fingerprint_raw,
        )
        cfg = Mfg1DConfig(
            grid_size=req.grid_size,
            time_steps=req.time_steps,
            s_max=req.s_max,
            horizon=req.horizon,
            sigma=req.sigma,
            edge_drift=req.edge_drift,
            blind_drift=req.blind_drift,
            control_cost=req.control_cost,
            alpha_min=req.alpha_min,
            alpha_max=req.alpha_max,
            concavity_beta=req.concavity_beta,
            prize_pool=req.prize_pool,
            bust_payout=req.bust_payout,
            survival_reward=req.survival_reward,
            max_mfg_iters=req.max_mfg_iters,
            tol=req.tol,
            damping=req.damping,
            prior_kappa=kappa,
            prior_theta=req.prior_theta,
        )
        res = solve_pmev_mfg_1d(cfg)
        return Mfg1DResponse(
            status="SUCCESS",
            converged=res.converged,
            iterations_run=res.iterations_run,
            fixed_point_residual=float(res.fixed_point_residual),
            max_mass_conservation_error=float(res.max_mass_conservation_error),
            bust_mass_terminal=float(res.bust_mass_curve[-1]),
            stack_grid=[float(v) for v in res.stack_grid],
            value_t0=[float(v) for v in res.value_surface[0]],
            optimal_control_t0=[float(v) for v in res.optimal_control_t0],
            assumptions=list(res.assumptions),
            limitations=(
                [
                    *res.limitations,
                    "theta global H6 (offline_kkt_oos) registrado apenas como proveniencia, sem efeito numerico no solver",
                ]
                if req.prior_theta is not None
                else list(res.limitations)
            ),
            prior_applied=bool(prov["prior_applied"]),
            prior_reason=prov["prior_reason"],
            regime=prov["regime"],
            cell=prov["cell"],
            mass_tourneys=prov["mass_tourneys"],
            regime_actions=prov["regime_actions"],
            bundle_sha256=prov["bundle_sha256"],
            bundle_fingerprint_raw=prov["bundle_fingerprint_raw"],
            theta_source=prov["theta_source"],
            theta_effect=prov["theta_effect"],
        )

    try:
        resp = await asyncio.to_thread(_run)
        return web.json_response(_with_execution_provenance(resp.model_dump(), "pmev-mfg-1d-solver"))
    except ValueError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)
    except Exception as exc:
        return _internal_error(exc, "handle_pmev_mfg_1d_solve", status="ERROR")


async def handle_pmev_kkt_calibrate(request: web.Request) -> web.Response:
    """Executa calibracao batch offline via Teorema da Funcao Implicita KKT + L-BFGS-B."""
    data, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or data is None:
        return err_resp or web.json_response({"status": "ERROR", "error": INVALID_JSON_BODY}, status=400)

    try:
        req = KktImplicitCalibrationRequest.model_validate(data)
    except ValidationError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)

    def _run() -> KktImplicitCalibrationResponse:
        observations = [
            OfflineEquilibriumObservation(
                base_payoff=np.asarray(obs.base_payoff, dtype=np.float64),
                payoff_basis=np.asarray(obs.payoff_basis, dtype=np.float64),
                target_hero=np.asarray(obs.target_hero, dtype=np.float64),
                target_villain=np.asarray(obs.target_villain, dtype=np.float64),
                weight=obs.weight,
            )
            for obs in req.observations
        ]
        res = calibrate_pmev_theta_offline(
            observations,
            req.theta_init,
            tau=req.tau,
            l2_reg=req.l2_reg,
            loss_type=req.loss_type,
            min_samples=req.min_samples,
            max_opt_iters=req.max_opt_iters,
        )
        return KktImplicitCalibrationResponse(
            status="SUCCESS",
            theta_opt=[float(v) for v in res.theta_opt],
            initial_loss=float(res.initial_loss),
            final_loss=float(res.final_loss),
            grad_norm=float(res.grad_norm),
            iterations=res.iterations,
            converged=res.converged,
            max_kkt_residual=float(res.max_kkt_residual),
            n_observations=res.n_observations,
            loss_type=res.loss_type,
            assumptions=list(res.assumptions),
            limitations=list(res.limitations),
        )

    try:
        resp = await asyncio.to_thread(_run)
        return web.json_response(_with_execution_provenance(resp.model_dump(), "pmev-kkt-implicit-calibrator"))
    except (ValueError, InsufficientDataCalibrationError) as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)
    except Exception as exc:
        return _internal_error(exc, "handle_pmev_kkt_calibrate", status="ERROR")


def _build_egraph_preset(req: PmevEgraphOptimizeRequest) -> Expr:
    """Constroi AST simbolica para um preset suportado pelo otimizador E-Graph."""
    if req.preset == "f4_absorption":
        return build_f4_absorption_expr(req.p_ruin_sym, req.u_term_sym, req.v_cont_sym)
    if req.preset == "redundant_identity":
        return add(mul(add(var(req.p_ruin_sym), const(0.0)), const(1.0)), const(0.0))
    return neg(neg(mul(var(req.p_ruin_sym), const(1.0))))


async def handle_pmev_egraph_optimize(request: web.Request) -> web.Response:
    """Otimiza expressoes simbolicas PMev por saturacao de igualdade (E-Graph)."""
    data, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or data is None:
        return err_resp or web.json_response({"status": "ERROR", "error": INVALID_JSON_BODY}, status=400)

    try:
        req = PmevEgraphOptimizeRequest.model_validate(data)
    except ValidationError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)

    def _run() -> PmevEgraphOptimizeResponse:
        expr = _build_egraph_preset(req)
        res = optimize_pmev_expr(expr, max_iters=req.max_iters, max_nodes=req.max_nodes)
        eval_orig: float | None = None
        eval_opt: float | None = None
        if req.eval_env is not None:
            eval_orig = float(evaluate_expr(res.original_expr, req.eval_env))
            eval_opt = float(evaluate_expr(res.optimized_expr, req.eval_env))
        return PmevEgraphOptimizeResponse(
            status="SUCCESS",
            preset=req.preset,
            original_cost=res.original_cost,
            optimized_cost=res.optimized_cost,
            cost_reduction=res.cost_reduction,
            eclasses=res.eclasses,
            enodes=res.enodes,
            iterations=res.iterations,
            saturated=res.saturated,
            evaluated_original=eval_orig,
            evaluated_optimized=eval_opt,
            assumptions=list(EGRAPH_ASSUMPTIONS),
            limitations=list(EGRAPH_LIMITATIONS),
        )

    try:
        resp = await asyncio.to_thread(_run)
        return web.json_response(_with_execution_provenance(resp.model_dump(), "pmev-egraph-optimizer"))
    except (KeyError, ValueError, ZeroDivisionError) as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)
    except Exception as exc:
        return _internal_error(exc, "handle_pmev_egraph_optimize", status="ERROR")


async def _parse_portfolio_probe_payload(request: web.Request) -> tuple[dict[str, Any] | None, web.Response | None]:
    if request.method == "GET":
        raw_data: dict[str, Any] = {}
        problem_class = request.query.get("problem_class")
        if problem_class is not None:
            raw_data["problem_class"] = problem_class
        return raw_data, None

    raw_bytes = await request.read()
    if not raw_bytes.strip():
        return {}, None
    parsed, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or parsed is None:
        return None, err_resp or web.json_response({"status": "ERROR", "error": INVALID_JSON_BODY}, status=400)
    return parsed, None


def _build_solver_portfolio_response(req: SolverPortfolioProbeRequest) -> SolverPortfolioProbeResponse:
    probed = probe_solver_portfolio()
    sel = select_solver_for_problem(req.problem_class)
    solvers_list = [
        {
            "solver_id": entry.solver_id,
            "package": entry.package,
            "problem_classes": list(entry.problem_classes),
            "available": entry.available,
            "version": entry.version,
            "notes": entry.notes,
        }
        for entry in probed.values()
    ]
    crosscheck = solve_zero_sum_game_lp_highs(req.crosscheck_payoff) if req.crosscheck_payoff is not None else None
    return SolverPortfolioProbeResponse(
        status="SUCCESS",
        problem_class=sel.problem_class,
        selected_solver=sel.selected_solver,
        selected_version=sel.version,
        fallback_chain=list(sel.fallback_chain),
        unavailable_candidates=list(sel.unavailable_candidates),
        solvers=solvers_list,
        highs_crosscheck=crosscheck,
        assumptions=list(PORTFOLIO_ASSUMPTIONS),
        limitations=list(PORTFOLIO_LIMITATIONS),
    )


async def handle_solver_portfolio_probe(request: web.Request) -> web.Response:
    """Sonda disponibilidade real dos resolvedores matematicos e executa crosscheck HiGHS opcional."""
    raw_data, err_resp = await _parse_portfolio_probe_payload(request)
    if err_resp is not None or raw_data is None:
        return err_resp or web.json_response({"status": "ERROR", "error": INVALID_JSON_BODY}, status=400)

    try:
        req = SolverPortfolioProbeRequest.model_validate(raw_data)
    except ValidationError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)

    try:
        resp = await asyncio.to_thread(_build_solver_portfolio_response, req)
        return web.json_response(_with_execution_provenance(resp.model_dump(), "solver-portfolio-router"))
    except ValueError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)
    except Exception as exc:
        return _internal_error(exc, "handle_solver_portfolio_probe", status="ERROR")


_EVIDENCE_BUNDLE_PATH = Path(__file__).resolve().parents[2] / "data" / "pmev_evidence_bundle.v1.json"


async def handle_pmev_evidence(request: web.Request) -> web.Response:
    """Retorna o bundle empirico versionado Solvers <-> Hipoteses H1-H12 (read-only)."""
    hypothesis_id = request.query.get("hypothesis_id")
    if hypothesis_id is not None and hypothesis_id not in EXPECTED_IDS:
        return web.json_response(
            {"status": "ERROR", "error": f"Unknown hypothesis_id: {hypothesis_id}"},
            status=400,
        )
    if not _EVIDENCE_BUNDLE_PATH.is_file():
        return web.json_response(
            {"status": "ERROR", "error": "pmev_evidence_bundle.v1.json not generated"},
            status=404,
        )

    try:
        bundle = await asyncio.to_thread(lambda: json.loads(_EVIDENCE_BUNDLE_PATH.read_text(encoding="utf-8")))
        registry = await asyncio.to_thread(load_registry)
        if hypothesis_id is not None:
            hypotheses = [h for h in bundle.get("hypotheses", []) if h.get("id") == hypothesis_id]
            registry_items = [h for h in registry if h.id == hypothesis_id]
        else:
            hypotheses = bundle.get("hypotheses", [])
            registry_items = list(registry)

        payload: dict[str, Any] = {
            "status": "SUCCESS",
            "schema": bundle.get("schema"),
            "bundle_sha256": bundle.get("bundle_sha256"),
            "digest_amostra": bundle.get("digest_amostra"),
            "seed": bundle.get("seed"),
            "bootstrap_resamples": bundle.get("bootstrap_resamples"),
            "funnel": bundle.get("funnel"),
            "buckets_summary": bundle.get("buckets_summary"),
            "hypotheses": hypotheses,
            "controlled_experiments": list_controlled_experiment_contracts(hypothesis_id),
            "registry": [
                {
                    "id": h.id,
                    "estado_evidencia": h.estado_evidencia.value,
                    "implementacoes": list(h.implementacoes),
                    "nota": h.nota,
                }
                for h in registry_items
            ],
        }
        return web.json_response(
            _with_execution_provenance(
                payload,
                "solver-portfolio-router",
                model_used="pmev-hypothesis-solver-bridge",
            )
        )
    except Exception as exc:
        return _internal_error(exc, "handle_pmev_evidence", status="ERROR")


def _execute_controlled_experiment_falsify(req: PmevFalsifyRequest) -> PmevFalsifyResponse:
    spec = ControlledExperimentSpec(
        hypothesis=ExperimentHypothesis(str(req.hypothesis)),
        control=req.control or {},
        treatment=req.treatment or {},
        primary_metric=req.primary_metric or "",
        falsification_rule=req.falsification_rule or "",
    )
    return PmevFalsifyResponse(
        mode=req.mode,
        hypothesis_id=spec.hypothesis.value,
        result={"valid": True, **serialize_controlled_experiment_spec(spec)},
    )


def _execute_pmev_falsify(req: PmevFalsifyRequest) -> PmevFalsifyResponse:
    if req.mode == "controlled_experiment":
        return _execute_controlled_experiment_falsify(req)
    if req.mode == "river_mdf":
        res = evaluate_river_defense_mdf(
            pot=float(req.pot),  # type: ignore[arg-type]
            bet=float(req.bet),  # type: ignore[arg-type]
            delta_rp_def=float(req.delta_rp_def),  # type: ignore[arg-type]
            s_eff=req.s_eff,
        )
        return PmevFalsifyResponse(
            mode=req.mode,
            hypothesis_id="H4",
            result={
                "mdf_linear": res.mdf_linear,
                "mdf_pmev": res.mdf_pmev,
                "spr_ratio": res.spr_ratio,
                "is_decoupled": res.is_decoupled,
                "defense_reduction_pct": res.defense_reduction_pct,
            },
        )
    if req.mode == "spr_optionality":
        res_spr = evaluate_spr_optionality(float(req.s_eff_bb))  # type: ignore[arg-type]
        return PmevFalsifyResponse(
            mode=req.mode,
            hypothesis_id="H7",
            result={
                "s_eff_bb": res_spr.s_eff_bb,
                "omega_value": res_spr.omega_value,
                "regime": res_spr.regime,
                "is_strictly_positive": res_spr.is_strictly_positive,
                "monotonicity_broken": res_spr.monotonicity_broken,
            },
        )
    if req.mode == "late_registration":
        if req.stacks is None or req.payouts is None or req.entrant_stack is None or req.buy_in is None:
            raise ValueError("late_registration requires stacks, payouts, entrant_stack, and buy_in")
        before = TournamentState(stacks=tuple(req.stacks), payouts=tuple(req.payouts))
        util = evaluate_late_registration_utility(
            before,
            entrant_stack=req.entrant_stack,
            buy_in=req.buy_in,
            rake_pct=req.rake_pct,
        )
        net_contrib = req.buy_in * (1.0 - req.rake_pct)
        pool_before = sum(before.payouts)
        scale = (pool_before + net_contrib) / pool_before
        payouts_after = tuple(p * scale for p in before.payouts)
        lr = evaluate_late_registration(
            LateRegistrationScenario(
                before=before,
                entrant_stack=req.entrant_stack,
                net_contribution=net_contrib,
                payouts_after=payouts_after,
            )
        )
        return PmevFalsifyResponse(
            mode=req.mode,
            hypothesis_id="H9",
            result={
                "conserved_chips": lr.conserved,
                "conservation_residual": lr.conservation_residual,
                "entrant_bonus": lr.entrant_bonus,
                "entrant_t_dollars": util.entrant_icm,
                "sum_delta_incumbents_t_dollars": util.sum_delta_incumbents,
                "conservation_error_t_dollars": util.conservation_error_t_dollars,
                "is_non_conserved_in_utility": util.is_non_conserved_in_utility,
            },
        )
    res_bic = evaluate_bic_parsimony(
        log_lik_d=float(req.log_lik_d),  # type: ignore[arg-type]
        log_lik_f=float(req.log_lik_f),  # type: ignore[arg-type]
        k_d=int(req.k_d),  # type: ignore[arg-type]
        k_f=int(req.k_f),  # type: ignore[arg-type]
        n_samples=int(req.n_samples),  # type: ignore[arg-type]
    )
    return PmevFalsifyResponse(
        mode=req.mode,
        hypothesis_id="H12",
        result={
            "bic_dynamic": res_bic.bic_dynamic,
            "bic_full": res_bic.bic_full,
            "delta_bic": res_bic.delta_bic,
            "log_likelihood_gain": res_bic.log_likelihood_gain,
            "complexity_penalty": res_bic.complexity_penalty,
            "is_expansion_admissible": res_bic.is_expansion_admissible,
        },
    )


async def handle_pmev_falsify(request: web.Request) -> web.Response:
    """Executa teste analitico de fronteira de falsificacao PMev (H4, H7, H9, H12)."""
    data, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or data is None:
        return err_resp or web.json_response({"status": "ERROR", "error": INVALID_JSON_BODY}, status=400)

    try:
        req = PmevFalsifyRequest.model_validate(data)
    except ValidationError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)

    try:
        resp = await asyncio.to_thread(_execute_pmev_falsify, req)
        return web.json_response(
            _with_execution_provenance(
                resp.model_dump(),
                "solver-portfolio-router",
                model_used="pmev-falsification-engine",
            )
        )
    except ValueError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)
    except Exception as exc:
        return _internal_error(exc, "handle_pmev_falsify", status="ERROR")


async def handle_pmev_live_audit(request: web.Request) -> web.Response:
    """Executa auditoria causal stateless HH/HRC Zero-PII (nunca loga raw_text)."""
    data, err_resp = await read_json_object(request, error_envelope=True)
    if err_resp is not None or data is None:
        return err_resp or web.json_response({"status": "ERROR", "error": INVALID_JSON_BODY}, status=400)

    try:
        req = PmevLiveAuditRequest.model_validate(data)
    except ValidationError:
        return web.json_response(
            {"status": "ERROR", "error": "Payload invalido para auditoria HH/HRC (verifique raw_text e max_hands)."},
            status=400,
        )

    try:
        report = await asyncio.to_thread(audit_session, req.raw_text, max_hands=req.max_hands)
        resp = PmevLiveAuditResponse.model_validate({"status": "SUCCESS", **report})
        return web.json_response(
            _with_execution_provenance(
                resp.model_dump(),
                "solver-portfolio-router",
                model_used=LIVE_AUDITOR_ENGINE_VERSION,
            )
        )
    except ValueError as ve:
        return web.json_response({"status": "ERROR", "error": str(ve)}, status=400)
    except Exception as exc:
        return _internal_error(exc, "handle_pmev_live_audit", status="ERROR")
