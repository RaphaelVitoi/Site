"""Hermetic unit tests for regularization and early-stopping in scripts/vegaml_finetune_local.py."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from unittest.mock import patch

import pytest
import torch

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import vegaml_finetune_local as vfl  # noqa: E402


def _make_args(**overrides: object) -> argparse.Namespace:
    base: dict[str, object] = {
        "batch": 4,
        "gate_batch": 2,
        "gate_weight": 0.0,
        "epochs": 6,
        "weight_decay": 0.05,
        "label_smoothing": 0.1,
        "patience": 2,
        "seed": 42,
    }
    base.update(overrides)
    return argparse.Namespace(**base)


def test_validate_train_args_bounds() -> None:
    vfl._validate_train_args(_make_args())
    vfl._validate_train_args(_make_args(label_smoothing=0.0, weight_decay=0.0, patience=0, epochs=1))

    args_ls_neg = _make_args(label_smoothing=-0.01)
    with pytest.raises(ValueError, match="label_smoothing"):
        vfl._validate_train_args(args_ls_neg)
    args_ls_pos = _make_args(label_smoothing=1.0)
    with pytest.raises(ValueError, match="label_smoothing"):
        vfl._validate_train_args(args_ls_pos)
    args_wd = _make_args(weight_decay=-0.1)
    with pytest.raises(ValueError, match="weight_decay"):
        vfl._validate_train_args(args_wd)
    args_pat = _make_args(patience=-1)
    with pytest.raises(ValueError, match="patience"):
        vfl._validate_train_args(args_pat)
    args_ep = _make_args(epochs=0)
    with pytest.raises(ValueError, match="epochs"):
        vfl._validate_train_args(args_ep)


def test_is_better_checkpoint_gate_floor_and_nll() -> None:
    assert vfl._is_better_checkpoint(1.5, 0.4, None, None) is True
    # Gate >= 0.5 sempre vence gate < 0.5 mesmo com NLL maior
    assert vfl._is_better_checkpoint(1.2, 0.6, 0.5, 0.4) is True
    assert vfl._is_better_checkpoint(0.4, 0.4, 1.2, 0.6) is False
    # Dentro da mesma faixa de gate, menor NLL vence
    assert vfl._is_better_checkpoint(0.8, 0.9, 1.0, 0.95) is True
    assert vfl._is_better_checkpoint(1.1, 0.95, 1.0, 0.9) is False
    # Fallback quando nenhum gate atinge 0.5
    assert vfl._is_better_checkpoint(0.7, 0.2, 0.9, 0.3) is True


def test_train_epochs_early_stopping_and_no_patience() -> None:
    param = torch.nn.Parameter(torch.zeros(2, 3))

    class _DummyEngine:
        def parameters(self) -> list[torch.nn.Parameter]:
            return [param]

    tr = (
        torch.zeros(4, 2),
        torch.zeros(4, 3),
        torch.ones(4, 3, dtype=torch.bool),
        torch.zeros(4, dtype=torch.long),
    )
    neg = (
        torch.zeros(1, 2),
        torch.zeros(1, 3),
        torch.ones(1, 3, dtype=torch.bool),
        torch.zeros(1, dtype=torch.long),
    )
    va = tr
    opt = torch.optim.SGD([param], lr=0.01)

    class _DummySched:
        def step(self) -> None:
            return None

    def fake_engine_logits(_eng: object, feats: torch.Tensor, _o: object, _m: object, _qt: object):
        logits = feats @ param
        return {"gates": torch.ones(len(feats), 1)}, logits

    # Epoca 1: melhor (1.0), epoca 2: melhora (0.8), epoca 3: piora (0.9), epoca 4: piora (1.0) -> para com patience=2
    eval_seq = [
        (1.0, 0.5, 0.9),
        (0.8, 0.6, 0.92),
        (0.9, 0.55, 0.93),
        (1.0, 0.5, 0.94),
    ]
    eval_iter = iter(eval_seq)
    state_calls = [0]

    def fake_adapter_state(_eng: object, _j: int) -> dict[str, torch.Tensor]:
        state_calls[0] += 1
        return {"w": torch.tensor([float(state_calls[0])])}

    with (
        patch.object(vfl.up, "engine_logits", side_effect=fake_engine_logits),
        patch.object(vfl, "_evaluate_valid_nll", side_effect=lambda *_a, **_k: next(eval_iter)),
        patch("vegaml._common.adapter_state", side_effect=fake_adapter_state),
    ):
        summary = vfl._train_epochs(
            _DummyEngine(), tr, neg, _make_args(patience=2, epochs=6), opt, _DummySched(), 6, "cpu", 0, va=va
        )

    assert summary["epochs_run"] == 4
    assert summary["best_epoch"] == 2
    assert summary["best_valid_nll"] == 0.8
    assert summary["best_state"] is not None
    assert float(summary["best_state"]["w"].item()) == 2.0

    # patience=0 roda todas as 4 epocas sem early stopping
    eval_iter2 = iter(eval_seq)
    with (
        patch.object(vfl.up, "engine_logits", side_effect=fake_engine_logits),
        patch.object(vfl, "_evaluate_valid_nll", side_effect=lambda *_a, **_k: next(eval_iter2)),
        patch("vegaml._common.adapter_state", side_effect=fake_adapter_state),
    ):
        summary_full = vfl._train_epochs(
            _DummyEngine(), tr, neg, _make_args(patience=0, epochs=4), opt, _DummySched(), 4, "cpu", 0, va=va
        )
    assert summary_full["epochs_run"] == 4
    assert summary_full["best_epoch"] == 2
