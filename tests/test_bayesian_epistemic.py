"""Testes do termo epistemico de Inferencia Ativa (EFE) sobre engine/bayesian_range.py."""

from __future__ import annotations

import math

import pytest

from engine.bayesian_range import (
    compute_epistemic_value_bits,
    compute_range_entropy_bits,
    evaluate_active_inference_action,
    rank_actions_by_expected_free_energy,
)


def _uniform_13x13() -> list[list[float]]:
    return [[1.0 for _ in range(13)] for _ in range(13)]


def _constant_likelihood(p: float) -> list[list[float]]:
    return [[p for _ in range(13)] for _ in range(13)]


def test_range_entropy_exact_uniform_and_point_mass() -> None:
    uni = _uniform_13x13()
    assert math.isclose(compute_range_entropy_bits(uni), math.log2(169.0), abs_tol=1e-9)

    point = [[0.0 for _ in range(13)] for _ in range(13)]
    point[0][0] = 1.0
    assert compute_range_entropy_bits(point) == 0.0


def test_mutual_information_identity_and_uninformative_action() -> None:
    prior = _uniform_13x13()
    uninformative = {
        "call": _constant_likelihood(0.5),
        "fold": _constant_likelihood(0.5),
    }
    h0, h_post, gain, kl, probs = compute_epistemic_value_bits(prior, uninformative)
    assert math.isclose(h0, h_post, abs_tol=1e-11)
    assert gain < 1e-12
    assert kl < 1e-12
    assert math.isclose(probs["call"], 0.5, abs_tol=1e-12)

    # Separacao forte: top range (5x5 superior esquerdo) vs resto
    l_raise = [[0.85 if r < 5 and c < 5 else 0.15 for c in range(13)] for r in range(13)]
    l_call = [[1.0 - l_raise[r][c] for c in range(13)] for r in range(13)]
    h0_s, h_post_s, gain_s, kl_s, _ = compute_epistemic_value_bits(
        prior,
        {"raise": l_raise, "call": l_call},
    )
    assert gain_s > 0.05
    assert math.isclose(h0_s - h_post_s, kl_s, abs_tol=1e-10)
    assert math.isclose(gain_s, kl_s, abs_tol=1e-10)


def test_active_inference_ranking_prefers_information_gain_on_ev_tie() -> None:
    prior = _uniform_13x13()
    uninformative = {"check_back": _constant_likelihood(1.0)}
    l_raise = [[0.90 if r < 4 and c < 4 else 0.10 for c in range(13)] for r in range(13)]
    l_fold = [[1.0 - l_raise[r][c] for c in range(13)] for r in range(13)]
    probe = {"raise": l_raise, "fold": l_fold}

    ranked = rank_actions_by_expected_free_energy(
        prior,
        [
            ("check_flat", 1.0, uninformative),
            ("probe_bet", 1.0, probe),
        ],
        epistemic_weight=0.5,
    )
    assert ranked[0].action == "probe_bet"
    assert ranked[0].expected_free_energy < ranked[1].expected_free_energy
    assert ranked[0].combined_score > ranked[1].combined_score

    ev_only_check = evaluate_active_inference_action("check_flat", 1.0, prior, uninformative, epistemic_weight=0.0)
    ev_only_probe = evaluate_active_inference_action("probe_bet", 1.0, prior, probe, epistemic_weight=0.0)
    assert math.isclose(ev_only_check.expected_free_energy, ev_only_probe.expected_free_energy, abs_tol=1e-12)


def test_epistemic_value_rejects_unnormalized_partition() -> None:
    prior = _uniform_13x13()
    bad = {"only_call": _constant_likelihood(0.4)}
    with pytest.raises(ValueError, match="sum to 1.0"):
        compute_epistemic_value_bits(prior, bad)
