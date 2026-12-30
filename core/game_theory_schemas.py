"""Esquemas Pydantic v2 para Motores de Teoria dos Jogos (Pluribus, DeepStack, ReBeL, Claudico).

Protocolo Chico SOTA v8.0 GOLD.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class StreetEnum(StrEnum):
    """Ruas canonicas de Texas Hold'em."""

    PREFLOP = "preflop"
    FLOP = "flop"
    TURN = "turn"
    RIVER = "river"


# ==============================================================================
# 1. PLURIBUS SCHEMAS (Multiway Solving & Depth-Limited CFR)
# ==============================================================================


class PluribusMultiwayStateSchema(BaseModel):
    """Estado do pote e jogadores para subjogos multiway."""

    model_config = ConfigDict(allow_inf_nan=False)

    pot: float = Field(..., ge=0.1, description="Tamanho do pote em big blinds ou fichas.")
    num_players: int = Field(..., ge=2, le=10, description="Numero total de jogadores ativos na mao.")
    street: StreetEnum = Field(StreetEnum.FLOP, description="Rua atual do subjogo.")
    active_stacks: list[float] = Field(..., min_length=2, description="Stacks ativos finitos e positivos.")
    lambda_factor: float = Field(2.25, ge=1.0, le=5.0, description="Fator de aversao a risco PMev multiway.")

    @model_validator(mode="after")
    def validate_active_stacks(self) -> PluribusMultiwayStateSchema:
        if len(self.active_stacks) != self.num_players:
            raise ValueError("active_stacks length must equal num_players")
        if any(stack <= 0 for stack in self.active_stacks):
            raise ValueError("active_stacks must contain only positive values")
        return self


class PluribusSolveRequest(BaseModel):
    """Requisicao para resolucao multiway depth-limited no estilo Pluribus."""

    model_config = ConfigDict(allow_inf_nan=False)

    state: PluribusMultiwayStateSchema = Field(..., description="Estado multiway do jogo.")
    equity: float = Field(..., ge=0.0, le=1.0, description="Equidade nominal do Hero [0.0 - 1.0].")
    hero_position: str = Field("BTN", description="Posicao do Hero (ex: BTN, CO, MP, UTG, SB, BB).")
    depth_streets: int = Field(1, ge=1, le=4, description="Profundidade do horizonte de busca em streets.")
    iterations: int = Field(50, ge=1, le=1000, description="Numero de iteracoes do self-play CFR+.")
    prompt: str | None = Field(
        default=None,
        description="Prompt textual opcional; ativa adaptacao S1 (Laya) para modular iteracoes e lambda_factor.",
    )
    intencao_s1: dict[str, Any] | None = Field(
        default=None,
        description="Classificacao System-1 (Laya) pre-registrada; quando presente, modulo prior de ruinha no solver.",
    )

    @model_validator(mode="after")
    def validate_street_horizon(self) -> PluribusSolveRequest:
        # pylint: disable=no-member
        maximum_depth = {
            StreetEnum.PREFLOP: 4,
            StreetEnum.FLOP: 3,
            StreetEnum.TURN: 2,
            StreetEnum.RIVER: 1,
        }[self.state.street]
        if self.depth_streets > maximum_depth:
            raise ValueError(f"depth_streets must be between 1 and {maximum_depth} on {self.state.street.value}")
        return self


