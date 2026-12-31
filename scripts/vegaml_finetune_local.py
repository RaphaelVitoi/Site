"""Fine-tune adaptado de adapter gated vegaml para os dados rotulados do ecossistema.

Deriva de ``notebooks/vega_finetune.py`` upstream (Apache-2.0), que foi escrito
para dair-ai/emotion + ag_news em 2xT4. Aqui:

  - dataset = JSONL no formato do canario (``{state, questions, expected}``);
  - ``--qid`` escolhe a pergunta ``choice`` a adaptar (adapter e por questao);
  - splits train/valid/test deterministicos por hash do state (70/15/15);
  - negativos do gate = linhas rotuladas de OUTRAS qids choice do mesmo arquivo
    (dominio proprio, em vez de ag_news) -- o gate aprende a nao disparar o
    adapter da pergunta X em prompts da pergunta Y;
  - CPU-friendly: ``quantize="int8"`` + ``threads`` casam com o serving da bridge;
  - ``--install`` grava ``<qid>.safetensors/.json`` em ``adapters/`` do snapshot
    local do checkpoint, para ``vegaml.load()`` padrão picks them up.

Custo medido neste host (CPU, int8, 8 threads): ~0.9 itens/s no extract
(features congeladas do reader). 500 linhas ~= 9 min; train/eval rodam so no
engine de 14.3M sobre features em cache -- segundos/minutos.

Uso:
    uv run python scripts/vegaml_finetune_local.py extract --data data/meu_rotulado.jsonl --qid intent
    uv run python scripts/vegaml_finetune_local.py train   --data data/meu_rotulado.jsonl --qid intent
    uv run python scripts/vegaml_finetune_local.py eval    --data data/meu_rotulado.jsonl --qid intent --install
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))  # _vega_finetune_upstream
sys.path.insert(0, str(REPO_ROOT))

import _vega_finetune_upstream as up  # noqa: E402  # type: ignore[reportMissingImports]  # pyrefly: ignore[missing-import]
import numpy as np  # noqa: E402
import torch  # noqa: E402
import torch.nn.functional as F  # noqa: E402,N812  # convencao upstream (F.cross_entropy)

from llm.vegaml_bridge import to_vegaml_questions  # noqa: E402

WORK = Path(os.environ.get("VEGA_WORK") or (REPO_ROOT / "data" / "vega_finetune"))
MODEL_REPO = os.environ.get("VEGA_MODEL_REPO") or "0.8b"
BACKBONE = os.environ.get("VEGA_BACKBONE") or up.SIZES.get("0.8b", "Qwen/Qwen3.5-0.8B")
HF_TOKEN = os.environ.get("HF_TOKEN") or None
QUANTIZE = (os.environ.get("VEGA_QUANTIZE") or "int8").strip() or None
THREADS = int(os.environ.get("VEGA_THREADS") or "0") or None


def _split_of(state: Any) -> str:
    digest = hashlib.sha1(
        str(state).encode("utf-8"), usedforsecurity=False
    ).hexdigest()  # Record-Id: registro-2026-11-29-s1-vegaml-timesfm-cascata
    bucket = int(digest[:8], 16) % 100
    if bucket < 70:
        return "train"
    return "valid" if bucket < 85 else "test"


def _qid_question(rows: list[dict], qid: str) -> dict | None:
    for row in rows:
        spec = (row.get("questions") or {}).get(qid)
        if isinstance(spec, dict):
            converted = to_vegaml_questions({qid: spec})
            return converted.get(qid)
    return None


def _label_index(question: dict, label: str) -> int | None:
    criteria = question.get("criteria")
    keys = list(criteria.keys()) if isinstance(criteria, dict) else [str(c) for c in (criteria or [])]
    try:
        return keys.index(label)
    except ValueError:
        return None


def _accumulate_labeled(splits: dict[str, list], question: dict, qid: str, state: Any, expected: dict) -> None:
    """Rotula ``state`` no split deterministico quando ``expected[qid]`` mapeia para um nivel valido."""
    idx = _label_index(question, str(expected[qid]))
    if idx is not None:
        splits[_split_of(state)].append((state, idx))


def _prepare(args: argparse.Namespace):
    """Devolve (question, splits{train/valid/test:[(state,label_idx)]}, neg_items)."""
    rows = [json.loads(line) for line in Path(args.data).read_text(encoding="utf-8").splitlines() if line.strip()]
    question = _qid_question(rows, args.qid)
    if question is None or question.get("type") != "choice":
        raise SystemExit(f"qid {args.qid!r} nao e uma question choice encontrada no JSONL")

    splits: dict[str, list[tuple[Any, int]]] = {"train": [], "valid": [], "test": []}
    neg_rows: list[tuple[Any, dict]] = []
    for row in rows:
        state, expected = row.get("state"), row.get("expected") or {}
        if state is None:
            continue
        if args.qid in expected:
            _accumulate_labeled(splits, question, args.qid, state, expected)
        else:
            others = {q: v for q, v in expected.items() if q != args.qid}
            if others:
                neg_rows.append((state, row))
    for name in splits:
        if not splits[name]:
            raise SystemExit(f"split {name} vazio para {args.qid} -- mais dados rotulados necessarios")
    return question, splits, neg_rows


def _engine():
    import vegaml
    from vegaml._api import Vega as Engine

    path = vegaml.fetch(MODEL_REPO, token=HF_TOKEN)
    return Engine(path, backbone=BACKBONE, device="cpu", adapters="off", quantize=QUANTIZE, threads=THREADS), path


def _extract_split_features(v: Any, name: str, items_in: list, question: dict, args, cache: Path) -> None:
    """Extrai features congeladas de um split e grava ``<name>_rank0.npz`` no cache."""
    texts = [s for s, _ in items_in]
    ys = [y for _, y in items_in]
    F_, O_, M_ = [], [], []
    t0 = __import__("time").time()
    for s in range(0, len(texts), args.batch):
        chunk = texts[s : s + args.batch]
        items, k = up.build_items(v, chunk, question)
        f, o, m = up.pool_batch(v, items, k)
        F_.append(f)
        O_.append(o)
        M_.append(m)
        if s % (args.batch * 10) == 0:
            up.log(f"  {name} {s + len(chunk)}/{len(texts)}")
    np.savez(
        cache / f"{name}_rank0.npz",
        feats=torch.cat(F_).numpy(),
        opts=torch.cat(O_).numpy(),
        mask=torch.cat(M_).numpy(),
        y=np.array(ys, dtype=np.int64),
    )
    up.log(f"{name}: {len(ys)} rows em {__import__('time').time() - t0:.0f}s")


def _extract_gate_negatives(v: Any, neg_rows: list, qid: str, n_neg_cap: int, cache: Path) -> None:
    """Extrai features dos negativos do gate: linhas rotuladas de OUTRAS qids choice do mesmo JSONL."""
    F_, O_, M_ = [], [], []
    n_neg = 0
    for state, row in neg_rows[:n_neg_cap]:
        expected = row.get("expected") or {}
        other_qid = next((q for q in expected if q != qid), None)
        spec_src = (row.get("questions") or {}).get(other_qid)
        if other_qid is None or not isinstance(spec_src, dict):
            continue
        spec = to_vegaml_questions({other_qid: spec_src}).get(other_qid)
        if not spec or spec.get("type") != "choice":
            continue
        items, k = up.build_items(v, [state], spec)
        f, o, m = up.pool_batch(v, items, k)
        F_.append(f)
        O_.append(o)
        M_.append(m)
        n_neg += 1
    if n_neg:
        np.savez(
            cache / "neg_rank0.npz",
            feats=torch.cat(F_).numpy(),
            opts=torch.cat(O_).numpy(),
            mask=torch.cat(M_).numpy(),
            y=np.zeros(n_neg, dtype=np.int64),
        )
    up.log(f"negativos: {n_neg} rows")


def stage_extract(args) -> None:
    question, splits, neg_rows = _prepare(args)
    cache = WORK / f"features-{args.qid}-0.8b"
    cache.mkdir(parents=True, exist_ok=True)
    up.CACHE = str(cache)  # load_split() le o global do modulo upstream

    eng, _ = _engine()

    class _VegaHolder:
        def __init__(self, perc: Any, cfg: Any, engine_api: Any) -> None:
            self.perc = perc
            self.cfg = cfg
            self.engine_api = engine_api

    v = _VegaHolder(eng.perc, eng.cfg, eng)

    for name, items_in in splits.items():
        _extract_split_features(v, name, items_in, question, args, cache)
    _extract_gate_negatives(v, neg_rows, args.qid, args.n_neg, cache)


def _meta_path(args) -> Path:
    return WORK / f"adapter-{args.qid}-0.8b" / f"{args.qid}.json"


_LORA_TARGET_PATHS = (
    "world.net.1",
    "probe.net.1",
    "impulse.net.1",
    "to_z0.net.1",
    "to_p0.net.1",
    "well.net.1",
    "well.net.4",
)


def _mark_adapter_trainable(engine: Any, j: int) -> list:
    """Congela tudo e libera LoRA das projecoes alvo + gate do adapter ``j``; devolve os trainable."""
    for p in engine.parameters():
        p.requires_grad_(False)
    for path_ in _LORA_TARGET_PATHS:
        mod: Any = engine
        for part in path_.split(".")[:-1]:
            mod = getattr(mod, part) if not part.isdigit() else mod[int(part)]
        lin = mod[int(path_.split(".")[-1])]
        lin.lora_A[j].requires_grad_(True)
        lin.lora_B[j].requires_grad_(True)
    for p in engine.gate_nets[j].parameters():
        p.requires_grad_(True)
    return [p for p in engine.parameters() if p.requires_grad]


def _gate_loss(engine: Any, feats, opts, mask, pos_qt, neg, nb, j: int, device: str, args) -> Any:
    """Gate loss: aberto no proprio task, fechado num batch de negativos de outras qids."""
    from vegaml._common import QTYPES  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    nf, no, nm = neg[0][nb].to(device), neg[1][nb].to(device), neg[2][nb].to(device)
    qt_neg = torch.full((len(nb),), QTYPES["choice"], device=device)
    out_pos, _ = up.engine_logits(engine, feats, opts, mask, pos_qt)
    out_neg, _ = up.engine_logits(engine, nf, no, nm, qt_neg)
    g_pos = out_pos["gates"][:, j]
    g_neg = out_neg["gates"][:, j]
    return args.gate_weight * (
        F.binary_cross_entropy(g_pos.clamp(1e-6, 1 - 1e-6), torch.ones_like(g_pos))
        + F.binary_cross_entropy(g_neg.clamp(1e-6, 1 - 1e-6), torch.zeros_like(g_neg))
    )


def _validate_train_args(args: argparse.Namespace) -> None:
    """Valida hiperparametros de regularizacao e early-stopping (fail-closed)."""
    if not (0.0 <= args.label_smoothing < 1.0):
        raise ValueError(f"label_smoothing deve estar em [0.0, 1.0), recebido {args.label_smoothing!r}")
    if args.weight_decay < 0.0:
        raise ValueError(f"weight_decay deve ser >= 0.0, recebido {args.weight_decay!r}")
    if args.patience < 0:
        raise ValueError(f"patience deve ser >= 0, recebido {args.patience!r}")
    if args.epochs < 1:
        raise ValueError(f"epochs deve ser >= 1, recebido {args.epochs!r}")


def _is_better_checkpoint(
    cand_nll: float,
    cand_gate: float,
    best_nll: float | None,
    best_gate: float | None,
    *,
    gate_floor: float = 0.5,
) -> bool:
    """Prefere gate >= gate_floor; dentro da mesma faixa de gate, prefere menor valid_nll."""
    if best_nll is None or best_gate is None:
        return True
    cand_ok = cand_gate >= gate_floor
    best_ok = best_gate >= gate_floor
    if cand_ok != best_ok:
        return cand_ok
    return cand_nll < best_nll


def _restore_adapter_state(engine: Any, j: int, state: dict[str, Any]) -> None:
    """Restaura os pesos salvos de adapter_state(engine, j) no adapter j."""
    from vegaml._common import ADAPTER_TARGETS, _target_parent  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    with torch.no_grad():
        for path in ADAPTER_TARGETS:
            parent, idx = _target_parent(engine, path)
            mod = parent[idx]
            mod.lora_A[j].copy_(state[path + ".lora_A"].to(mod.lora_A[j].device, dtype=mod.lora_A[j].dtype))
            mod.lora_B[j].copy_(state[path + ".lora_B"].to(mod.lora_B[j].device, dtype=mod.lora_B[j].dtype))
        gate_state = {k[5:]: v for k, v in state.items() if k.startswith("gate.")}
        engine.gate_nets[j].load_state_dict(gate_state)


def _evaluate_valid_nll(engine: Any, va: Any, batch: int, device: str, j: int) -> tuple[float, float, float]:
    """Avalia (valid_nll, valid_acc, valid_mean_gate) sem label smoothing sobre logits crus."""
    from vegaml._common import QTYPES  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    was_training = bool(getattr(engine, "training", False))
    engine.eval()
    feats, opts, mask, y = va
    total_nll = 0.0
    total_hits = 0
    total_seen = 0
    gate_sum = 0.0
    with torch.no_grad():
        for s in range(0, len(y), batch):
            f = feats[s : s + batch].to(device)
            o = opts[s : s + batch].to(device)
            m = mask[s : s + batch].to(device)
            yb = y[s : s + batch].to(device)
            qt = torch.full((len(f),), QTYPES["choice"], device=device)
            out, logits = up.engine_logits(engine, f, o, m, qt)
            nll = F.cross_entropy(logits, yb, reduction="sum")
            total_nll += float(nll.detach())
            total_hits += int((logits.argmax(-1) == yb).sum())
            gate_sum += float(out["gates"][:, j].sum().detach())
            total_seen += len(f)
    if was_training:
        engine.train()
    if total_seen == 0:
        return float("inf"), 0.0, 0.0
    return total_nll / total_seen, total_hits / total_seen, gate_sum / total_seen


@dataclass
class _EpochContext:
    """Insumos invariantes entre epocas do loop de treino (evita 14 parametros soltos)."""

    engine: Any
    tr: Any
    neg: Any
    args: argparse.Namespace
    device: str
    j: int
    qt_pos: Any
    trainable: list[Any]
    label_smoothing: float
    n: int


def _train_one_epoch(
    ctx: _EpochContext,
    opt: Any,
    sched: Any,
    steps: int,
    step: int,
) -> tuple[float, int, int, int]:
    """Uma epoca de treino sobre batches embaralhados -> (run_loss, hits, seen, step)."""
    engine, tr, neg, args = ctx.engine, ctx.tr, ctx.neg, ctx.args
    device, j, qt_pos = ctx.device, ctx.j, ctx.qt_pos
    trainable, label_smoothing, n = ctx.trainable, ctx.label_smoothing, ctx.n
    perm = torch.randperm(n)
    negperm = torch.randperm(max(len(neg[3]), 1))
    run, hits, seen = 0.0, 0, 0
    for s in range(0, n - args.batch + 1, args.batch):
        b = perm[s : s + args.batch]
        feats, opts, mask, y = (tr[0][b].to(device), tr[1][b].to(device), tr[2][b].to(device), tr[3][b].to(device))
        _, logits = up.engine_logits(engine, feats, opts, mask, qt_pos[: len(b)])
        loss = F.cross_entropy(logits, y, label_smoothing=label_smoothing)
        if len(neg[3]) > 1:
            off = (s // args.batch * args.gate_batch) % max(len(neg[3]) - args.gate_batch, 1)
            nb = negperm[off : off + args.gate_batch]
            loss = loss + _gate_loss(engine, feats, opts, mask, qt_pos[: len(b)], neg, nb, j, device, args)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(trainable, 1.0)
        opt.step()
        if step < steps:
            sched.step()
        step += 1
        run += float(loss.detach()) * len(b)
        hits += int((logits.argmax(-1) == y).sum())
        seen += len(b)
    return run, hits, seen, step


def _train_epochs(
    engine: Any,
    tr: Any,
    neg: Any,
    args: argparse.Namespace,
    opt: Any,
    sched: Any,
    steps: int,
    device: str,
    j: int,
    va: Any | None = None,
) -> dict[str, Any]:
    """Loop de treino sobre features cacheadas com label smoothing e early-stopping por valid_nll."""
    from vegaml._common import QTYPES, adapter_state  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    qt_pos = torch.full((args.batch,), QTYPES["choice"], device=device)
    trainable = [p for p in engine.parameters() if p.requires_grad]
    label_smoothing = float(getattr(args, "label_smoothing", 0.0))
    patience = int(getattr(args, "patience", 0))
    n = len(tr[3])
    step = 0
    best_nll: float | None = None
    best_acc = 0.0
    best_gate: float | None = None
    best_epoch = 0
    best_state: dict[str, Any] | None = None
    no_improve = 0
    epochs_run = 0

    for ep in range(args.epochs):
        epochs_run = ep + 1
        ctx = _EpochContext(engine, tr, neg, args, device, j, qt_pos, trainable, label_smoothing, n)
        run, hits, seen, step = _train_one_epoch(ctx, opt, sched, steps, step)

        if va is None:
            up.log(f"epoch {epochs_run}: loss {run / seen:.4f} train acc {hits / seen:.4f}")
            continue

        val_nll, val_acc, val_gate = _evaluate_valid_nll(engine, va, args.batch, device, j)
        improved = _is_better_checkpoint(val_nll, val_gate, best_nll, best_gate)
        if improved:
            best_nll = val_nll
            best_acc = val_acc
            best_gate = val_gate
            best_epoch = epochs_run
            best_state = {k: v.detach().cpu().clone() for k, v in adapter_state(engine, j).items()}
            no_improve = 0
        else:
            no_improve += 1
        up.log(
            f"epoch {epochs_run}: loss {run / seen:.4f} train acc {hits / seen:.4f} "
            f"| valid nll {val_nll:.4f} acc {val_acc:.4f} gate {val_gate:.3f}" + (" *" if improved else "")
        )
        if patience > 0 and no_improve >= patience:
            up.log(f"early stop na epoca {epochs_run} (best epoch {best_epoch}, valid nll {best_nll:.4f})")
            break

    return {
        "best_epoch": best_epoch,
        "best_valid_nll": best_nll,
        "best_valid_acc": best_acc,
        "best_valid_gate": best_gate,
        "epochs_run": epochs_run,
        "best_state": best_state,
    }


def _collect_adapter_metrics(engine: Any, split, batch: int, device: str, j: int):
    """Forward no split coletando logits, features termicas e gates do adapter."""
    from vegaml._common import QTYPES, thermal_features  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    feats, opts, mask, y = split
    L, P, G = [], [], []
    with torch.no_grad():
        for s in range(0, len(y), batch):
            f = feats[s : s + batch].to(device)
            o = opts[s : s + batch].to(device)
            m = mask[s : s + batch].to(device)
            qt = torch.full((len(f),), QTYPES["choice"], device=device)
            out, logits = up.engine_logits(engine, f, o, m, qt)
            L.append(logits.cpu().numpy())
            P.append(thermal_features(out, m, engine.max_steps).cpu().numpy())
            G.append(out["gates"][:, j].cpu().numpy())
    return np.concatenate(L), np.concatenate(P), np.concatenate(G), y.numpy()


def stage_train(args) -> None:
    _validate_train_args(args)
    _question, _splits, _neg = _prepare(args)
    cache = WORK / f"features-{args.qid}-0.8b"
    up.CACHE = str(cache)
    device = "cpu"

    seed = int(getattr(args, "seed", 42))
    torch.manual_seed(seed)
    np.random.seed(seed)

    from safetensors.torch import save_file
    import vegaml
    from vegaml._api import Vega as Engine
    from vegaml._common import (
        adapter_state,
        attach_adapter,
        conformal_thresholds,
        fit_thermal,
        softmax_np,
        thermal_tau,
    )

    path = vegaml.fetch(MODEL_REPO, token=HF_TOKEN)
    eng = Engine(path, backbone=BACKBONE, device=device, adapters="off", quantize=QUANTIZE, threads=THREADS)
    engine: Any = eng._core()  # VegaEngine cru: no checkpoint vega-U, eng.engine e o wrapper de port
    base_sha = eng.base_sha256()

    j = attach_adapter(engine, rank=args.rank, alpha=float(args.rank))
    engine.adapter_mode = "auto"
    trainable = _mark_adapter_trainable(engine, j)
    up.log(f"training {sum(p.numel() for p in trainable)} parameters")

    tr, va, neg = up.load_split("train"), up.load_split("valid"), up.load_split("neg")
    up.log(f"train {len(tr[3])}, valid {len(va[3])}, neg {len(neg[3])}")

    weight_decay = float(getattr(args, "weight_decay", 0.01))
    opt = torch.optim.AdamW(trainable, lr=args.lr, weight_decay=weight_decay)
    n = len(tr[3])
    steps = max(1, n // args.batch) * args.epochs
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=args.lr, total_steps=steps)
    engine.train()
    summary = _train_epochs(engine, tr, neg, args, opt, sched, steps, device, j, va=va)

    if args.patience > 0 and summary["best_state"] is not None:
        _restore_adapter_state(engine, j, summary["best_state"])
        up.log(
            f"restored best checkpoint from epoch {summary['best_epoch']} (valid nll {summary['best_valid_nll']:.4f})"
        )

    engine.eval()
    lv, pv, gv, yv = _collect_adapter_metrics(engine, va, args.batch, device, j)
    qt_v = np.zeros(len(yv), dtype=np.int64)
    onehot = np.zeros_like(lv, dtype=np.float64)
    onehot[np.arange(len(yv)), yv] = 1.0
    theta = fit_thermal(lv, onehot, qt_v, pv)
    probs = softmax_np(lv, thermal_tau(theta, qt_v, pv))
    conf = conformal_thresholds(probs, yv, qt_v)
    acc = float((probs.argmax(1) == yv).mean())
    up.log(f"valid: acc {acc:.4f} mean gate {float(gv.mean()):.3f}")

    out_dir = WORK / f"adapter-{args.qid}-0.8b"
    out_dir.mkdir(parents=True, exist_ok=True)
    save_file(adapter_state(engine, j), out_dir / f"{args.qid}.safetensors")
    meta = {
        "name": args.qid,
        "rank": args.rank,
        "alpha": float(args.rank),
        "targets": list(_LORA_TARGET_PATHS),
        "mode": "auto",
        "gate_trained": len(neg[3]) > 1,
        "gate_threshold": 0.5,
        "calibration": {"mode": "thermal", "theta": theta.tolist(), "conformal": conf},
        "trained_on": f"{args.data} qid={args.qid}; negatives: outras qids do mesmo arquivo",
        "base_engine_sha256": base_sha,
        "adapter_params": int(sum(p.numel() for p in trainable)),
        "valid_accuracy": acc,
        "valid_nll": summary["best_valid_nll"],
        "best_epoch": summary["best_epoch"],
        "epochs_run": summary["epochs_run"],
        "label_smoothing": float(getattr(args, "label_smoothing", 0.0)),
        "weight_decay": weight_decay,
        "patience": int(getattr(args, "patience", 0)),
        "seed": seed,
        "gate_stats": {"mean_gate": float(gv.mean()), "open_frac": float((gv >= 0.5).mean())},
    }
    _meta_path(args).write_text(json.dumps(meta, indent=1), encoding="utf-8")
    up.log(f"wrote {_meta_path(args)}")


def stage_eval(args) -> None:

    from safetensors.torch import load_file
    import vegaml
    from vegaml._api import Vega as Engine
    from vegaml._common import QTYPES, ece_score, load_adapter, softmax_np, thermal_features, thermal_tau

    _question, _splits, _neg = _prepare(args)
    up.CACHE = str(WORK / f"features-{args.qid}-0.8b")
    te = up.load_split("test")
    y = te[3].numpy()
    device = "cpu"

    def run(engine, theta, j=None):
        L, P, G = [], [], []
        with torch.no_grad():
            for s in range(0, len(y), args.batch):
                f = te[0][s : s + args.batch].to(device)
                o = te[1][s : s + args.batch].to(device)
                m = te[2][s : s + args.batch].to(device)
                qt = torch.full((len(f),), QTYPES["choice"], device=device)
                out = engine(f, o, m, qt, halt=False, return_traj=False)
                L.append(out["logits"].masked_fill(~m, -1e4).cpu().numpy())
                P.append(thermal_features(out, m, engine.max_steps).cpu().numpy())
                if j is not None and out.get("gates") is not None:
                    G.append(out["gates"][:, j].cpu().numpy())
        L, P = np.concatenate(L), np.concatenate(P)
        qt = np.zeros(len(y), dtype=np.int64)
        probs = softmax_np(L, thermal_tau(np.asarray(theta), qt, P))
        pred = probs.argmax(1)
        return (
            float((pred == y).mean()),
            100 * ece_score(probs.max(1), (pred == y).astype(float)),
            float(np.concatenate(G).mean()) if G else None,
        )

    path = vegaml.fetch(MODEL_REPO, token=HF_TOKEN)
    base = Engine(path, backbone=BACKBONE, device=device, adapters="off", quantize=QUANTIZE, threads=THREADS)
    acc_b, ece_b, _ = run(base._core(), base.theta)
    up.log(f"base engine      acc {acc_b:.4f}  ECE {ece_b:.2f}")

    meta = json.loads(_meta_path(args).read_text(encoding="utf-8"))
    tuned = Engine(path, backbone=BACKBONE, device=device, adapters="off", quantize=QUANTIZE, threads=THREADS)
    tuned_core: Any = tuned._core()
    j = load_adapter(
        tuned_core,
        load_file(WORK / f"adapter-{args.qid}-0.8b" / f"{args.qid}.safetensors"),
        meta["rank"],
        meta["alpha"],
    )
    tuned_core.adapter_mode = "auto"
    tuned_core.eval()
    acc_a, ece_a, gate = run(tuned_core, meta["calibration"]["theta"], j=j)
    up.log(f"+ adapter acc {acc_a:.4f}  ECE {ece_a:.2f}  mean gate {gate or -1:.3f}")
    up.log(f"delta: acc {acc_a - acc_b:+.4f}  ECE {ece_a - ece_b:+.2f}")

    results = {
        "qid": args.qid,
        "n_test": len(y),
        "base": {"accuracy": acc_b, "ece": ece_b},
        "adapter": {"accuracy": acc_a, "ece": ece_a, "mean_gate": gate},
    }
    (WORK / "finetune_results.json").write_text(json.dumps(results, indent=1), encoding="utf-8")

    if args.install:
        snap = Path(path)
        adir = snap / "adapters"
        adir.mkdir(parents=True, exist_ok=True)
        for ext in ("safetensors", "json"):
            src = WORK / f"adapter-{args.qid}-0.8b" / f"{args.qid}.{ext}"
            (adir / src.name).write_bytes(src.read_bytes())
        up.log(f"installed em {snap}/adapters/ -- vegaml.load() passa a ver o adapter")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stage", choices=["extract", "train", "eval"])
    ap.add_argument("--data", required=True, help="JSONL rotulado (formato do canario)")
    ap.add_argument("--qid", required=True, help="question choice a adaptar")
    ap.add_argument("--batch", type=int, default=8)
    ap.add_argument("--gate-batch", type=int, default=8)
    ap.add_argument("--gate-weight", type=float, default=0.5)
    ap.add_argument("--rank", type=int, default=32)
    ap.add_argument("--lr", type=float, default=3e-4)
    ap.add_argument("--epochs", type=int, default=3)
    ap.add_argument("--weight-decay", type=float, default=0.01)
    ap.add_argument("--label-smoothing", type=float, default=0.0)
    ap.add_argument("--patience", type=int, default=0, help="early stopping por valid_nll (0=desligado)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--n-neg", type=int, default=2000)
    ap.add_argument("--install", action="store_true", help="eval: grava adapter no snapshot local do checkpoint")
    args = ap.parse_args()
    {"extract": stage_extract, "train": stage_train, "eval": stage_eval}[args.stage](args)


if __name__ == "__main__":
    main()
