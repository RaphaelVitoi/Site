"""HTTP handlers for PMev v2/v3 frontier solvers and Matrix-Free OGDA/PDHG."""

from __future__ import annotations

import asyncio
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
    SolverPortfolioProbeRequest,
    SolverPortfolioProbeResponse,
)
from engine.matrix_free_equilibrium import solve_matrix_game_ogda, solve_matrix_game_pdhg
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
from engine.pmev_kkt_implicit import (
    OfflineEquilibriumObservation,
    calibrate_pmev_theta_offline,
)
from engine.pmev_mfg_1d import Mfg1DConfig, solve_pmev_mfg_1d
from engine.pmev_operators import build_f4_absorption_expr
from engine.pmev_spec import InsufficientDataCalibrationError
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
            limitations=list(res.limitations),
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