class PluribusSolveResponse(BaseModel):
    """Resposta com a estrategia calculada e metricas de passivo multiway."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    optimal_action: str = Field(..., description="Acao preferida pela aproximacao (FOLD, CALL, RAISE_POT).")
    strategy: dict[str, float] = Field(..., description="Distribuicao de probabilidade sobre as acoes validas.")
    structural_liability: float = Field(..., description="Passivo estrutural multiway N^2 deduzido do EV.")
    effective_equity: float = Field(..., description="Equidade efetiva corrigida por posicao e passivo multiway.")
    pos_multiplier: float = Field(..., description="Multiplicador posicional aplicado a equidade nominal.")
    k_opponents: int = Field(..., description="Numero de oponentes ativos.")
    depth_streets: int = Field(..., description="Profundidade simulada.")
    future_streets: int = Field(..., description="Ruas futuras incorporadas pela aproximacao de horizonte.")
    effective_stack: float = Field(..., description="Menor stack ativo, na mesma unidade do pote.")
    stack_to_pot_ratio: float = Field(..., description="Razao entre stack efetivo e pote.")
    call_cost: float = Field(..., description="Capital efetivo exposto no call.")
    raise_cost: float = Field(..., description="Capital efetivo exposto no raise.")
    horizon_liability: float = Field(..., description="Passivo adicional da aproximacao de horizonte.")
    action_evs: dict[str, float] = Field(..., description="EV deterministico aproximado por acao.")
    iterations_run: int = Field(..., description="Iteracoes de CFR+ executadas.")
    execution_time_ms: float = Field(..., description="Tempo de calculo em milissegundos.")
    error: str | None = None


# ==============================================================================
# 2. DEEPSTACK SCHEMAS (Continual Resolving & Gadget Game Bounds)
# ==============================================================================


class DeepStackResolveRequest(BaseModel):
    """Requisicao para Continual Resolving com restricoes de Gadget Game."""

    model_config = ConfigDict(allow_inf_nan=False)

    street: StreetEnum = Field(StreetEnum.FLOP, description="Street do subgame local.")
    pot: float = Field(..., ge=0.1, description="Tamanho do pote em big blinds.")
    ranges_ip: dict[str, float] = Field(
        ..., min_length=1, description="Distribuicao de probabilidade de maos do jogador Em Posicao (IP)."
    )
    ranges_oop: dict[str, float] = Field(
        ..., min_length=1, description="Distribuicao de probabilidade de maos do jogador Fora de Posicao (OOP)."
    )
    opponent_cfvs: dict[str, float] = Field(
        default_factory=dict,
        description="Contra-valores esperados do oponente (CBV) vindos da arvore mestre.",
    )
    iterations: int = Field(100, ge=1, le=2000, description="Numero de iteracoes de amortecimento/resolucao.")
    prompt: str | None = Field(
        default=None,
        description="Prompt textual opcional; ativa adaptacao S1 (Laya) para modular iteracoes e tolerance.",
    )
    intencao_s1: dict[str, Any] | None = Field(
        default=None,
        description="Classificacao System-1 (Laya) pre-registrada; quando presente, modulo prior de ruinha no solver.",
    )


class DeepStackResolveResponse(BaseModel):
    """Resultado da resolucao continua DeepStack."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    street: StreetEnum
    pot: float
    gadget_game_bounds: dict[str, float] = Field(
        ..., description="Limites de contra-valor calculados para o oponente (garantia de subgame safety)."
    )
    strategy: dict[str, dict[str, float]] = Field(
        ..., description="Mapeamento de mao para distribuicao sobre [CHECK, BET_HALF_POT, BET_POT, ALL_IN]."
    )
    aggregated_action_frequencies: dict[str, float] = Field(
        ..., description="Frequencia global ponderada de cada acao no range do Hero."
    )
    iterations_run: int
    execution_time_ms: float
    error: str | None = None


# ==============================================================================
# 3. REBEL SCHEMAS (Public Belief State & Entropy Tracking)
# ==============================================================================


class RebelPbsEvaluateRequest(BaseModel):
    """Requisicao para avaliacao e tracking de Public Belief State."""

    model_config = ConfigDict(allow_inf_nan=False)

    board: list[str] = Field(
        default_factory=list, description="Cartas comunitarias conhecidas (ex: ['Ah', 'Kd', '2c'])."
    )
    pot: float = Field(..., ge=0.0, description="Tamanho atual do pote.")
    hero_range: dict[str, float] = Field(..., min_length=1, description="Distribuicao de range do Hero.")
    villain_range: dict[str, float] = Field(..., min_length=1, description="Distribuicao de range do Villain.")


class RebelPbsEvaluateResponse(BaseModel):
    """Resultado do calculo do Public Belief State."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    board: list[str]
    pot: float
    hero_range_entropy: float = Field(..., description="Entropia de Shannon (bits) do range do Hero.")
    villain_range_entropy: float = Field(..., description="Entropia de Shannon (bits) do range do Villain.")
    is_terminal: bool = Field(False, description="Indica se o estado e terminal (showdown/fold).")
    board_card_count: int
    normalized_ranges_valid: bool = Field(..., description="Validacao de normalizacao das probabilidades.")
    entropy_delta_alert: str | None = Field(
        None, description="Alerta caso a entropia do oponente indique polarizacao extrema."
    )
    error: str | None = None


# ==============================================================================
# 4. CLAUDICO SCHEMAS (Action Translation & Board Abstraction)
# ==============================================================================


class ClaudicoTranslateRequest(BaseModel):
    """Requisicao de mapeamento pseudo-harmonico de aposta continua off-tree."""

    model_config = ConfigDict(allow_inf_nan=False)

    actual_bet: float = Field(..., ge=0.0, description="Valor da aposta real recebida.")
    allowed_bets: list[float] = Field(..., min_length=1, description="Apostas permitidas no no discreto do solver.")
    pot_size: float = Field(..., ge=0.1, description="Tamanho do pote.")


class ClaudicoTranslateResponse(BaseModel):
    """Mapeamento probabilistico sobre as apostas discretas vizinhas."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    mapped_distribution: dict[float, float] = Field(..., description="Pesos atribuidos a cada aposta permitida.")
    target_bet: float
    error: str | None = None


