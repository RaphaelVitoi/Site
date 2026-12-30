"""Gates anti-confusao para H3, H4 e H8."""

from __future__ import annotations

import json
from typing import Any

import pytest

from engine.pmev_controlled_experiments import (
    ControlledExperimentSpec,
    ExperimentHypothesis,
    canonical_controlled_experiment_specs,
    list_controlled_experiment_contracts,
    serialize_controlled_experiment_spec,
)


def h3_arm(time_to_blind_jump_minutes: int) -> dict[str, Any]:
    """Estado minimo para o par de bracos H3."""

    return {
        "stacks": [40, 35, 25],
        "payouts": [70, 30],
        "positions": ["BTN", "SB", "BB"],
        "blinds": [1, 2],
        "ranges": "ranges-v1",
        "betting_tree": "tree-v1",
        "time_to_blind_jump_minutes": time_to_blind_jump_minutes,
    }


def h8_arm(*, payouts: list[int], utility_model: str) -> dict[str, Any]:
    """Estado minimo para verificar a disciplina de uma intervencao em H8."""

    return {
        "stacks": [50, 30, 20],
        "payouts": payouts,
        "positions": ["BTN", "SB", "BB"],
        "board": "AsKd7h2c",
        "ranges": "river-ranges-v1",
        "betting_tree": "river-tree-v1",
        "utility_model": utility_model,
    }


def test_h3_accepts_only_a_clock_intervention() -> None:
    spec = ControlledExperimentSpec(
        hypothesis=ExperimentHypothesis.H3_TEMPORAL_EROSION,
        control=h3_arm(15),
        treatment=h3_arm(2),
        primary_metric="delta_q_open",
        falsification_rule="A abertura nao aumenta de modo pre-especificado.",
    )

    assert spec.intervention_fields == ("time_to_blind_jump_minutes",)


def test_h3_rejects_a_confounded_stack_change() -> None:
    treatment = h3_arm(2)
    treatment["stacks"] = [45, 30, 25]
    control = h3_arm(15)

    with pytest.raises(ValueError, match="variaveis de confusao"):
        ControlledExperimentSpec(
            hypothesis=ExperimentHypothesis.H3_TEMPORAL_EROSION,
            control=control,
            treatment=treatment,
            primary_metric="delta_q_open",
            falsification_rule="A abertura nao aumenta.",
        )


def test_h4_accepts_full_river_state_in_both_arms() -> None:
    control = {
        "stacks": [50, 30, 20],
        "payouts": [70, 30],
        "positions": ["BTN", "SB", "BB"],
        "board": "AsKd7h2c",
        "ranges": "river-ranges-v1",
        "pot": 100,
        "bet": 100,
        "betting_tree": "river-tree-v1",
        "equity_baseline": "ICMev/Malmuth-Harville",
    }
    treatment = {**control, "payouts": [90, 10]}

    spec = ControlledExperimentSpec(
        hypothesis=ExperimentHypothesis.H4_RIVER_DEFENSE,
        control=control,
        treatment=treatment,
        primary_metric="defense_frequency",
        falsification_rule="A defesa nao diverge da referencia ICMev/Malmuth-Harville.",
    )

    assert spec.intervention_fields == ("payouts",)


def test_h4_rejects_a_chipev_baseline() -> None:
    control = {
        "stacks": [50, 30, 20],
        "payouts": [70, 30],
        "positions": ["BTN", "SB", "BB"],
        "board": "AsKd7h2c",
        "ranges": "river-ranges-v1",
        "pot": 100,
        "bet": 100,
        "betting_tree": "river-tree-v1",
        "equity_baseline": "ChipEV",
    }
    treatment = {**control, "payouts": [90, 10]}

    with pytest.raises(ValueError, match="baseline ICMev"):
        ControlledExperimentSpec(
            hypothesis=ExperimentHypothesis.H4_RIVER_DEFENSE,
            control=control,
            treatment=treatment,
            primary_metric="defense_frequency",
            falsification_rule="A defesa nao diverge da referencia.",
        )


