"""Contratos de desenho para os experimentos controlados H3, H4 e H8.

Os contratos impedem que uma comparacao seja chamada de causal quando modifica
mais de uma variavel entre controle e tratamento. Eles nao substituem uma
exportacao de solver: registram o estado que a exportacao deve tornar
reproduzivel.
"""

# CONSUMIDOR DE RUNTIME: api/v1/handlers_pmev_frontier.py (handle_pmev_evidence, handle_pmev_falsify).

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import Any


class ExperimentHypothesis(StrEnum):
    """Hipoteses do primeiro protocolo controlado PMev."""

    H3_TEMPORAL_EROSION = "H3"
    H4_RIVER_DEFENSE = "H4"
    H8_DOWNWARD_DRIFT = "H8"


_ALLOWED_TREATMENT_FIELDS: dict[ExperimentHypothesis, frozenset[str]] = {
    ExperimentHypothesis.H3_TEMPORAL_EROSION: frozenset({"time_to_blind_jump_minutes"}),
    ExperimentHypothesis.H4_RIVER_DEFENSE: frozenset({"payouts"}),
    ExperimentHypothesis.H8_DOWNWARD_DRIFT: frozenset({"payouts", "utility_model"}),
}

_REQUIRED_FIELDS: dict[ExperimentHypothesis, frozenset[str]] = {
    ExperimentHypothesis.H3_TEMPORAL_EROSION: frozenset(
        {"stacks", "payouts", "positions", "blinds", "ranges", "betting_tree", "time_to_blind_jump_minutes"}
    ),
    ExperimentHypothesis.H4_RIVER_DEFENSE: frozenset(
        {"stacks", "payouts", "positions", "board", "ranges", "pot", "bet", "betting_tree", "equity_baseline"}
    ),
    ExperimentHypothesis.H8_DOWNWARD_DRIFT: frozenset(
        {"stacks", "payouts", "positions", "board", "ranges", "betting_tree", "utility_model"}
    ),
}

_MISSING = object()
_H4_EQUITY_BASELINE = "ICMev/Malmuth-Harville"


def _freeze(value: Any) -> Any:
    """Produz um snapshot recursivamente imutavel da entrada do experimento."""

    if isinstance(value, Mapping):
        return MappingProxyType({key: _freeze(item) for key, item in value.items()})
    if isinstance(value, (list, tuple)):
        return tuple(_freeze(item) for item in value)
    if isinstance(value, (set, frozenset)):
        return frozenset(_freeze(item) for item in value)
    return value


def _changed_fields(control: Mapping[str, Any], treatment: Mapping[str, Any]) -> set[str]:
    """Distingue explicitamente uma chave ausente de uma chave com valor ``None``."""

    return {
        field
        for field in set(control).union(treatment)
        if control.get(field, _MISSING) != treatment.get(field, _MISSING)
    }


@dataclass(frozen=True)
class ControlledExperimentSpec:
    """Par controle/tratamento com exatamente uma intervencao permitida."""

    hypothesis: ExperimentHypothesis
    control: Mapping[str, Any]
    treatment: Mapping[str, Any]
    primary_metric: str
    falsification_rule: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "control", _freeze(self.control))
        object.__setattr__(self, "treatment", _freeze(self.treatment))
        required = _REQUIRED_FIELDS[self.hypothesis]
        missing_control = required.difference(self.control)
        missing_treatment = required.difference(self.treatment)
        if missing_control or missing_treatment:
            raise ValueError(
                f"{self.hypothesis} requer os mesmos campos em ambos os bracos: "
                f"controle ausente={sorted(missing_control)}, tratamento ausente={sorted(missing_treatment)}."
            )

        if self.hypothesis is ExperimentHypothesis.H4_RIVER_DEFENSE and (
            self.control["equity_baseline"] != _H4_EQUITY_BASELINE
            or self.treatment["equity_baseline"] != _H4_EQUITY_BASELINE
        ):
            raise ValueError("H4 exige baseline ICMev/Malmuth-Harville em ambos os bracos.")

        changed_fields = _changed_fields(self.control, self.treatment)
        allowed = _ALLOWED_TREATMENT_FIELDS[self.hypothesis]
        if not changed_fields:
            raise ValueError(f"{self.hypothesis} exige uma intervencao entre controle e tratamento.")
        if not changed_fields.issubset(allowed):
            raise ValueError(
                f"{self.hypothesis} alterou variaveis de confusao: {sorted(changed_fields.difference(allowed))}."
            )
        if len(changed_fields) != 1:
            raise ValueError(f"{self.hypothesis} exige exatamente uma intervencao; recebeu {sorted(changed_fields)}.")
        if not self.primary_metric.strip() or not self.falsification_rule.strip():
            raise ValueError("Todo experimento exige metrica primaria e regra de falsificacao.")

    @property
    def intervention_fields(self) -> tuple[str, ...]:
        """Campos que diferem entre os dois bracos, em ordem deterministica."""

        return tuple(sorted(_changed_fields(self.control, self.treatment)))