# ==============================================================================
# 5. MATRIX-FREE EQUILIBRIUM SCHEMAS (OGDA / PDHG & Depth-Limited PBS Bridge)
# ==============================================================================


class MatrixFreeEquilibriumRequest(BaseModel):
    """Requisicao para equilibrio soma-zero last-iterate (OGDA ou PDHG)."""

    model_config = ConfigDict(allow_inf_nan=False)

    payoffs: list[float] = Field(..., min_length=1, description="Matriz de payoffs row-major (rows * cols).")
    rows: int = Field(..., ge=1, le=512, description="Numero de acoes do Hero.")
    cols: int = Field(..., ge=1, le=512, description="Numero de acoes do Villain.")
    algorithm: Literal["ogda", "pdhg"] = Field("pdhg", description="Algoritmo last-iterate matrix-free.")
    max_iters: int = Field(2000, ge=1, le=20000, description="Limite maximo de iteracoes.")
    tol: float = Field(1e-6, gt=0.0, le=1.0, description="Tolerancia no duality gap NashConv.")
    step_scale: float = Field(0.45, gt=0.0, le=0.49, description="Fator do passo OGDA em relacao a 1/||A||_2.")
    theta: float = Field(1.0, ge=0.0, le=1.0, description="Parametro de extrapolacao PDHG.")

    @model_validator(mode="after")
    def _validate_matrix_shape(self) -> MatrixFreeEquilibriumRequest:
        if len(self.payoffs) != self.rows * self.cols:
            msg = "payoffs length must equal rows * cols"
            raise ValueError(msg)
        return self


