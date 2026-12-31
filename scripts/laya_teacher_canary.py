"""Canario de concordancia do teacher local (OpenAI-compatible) para decisoes tipadas.

Audita um servidor local (llama.cpp ``llama-server`` :8000, Ollama :11434/v1,
vLLM, LM Studio) contra um conjunto rotulado em ``data/laya_teacher_canary.jsonl``.
Detecta degradacao sistematica do teacher antes que ela contamine um pipeline
tipo Escalator/Learner (vegaml-learn): o Learner nunca treina em registros
rotulados, entao este arquivo e o unico termometro de drift.

Uso:
    uv run python scripts/laya_teacher_canary.py --base-url http://127.0.0.1:8000/v1 \
        --model qwen3:8b --data data/laya_teacher_canary.jsonl
    uv run python scripts/laya_teacher_canary.py --emit-seed   # grava template

Cada linha do JSONL:
    {"id": str, "state": str, "questions": {...}, "expected": {qid: valor}}
``expected`` segue o tipo da pergunta: ``choice`` -> chave da opcao;
``noul`` -> true/false; ``score`` -> indice numerico da lista de criterios.

Exit code 0 quando concordancia >= --min-agreement (default 0.80), 1 caso
contrario ou se o endpoint estiver inacessivel.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.request

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA = REPO_ROOT / "data" / "laya_teacher_canary.jsonl"

_SEED_ROWS: list[dict[str, Any]] = [
    {
        "id": "cp-route-simple",
        "state": "Corrija um typo num comentario CSS do footer.",
        "questions": {
            "route_tier": {
                "type": "choice",
                "instructions": "Selecione o tier de execucao ideal.",
                "criteria": {
                    "apex_carbon": "Arquitetura critica multi-repo ou prova formal extrema.",
                    "edge_local": "Triagem curta, parsing local ou tarefa sensivel a privacidade.",
                    "fast_worker": "Edicao de codigo cotidiana, builds, testes ou extracao estruturada.",
                    "frontier_neon": "Engenharia complexa ou travessia de grafo 256K-1M.",
                },
            }
        },
        "expected": {"route_tier": "fast_worker"},
    },
    {
        "id": "cp-effort-low",
        "state": "Responda em uma frase: quantos dias tem fevereiro em ano bissexto?",
        "questions": {
            "thinking_effort": {
                "type": "choice",
                "instructions": "Seletor minimo de esforco de raciocinio.",
                "criteria": {
                    "high": "Engenharia multi-step com tool calling e debug.",
                    "low": "Chat rapido, lookup simples ou triagem sensivel a latencia.",
                    "medium": "Coding interativo ou prototipacao de UI.",
                    "xhigh": "Provas matematicas duras ou auditorias de race-condition.",
                },
            }
        },
        "expected": {"thinking_effort": "low"},
    },
    {
        "id": "poker-bubble-noul",
        "state": (
            "MTT final table, 9 players. Hero has 8BB, blinds 1.5/3k with ante. "
            "UTG+1 open-shoves 12BB, folds to Hero on the button holding AKo."
        ),
        "questions": {
            "elimination_risk": {
                "type": "noul",
                "instructions": "O Hero corre risco imediato de eliminacao nesta acao?",
                "criteria": {
                    "true": "Risco real e iminente de bustout antes do payjump.",
                    "false": "Stack folgado ou EV de sobrevivencia positivo.",
                },
            }
        },
        "expected": {"elimination_risk": True},
    },
    {
        "id": "poker-dry-board",
        "state": "Flop Kh7d2c rainbow, Hero IP com top pair top kicker, vilao donk-bet 33% pot.",
        "questions": {
            "board_texture": {
                "type": "choice",
                "instructions": "Classifique a textura do bordo.",
                "criteria": {
                    "dry": "Desconectado, rainbow, pouca interacao de draws.",
                    "wet": "Coordenado, draws de sequencia ou cor provaveis.",
                    "monotone": "Tres ou mais cartas do mesmo naipe.",
                    "paired": "Bordo com par, potencial de full house.",
                },
            }
        },
        "expected": {"board_texture": "dry"},
    },
]


_UNWRAP_KEYS: tuple[str, ...] = ("choice", "score", "noul", "value", "answer", "label", "option", "index")
_NOUL_TRUE = frozenset({"true", "1", "yes", "sim"})
_NOUL_FALSE = frozenset({"false", "0", "no", "nao", "n\u00e3o"})
_SCORE_PREFIX_RE = re.compile(r"^(\d+)\s*(?:[:.\-)]|$)")
# Conteudo de fence JSON nao contem backtick: classe negada possessiva elimina o
# backtracking do antigo `(.*?)\n?[ \t]*` (S8786). `.strip()` no consumidor absorve o
# whitespace que passa a ficar dentro do grupo.
_FENCE_RE = re.compile(r"^\s*+```(?:json)?([^`]*+)```[ \t]*$", re.IGNORECASE | re.DOTALL)
_SYSTEM_PROMPT = (
    "Voce e um classificador de decisoes tipadas. Responda APENAS um objeto JSON plano "
    "mapeando cada chave de pergunta para um unico valor escalar puro (boolean, string ou int). "
    "Para 'noul' use true ou false; para 'choice' use exatamente uma das chaves de options; "
    "para 'score' use o indice numerico inteiro da lista valid_indices. "
    "NUNCA copie, ecoe ou aninhe as chaves type, instructions, options ou valid_indices na resposta. "
    'Exemplo de saida valida: {"elimination_risk": true, "board_texture": "dry", "complexity_score": 1}.'
)


def _schema_desc(questions: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for qid, spec in questions.items():
        qtype = spec.get("type")
        criteria = spec.get("criteria")
        entry: dict[str, Any] = {
            "type": qtype,
            "instructions": spec.get("instructions"),
            "options": criteria,
        }
        if qtype == "score" and isinstance(criteria, list):
            entry["valid_indices"] = list(range(len(criteria)))
        out[qid] = entry
    return out


def _strip_markdown_fences(content: str) -> str:
    match = _FENCE_RE.match(content)
    return match.group(1).strip() if match else content.strip()


def call_teacher(base_url: str, model: str, state: str, questions: dict[str, Any], timeout: float) -> dict[str, Any]:
    """Uma chamada OpenAI-compatible; retorna o JSON de respostas por qid."""
    payload = {
        "model": model,
        "temperature": 0.0,
        "response_format": {"type": "json_object"},
        "messages": [
            {
                "role": "system",
                "content": _SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": json.dumps({"state": state, "questions": _schema_desc(questions)}, ensure_ascii=False),
            },
        ],
    }
    req = urllib.request.Request(  # noqa: S310 - endpoint local OpenAI-compat configurado pelo operador  # Record-Id: registro-2026-11-29-s1-vegaml-timesfm-cascata
        f"{base_url.rstrip('/')}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    inicio = time.perf_counter()
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310  # Record-Id: registro-2026-11-29-s1-vegaml-timesfm-cascata
        body = json.loads(resp.read().decode("utf-8"))
    latency_ms = (time.perf_counter() - inicio) * 1000.0
    content = body["choices"][0]["message"]["content"]
    cleaned = _strip_markdown_fences(content) if isinstance(content, str) else content
    parsed = json.loads(cleaned)
    return {"answers": parsed if isinstance(parsed, dict) else {}, "latency_ms": latency_ms}


def _unwrap_answer(qtype: str, got: Any) -> Any:
    if not isinstance(got, dict):
        return got
    if qtype in got:
        return got[qtype]
    for key in _UNWRAP_KEYS:
        if key in got:
            return got[key]
    if len(got) == 1:
        return next(iter(got.values()))
    return None


def _coerce_noul(got: Any) -> bool | None:
    if got is None:
        return None
    if isinstance(got, bool):
        return got
    if isinstance(got, (int, float)) and got in (0, 1):
        return bool(got)
    if isinstance(got, str):
        norm = got.strip().lower()
        if norm in _NOUL_TRUE:
            return True
        if norm in _NOUL_FALSE:
            return False
    return None


def _score_from_prefix(text: str) -> int | None:
    match = _SCORE_PREFIX_RE.match(text)
    return int(match.group(1)) if match else None


def _score_from_criteria(text: str, criteria: Any) -> int | None:
    if not isinstance(criteria, list):
        return None
    low = text.lower()
    for idx, item in enumerate(criteria):
        if str(item).strip().lower() == low:
            return idx
    return None


def _coerce_score(got: Any, criteria: Any = None) -> int | None:
    if got is None or isinstance(got, bool):
        return None
    if isinstance(got, int):
        return got
    if isinstance(got, float) and got.is_integer():
        return int(got)
    if not isinstance(got, str):
        return None
    text = got.strip()
    if not text:
        return None
    prefix_score = _score_from_prefix(text)
    if prefix_score is not None:
        return prefix_score
    return _score_from_criteria(text, criteria)


def _choice_from_criteria(text: str, criteria: dict[str, Any]) -> str | None:
    if text in criteria:
        return text
    low = text.lower()
    ci_matches = [k for k in criteria if k.lower() == low]
    if len(ci_matches) == 1:
        return ci_matches[0]
    if ":" in text:
        prefix = text.split(":", 1)[0].strip()
        if prefix in criteria:
            return prefix
        prefix_low = prefix.lower()
        prefix_matches = [k for k in criteria if k.lower() == prefix_low]
        if len(prefix_matches) == 1:
            return prefix_matches[0]
    return None


def _coerce_choice(got: Any, criteria: Any = None) -> str | None:
    if got is None or isinstance(got, (bool, dict, list, tuple, set)):
        return None
    text = str(got).strip()
    if not text:
        return None
    if isinstance(criteria, dict):
        matched = _choice_from_criteria(text, criteria)
        if matched is not None:
            return matched
    return text


def _expected_match(qtype: str, expected: Any, got: Any, spec: dict[str, Any] | None = None) -> bool:
    val = _unwrap_answer(qtype, got)
    criteria = spec.get("criteria") if isinstance(spec, dict) else None
    if qtype == "noul":
        parsed_noul = _coerce_noul(val)
        return parsed_noul is not None and parsed_noul is bool(expected)
    if qtype == "choice":
        parsed_choice = _coerce_choice(val, criteria)
        return parsed_choice is not None and parsed_choice == str(expected).strip()
    if qtype == "score":
        parsed_score = _coerce_score(val, criteria)
        try:
            return parsed_score is not None and parsed_score == int(expected)
        except (TypeError, ValueError):
            return False
    return val is not None and val == expected


def _canary_misses_for_error(row_id: str, expected: dict[str, Any], exc: Exception) -> list[str]:
    return [f"{row_id}:{qid} esperado={exp!r} erro={exc}" for qid, exp in expected.items()]


def _evaluate_canary_row(
    row_id: str, questions: dict[str, Any], expected: dict[str, Any], answers: dict[str, Any]
) -> tuple[int, int, list[str]]:
    total = hits = 0
    misses: list[str] = []
    for qid, exp in expected.items():
        qspec = questions[qid]
        qtype = qspec["type"]
        total += 1
        got = answers.get(qid)
        if _expected_match(qtype, exp, got, spec=qspec):
            hits += 1
        else:
            misses.append(f"{row_id}:{qid} esperado={exp!r} obtido={got!r}")
    return total, hits, misses


def run_canary(args: argparse.Namespace) -> int:
    rows = [json.loads(line) for line in Path(args.data).read_text(encoding="utf-8").splitlines() if line.strip()]
    total = hits = errors = 0
    latencies: list[float] = []
    misses: list[str] = []
    for row in rows:
        row_id = row.get("id", "?")
        questions = row["questions"]
        expected = row.get("expected", {})
        try:
            out = call_teacher(args.base_url, args.model, row["state"], questions, args.timeout)
        except Exception as exc:  # noqa: BLE001 - canario reporta falha de endpoint por linha
            errors += 1
            print(f"[ERRO] {row_id}: {exc}")
            misses.extend(_canary_misses_for_error(row_id, expected, exc))
            total += len(expected)
            continue
        latencies.append(out["latency_ms"])
        row_total, row_hits, row_misses = _evaluate_canary_row(row_id, questions, expected, out["answers"])
        total += row_total
        hits += row_hits
        misses.extend(row_misses)
    agreement = hits / total if total else 0.0
    avg_ms = sum(latencies) / len(latencies) if latencies else 0.0
    print(f"canario: {hits}/{total} concordancias ({agreement:.1%}), erros={errors}, latencia media {avg_ms:.0f} ms")
    for miss in misses:
        print(f"  MISS {miss}")
    ok = agreement >= args.min_agreement and total > 0
    print("VEREDITO:", "OK" if ok else "DRIFT/FALHA — teacher nao confiavel para o pipeline")
    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base-url", default="http://127.0.0.1:8000/v1", help="endpoint OpenAI-compatible")
    parser.add_argument("--model", required=False, help="tag do modelo no servidor local")
    parser.add_argument("--data", default=str(DEFAULT_DATA), help="JSONL rotulado do canario")
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument("--min-agreement", type=float, default=0.80)
    parser.add_argument("--emit-seed", action="store_true", help="grava o template e sai")
    args = parser.parse_args()

    if args.emit_seed:
        DEFAULT_DATA.parent.mkdir(parents=True, exist_ok=True)
        with DEFAULT_DATA.open("w", encoding="utf-8") as fh:
            for row in _SEED_ROWS:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"seed gravado em {DEFAULT_DATA} ({len(_SEED_ROWS)} linhas)")
        return 0
    if not args.model:
        parser.error("--model obrigatorio (ou --emit-seed)")
    return run_canary(args)


if __name__ == "__main__":
    sys.exit(main())