def _thaw(value: Any) -> Any:
    """Converte snapshot imutavel de volta para tipos JSON-serializaveis."""

    if isinstance(value, Mapping):
        return {str(key): _thaw(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [_thaw(item) for item in value]
    if isinstance(value, frozenset):
        return sorted((_thaw(item) for item in value), key=str)
    return value


def serialize_controlled_experiment_spec(spec: ControlledExperimentSpec) -> dict[str, Any]:
    """Serializa uma especificacao controlada validada para JSON de API/Paper Vivo."""

    return {
        "hypothesis": spec.hypothesis.value,
        "intervention_fields": list(spec.intervention_fields),
        "allowed_treatment_fields": sorted(_ALLOWED_TREATMENT_FIELDS[spec.hypothesis]),
        "required_fields": sorted(_REQUIRED_FIELDS[spec.hypothesis]),
        "primary_metric": spec.primary_metric,
        "falsification_rule": spec.falsification_rule,
        "control": _thaw(spec.control),
        "treatment": _thaw(spec.treatment),
    }


def canonical_controlled_experiment_specs() -> tuple[ControlledExperimentSpec, ...]:
    """Contratos canonicos anti-confusao para H3, H4 e H8."""

    h3_control = {
        "stacks": [40, 35, 25],
        "payouts": [70, 30],
        "positions": ["BTN", "SB", "BB"],
        "blinds": [1, 2],
        "ranges": "ranges-v1",
        "betting_tree": "tree-v1",
        "time_to_blind_jump_minutes": 15,
    }
    h4_control = {
        "stacks": [50, 30, 20],
        "payouts": [70, 30],
        "positions": ["BTN", "SB", "BB"],
        "board": "AsKd7h2c",
        "ranges": "river-ranges-v1",
        "pot": 100,
        "bet": 100,
        "betting_tree": "river-tree-v1",
        "equity_baseline": _H4_EQUITY_BASELINE,
    }
    h8_control = {
        "stacks": [50, 30, 20],
        "payouts": [70, 30],
        "positions": ["BTN", "SB", "BB"],
        "board": "AsKd7h2c",
        "ranges": "river-ranges-v1",
        "betting_tree": "river-tree-v1",
        "utility_model": "icmev",
    }
    return (
        ControlledExperimentSpec(
            hypothesis=ExperimentHypothesis.H3_TEMPORAL_EROSION,
            control=h3_control,
            treatment={**h3_control, "time_to_blind_jump_minutes": 2},
            primary_metric="delta_q_open",
            falsification_rule="A abertura nao aumenta com a reducao isolada do tempo ate o salto de blinds.",
        ),
        ControlledExperimentSpec(
            hypothesis=ExperimentHypothesis.H4_RIVER_DEFENSE,
            control=h4_control,
            treatment={**h4_control, "payouts": [90, 10]},
            primary_metric="defense_frequency",
            falsification_rule="A defesa no river nao diverge da referencia ICMev/Malmuth-Harville.",
        ),
        ControlledExperimentSpec(
            hypothesis=ExperimentHypothesis.H8_DOWNWARD_DRIFT,
            control=h8_control,
            treatment={**h8_control, "utility_model": "pmev-d"},
            primary_metric="aggression_delta",
            falsification_rule="O efeito direcional nao se sustenta ao isolar apenas o modelo de utilidade.",
        ),
    )


def list_controlled_experiment_contracts(hypothesis_id: str | None = None) -> list[dict[str, Any]]:
    """Lista contratos controlados serializados, opcionalmente filtrados por hipotese."""

    specs = canonical_controlled_experiment_specs()
    if hypothesis_id is not None:
        specs = tuple(spec for spec in specs if spec.hypothesis.value == hypothesis_id)
    return [serialize_controlled_experiment_spec(spec) for spec in specs]