class MatrixFreeEquilibriumResponse(BaseModel):
    """Resposta deterministica do resolvedor Matrix-Free Last-Iterate."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    algorithm: Literal["ogda", "pdhg"]
    game_value: float
    duality_gap: float
    converged: bool
    iterations_run: int
    spectral_norm: float
    hero_strategy: list[float]
    villain_strategy: list[float]
    error: str | None = None


class PbsSubgamePayoffRequest(BaseModel):
    """Subjogo raso acoplado a um Public Belief State."""

    model_config = ConfigDict(allow_inf_nan=False)

    pbs: RebelPbsEvaluateRequest
    hero_actions: list[str] = Field(..., min_length=1)
    villain_actions: list[str] = Field(..., min_length=1)
    payoff_matrix: list[float] = Field(..., min_length=1)
    algorithm: Literal["ogda", "pdhg"] = "pdhg"
    max_iters: int = Field(2000, ge=1, le=20000)
    tol: float = Field(1e-6, gt=0.0, le=1.0)

    @model_validator(mode="after")
    def _validate_subgame_shape(self) -> PbsSubgamePayoffRequest:
        if len(set(self.hero_actions)) != len(self.hero_actions):
            msg = "hero_actions must contain unique labels"
            raise ValueError(msg)
        if len(set(self.villain_actions)) != len(self.villain_actions):
            msg = "villain_actions must contain unique labels"
            raise ValueError(msg)
        if len(self.payoff_matrix) != len(self.hero_actions) * len(self.villain_actions):
            msg = "payoff_matrix length must equal len(hero_actions) * len(villain_actions)"
            raise ValueError(msg)
        return self


# ==============================================================================
# 6. PMEV V2 SCHEMAS (MFG 1D & OFFLINE KKT IMPLICIT CALIBRATION)
# ==============================================================================


class Mfg1DRequest(BaseModel):
    """Requisicao tipada para o sistema acoplado HJB + Fokker-Planck 1D PMev v2."""

    model_config = ConfigDict(allow_inf_nan=False)

    grid_size: int = Field(64, ge=16, le=512)
    time_steps: int = Field(40, ge=5, le=500)
    s_max: float = Field(100.0, gt=0.0, le=10000.0)
    horizon: float = Field(1.0, gt=0.0, le=100.0)
    sigma: float = Field(12.0, gt=0.0, le=500.0)
    edge_drift: float = Field(4.0, ge=0.0, le=500.0)
    blind_drift: float = Field(2.0, ge=0.0, le=500.0)
    control_cost: float = Field(1.0, gt=0.0, le=1000.0)
    alpha_min: float = Field(0.0, ge=-10.0, le=10.0)
    alpha_max: float = Field(2.0, ge=-10.0, le=20.0)
    concavity_beta: float = Field(0.75, gt=0.0, le=1.0)
    prize_pool: float = Field(100.0, gt=0.0, le=1000000.0)
    bust_payout: float = Field(0.0, ge=0.0, le=100000.0)
    survival_reward: float = Field(5.0, ge=0.0, le=1000.0)
    max_mfg_iters: int = Field(80, ge=1, le=500)
    tol: float = Field(1e-6, gt=0.0, le=1.0)
    damping: float = Field(0.5, gt=0.0, le=1.0)
    regime_speed: str | None = None
    regime_format: str | None = None
    regime_field: str | None = None
    prior_theta: tuple[float, float] | None = Field(
        None,
        description="theta global 2d (offline KKT H6) apenas proveniencia, sem ponto numerico no solver; nunca por-regime (bundle nao tem chave theta por-regime)",
    )
    effective_spr: float | None = Field(
        None,
        ge=0.0,
        description="SPR river efetivo pre-prior; exigido para aplicacao do prior (omitido com pedido => river_spr_unknown; <=1.5 => river_spr_locked_h4)",
    )

    @model_validator(mode="after")
    def _validate_control_bounds(self) -> Mfg1DRequest:
        if self.alpha_max < self.alpha_min:
            msg = "alpha_max must be >= alpha_min"
            raise ValueError(msg)
        if self.prior_theta is not None and len(self.prior_theta) != 2:
            msg = "prior_theta must have exactly 2 components"
            raise ValueError(msg)
        return self


class Mfg1DResponse(BaseModel):
    """Resposta resumida da superficie HJB + FPK 1D PMev v2."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    converged: bool
    iterations_run: int
    fixed_point_residual: float
    max_mass_conservation_error: float
    bust_mass_terminal: float
    stack_grid: list[float]
    value_t0: list[float]
    optimal_control_t0: list[float]
    assumptions: list[str]
    limitations: list[str]
    prior_applied: bool = False
    prior_reason: Literal[
        "applied",
        "not_requested",
        "insufficient_cell_mass",
        "insufficient_regime_actions",
        "river_spr_locked_h4",
        "bundle_unavailable",
        "regime_kappa_unavailable",
        "river_spr_unknown",
    ] = "not_requested"
    regime: str | None = None
    cell: str | None = None
    mass_tourneys: int | None = None
    regime_actions: int | None = None
    bundle_sha256: str | None = None
    bundle_fingerprint_raw: str | None = None
    theta_source: str | None = None
    theta_effect: Literal["none_provenance_only"] | None = None
    error: str | None = None


class KktObservationSchema(BaseModel):
    """Observacao empirica para calibracao implicita KKT offline."""

    model_config = ConfigDict(allow_inf_nan=False)

    base_payoff: list[list[float]] = Field(..., min_length=1)
    payoff_basis: list[list[list[float]]] = Field(..., min_length=1)
    target_hero: list[float] = Field(..., min_length=1)
    target_villain: list[float] = Field(..., min_length=1)
    weight: float = Field(1.0, gt=0.0)

    @model_validator(mode="after")
    def _validate_shapes(self) -> KktObservationSchema:
        m = len(self.base_payoff)
        n = len(self.base_payoff[0])
        if n < 1 or any(len(row) != n for row in self.base_payoff):
            msg = "base_payoff must be a non-empty rectangular matrix"
            raise ValueError(msg)
        for bk in self.payoff_basis:
            if len(bk) != m or any(len(row) != n for row in bk):
                msg = "Each payoff_basis slice must match base_payoff shape"
                raise ValueError(msg)
        if len(self.target_hero) != m or len(self.target_villain) != n:
            msg = "target_hero and target_villain lengths must match base_payoff dimensions"
            raise ValueError(msg)
        if any(v < 0.0 for v in (*self.target_hero, *self.target_villain)):
            msg = "target distributions must be non-negative"
            raise ValueError(msg)
        if abs(sum(self.target_hero) - 1.0) > 1e-6 or abs(sum(self.target_villain) - 1.0) > 1e-6:
            msg = "target distributions must sum to 1.0 within 1e-6"
            raise ValueError(msg)
        return self


