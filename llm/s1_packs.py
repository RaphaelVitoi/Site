"""Fonte unica Python dos packs de perguntas System-1.

Le ``frontend/src/constants/s1-question-packs.json`` (mesmo arquivo consumido
pela bancada ``/templo/s1-cascade`` e por ``scripts/vegaml_pseudolabel.py``),
com cache invalidado por ``mtime_ns``.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
import threading
from typing import Any

__all__ = [
    "PACKS_JSON_PATH",
    "get_s1_pack_questions",
    "list_s1_packs",
    "load_s1_packs",
    "merge_s1_packs",
]

REPO_ROOT = Path(__file__).resolve().parent.parent
PACKS_JSON_PATH: Path = REPO_ROOT / "frontend" / "src" / "constants" / "s1-question-packs.json"

_MAX_QID_LEN = 64
_LOCK = threading.Lock()
_CACHE: dict[str, Any] = {"mtime_ns": None, "data": {}}


def load_s1_packs() -> dict[str, dict[str, Any]]:
    """Carrega todos os packs (``{pack_id: {label, icon, questions}}``) com cache por mtime."""
    mtime = PACKS_JSON_PATH.stat().st_mtime_ns
    with _LOCK:
        if _CACHE["mtime_ns"] != mtime:
            data = json.loads(PACKS_JSON_PATH.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("s1-question-packs.json deve ser um objeto.")
            _CACHE["data"] = data
            _CACHE["mtime_ns"] = mtime
        return copy.deepcopy(_CACHE["data"])


def list_s1_packs() -> list[dict[str, Any]]:
    """Metadados por pack: id, label, icon, question_count, question_types, questions."""
    out: list[dict[str, Any]] = []
    for pack_id, pack in load_s1_packs().items():
        questions = pack.get("questions") or {}
        out.append(
            {
                "id": pack_id,
                "label": pack.get("label", pack_id),
                "icon": pack.get("icon", ""),
                "question_count": len(questions),
                "question_types": sorted({str(q.get("type")) for q in questions.values()}),
                "questions": questions,
            }
        )
    return out


def get_s1_pack_questions(pack_id: str) -> dict[str, dict[str, Any]]:
    """Perguntas de um pack; ``KeyError`` se ausente."""
    packs = load_s1_packs()
    if pack_id not in packs:
        raise KeyError(f"pack S1 desconhecido: {pack_id!r}")
    return dict(packs[pack_id].get("questions") or {})


def merge_s1_packs(pack_ids: list[str]) -> dict[str, dict[str, Any]]:
    """Mescla packs em ordem; qid colidente vira ``{pack_id}__{qid}`` (ate 64 chars)."""
    merged: dict[str, dict[str, Any]] = {}
    for pack_id in pack_ids:
        for qid, spec in get_s1_pack_questions(pack_id).items():
            key = qid
            if key in merged:
                key = f"{pack_id}__{qid}"[:_MAX_QID_LEN]
            merged[key] = spec
    return merged