def test_h4_rejects_missing_river_state() -> None:
    control = {
        "stacks": [50, 30, 20],
        "payouts": [70, 30],
        "positions": ["BTN", "SB", "BB"],
        "board": "AsKd7h2c",
        "ranges": "river-ranges-v1",
        "pot": 100,
        "bet": 100,
        "betting_tree": "river-tree-v1",
        "equity_baseline": "ICMev/Malmuth-Harville",
    }
    treatment = {key: value for key, value in control.items() if key != "board"}
    treatment["payouts"] = [90, 10]

    with pytest.raises(ValueError, match="tratamento ausente"):
        ControlledExperimentSpec(
            hypothesis=ExperimentHypothesis.H4_RIVER_DEFENSE,
            control=control,
            treatment=treatment,
            primary_metric="defense_frequency",
            falsification_rule="A defesa nao diverge da referencia ICMev/Malmuth-Harville.",
        )


def test_h8_accepts_one_allowed_intervention() -> None:
    spec = ControlledExperimentSpec(
        hypothesis=ExperimentHypothesis.H8_DOWNWARD_DRIFT,
        control=h8_arm(payouts=[70, 30], utility_model="icmev"),
        treatment=h8_arm(payouts=[70, 30], utility_model="pmev-d"),
        primary_metric="aggression_delta",
        falsification_rule="O efeito nao aparece com a mesma direcao no output do solver.",
    )

    assert spec.intervention_fields == ("utility_model",)


def test_h8_rejects_two_allowed_interventions_in_the_same_comparison() -> None:
    control = h8_arm(payouts=[70, 30], utility_model="icmev")
    treatment = h8_arm(payouts=[90, 10], utility_model="pmev-d")
    with pytest.raises(ValueError, match="exatamente uma intervencao"):
        ControlledExperimentSpec(
            hypothesis=ExperimentHypothesis.H8_DOWNWARD_DRIFT,
            control=control,
            treatment=treatment,
            primary_metric="aggression_delta",
            falsification_rule="O efeito nao aparece com a mesma direcao no output do solver.",
        )


def test_controlled_experiment_distinguishes_missing_keys_from_none() -> None:
    control = h8_arm(payouts=[70, 30], utility_model="icmev")
    control["optional_context"] = None
    treatment = h8_arm(payouts=[70, 30], utility_model="pmev-d")

    with pytest.raises(ValueError, match="variaveis de confusao"):
        ControlledExperimentSpec(
            hypothesis=ExperimentHypothesis.H8_DOWNWARD_DRIFT,
            control=control,
            treatment=treatment,
            primary_metric="aggression_delta",
            falsification_rule="O efeito nao aparece com a mesma direcao no output do solver.",
        )


def test_controlled_experiment_freezes_validated_arm_data() -> None:
    control = h3_arm(15)
    treatment = h3_arm(2)
    spec = ControlledExperimentSpec(
        hypothesis=ExperimentHypothesis.H3_TEMPORAL_EROSION,
        control=control,
        treatment=treatment,
        primary_metric="delta_q_open",
        falsification_rule="A abertura nao aumenta de modo pre-especificado.",
    )

    control["stacks"][0] = 999
    control["new_confusor"] = "alterado apos validacao"

    assert spec.control["stacks"] == (40, 35, 25)
    assert "new_confusor" not in spec.control
    assert spec.intervention_fields == ("time_to_blind_jump_minutes",)


def test_canonical_specs_and_serialization_are_json_safe() -> None:
    specs = canonical_controlled_experiment_specs()
    assert [s.hypothesis.value for s in specs] == ["H3", "H4", "H8"]
    for spec in specs:
        assert len(spec.intervention_fields) == 1
        serialized = serialize_controlled_experiment_spec(spec)
        encoded = json.dumps(serialized)
        assert encoded

    all_contracts = list_controlled_experiment_contracts()
    assert [c["hypothesis"] for c in all_contracts] == ["H3", "H4", "H8"]
    h4_only = list_controlled_experiment_contracts("H4")
    assert len(h4_only) == 1
    assert h4_only[0]["intervention_fields"] == ["payouts"]
    assert list_controlled_experiment_contracts("H9") == []