class KktImplicitCalibrationRequest(BaseModel):
    """Requisicao para calibracao batch offline via Teorema da Funcao Implicita KKT."""

    model_config = ConfigDict(allow_inf_nan=False)

    observations: list[KktObservationSchema] = Field(..., min_length=1)
    theta_init: list[float] = Field(..., min_length=1)
    tau: float = Field(0.1, gt=0.0, le=10.0)
    l2_reg: float = Field(1e-4, ge=0.0, le=100.0)
    loss_type: Literal["kl", "mse"] = "kl"
    min_samples: int = Field(3, ge=1, le=10000)
    max_opt_iters: int = Field(200, ge=1, le=2000)

    @model_validator(mode="after")
    def _validate_batch(self) -> KktImplicitCalibrationRequest:
        if len(self.observations) < self.min_samples:
            msg = f"Insufficient samples for offline calibration ({len(self.observations)} < {self.min_samples})"
            raise ValueError(msg)
        p = len(self.theta_init)
        for obs in self.observations:
            if len(obs.payoff_basis) != p:
                msg = "Every observation payoff_basis must match len(theta_init)"
                raise ValueError(msg)
        return self


class KktImplicitCalibrationResponse(BaseModel):
    """Resultado da calibracao implicita KKT offline."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    theta_opt: list[float]
    initial_loss: float
    final_loss: float
    grad_norm: float
    iterations: int
    converged: bool
    max_kkt_residual: float
    n_observations: int
    loss_type: Literal["kl", "mse"]
    assumptions: list[str]
    limitations: list[str]
    error: str | None = None


# ==============================================================================
# 7. PMEV V3 SCHEMAS (E-GRAPH EQUALITY SATURATION & SOLVER PORTFOLIO)
# ==============================================================================


class PmevEgraphOptimizeRequest(BaseModel):
    """Requisicao para otimizacao simbolica via E-Graph Equality Saturation."""

    model_config = ConfigDict(allow_inf_nan=False)

    preset: Literal["f4_absorption", "redundant_identity", "double_negation"] = "f4_absorption"
    p_ruin_sym: str = Field("p_ruin", min_length=1, max_length=32)
    u_term_sym: str = Field("u_terminal", min_length=1, max_length=32)
    v_cont_sym: str = Field("v_continue", min_length=1, max_length=32)
    max_iters: int = Field(12, ge=1, le=50)
    max_nodes: int = Field(2000, ge=50, le=10000)
    eval_env: dict[str, float] | None = None

    @model_validator(mode="after")
    def _validate_symbols(self) -> PmevEgraphOptimizeRequest:
        for sym in (self.p_ruin_sym, self.u_term_sym, self.v_cont_sym):
            if not sym.strip():
                msg = "Symbol names must not be blank"
                raise ValueError(msg)
        return self


class PmevEgraphOptimizeResponse(BaseModel):
    """Resultado da otimizacao e extracao global de custo via E-Graph."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    preset: str
    original_cost: int
    optimized_cost: int
    cost_reduction: int
    eclasses: int
    enodes: int
    iterations: int
    saturated: bool
    evaluated_original: float | None = None
    evaluated_optimized: float | None = None
    assumptions: list[str]
    limitations: list[str]
    error: str | None = None


class SolverPortfolioProbeRequest(BaseModel):
    """Requisicao de roteamento de portfolio matematico e crosscheck LP HiGHS."""

    model_config = ConfigDict(allow_inf_nan=False)

    problem_class: Literal[
        "smt_verification",
        "zero_sum_equilibrium",
        "lp_mip_optimization",
        "mfg_macro_tournament",
        "kkt_offline_calibration",
        "vector_columnar_analytics",
    ] = "zero_sum_equilibrium"
    crosscheck_payoff: list[list[float]] | None = None

    @model_validator(mode="after")
    def _validate_crosscheck_matrix(self) -> SolverPortfolioProbeRequest:
        if self.crosscheck_payoff is None:
            return self
        rows = len(self.crosscheck_payoff)
        if rows < 1 or rows > 32:
            msg = "crosscheck_payoff rows must be in [1, 32]"
            raise ValueError(msg)
        cols = len(self.crosscheck_payoff[0])
        if cols < 1 or cols > 32 or any(len(r) != cols for r in self.crosscheck_payoff):
            msg = "crosscheck_payoff must be a non-empty rectangular matrix with cols in [1, 32]"
            raise ValueError(msg)
        return self


