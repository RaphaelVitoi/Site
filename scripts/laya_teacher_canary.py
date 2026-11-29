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


def _schema_desc(questions: dict[str, Any]) -> dict[str, Any]:
    return {
        qid: {
            "instructions": spec.get("instructions"),
            "options": (
                list(spec["criteria"].keys()) if isinstance(spec.get("criteria"), dict) else spec.get("criteria")
            ),
        }
        for qid, spec in questions.items()
    }


def call_teacher(base_url: str, model: str, state: str, questions: dict[str, Any], timeout: float) -> dict[str, Any]:
    """Uma chamada OpenAI-compatible; retorna o JSON de respostas por qid."""
    payload = {
        "model": model,
        "temperature": 0.0,
        "response_format": {"type": "json_object"},
        "messages": [
            {
                "role": "system",
                "content": (
                    "Voce e um classificador de decisoes tipadas. Responda APENAS um objeto JSON "
                    "mapeando cada chave de pergunta para a opcao correta. Para 'noul' use true/false; "
                    "para 'choice' use exatamente uma das chaves de options; para 'score' use o "
                    "indice numerico do nivel na lista."
                ),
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
    parsed = json.loads(content)
    return {"answers": parsed if isinstance(parsed, dict) else {}, "latency_ms": latency_ms}


def _expected_match(qtype: str, expected: Any, got: Any) -> bool:
    if qtype == "noul":
        return bool(got) is bool(expected)
    if qtype == "choice":
        return str(got).strip() == str(expected).strip()
    if qtype == "score":
        try:
            return int(float(got)) == int(float(expected))
        except (TypeError, ValueError):
            return False
    return got == expected


def run_canary(args: argparse.Namespace) -> int:
    rows = [json.loads(line) for line in Path(args.data).read_text(encoding="utf-8").splitlines() if line.strip()]
    total = hits = 0
    latencies: list[float] = []
    misses: list[str] = []
    for row in rows:
        questions = row["questions"]
        expected = row.get("expected", {})
        try:
            out = call_teacher(args.base_url, args.model, row["state"], questions, args.timeout)
        except Exception as exc:  # noqa: BLE001 - canario reporta falha de endpoint por linha
            print(f"[ERRO] {row.get('id', '?')}: {exc}")
            continue
        latencies.append(out["latency_ms"])
        answers = out["answers"]
        for qid, exp in expected.items():
            qtype = questions[qid]["type"]
            total += 1
            got = answers.get(qid)
            if _expected_match(qtype, exp, got):
                hits += 1
            else:
                misses.append(f"{row.get('id', '?')}:{qid} esperado={exp!r} obtido={got!r}")
    agreement = hits / total if total else 0.0
    avg_ms = sum(latencies) / len(latencies) if latencies else 0.0
    print(f"canario: {hits}/{total} concordancias ({agreement:.1%}), latencia media {avg_ms:.0f} ms")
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
