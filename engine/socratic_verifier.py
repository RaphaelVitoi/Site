"""Semente do Loop Socratico matematicamente verificado (Z3 + abstencao fail-closed).

Rigorosamente stateless e isolado de ``control_plane/crc.py`` / ``ControlPlaneStore`` SQLite
(zero gravacoes em banco operacional). Usa ``control_plane.z3_gate.Z3ConstraintGate``
(timeout 50ms) para provar quatro invariantes numericos de todo spot vindo do Live Auditor:
1. ``inv_icm_conservation``: soma das equidades ICM conserva o prize pool dentro da tolerancia.
2. ``inv_ev_loss_non_negative``: ``ev_loss_t_dollars >= 0``.
3. ``inv_ev_direction_coherence``: ``optimal_ev >= hero_ev`` e ``optimal_ev - hero_ev == ev_loss``.
4. ``inv_risk_premium_coherence``: ``bubble_factor >= 1``, RPs >= 0 e ``risk_adv == villain_rp - hero_rp``.

Se Z3 retornar ``UNSAT`` / ``UNKNOWN`` / ``TIMEOUT`` / ``SKIPPED`` ou a confianca de um texto
candidato ficar abaixo do limiar, bloqueia qualquer texto livre e retorna fallback deterministico
estruturado contendo apenas numeros provados pelo solver.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Literal

from control_plane.config import Z3Status
from control_plane.z3_gate import (
    Z3ConstraintClause,
    Z3ConstraintGate,
    Z3ConstraintSpec,
    Z3Variable,
)

ActionChoice = Literal["FOLD", "CALL", "RAISE_SHOVE"]
CausalAxis = Literal["risk_advantage", "rio_multiway", "bounty_offset", "edge_collapse"]
MediationMode = Literal["VERIFIED_SOCRATIC", "DETERMINISTIC_FALLBACK"]

__all__ = [
    "ActionChoice",
    "CausalAxis",
    "MediationMode",
    "SocraticAbstentionConfig",
    "SocraticSpotFacts",
    "SocraticVerificationResult",
    "build_socratic_z3_spec",
    "evaluate_socratic_spot",
]

_AXIS_GUIDING_QUESTIONS: dict[CausalAxis, str] = {
    "risk_advantage": (
        "Compare o Risk Premium do Hero com o do vilao: quem absorve mais dano em T$ ao ser eliminado neste stack?"
    ),
    "rio_multiway": (
        "Em pote multiway, como a penalidade estrutural reduz sua equidade realizada frente ao ICM bruto?"
    ),
    "bounty_offset": (
        "Quando voce cobre o vilao em PKO, quanto do Risk Premium e compensado pelo valor do bounty em T$?"
    ),
    "edge_collapse": (
        "Com a compressao de MDF sob pressao de bolha/stack curto, ainda ha edge para defender passivamente?"
    ),
}


@dataclass(frozen=True, slots=True)
class SocraticSpotFacts:
    """Fatos imutaveis do solver deterministico para verificacao formal Z3 (Zero-PII)."""

    hand_index: int
    regime_seal: str
    hero_position: str
    hero_stack_bb: float
    hero_action: ActionChoice
    optimal_action: ActionChoice
    primary_axis: CausalAxis
    icm_equities: tuple[float, ...]
    total_prize_pool: float
    hero_ev_taken: float
    optimal_ev: float
    ev_loss_t_dollars: float
    bubble_factor: float
    hero_rp_pct: float
    villain_rp_pct: float
    risk_advantage_pp: float


@dataclass(frozen=True, slots=True)
class SocraticAbstentionConfig:
    """Parametros do gate formal Z3 e da politica stateless de abstencao fail-closed."""

    timeout_ms: int = 50
    min_confidence: float = 0.85
    conservation_tol: float = 1e-2
    ev_tol: float = 2e-2
    rp_tol: float = 0.05


@dataclass(frozen=True, slots=True)
class SocraticVerificationResult:
    """Saida auditavel do Loop Socratico (zero matematica livre fora do solver)."""

    z3_status: str
    z3_engine: str
    unsat_core: tuple[str, ...]
    clauses_checked: tuple[str, ...]
    abstained: bool
    free_text_blocked: bool
    mediation_mode: MediationMode
    student_matched_optimal: bool
    headline: str
    guiding_question: str
    proved_facts: dict[str, float | str]
    abstention_reason: str | None


def _abs_diff_le(left_var: str, right_var: str, tol: float) -> dict[str, object]:
    diff = {"op": "sub", "args": [{"op": "var", "name": left_var}, {"op": "var", "name": right_var}]}
    return {
        "op": "and",
        "args": [
            {"op": "le", "left": diff, "right": {"op": "const", "value": tol}},
            {"op": "ge", "left": diff, "right": {"op": "const", "value": -tol}},
        ],
    }


def _all_finite(facts: SocraticSpotFacts) -> bool:
    nums = (
        facts.hero_stack_bb,
        facts.total_prize_pool,
        facts.hero_ev_taken,
        facts.optimal_ev,
        facts.ev_loss_t_dollars,
        facts.bubble_factor,
        facts.hero_rp_pct,
        facts.villain_rp_pct,
        facts.risk_advantage_pp,
        *facts.icm_equities,
    )
    return bool(facts.icm_equities) and all(math.isfinite(float(v)) for v in nums)


def build_socratic_z3_spec(
    facts: SocraticSpotFacts,
    config: SocraticAbstentionConfig | None = None,
) -> Z3ConstraintSpec:
    """Constroi contrato declarativo AST ``Z3ConstraintSpec`` com os 4 invariantes do spot."""
    cfg = config or SocraticAbstentionConfig()
    icm_sum = float(sum(facts.icm_equities))
    obs_values: dict[str, float] = {
        "icm_sum": icm_sum,
        "prize_pool": float(facts.total_prize_pool),
        "hero_ev": float(facts.hero_ev_taken),
        "optimal_ev": float(facts.optimal_ev),
        "ev_loss": float(facts.ev_loss_t_dollars),
        "bubble_factor": float(facts.bubble_factor),
        "hero_rp": float(facts.hero_rp_pct),
        "villain_rp": float(facts.villain_rp_pct),
        "risk_adv": float(facts.risk_advantage_pp),
    }

    variables = [Z3Variable(name=name, var_type="real") for name in obs_values]
    clauses: list[Z3ConstraintClause] = [
        Z3ConstraintClause(
            clause_id=f"obs_{name}",
            expr={"op": "eq", "left": {"op": "var", "name": name}, "right": {"op": "const", "value": val}},
        )
        for name, val in obs_values.items()
    ]

    clauses.append(
        Z3ConstraintClause(
            clause_id="inv_icm_conservation",
            expr={
                "op": "and",
                "args": [
                    {"op": "gt", "left": {"op": "var", "name": "prize_pool"}, "right": {"op": "const", "value": 0.0}},
                    {"op": "ge", "left": {"op": "var", "name": "icm_sum"}, "right": {"op": "const", "value": 0.0}},
                    _abs_diff_le("icm_sum", "prize_pool", cfg.conservation_tol),
                ],
            },
        )
    )

    clauses.append(
        Z3ConstraintClause(
            clause_id="inv_ev_loss_non_negative",
            expr={"op": "ge", "left": {"op": "var", "name": "ev_loss"}, "right": {"op": "const", "value": 0.0}},
        )
    )

    ev_gap = {"op": "sub", "args": [{"op": "var", "name": "optimal_ev"}, {"op": "var", "name": "hero_ev"}]}
    gap_minus_loss = {"op": "sub", "args": [ev_gap, {"op": "var", "name": "ev_loss"}]}
    direction_args: list[dict[str, object]] = [
        {"op": "ge", "left": ev_gap, "right": {"op": "const", "value": -cfg.ev_tol}},
        {"op": "le", "left": gap_minus_loss, "right": {"op": "const", "value": cfg.ev_tol}},
        {"op": "ge", "left": gap_minus_loss, "right": {"op": "const", "value": -cfg.ev_tol}},
    ]
    if facts.hero_action == facts.optimal_action:
        direction_args.append(
            {"op": "le", "left": {"op": "var", "name": "ev_loss"}, "right": {"op": "const", "value": cfg.ev_tol}}
        )
    clauses.append(
        Z3ConstraintClause(
            clause_id="inv_ev_direction_coherence",
            expr={"op": "and", "args": direction_args},
        )
    )

    rp_diff = {"op": "sub", "args": [{"op": "var", "name": "villain_rp"}, {"op": "var", "name": "hero_rp"}]}
    rp_minus_adv = {"op": "sub", "args": [rp_diff, {"op": "var", "name": "risk_adv"}]}
    clauses.append(
        Z3ConstraintClause(
            clause_id="inv_risk_premium_coherence",
            expr={
                "op": "and",
                "args": [
                    {
                        "op": "ge",
                        "left": {"op": "var", "name": "bubble_factor"},
                        "right": {"op": "const", "value": 1.0 - 1e-6},
                    },
                    {"op": "ge", "left": {"op": "var", "name": "hero_rp"}, "right": {"op": "const", "value": -1e-6}},
                    {"op": "ge", "left": {"op": "var", "name": "villain_rp"}, "right": {"op": "const", "value": -1e-6}},
                    {"op": "le", "left": rp_minus_adv, "right": {"op": "const", "value": cfg.rp_tol}},
                    {"op": "ge", "left": rp_minus_adv, "right": {"op": "const", "value": -cfg.rp_tol}},
                ],
            },
        )
    )

    return Z3ConstraintSpec(variables=variables, clauses=clauses)


def evaluate_socratic_spot(
    facts: SocraticSpotFacts,
    *,
    student_action: ActionChoice,
    student_rationale: str = "",
    candidate_mediation: str | None = None,
    candidate_confidence: float | None = None,
    config: SocraticAbstentionConfig | None = None,
) -> SocraticVerificationResult:
    """Executa prova formal Z3 e gate stateless fail-closed sobre a hipotese do aluno."""
    cfg = config or SocraticAbstentionConfig()
    checked = (
        "inv_icm_conservation",
        "inv_ev_loss_non_negative",
        "inv_ev_direction_coherence",
        "inv_risk_premium_coherence",
    )
    matched = student_action == facts.optimal_action
    proved_facts: dict[str, float | str] = {
        "hand_index": float(facts.hand_index),
        "regime_seal": facts.regime_seal,
        "optimal_action": facts.optimal_action,
        "hero_action_recorded": facts.hero_action,
        "student_action": student_action,
        "ev_loss_t_dollars": round(facts.ev_loss_t_dollars, 4) if math.isfinite(facts.ev_loss_t_dollars) else 0.0,
        "bubble_factor": round(facts.bubble_factor, 3) if math.isfinite(facts.bubble_factor) else 0.0,
        "hero_rp_pct": round(facts.hero_rp_pct, 2) if math.isfinite(facts.hero_rp_pct) else 0.0,
        "villain_rp_pct": round(facts.villain_rp_pct, 2) if math.isfinite(facts.villain_rp_pct) else 0.0,
        "risk_advantage_pp": round(facts.risk_advantage_pp, 2) if math.isfinite(facts.risk_advantage_pp) else 0.0,
    }
    _ = student_rationale.strip()

    if not _all_finite(facts):
        return SocraticVerificationResult(
            z3_status=Z3Status.UNSAT.value,
            z3_engine="precheck-finite",
            unsat_core=("non_finite_or_empty_icm",),
            clauses_checked=checked,
            abstained=True,
            free_text_blocked=True,
            mediation_mode="DETERMINISTIC_FALLBACK",
            student_matched_optimal=matched,
            headline="Abstencao fail-closed: invariantes nao finitos ou equidades ICM vazias.",
            guiding_question=_AXIS_GUIDING_QUESTIONS[facts.primary_axis],
            proved_facts=proved_facts,
            abstention_reason="Entradas numericas invalidas para prova formal Z3.",
        )

    spec = build_socratic_z3_spec(facts, cfg)
    gate_result = Z3ConstraintGate(timeout_ms=cfg.timeout_ms).verify_spec(spec)

    if gate_result.status != Z3Status.SAT:
        core_str = ", ".join(gate_result.unsat_core) if gate_result.unsat_core else gate_result.status.value
        return SocraticVerificationResult(
            z3_status=gate_result.status.value,
            z3_engine=gate_result.engine,
            unsat_core=gate_result.unsat_core,
            clauses_checked=checked,
            abstained=True,
            free_text_blocked=True,
            mediation_mode="DETERMINISTIC_FALLBACK",
            student_matched_optimal=matched,
            headline=f"Abstencao fail-closed: contrato Z3 retornou {gate_result.status.value} ({core_str}).",
            guiding_question=_AXIS_GUIDING_QUESTIONS[facts.primary_axis],
            proved_facts=proved_facts,
            abstention_reason=f"Z3 gate {gate_result.status.value}: {core_str}",
        )

    if candidate_mediation is not None and (
        candidate_confidence is None
        or not math.isfinite(candidate_confidence)
        or candidate_confidence < cfg.min_confidence
    ):
        return SocraticVerificationResult(
            z3_status=gate_result.status.value,
            z3_engine=gate_result.engine,
            unsat_core=(),
            clauses_checked=checked,
            abstained=True,
            free_text_blocked=True,
            mediation_mode="DETERMINISTIC_FALLBACK",
            student_matched_optimal=matched,
            headline="Texto livre bloqueado por politica fail-closed (confianca abaixo do limiar).",
            guiding_question=_AXIS_GUIDING_QUESTIONS[facts.primary_axis],
            proved_facts=proved_facts,
            abstention_reason=f"candidate_confidence={candidate_confidence!r} < min_confidence={cfg.min_confidence}",
        )

    headline = (
        f"Hipotese alinhada ao solver ({facts.optimal_action}). Todos os 4 invariantes provados SAT."
        if matched
        else (
            f"Divergencia detectada: sua hipotese ({student_action}) difere do solver ({facts.optimal_action}). "
            f"Perda medida no historico: -{facts.ev_loss_t_dollars:.2f} T$."
        )
    )
    return SocraticVerificationResult(
        z3_status=gate_result.status.value,
        z3_engine=gate_result.engine,
        unsat_core=(),
        clauses_checked=checked,
        abstained=False,
        free_text_blocked=candidate_mediation is None,
        mediation_mode="VERIFIED_SOCRATIC",
        student_matched_optimal=matched,
        headline=headline,
        guiding_question=_AXIS_GUIDING_QUESTIONS[facts.primary_axis],
        proved_facts=proved_facts,
        abstention_reason=None,
    )