class SolverPortfolioProbeResponse(BaseModel):
    """Resultado da sonda real de portfolio de solvers e crosscheck LP HiGHS."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    problem_class: str
    selected_solver: str
    selected_version: str | None
    fallback_chain: list[str]
    unavailable_candidates: list[str]
    solvers: list[dict[str, Any]]
    highs_crosscheck: dict[str, Any] | None = None
    assumptions: list[str]
    limitations: list[str]
    error: str | None = None


class PmevFalsifyRequest(BaseModel):
    """Requisicao para testes de fronteira de falsificacao PMev (H3, H4, H7, H8, H9, H12)."""

    model_config = ConfigDict(allow_inf_nan=False)

    mode: Literal["river_mdf", "spr_optionality", "late_registration", "bic_parsimony", "controlled_experiment"]
    # river_mdf (H4)
    pot: float | None = Field(default=None, gt=0)
    bet: float | None = Field(default=None, gt=0)
    delta_rp_def: float | None = Field(default=None, ge=0.0, lt=1.0)
    s_eff: float | None = Field(default=None, gt=0)
    # spr_optionality (H7)
    s_eff_bb: float | None = Field(default=None, ge=0.0)
    # late_registration (H9)
    stacks: list[float] | None = None
    payouts: list[float] | None = None
    entrant_stack: float | None = Field(default=None, gt=0)
    buy_in: float | None = Field(default=None, gt=0)
    rake_pct: float = Field(default=0.10, ge=0.0, lt=1.0)
    # bic_parsimony (H12)
    log_lik_d: float | None = None
    log_lik_f: float | None = None
    k_d: int | None = Field(default=None, ge=1)
    k_f: int | None = Field(default=None, ge=2)
    n_samples: int | None = Field(default=None, ge=2)
    # controlled_experiment (H3, H4, H8)
    hypothesis: Literal["H3", "H4", "H8"] | None = None
    control: dict[str, Any] | None = None
    treatment: dict[str, Any] | None = None
    primary_metric: str | None = None
    falsification_rule: str | None = None

    def _validate_river_mdf(self) -> None:
        if self.pot is None or self.bet is None or self.delta_rp_def is None:
            raise ValueError("river_mdf requires pot, bet, and delta_rp_def")

    def _validate_spr_optionality(self) -> None:
        if self.s_eff_bb is None:
            raise ValueError("spr_optionality requires s_eff_bb")

    def _validate_late_registration(self) -> None:
        if self.stacks is None or self.payouts is None or self.entrant_stack is None or self.buy_in is None:
            raise ValueError("late_registration requires stacks, payouts, entrant_stack, and buy_in")
        if len(self.stacks) < 2 or any(s <= 0 for s in self.stacks):
            raise ValueError("stacks must have at least 2 positive elements")
        if not self.payouts or any(p < 0 for p in self.payouts) or sum(self.payouts) <= 0:
            raise ValueError("payouts must be non-empty non-negative with positive sum")

    def _validate_bic_parsimony(self) -> None:
        if (
            self.log_lik_d is None
            or self.log_lik_f is None
            or self.k_d is None
            or self.k_f is None
            or self.n_samples is None
        ):
            raise ValueError("bic_parsimony requires log_lik_d, log_lik_f, k_d, k_f, and n_samples")
        if self.k_f <= self.k_d:
            raise ValueError("k_f must be strictly greater than k_d")

    def _validate_controlled_experiment(self) -> None:
        if (
            self.hypothesis is None
            or not self.control
            or not self.treatment
            or not self.primary_metric
            or not self.primary_metric.strip()
            or not self.falsification_rule
            or not self.falsification_rule.strip()
        ):
            raise ValueError(
                "controlled_experiment requires hypothesis, control, treatment, primary_metric, and falsification_rule"
            )

    @model_validator(mode="after")
    def _validate_mode_fields(self) -> PmevFalsifyRequest:
        if self.mode == "river_mdf":
            self._validate_river_mdf()
        elif self.mode == "spr_optionality":
            self._validate_spr_optionality()
        elif self.mode == "late_registration":
            self._validate_late_registration()
        elif self.mode == "bic_parsimony":
            self._validate_bic_parsimony()
        elif self.mode == "controlled_experiment":
            self._validate_controlled_experiment()
        return self


class PmevFalsifyResponse(BaseModel):
    """Resultado do teste de fronteira de falsificacao PMev."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    mode: str
    hypothesis_id: str
    result: dict[str, Any]
    error: str | None = None


