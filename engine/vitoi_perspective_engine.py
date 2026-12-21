# pylint: disable=invalid-name, too-many-locals, too-many-statements, too-many-positional-arguments, too-many-lines
"""Modulo de Perspectiva Matematica VITOI (PMev Engine v8.0 GOLD)."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
import math
from pathlib import Path
import sys
from typing import Final

from engine.game_theory_solvers import PluribusMultiwayState, Street

EPSILON: Final[float] = 1e-12
DEFAULT_ALPHA: Final[float] = 0.88
DEFAULT_BETA: Final[float] = 0.88
DEFAULT_LAMBDA: Final[float] = 2.25
# Piso numerico do BF: 0.5 equivale a RP -100% na grandeza (BF-1)/BF. Limite de engenharia, nao dos autos --
# o Teorema 2 exige BF < 1 representavel, e o caso canonico (residual 4 BB, pote 36 BB) mede BF 0.812.
BF_PISO_NUMERICO: Final[float] = 0.5
RP_PISO_NUMERICO: Final[float] = -100.0


def premio_de_risco_canonico(bf: float, pot_odds: float = 0.5) -> float:
    """Grandeza Canonica do Risk Premium (Teorema Vitoi / PMev Master).

    RP = (E* - a) / (1 - a) = a * (BF - 1) / (a * BF + 1 - a)

    Para a = 0.5 (all-in even money), reduz-se algebricamente a (BF - 1) / (BF + 1).
    Devolve o valor em percentual (-100.0 a 100.0).
    """
    if not math.isfinite(bf):
        return 0.0
    if bf <= 0.0:
        return RP_PISO_NUMERICO
    a = min(max(pot_odds, 1e-6), 1.0 - 1e-6)
    denom = a * bf + 1.0 - a
    if denom <= 0.0:
        return RP_PISO_NUMERICO
    rp = (100.0 * (a * (bf - 1.0))) / denom
    return max(RP_PISO_NUMERICO, rp)


StackVector = list[float]
PayoutVector = list[float]
PlayerIndex = int


# ==============================================================================
# 1. NUCLEO DA ETAPA 1: EV_dyn(fold) & BYSTANDER DRIFT
# ==============================================================================


@dataclass(frozen=True, slots=True)
class TableState:
    """Representacao imutavel do estado da mesa de torneio."""

    stacks: StackVector
    payouts: PayoutVector
    small_blind: float
    big_blind: float
    ante: float = 0.0
    hero_index: PlayerIndex = 0

    @property
    def total_chips(self) -> float:
        return max(EPSILON, sum(self.stacks))

    @property
    def num_players(self) -> int:
        return len(self.stacks)

    @property
    def orbit_cost(self) -> float:
        return self.small_blind + self.big_blind + (self.ante * self.num_players)


class DynamicFoldEngine:
    """Calculador do valor estocastico do Fold sob atrito de blinds e colisao.

    DEPRECATED (demarcacao Estrato Q, 2026-12-15): `compute_static_icm` e a fracao
    linear de fichas (ChipEV disfarcado de ICM) — nao usar em rotas de producao;
    o calculo ICM canonico vive em `engine/icm_matrix.py`. Mantido para testes e
    historico ate remocao formal em onda futura.
    """

    def __init__(self, state: TableState) -> None:
        self._state = state

    def compute_static_icm(self, stacks: Sequence[float]) -> float:
        total = max(EPSILON, sum(stacks))
        hero_stack = stacks[self._state.hero_index]
        return (hero_stack / total) * sum(self._state.payouts)

    def calculate_orbit_friction(self, pos_from_bb: int) -> float:
        n = self._state.num_players
        weight = 1.0 + (pos_from_bb / max(1, n))
        return (self._state.orbit_cost / n) * weight

    def calculate_bystander_collision_gain(self) -> float:
        n = self._state.num_players
        hero_idx = self._state.hero_index
        total_payout = sum(self._state.payouts)
        bystander_gain_total = 0.0

        for j in range(n):
            for k in range(j + 1, n):
                if hero_idx in (j, k):
                    continue

                stack_j = self._state.stacks[j]
                stack_k = self._state.stacks[k]
                shorter_stack = min(stack_j, stack_k)
                larger_stack = max(stack_j, stack_k)

                # 1. Probabilidade de all-in: Stacks mais curtos sofrem maior urgencia de all-in
                p_allin = math.exp(-0.08 * shorter_stack)

                # 2. Probabilidade de eliminacao do stack menor no confronto
                p_elim = larger_stack / max(EPSILON, stack_j + stack_k)

                # 3. Salto de equidade para o Hero ao subir de colocacao
                hero_share = self._state.stacks[hero_idx] / max(EPSILON, self._state.total_chips - shorter_stack)
                payjump_value = (total_payout / max(1, n)) * 0.40

                bystander_gain_total += p_allin * p_elim * hero_share * payjump_value

        return bystander_gain_total

    def evaluate_dynamic_ev_fold(self, pos_from_bb: int = 2) -> float:
        hero_stack = self._state.stacks[self._state.hero_index]
        friction = self.calculate_orbit_friction(pos_from_bb)

        decayed_hero_stack = max(0.0, hero_stack - friction)
        decayed_stacks = list(self._state.stacks)
        decayed_stacks[self._state.hero_index] = decayed_hero_stack

        base_fold_ev = self.compute_static_icm(decayed_stacks)
        bystander_gain = self.calculate_bystander_collision_gain()

        return base_fold_ev + bystander_gain


# ==============================================================================
# 2. NUCLEO DA ETAPA 2: REALIZACAO (R) & PASSIVO MULTIWAY (L_multi)
# ==============================================================================


@dataclass(frozen=True, slots=True)
class HandContext:
    """Contexto tatico da mao e da posicao."""

    raw_equity: float
    is_in_position: bool
    spr: float
    num_opponents: int
    hand_playability_index: float = 1.0
    base_rio_penalty: float = 0.08


class PerspectiveActionEvaluator:
    """Calculador de Equidade Realizavel e Risco Multiway."""

    def __init__(self, context: HandContext) -> None:
        self._ctx = context

    def calculate_realization_factor(self) -> float:
        pos_base = 1.15 if self._ctx.is_in_position else 0.85

        if self._ctx.spr <= 0.1:
            return 1.0

        spr_modifier = math.tanh(0.35 * self._ctx.spr)
        realization = pos_base * (1.0 + (spr_modifier * (self._ctx.hand_playability_index - 1.0)))
        return max(0.40, min(1.40, realization))

    def calculate_multiway_structural_liability(self, pot_size: float, hero_stack: float) -> float:
        n = max(1, self._ctx.num_opponents)
        if n == 1:
            return 0.0

        pot_ratio = pot_size / max(EPSILON, hero_stack)
        return self._ctx.base_rio_penalty * (n**2) * pot_ratio


# ==============================================================================
# 3. NUCLEO DA ETAPA 3: UTILIDADE PROSPECTIVA & PREMIO DE RISCO DINAMICO
# ==============================================================================


@dataclass(frozen=True, slots=True)
class RiskContext:
    """Contexto comportamental e financeiro sob a Teoria do Prospecto."""

    delta_win_dollars: float
    delta_lose_dollars: float
    hero_edge: float
    time_to_blind_increase: int
    is_in_position: bool
    alpha: float = DEFAULT_ALPHA
    beta: float = DEFAULT_BETA
    loss_aversion_lambda: float = DEFAULT_LAMBDA


@dataclass(frozen=True, slots=True)
class StochasticCorridorResult:
    """Resultado da modelagem estocastica de realizacao de equidade e perspectiva.

    Combina Fator Psi (modulador psicotemporal), Realizacao de Equidade (R)
    e a Curva de Utilidade S-Shape (Kahneman & Tversky) em um corredor estocastico
    de media (tendencia central mu) e desvios-padrao (dispersao sigma).
    """

    mu: float
    sigma: float
    band_1s_lower: float
    band_1s_upper: float
    band_2s_lower: float
    band_2s_upper: float
    realization_factor: float
    psi_factor: float
    solvency_probability: float
    active_anchor_id: str


class ProspectRiskEngine:
    """Motor de calculo de Utilidade S-Shape e Bubble Factor Dinamico."""

    def __init__(self, ctx: RiskContext) -> None:
        self._ctx = ctx

    def calculate_prospect_utility(self, delta_dollars: float) -> float:
        if delta_dollars >= 0:
            return math.pow(delta_dollars, self._ctx.alpha)
        return -self._ctx.loss_aversion_lambda * math.pow(abs(delta_dollars), self._ctx.beta)

    def calculate_dynamic_bubble_factor(self) -> float:
        u_win = self.calculate_prospect_utility(self._ctx.delta_win_dollars)
        u_lose = abs(self.calculate_prospect_utility(-self._ctx.delta_lose_dollars))

        if u_win <= EPSILON:
            return 10.0
        # Teorema 2 (docs/PERSPECTIVA_MATEMATICA_PMEV_MASTER.md): BF < 1 e legitimo e produz RP negativo.
        # Ate 2026-09-17 o piso era 1.0, e o teorema nao tinha como aparecer.
        return max(BF_PISO_NUMERICO, u_lose / u_win)

    def calculate_edge_time_modulator(self) -> float:
        time_factor = min(2.0, self._ctx.time_to_blind_increase / 20.0)
        edge_discount = -0.15 * self._ctx.hero_edge * time_factor
        pos_bonus = -0.05 if self._ctx.is_in_position else 0.05
        return math.exp(edge_discount + pos_bonus)

    def evaluate_required_equilibrium_equity(self, raw_pot_odds: float) -> float:
        """Equidade requerida sob pressao de bolha, pela formula exata dos autos.

        Teorema 6 do tratado canonico (docs/PERSPECTIVA_MATEMATICA_PMEV_MASTER.md), com
        `a = B / (P + 2B)` as pot odds cruas: `E* = BF*a / (BF*a + 1 - a)`. E a mesma
        equidade exata medida no LIMITE DECLARADO B06/F07 (frontend/src/lib/rpDeriver.ts).

        Ate 2026-09-17 esta funcao recompunha `(a + rp) / (1 + rp)` a partir da grandeza
        B, `(bf-1)/bf`, que os autos mediram como inexata: subestimava o preco em ate
        11.11 pontos percentuais em BF=5, a=0.5. E o piso `max(a, ...)` apagava o
        Teorema 2, em que a equidade requerida fica ABAIXO das pot odds (BF < 1).

        O modulador `psi` continua escalando o premio de risco, agora na forma relativa
        `(E* - a) / (1 - a)`, que com psi = 1 devolve exatamente E* e em a = 0.5 vale a
        grandeza A, `(bf-1)/(bf+1)`.
        """
        a = min(max(raw_pot_odds, 0.0), 1.0 - EPSILON)
        bf = self.calculate_dynamic_bubble_factor()
        premio_relativo = premio_de_risco_canonico(bf, a) / 100.0
        psi = self.calculate_edge_time_modulator()
        req_equity = a + premio_relativo * psi * (1.0 - a)
        return min(0.95, max(0.0, req_equity))

    def evaluate_stochastic_corridor(
        self,
        raw_equity: float,
        spr: float = 1.0,
        num_opponents: int = 1,
        playability: float = 1.0,
        raw_pot_odds: float = 0.33,
    ) -> StochasticCorridorResult:
        """Modela o corredor estocastico de perspectiva (mu +- sigma).

        Integra o Fator Psi com a Realizacao de Equidade (R) e a Curva de Utilidade S-Shape,
        gerando uma distribuicao com tendencia central (mu) e bandas de dispersao (1s e 2s).
        """
        psi = self.calculate_edge_time_modulator()

        # Realizacao posicional e estrutural (R)
        pos_base = 1.15 if self._ctx.is_in_position else 0.85
        if spr <= 0.1:
            r = 1.0
        else:
            spr_modifier = math.tanh(0.35 * spr)
            r = pos_base * (1.0 + (spr_modifier * (playability - 1.0)))

        # Damping multiway na realizacao (Teorema 7)
        n = max(1, num_opponents)
        if n > 1:
            r *= max(0.40, 1.0 - 0.12 * (n - 1))
        r = max(0.30, min(1.60, r))

        # Equidade realizada efetiva
        eff_equity = min(0.99, max(0.01, raw_equity * r))

        # Equidade de equilibrio requerida sob pressao de bolha
        req_eq = self.evaluate_required_equilibrium_equity(raw_pot_odds)

        # Tendencia central mu (margem percentual sobre o equilibrio)
        mu = round((eff_equity - req_eq) * 100.0, 2)

        # Dispersao / Desvio-padrao sigma
        # A volatilidade escala com SPR, numero de oponentes e aversao ao risco (lambda)
        vol_spr = math.sqrt(max(0.2, spr / 2.0))
        vol_mw = math.sqrt(float(n))
        vol_lambda = math.sqrt(max(0.5, self._ctx.loss_aversion_lambda / 2.25))
        vol_scale = vol_spr * vol_mw * vol_lambda * psi

        # Base binomial de desvio de equidade
        base_std = math.sqrt(max(0.01, raw_equity * (1.0 - raw_equity)))
        sigma_raw = base_std * 32.0 * vol_scale / math.sqrt(8.0)
        sigma = round(max(1.5, min(40.0, sigma_raw)), 2)

        band_1s_lower = round(mu - sigma, 2)
        band_1s_upper = round(mu + sigma, 2)
        band_2s_lower = round(mu - 2.0 * sigma, 2)
        band_2s_upper = round(mu + 2.0 * sigma, 2)

        # Probabilidade de solvencia aproximada via Funcao Erro (Gaussiana)
        z = mu / max(EPSILON, sigma)
        solvency_prob = round(0.5 * (1.0 + math.erf(z / math.sqrt(2.0))), 4)

        # Deteccao da ancora canonica mais compativel
        if n >= 3 and not self._ctx.is_in_position:
            active_anchor = "multiway_hydra"
        elif self._ctx.loss_aversion_lambda >= 2.8 or self._ctx.delta_lose_dollars >= 2.0 * self._ctx.delta_win_dollars:
            active_anchor = "ft_bubble"
        elif spr >= 5.0 and self._ctx.is_in_position and playability >= 1.1:
            active_anchor = "convex_leverage_ip"
        elif spr <= 0.25:
            active_anchor = "river_bluffcatcher"
        elif self._ctx.time_to_blind_increase <= 4:
            active_anchor = "orbital_inertia_fold"
        else:
            active_anchor = "custom"

        return StochasticCorridorResult(
            mu=mu,
            sigma=sigma,
            band_1s_lower=band_1s_lower,
            band_1s_upper=band_1s_upper,
            band_2s_lower=band_2s_lower,
            band_2s_upper=band_2s_upper,
            realization_factor=round(r, 3),
            psi_factor=round(psi, 3),
            solvency_probability=solvency_prob,
            active_anchor_id=active_anchor,
        )


try:
    import numpy as np

    NUMPY_AVAILABLE = True
except ImportError:
    np = None  # type: ignore
    NUMPY_AVAILABLE = False

# SOTA: Bootstrap de Aceleracao Nativa C++ (AVX2 / Quantum Tensor Engine)
TENSOR_ENGINE_AVAILABLE: bool = False
QUANTUM_TENSOR_ENGINE: object | None = None

try:
    import quantum_tensor_engine as _qte  # type: ignore

    QUANTUM_TENSOR_ENGINE = _qte
    TENSOR_ENGINE_AVAILABLE = True
except ImportError:
    _build_paths = [
        Path(__file__).resolve().parent.parent / "core" / "tensor_engine" / "build" / "Release",
        Path(__file__).resolve().parent.parent / "core" / "tensor_engine" / "build",
    ]
    for _bp in _build_paths:
        if _bp.exists() and str(_bp) not in sys.path:
            sys.path.insert(0, str(_bp))
    try:
        import quantum_tensor_engine as _qte  # type: ignore

        QUANTUM_TENSOR_ENGINE = _qte
        TENSOR_ENGINE_AVAILABLE = True
    except ImportError:
        QUANTUM_TENSOR_ENGINE = None
        TENSOR_ENGINE_AVAILABLE = False

try:
    import numba as _numba

    NUMBA_AVAILABLE = True
except ImportError:
    NUMBA_AVAILABLE = False
    _numba = None

_numba_fast_perspective_batch: Callable[..., object] | None = None
if NUMBA_AVAILABLE and _numba is not None and NUMPY_AVAILABLE and np is not None:

    @_numba.njit(fastmath=True, cache=True)
    def _compiled_numba_fast_perspective_batch(equity_arr, pot_arr, noise_factor):
        n = len(equity_arr)
        out = np.empty(n, dtype=np.float32)  # pyright: ignore[reportOptionalMemberAccess]
        factor = np.float32(1.0 - noise_factor)  # pyright: ignore[reportOptionalMemberAccess]
        for i in range(n):
            out[i] = equity_arr[i] * pot_arr[i] * factor
        return out

    _numba_fast_perspective_batch = _compiled_numba_fast_perspective_batch


try:
    import sympy as sp

    SYMPY_AVAILABLE = True
except ImportError:
    sp = None
    SYMPY_AVAILABLE = False


def _pure_python_perspective(
    equity: float | Sequence[float],
    pot: float | Sequence[float],
    human_noise_factor: float,
) -> float | list[float]:
    """Calculo analitico de perspectiva em Python puro para fallback deterministico."""
    scale = 1.0 - human_noise_factor
    if isinstance(equity, (int, float)):
        if isinstance(pot, (int, float)):
            return (equity * pot) * scale
        return [(equity * float(p)) * scale for p in pot]
    if isinstance(pot, (int, float)):
        return [(float(e) * pot) * scale for e in equity]

    return [(float(e) * float(p)) * scale for e, p in zip(equity, pot, strict=False)]


def _try_tensor_perspective(
    equity: float | Sequence[float],
    pot: float | Sequence[float],
    human_noise_factor: float,
) -> object | None:
    if not (TENSOR_ENGINE_AVAILABLE and QUANTUM_TENSOR_ENGINE is not None and NUMPY_AVAILABLE and np is not None):
        return None
    try:
        simd_fn = getattr(QUANTUM_TENSOR_ENGINE, "calculate_perspective_simd", None)
        if simd_fn is not None:
            eq_arr = np.ascontiguousarray(equity, dtype=np.float32)
            pot_arr = np.ascontiguousarray(pot, dtype=np.float32)
            return simd_fn(eq_arr, pot_arr, human_noise_factor)
    except Exception:
        pass
    return None


def _try_numba_perspective(
    equity: float | Sequence[float],
    pot: float | Sequence[float],
    human_noise_factor: float,
) -> object | None:
    if not (callable(_numba_fast_perspective_batch) and NUMPY_AVAILABLE and np is not None):
        return None
    try:
        eq_arr = np.ascontiguousarray(equity, dtype=np.float32)
        pot_arr = np.ascontiguousarray(pot, dtype=np.float32)
        if len(eq_arr) == len(pot_arr):
            return _numba_fast_perspective_batch(eq_arr, pot_arr, human_noise_factor)
    except Exception:
        pass
    return None


def _try_numpy_perspective(
    equity: float | Sequence[float],
    pot: float | Sequence[float],
    human_noise_factor: float,
) -> object | None:
    if not (NUMPY_AVAILABLE and np is not None):
        return None
    try:
        eq_arr = np.asarray(equity, dtype=np.float32)
        pot_arr = np.asarray(pot, dtype=np.float32)
        return (eq_arr * pot_arr) * (1.0 - human_noise_factor)
    except Exception:
        pass
    return None


class VitoiPerspectiveEngine:
    """
    SOTA: Motor Hibrido de Perspectiva Matematica (VITOI 3.2).
    Substitui a metrica estatica de Pot Odds e o FGS Limitado pela Antevisao de Fluxo.
    """

    @staticmethod
    def calculate_dynamic_ev_fold(
        base_antes: float,
        time_to_blind_minutes: float,
        payjump_proximity_factor: float,
        position: str,
    ) -> float:
        """
        Calcula o baseline dinamico (Custo de Existencia na Orbita).
        """
        positional_penalty = 0.5 if position.upper() == "UTG" else 0.0
        time_penalty = 0.0
        if 0 < time_to_blind_minutes <= 3.0:
            time_penalty = (3.0 - time_to_blind_minutes) * 0.25
        payjump_bonus = (1.0 - payjump_proximity_factor) * 2.5
        ev_fold = (-base_antes) - time_penalty - positional_penalty + payjump_bonus
        return round(ev_fold, 4)

    @staticmethod
    def calculate_structural_liability(
        multiway_opponents: int,
        base_rio: float,
        pot: float | None = None,
        lambda_factor: float = 2.25,
    ) -> float:
        """O Passivo Estrutural de Colisao.

        Em Multiway, as Reverse Implied Odds crescem em coeficiente exponencial (x^2).
        Quando o pote e fornecido, utiliza a formulacao de PluribusMultiwayState (PMev SOTA).
        """
        if multiway_opponents <= 1:
            return base_rio
        if pot is not None and pot > 0:
            state = PluribusMultiwayState(
                pot=pot,
                num_players=multiway_opponents + 1,
                street=Street.FLOP,
                active_stacks=[pot] * (multiway_opponents + 1),
                lambda_factor=lambda_factor,
            )
            return round(state.compute_multiway_structural_liability() + base_rio, 4)
        return round(base_rio * math.pow(multiway_opponents, 2), 4)

    @staticmethod
    def calculate_edge_amortization(stack_depth_bb: float, edge_base: float, aggression_factor: float) -> float:
        """
        Amortizacao de Edge pela Profundidade de Stack.
        A arvore de decisao colapsa logaritmicamente para a Invariancia de Nash em ~10bb.
        """
        if stack_depth_bb <= 0:
            return 0.0
        tree_complexity = math.log10(max(stack_depth_bb, 1.0))
        effective_edge = edge_base * tree_complexity
        capture_rate = aggression_factor * 0.15
        return round(effective_edge + capture_rate, 4)

    @classmethod
    def calculate_utility(cls, x: float, loss_aversion: float) -> float:
        """Funcao de Utilidade da Teoria do Prospecto (Kahneman-Tversky)."""
        alpha = 0.88
        beta = 0.88
        if x >= 0:
            return math.pow(x, alpha)
        return -loss_aversion * math.pow(abs(x), beta)

    @staticmethod
    def calculate_janda_vitoi_defense(pot_size: float, bet_size: float, bubble_factor: float = 1.0) -> dict[str, float]:
        """
        Ponte Janda-Vitoi Analitica Exata para defesa no River sob ICM/PMev.
        Calcula a equidade minima de indiferenca, o Risk Premium exato em p.p. e a MDF sob perspectiva.
        """
        if pot_size <= 0 or bet_size <= 0:
            return {
                "equity_required_pmev": 0.0,
                "equity_required_chipev": 0.0,
                "risk_premium_pp": 0.0,
                "mdf_pmev": 1.0,
                "mdf_chipev": 1.0,
            }
        bf = max(1.0, bubble_factor)
        e_chipev = bet_size / (pot_size + 2.0 * bet_size)
        mdf_chipev = pot_size / (pot_size + bet_size)

        denom = pot_size + bet_size + (bet_size * bf)
        e_pmev = (bet_size * bf) / denom if denom > 0 else 0.0
        delta_eq_pp = max(0.0, e_pmev - e_chipev)
        delta_rp = min(0.9999, delta_eq_pp)
        mdf_num = pot_size - (delta_rp * (pot_size + bet_size))
        mdf_den = (pot_size + bet_size) * (1.0 - delta_rp)
        mdf_pmev = 0.0 if mdf_den <= 0 else max(0.0, min(1.0, mdf_num / mdf_den))

        return {
            "equity_required_pmev": round(e_pmev, 4),
            "equity_required_chipev": round(e_chipev, 4),
            "delta_equidade_pp": round(delta_eq_pp, 4),
            "risk_premium_pp": round(delta_eq_pp, 4),
            "mdf_pmev": round(mdf_pmev, 4),
            "mdf_chipev": round(mdf_chipev, 4),
        }

    @staticmethod
    def calculate_combinatorial_multiway_liability(
        active_players: int,
        base_rio: float,
        equity: float,
        bubble_factor_avg: float = 1.0,
    ) -> float:
        """
        Deducao Combinatoria Rigorosa do Passivo Estrutural Multiway K = n*(n-1)/2.
        """
        if active_players <= 2:
            return round(base_rio * (1.0 - max(0.0, min(1.0, equity))), 4)
        k_combinations = (active_players * (active_players - 1)) / 2.0
        liability = base_rio * k_combinations * (1.0 - max(0.0, min(1.0, equity))) * max(1.0, bubble_factor_avg)
        return round(liability, 4)

    @classmethod
    def simulate_decision_tree(
        cls,
        equity: float,
        pot_size: float,
        stack_eff: float,
        active_players: int,
        street_idx: int,
        hero_invested: float,
        ev_fold_dynamic: float,
        structural_liability: float,
        valuation_stack: float,
        amortized_edge: float,
        aggression_factor: float,
        realization_factor: float,
        **kwargs: float,
    ) -> dict[str, float | str]:
        """
        Simula recursivamente a arvore de decisoes situacionais com multiplos galhos.
        Mapeia a Analise Preditiva e Precursiva profunda de outcomes.
        Retorna as utilidades esperadas (PM) de cada acao, a probabilidade do melhor outcome e a PMev.
        """
        loss_aversion_base = kwargs.get("loss_aversion_base", 2.25)
        fgs_health = kwargs.get("fgs_health", 1.0)
        rp_opp = kwargs.get("rp_opp", 20.0)
        fold_equity = kwargs.get("fold_equity", 0.30)

        # Calcular aversao ao risco dinamica do Hero para a utilidade
        safe_stack = max(2.718, stack_eff)
        stack_modifier = math.log(100.0) / math.log(safe_stack)
        fgs_modifier = 1.0 / max(0.1, math.pow(fgs_health, 2.0))
        loss_aversion = loss_aversion_base * stack_modifier * fgs_modifier

        # Showdown Convergence (Short Stack physics): as stack gets shorter,
        # play collapses to all-in/showdown, forcing R to converge to 1.0.
        spr = stack_eff / (pot_size if pot_size > 0.0 else 1.0)
        showdown_force = math.exp(-spr / 1.5)
        r_eff = realization_factor * (1.0 - showdown_force) + 1.0 * showdown_force
        r_eff = max(0.1, min(2.0, r_eff))
        realized_eq = min(0.99, max(0.01, equity * r_eff))

        # 1. Opcao: FOLD (Saida deterministica de conservacao de stack)
        pm_fold = ev_fold_dynamic
        p_best_fold = 1.0 if ev_fold_dynamic >= 0 else 0.0

        # Determinar tamanho do bet/call do Hero (situacional)
        bet_to_call = min(pot_size * 0.5, stack_eff)
        raise_size = min(pot_size * 0.75, stack_eff)

        # 2. Opcao: CALL / CHECK (Progressao ou Showdown)
        if street_idx >= 2:  # River (Showdown)
            win_delta = pot_size - hero_invested
            lose_delta = -(hero_invested + bet_to_call)
            u_win = cls.calculate_utility(win_delta, loss_aversion) * valuation_stack
            u_lose = cls.calculate_utility(lose_delta, loss_aversion) * valuation_stack
            pm_call = (realized_eq * u_win) + ((1.0 - realized_eq) * u_lose) - structural_liability
            p_best_call = realized_eq
        else:  # Flop/Turn (Progressao)
            next_pot = pot_size + 2 * bet_to_call
            next_stack = max(0.1, stack_eff - bet_to_call)
            next_street = cls.simulate_decision_tree(
                equity=equity,
                pot_size=next_pot,
                stack_eff=next_stack,
                active_players=active_players,
                street_idx=street_idx + 1,
                hero_invested=hero_invested + bet_to_call,
                ev_fold_dynamic=ev_fold_dynamic,
                structural_liability=structural_liability,
                valuation_stack=valuation_stack,
                amortized_edge=amortized_edge,
                aggression_factor=aggression_factor,
                realization_factor=realization_factor,
                loss_aversion_base=loss_aversion_base,
                fgs_health=fgs_health,
                rp_opp=rp_opp,
                fold_equity=fold_equity,
            )
            pm_call = float(next_street["pm_best"]) * 0.9 - structural_liability
            p_best_call = float(next_street["p_best_outcome"]) * 0.9

        # 3. Opcao: BET / RAISE (Ramificacoes com reacoes do oponente)
        p_opp_fold = fold_equity
        remaining = max(0.0, 1.0 - p_opp_fold)
        if remaining <= 0.0:
            p_opp_raise = 0.0
            p_opp_call = 0.0
        elif remaining < 0.04:
            p_opp_raise = remaining * 0.5
            p_opp_call = remaining * 0.5
        else:
            p_opp_raise = max(0.02, min(remaining - 0.02, 0.15 * aggression_factor * (1.0 - 0.003 * rp_opp)))
            p_opp_call = max(0.0, remaining - p_opp_raise)

        # Ramo A: Oponente Folda
        u_opp_fold = cls.calculate_utility(pot_size - hero_invested, loss_aversion) * valuation_stack
        p_best_opp_fold = 1.0

        # Ramo B: Oponente da Call
        if street_idx >= 2:  # River (Showdown)
            win_delta = pot_size + raise_size - hero_invested
            lose_delta = -(hero_invested + raise_size)
            u_opp_call_win = cls.calculate_utility(win_delta, loss_aversion) * valuation_stack
            u_opp_call_lose = cls.calculate_utility(lose_delta, loss_aversion) * valuation_stack
            u_opp_call = (realized_eq * u_opp_call_win) + ((1.0 - realized_eq) * u_opp_call_lose)
            p_best_opp_call = realized_eq
        else:  # Flop/Turn (Progressao)
            next_pot = pot_size + 2 * raise_size
            next_stack = max(0.1, stack_eff - raise_size)
            next_street = cls.simulate_decision_tree(
                equity=equity,
                pot_size=next_pot,
                stack_eff=next_stack,
                active_players=active_players,
                street_idx=street_idx + 1,
                hero_invested=hero_invested + raise_size,
                ev_fold_dynamic=ev_fold_dynamic,
                structural_liability=structural_liability,
                valuation_stack=valuation_stack,
                amortized_edge=amortized_edge,
                aggression_factor=aggression_factor,
                realization_factor=realization_factor,
                loss_aversion_base=loss_aversion_base,
                fgs_health=fgs_health,
                rp_opp=rp_opp,
                fold_equity=fold_equity,
            )
            u_opp_call = float(next_street["pm_best"]) * 0.9
            p_best_opp_call = float(next_street["p_best_outcome"]) * 0.9

        # Ramo C: Oponente da Raise/Shove
        _shove_size = stack_eff - raise_size
        u_hero_fold_to_shove = cls.calculate_utility(-(hero_invested + raise_size), loss_aversion) * valuation_stack
        p_best_hero_fold_to_shove = 0.0

        win_delta = pot_size + stack_eff - hero_invested
        lose_delta = -(hero_invested + stack_eff)
        u_hero_call_shove_win = cls.calculate_utility(win_delta, loss_aversion) * valuation_stack
        u_hero_call_shove_lose = cls.calculate_utility(lose_delta, loss_aversion) * valuation_stack
        u_hero_call_shove = (realized_eq * u_hero_call_shove_win) + ((1.0 - realized_eq) * u_hero_call_shove_lose)
        p_best_hero_call_shove = realized_eq

        if u_hero_call_shove > u_hero_fold_to_shove:
            u_opp_raise = u_hero_call_shove
            p_best_opp_raise = p_best_hero_call_shove
        else:
            u_opp_raise = u_hero_fold_to_shove
            p_best_opp_raise = p_best_hero_fold_to_shove

        pm_raise = (
            (p_opp_fold * u_opp_fold) + (p_opp_call * u_opp_call) + (p_opp_raise * u_opp_raise)
        ) - structural_liability

        p_best_raise = (
            (p_opp_fold * p_best_opp_fold) + (p_opp_call * p_best_opp_call) + (p_opp_raise * p_best_opp_raise)
        )

        # 4. Selecionar o melhor outcome em Perspectiva (PM)
        decisions = {
            "FOLD": {"pm": pm_fold, "p_best": p_best_fold},
            "CALL": {"pm": pm_call, "p_best": p_best_call},
            "RAISE": {"pm": pm_raise, "p_best": p_best_raise},
        }

        best_action = max(decisions.keys(), key=lambda k: decisions[k]["pm"])
        pm_best = decisions[best_action]["pm"]
        p_best_outcome = decisions[best_action]["p_best"]

        return {
            "pm_fold": pm_fold,
            "pm_call": pm_call,
            "pm_raise": pm_raise,
            "pm_best": pm_best,
            "p_best_outcome": p_best_outcome,
            "best_action": best_action,
        }

    @classmethod
    def get_mathematical_perspective(
        cls,
        equity: float,
        realization_factor: float,
        valuation_stack: float,
        ev_fold_dynamic: float,
        structural_liability: float,
        stack_depth_bb: float = 30.0,
        active_players: int = 2,
        edge_base: float = 1.0,
        aggression_factor: float = 0.0,
        pot_size: float = 10.0,
    ) -> float:
        """
        Legado wrapper para manter retrocompatibilidade com o endpoint.
        Calcula a Perspectiva Matematica chamando a simulacao de arvore.
        """
        res = cls.simulate_decision_tree(
            equity=equity,
            pot_size=pot_size,
            stack_eff=stack_depth_bb,
            active_players=active_players,
            street_idx=0,
            hero_invested=2.0,
            ev_fold_dynamic=ev_fold_dynamic,
            structural_liability=structural_liability,
            valuation_stack=valuation_stack,
            amortized_edge=edge_base,
            aggression_factor=aggression_factor,
            realization_factor=realization_factor,
        )
        return round(float(res["pm_best"]), 4)

    @staticmethod
    def calculate_negative_risk_premium_river(
        pot_size: float,
        bet_size: float,
        residual_stack_bb: float,
        fold_survival_prob: float,
        call_win_survival_prob: float,
        ruin_prior: float = 1.0,
    ) -> dict[str, float]:
        """
        Teorema 2 (Vitoi): Inversao de Valuation e Risk Premium Negativo (RP menor que 0) no River.
        Quando a stack residual encolhe para zona de morte (<= 4bb) e o pote infla,
        a probabilidade de ressurgir com o Bluffcatcher supera a morte por inanicao com micro-stack.

        Etapa 0 (laya S1): ``ruin_prior`` modula a barreira de ruina (Teorema 2, BF<1).
        1.0 = desativado (backward-compat). nao_latin>0 (via
        llm.laya_bridge.ruin_priority_from_intencao sobre Task.metadata['n']) ->
        ruin_prior>1 infla o prior de sobrevivencia (fold_survival/call_win_survival)
        -> exige mais equidade para chamar -> Cautela (aniquila variancia) para input
        incerto. S1 nao altera os 10 teoremas (invariante Secao 3): apenas o prior de
        sobrevivencia e modulado, nunca a estrutura de decisao dos teoremas.
        """
        chipev_equity = bet_size / (pot_size + 2.0 * bet_size)
        if fold_survival_prob <= 0:
            fold_survival_prob = 1e-6
        relative_survival_ratio = fold_survival_prob / max(call_win_survival_prob, 1e-6)
        relative_survival_ratio *= ruin_prior
        pmev_required_equity = chipev_equity * relative_survival_ratio
        delta_equidade = pmev_required_equity - chipev_equity
        is_negative_rp = delta_equidade < 0.0 or residual_stack_bb <= 4.0

        return {
            "chipev_equity": round(chipev_equity, 4),
            "pmev_required_equity": round(pmev_required_equity, 4),
            "delta_equidade_pp": round(delta_equidade, 4),
            "risk_premium": round(delta_equidade, 4),
            "is_negative_rp": 1.0 if is_negative_rp else 0.0,
            "bluffcatcher_call_mandatory": 1.0 if (is_negative_rp or pmev_required_equity <= chipev_equity) else 0.0,
        }

    @staticmethod
    def calculate_symmetric_dissipation_vector(
        stacks: list[float],
        eliminated_idx: int,
        lost_perspective: float,
    ) -> list[float]:
        """
        Teorema 3 (Vitoi): 1a Lei da Termodinamica do Poker (Conservacao e Dissipacao).
        A soma das perspectivas no Simplex e constante (sum(Omega_i) == 1).
        A perspectiva perdida por um jogador e simetricamente dissipada para todos os outros sobreviventes.
        """
        n = len(stacks)
        if n <= 1:
            return [0.0] * n
        surviving_indices = [i for i in range(n) if i != eliminated_idx]
        total_surviving_stack = sum(stacks[i] for i in surviving_indices)
        if total_surviving_stack <= 0:
            share = lost_perspective / len(surviving_indices)
            return [round(-lost_perspective, 4) if i == eliminated_idx else round(share, 4) for i in range(n)]

        dissipation = [0.0] * n
        dissipation[eliminated_idx] = round(-lost_perspective, 4)
        for i in surviving_indices:
            weight = stacks[i] / total_surviving_stack
            dissipation[i] = round(lost_perspective * weight, 4)
        return dissipation

    @staticmethod
    def calculate_convex_speculation_ev(
        entry_cost_bb: float,
        prob_hit_cooler: float,
        current_title_prob: float,
        new_leader_title_prob: float,
    ) -> dict[str, float]:
        """
        Teorema 4 (Vitoi): Alavancagem Convexa Especulativa vs Chip Leader.
        Opcao de Black-Scholes no poker: custo marginal linear minusculo (-entry_cost) vs
        payoff exponencial quantico ao sequestrar o centro gravitacional da mesa.
        """
        linear_cost = (1.0 - prob_hit_cooler) * (-entry_cost_bb)
        perspective_jump = new_leader_title_prob - current_title_prob
        convex_payoff = prob_hit_cooler * perspective_jump
        net_ev_speculation = linear_cost + (convex_payoff * 100.0)

        return {
            "linear_cost": round(linear_cost, 4),
            "perspective_jump": round(perspective_jump, 4),
            "convex_payoff": round(convex_payoff, 4),
            "net_ev_speculation": round(net_ev_speculation, 4),
            "speculation_approved": 1.0 if net_ev_speculation > 0.0 else 0.0,
        }

    @staticmethod
    def calculate_static_overpair_decay(
        preflop_equity: float,
        street_idx: int,
        board_connectedness: float,
        active_opponents: int,
    ) -> float:
        """
        Teorema 9 (Vitoi): Decaimento Entropico Monotono do Par de As (AA).
        O AA e estatico com apenas 2 outs de trinca (~4.3%), sofrendo degradacao continua
        conforme o board avanca (Flop -> Turn -> River) contra ranges conectados vivos (8 a 15 outs).
        """
        if street_idx <= 0:
            return round(preflop_equity, 4)
        decay_rate = 0.08 * street_idx * (1.0 + board_connectedness * 0.5) * math.log2(max(active_opponents, 2))
        realized_equity = max(preflop_equity - decay_rate, 0.12)
        return round(realized_equity, 4)

    @staticmethod
    def calculate_utg_disguised_open_ev(
        hero_stack_bb: float,
        hero_open_size_bb: float,
        dead_money_bb: float,
        num_players_behind: int,
        short_stacks_behind_count: int,
        hero_equity_vs_bb: float,
        flop_cbet_fe: float = 0.50,
        realization_factor: float = 1.15,
    ) -> dict[str, float]:
        """
        Teorema 5 (Vitoi): O Open Disfarcado do UTG & O Escudo de Transito.
        Abrir de posicao inicial (UTG) com stack confortavel na presenca de short-stacks atras
        esteriliza 3-bets leves dos lideres e impede Check-Raises do Big Blind OOP.
        """
        _ = hero_stack_bb  # Profundidade efetiva de manobra do UTG
        base_3bet_threat = 0.08 * math.log2(max(num_players_behind, 2))
        transit_shield_suppression = 0.40 * min(short_stacks_behind_count, 3)
        prob_3bet_absorbed = max(0.01, base_3bet_threat * (1.0 - transit_shield_suppression))

        prob_fold_around = max(0.15, 0.50 * (1.0 - 0.04 * num_players_behind))
        prob_bb_call = max(0.20, 1.0 - prob_fold_around - prob_3bet_absorbed)

        pot_flop = dead_money_bb + (hero_open_size_bb * 2.0)
        r_eff = realization_factor * (1.0 + 0.10 * short_stacks_behind_count)
        postflop_ev = (flop_cbet_fe * pot_flop) + (
            (1.0 - flop_cbet_fe) * ((hero_equity_vs_bb * r_eff * pot_flop) - hero_open_size_bb)
        )

        net_ev_open = (
            (prob_fold_around * dead_money_bb) + (prob_bb_call * postflop_ev) - (prob_3bet_absorbed * hero_open_size_bb)
        )

        return {
            "prob_fold_around": round(prob_fold_around, 4),
            "prob_3bet_absorbed": round(prob_3bet_absorbed, 4),
            "prob_bb_call": round(prob_bb_call, 4),
            "postflop_ev_bb": round(postflop_ev, 4),
            "net_ev_open": round(net_ev_open, 4),
            "transit_shield_active": 1.0 if short_stacks_behind_count >= 1 else 0.0,
            "open_approved": 1.0 if net_ev_open > 0.0 else 0.0,
        }

    @staticmethod
    def calculate_check_condensation_and_ip_aggression(
        oop_check_strategy_pct: float,
        is_multiway: bool,
        pot_size: float,
        board_texture_wetness: float = 0.5,
    ) -> dict[str, float]:
        """
        Teorema 8 (Vitoi): A Poda Bipolar do Check e o Teorema 'Quem Checa Tudo, Tem Tudo'.
        Quando o agressor OOP adota Check-100% de range no 3-way, o range permanece estritamente
        NAO-CAPADO ('quem checa tudo, tem tudo'). Checagens parciais condensam a meiuca.
        """
        _ = pot_size  # Volume nominal do pote na street
        clamped_check = max(0.0, min(1.0, oop_check_strategy_pct))
        is_pure_range_check = clamped_check >= 0.95

        if is_pure_range_check:
            uncapped_retention = 1.0
            condensed_middle_retention = 1.0
            oop_range_capped = 0.0
            recommended_ip_bet_frequency = 0.33 if is_multiway else 0.45
            ip_check_back_realization = 0.85
        else:
            uncapped_retention = max(0.05, clamped_check * 0.4)
            condensed_middle_retention = min(1.0, clamped_check * 1.5)
            oop_range_capped = 1.0
            wetness_mod = 1.0 + (board_texture_wetness * 0.25)
            recommended_ip_bet_frequency = min(0.85, (0.55 if not is_multiway else 0.42) * wetness_mod)
            ip_check_back_realization = 0.65

        return {
            "oop_check_strategy_pct": round(clamped_check, 4),
            "is_pure_range_check": 1.0 if is_pure_range_check else 0.0,
            "oop_range_capped": oop_range_capped,
            "uncapped_retention": round(uncapped_retention, 4),
            "condensed_middle_retention": round(condensed_middle_retention, 4),
            "recommended_ip_bet_frequency": round(recommended_ip_bet_frequency, 4),
            "ip_check_back_realization": round(ip_check_back_realization, 4),
        }

    @classmethod
    def evaluate_vitoi_theorems(
        cls,
        equity: float,
        pot_size: float,
        stack_eff_bb: float,
        active_players: int = 2,
        street_idx: int = 0,
        position: str = "BTN",
        bubble_factor: float = 1.30,
        time_to_blind_minutes: float = 10.0,
        payjump_proximity: float = 0.5,
        base_rio: float = 1.0,
        board_connectedness: float = 0.5,
        ruin_prior: float = 1.0,
    ) -> dict[str, object]:
        """
        SOTA: Sintese Unificada dos 10 Teoremas Canonicos da Perspectiva Matematica (PMev).
        Executa uma auditoria multidimensional diacronica do cenario em tempo real.

        Etapa 0 (laya S1): ``ruin_prior`` modula a barreira de ruina do Teorema 2
        (relative_survival_ratio). 1.0 = desativado (backward-compat); >1 conservador.
        """
        ev_fold = cls.calculate_dynamic_ev_fold(
            base_antes=1.0,
            time_to_blind_minutes=time_to_blind_minutes,
            payjump_proximity_factor=payjump_proximity,
            position=position,
        )

        t2_res = cls.calculate_negative_risk_premium_river(
            pot_size=pot_size,
            bet_size=min(pot_size * 0.5, stack_eff_bb),
            residual_stack_bb=stack_eff_bb,
            fold_survival_prob=0.05,
            call_win_survival_prob=0.40,
            ruin_prior=ruin_prior,
        )

        t3_dissipation = cls.calculate_symmetric_dissipation_vector(
            stacks=[stack_eff_bb * 2.0, stack_eff_bb, stack_eff_bb * 0.7, stack_eff_bb * 0.4],
            eliminated_idx=3,
            lost_perspective=0.15,
        )

        t4_spec = cls.calculate_convex_speculation_ev(
            entry_cost_bb=2.0,
            prob_hit_cooler=0.12,
            current_title_prob=0.18,
            new_leader_title_prob=0.55,
        )

        t5_utg = cls.calculate_utg_disguised_open_ev(
            hero_stack_bb=stack_eff_bb,
            hero_open_size_bb=2.0,
            dead_money_bb=2.5,
            num_players_behind=7,
            short_stacks_behind_count=2 if stack_eff_bb >= 20 else 0,
            hero_equity_vs_bb=equity,
        )

        t6_janda = cls.calculate_janda_vitoi_defense(
            pot_size=pot_size,
            bet_size=min(pot_size * 0.5, stack_eff_bb),
            bubble_factor=bubble_factor,
        )

        t7_multiway = cls.calculate_combinatorial_multiway_liability(
            active_players=active_players,
            base_rio=base_rio,
            equity=equity,
            bubble_factor_avg=bubble_factor,
        )

        t8_check = cls.calculate_check_condensation_and_ip_aggression(
            oop_check_strategy_pct=1.0 if active_players >= 3 else 0.70,
            is_multiway=active_players >= 3,
            pot_size=pot_size,
            board_texture_wetness=board_connectedness,
        )

        t9_decay = cls.calculate_static_overpair_decay(
            preflop_equity=equity if equity > 0.70 else 0.85,
            street_idx=street_idx,
            board_connectedness=board_connectedness,
            active_opponents=active_players,
        )

        t10_vector = cls.calculate_dual_navigation_vector(
            alpha_attack=0.65 if stack_eff_bb > 25 else 0.25,
            expansion_title_value=0.75,
            conservation_survival_value=0.45,
        )

        tree_res = cls.simulate_decision_tree(
            equity=equity,
            pot_size=pot_size,
            stack_eff=stack_eff_bb,
            active_players=active_players,
            street_idx=street_idx,
            hero_invested=2.0,
            ev_fold_dynamic=ev_fold,
            structural_liability=t7_multiway,
            valuation_stack=1.0,
            amortized_edge=cls.calculate_edge_amortization(stack_eff_bb, 0.05, 1.5),
            aggression_factor=1.5,
            realization_factor=1.0,
        )

        return {
            "teorema_1_dynamic_ev_fold": ev_fold,
            "teorema_2_river_inversion": t2_res,
            "teorema_3_thermodynamic_dissipation": t3_dissipation,
            "teorema_4_convex_speculation": t4_spec,
            "teorema_5_utg_disguised_open": t5_utg,
            "teorema_6_janda_vitoi_defense": t6_janda,
            "teorema_7_multiway_liability": t7_multiway,
            "teorema_8_check_condensation": t8_check,
            "teorema_9_overpair_decay": t9_decay,
            "teorema_10_dual_navigation_vector": t10_vector,
            "decision_tree_synthesis": tree_res,
            "recommended_action": tree_res["best_action"],
            "pmev_value": tree_res["pm_best"],
        }

    @staticmethod
    def calculate_dual_navigation_vector(
        alpha_attack: float,
        expansion_title_value: float,
        conservation_survival_value: float,
    ) -> float:
        """
        Teorema 10 (Vitoi): O Vetor Duplo de Navegacao da PMev.
        Omega*(a|t) = alpha * Omega_Expansao(1o Lugar) + (1 - alpha) * Omega_Conservacao(Trajetoria)
        """
        clamped_alpha = max(0.0, min(1.0, alpha_attack))
        res = (clamped_alpha * expansion_title_value) + ((1.0 - clamped_alpha) * conservation_survival_value)
        return round(res, 4)

    @classmethod
    def calculate_perspective_vectorized(
        cls,
        equity: float | Sequence[float],
        pot: float | Sequence[float],
        human_noise_factor: float = 0.05,
    ) -> float | list[float] | object:
        """
        Executa calculo vetorizado de Perspectiva via Kernel C++ SIMD (AVX2)
        com fallback transparente para NumPy/Python puro.
        """
        tensor_res = _try_tensor_perspective(equity, pot, human_noise_factor)
        if tensor_res is not None:
            return tensor_res

        numba_res = _try_numba_perspective(equity, pot, human_noise_factor)
        if numba_res is not None:
            return numba_res

        numpy_res = _try_numpy_perspective(equity, pot, human_noise_factor)
        if numpy_res is not None:
            return numpy_res

        return _pure_python_perspective(equity, pot, human_noise_factor)

    @staticmethod
    def derive_symbolic_pmev_sensitivities() -> dict[str, object]:
        r"""Deriva simbolicamente via SymPy as sensibilidades analiticas de PMev (Vitoi 3.2):

        $$\text{PMev} = \frac{E \cdot R \cdot \text{Pot}}{\text{BF}} - \Lambda + \text{EV}_{\text{fold}}$$
        Sensibilidade marginal de realizacao: $\frac{\partial \text{PMev}}{\partial R}$
        Sensibilidade a barreira de ruina (Bubble Factor): $\frac{\partial \text{PMev}}{\partial \text{BF}}$
        Sensibilidade ao passivo estrutural: $\frac{\partial \text{PMev}}{\partial \Lambda}$
        """
        if not SYMPY_AVAILABLE or sp is None:
            raise ImportError("sympy nao esta instalado. Instale com 'uv sync --extra pmev'.")

        eq_sym, r_sym, pot_sym = sp.symbols("E R Pot", positive=True, real=True)
        lambda_sym, bf_sym = sp.symbols("Lambda BF", positive=True, real=True)
        ev_fold_sym = sp.Symbol("EV_fold", real=True)

        pmev_expr = ((eq_sym * r_sym * pot_sym) / bf_sym) - lambda_sym + ev_fold_sym
        d_pmev_dr = sp.diff(pmev_expr, r_sym)
        d_pmev_dbf = sp.diff(pmev_expr, bf_sym)
        d_pmev_dlambda = sp.diff(pmev_expr, lambda_sym)

        return {
            "pmev_expr": pmev_expr,
            "d_pmev_dR": d_pmev_dr,
            "d_pmev_dBF": d_pmev_dbf,
            "d_pmev_dLambda": d_pmev_dlambda,
        }