# ==============================================================================
# LIVE AUDITOR MVP (ONDA 2 - 3A)
# ==============================================================================


class PmevLiveAuditRequest(BaseModel):
    """Requisicao stateless de auditoria causal HH/HRC (Zero-PII persistido)."""

    model_config = ConfigDict(allow_inf_nan=False)

    raw_text: str = Field(..., min_length=1, max_length=5_242_880)
    max_hands: int = Field(2000, ge=1, le=2000)


class PmevAuditFunnel(BaseModel):
    """Funil transparente de leitura, sanitizacao e elegibilidade ICM."""

    model_config = ConfigDict(allow_inf_nan=False)

    maos_lidas: int
    maos_sanitizadas: int
    maos_icm_exato: int
    maos_icm_cluster_n10: int = 0
    maos_cenario_assumido: int = 0
    maos_excluidas_field_parcial: int
    maos_excluidas_fora_escopo: int = 0
    pii_tokens_redacted: int
    truncated_by_limit: bool
    tempo_ms: float


class PmevAuditAxisSummaryEntry(BaseModel):
    """Agregado deterministico de perda em T$ por eixo causal."""

    model_config = ConfigDict(allow_inf_nan=False)

    ev_loss_t_dollars: float
    spot_count: int


class PmevAuditLeakSpot(BaseModel):
    """Spot ranqueado no Top 10 vazamentos PMev (zero PII)."""

    model_config = ConfigDict(allow_inf_nan=False)

    hand_index: int
    source_format: str
    regime_seal: Literal[
        "EXACT_ICM_STATE",
        "EXACT_FIELD_CLUSTER_N10",
        "ASSUMED_PAYOUT_SCENARIO",
        "PARTIAL_FIELD_ESTIMATE",
    ]
    structure_id: str | None
    icm_approximation: str
    fgs_applied: bool
    hero_position: str
    villain_position: str
    hero_stack_bb: float
    spr: float
    street: str
    board: str
    hero_cards: str | None
    active_players_in_pot: int
    is_pko: bool
    equity_source: str
    raw_equity: float
    effective_equity: float
    chip_ev_t_dollars: float
    icm_ev_t_dollars: float
    pmev_t_dollars: float
    fgs_ev_t_dollars: float | None
    bubble_factor: float
    hero_rp_pct: float
    villain_rp_pct: float
    risk_advantage_pp: float
    mdf_chipev_pct: float
    mdf_pmev_pct: float
    mdf_compression_pp: float
    bounty_ev_t_dollars: float
    hero_action: Literal["FOLD", "CALL", "RAISE_SHOVE"]
    optimal_action: Literal["FOLD", "CALL", "RAISE_SHOVE"]
    action_evs_t_dollars: dict[str, float]
    ev_loss_t_dollars: float
    ev_loss_pct_buyin: float
    primary_axis: Literal["risk_advantage", "rio_multiway", "bounty_offset", "edge_collapse"]
    axis_loss_t_dollars: dict[str, float]
    axis_weights_pct: dict[str, float]
    normalized_stacks: list[dict[str, Any]]
    causal_explanation: str


class PmevLiveAuditResponse(BaseModel):
    """Resposta completa da auditoria causal stateless."""

    model_config = ConfigDict(allow_inf_nan=False)

    status: Literal["SUCCESS", "ERROR"] = "SUCCESS"
    engine_version: str
    source_format: str
    session_reproducibility_hash: str
    zero_pii_verified: bool
    funnel: PmevAuditFunnel
    total_ev_loss_t_dollars: float
    total_ev_loss_pct_buyin: float
    axis_summary: dict[str, PmevAuditAxisSummaryEntry]
    partial_field_notices: dict[str, Any]
    out_of_scope_notices: dict[str, Any] = Field(default_factory=dict)
    top_leaks: list[PmevAuditLeakSpot]
    error: str | None = None
