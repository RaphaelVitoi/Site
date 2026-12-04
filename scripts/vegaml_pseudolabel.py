"""Pseudo-rotulagem flash-lite -> JSONL rotulado para vegaml (calibrate/fit/finetune).

Duas fases por pack de perguntas:

1. ``--generate`` (default quando nao ha ``--states-file``): o
   ``gemini-3.5-flash-lite`` gera estados diversos do dominio via prompt
   (Gemini 3.x ignora ``temperature`` — a diversidade vem da instrucao de
   cobertura, nao de sampling).
2. Rotulagem: cada estado e classificado com as ``questions`` do pack usando
   o MESMO prompt do ``scripts/laya_teacher_canary.py`` e do probe
   ``/api/v1/s1/probe``. Respostas sao validadas contra o schema da pergunta
   (choice -> chave de criteria; noul -> bool; score -> indice do nivel);
   uma tentativa extra com nota corretiva; linha invalida e descartada.

Saida no formato do canario::

    {"id", "state", "questions", "expected", "pseudo": true, "teacher": "gemini-3.5-flash-lite"}

consumivel diretamente por ``vegaml_calibrate.py``, ``CHICO_VEGAML_FIT_JSONL``
e ``scripts/vegaml_finetune_local.py --data``.

Fila de estados: ``<out>.pending.jsonl`` (append-only) guarda todo state gerado
ou fornecido ainda nao rotulado — rerodar nao regenera states nem perde os que
falharam por 429/quota. "Pendente" = presente no pending e ausente do out.

Uso:
    uv run python scripts/vegaml_pseudolabel.py --pack support --n 200
    uv run python scripts/vegaml_pseudolabel.py --pack poker --states-file corpus.jsonl
    uv run python scripts/vegaml_pseudolabel.py --pack control-plane --n 50 --dry-run

``--states-file`` aceita JSONL ``{"state": ...}`` (questions opcional por linha
para sobrescrever o pack). Resume automatico: estados ja presentes no ``--out``
(hash normalizado) sao pulados.
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
# ``python scripts/x.py`` coloca ``scripts/`` em sys.path[0]; sem esta linha o
# namespace ``scripts/utils/`` (sem __init__) sombreia o pacote real ``utils/``
# da raiz e ``utils.notifications`` resolve para o wrapper local, que importa
# a si mesmo (circular). Root primeiro => pacote regular vence o namespace.
sys.path.insert(0, str(REPO_ROOT))
DEFAULT_OUT_DIR = REPO_ROOT / "data"

# Fonte unica dos packs de questions: frontend/src/constants/s1-question-packs.json
# (mesmo arquivo importado pela pagina /templo/s1-cascade). Domain hints de
# geracao de states ficam aqui — saoconcern do rotulador, nao do contrato.
PACKS_JSON_PATH = REPO_ROOT / "frontend" / "src" / "constants" / "s1-question-packs.json"


def _load_pack_questions() -> dict[str, dict[str, Any]]:
    data = json.loads(PACKS_JSON_PATH.read_text(encoding="utf-8"))
    return {pack_id: pack["questions"] for pack_id, pack in data.items()}


TEACHER_MODEL = "gemini-3.5-flash-lite"

_DOMAIN_HINTS: dict[str, str] = {
    "control-plane": (
        "tarefas de engenharia de software e operacao de um control plane de agentes de IA "
        "(triagem de prompts, roteamento de tiers de compute, debugging, provas matematicas, "
        "edicao de codigo, extracao estruturada). Escreva cada state como um pedido/tarefa realista "
        "de 1-3 frases, em ingles ou portugues, cobrindo desde tarefas triviais ate provas de "
        "fronteira. Varie dominios: backend, frontend, DevOps, dados, seguranca, documentacao."
    ),
    "poker": (
        "spots de poker MTT (torneios multi-table) em texto livre: stacks em BB, posicao, "
        "estrutura de blinds/antes, acoes anteriores dos vilao, textura do flop/turn/river, "
        "mao do Hero. Cubra early/middle/late game, bubble, final table, diferentes textures "
        "(dry/wet/monotone/paired) e acoes fold/call/raise. Escreva em ingles ou portugues."
    ),
    "support": (
        "tickets de suporte ao cliente de uma plataforma SaaS de poker: cobranca, pagamento, "
        "reembolso, bug, crash, erro de login, cancelamento, conta, duvida de produto. Varie "
        "o tom de hostil a elogioso e a presenca/ausencia de urgencia ou ameaca de churn. "
        "Escreva em portugues, ingles ou mistura."
    ),
    "pmev-icm": (
        "spots de poker MTT focados em ICM e Risk Premium: bolha, satellite, final table com "
        "pay ladder inclinada, stacks em BB, SPR variado (micro-jam a deep), pots multiway e "
        "heads-up, leituras exploitativas (overfold/overcall) versus baseline GTO. "
        "Escreva em ingles ou portugues, 1-3 frases."
    ),
    "security-governance": (
        "pedidos e acoes de engenharia avaliados por governanca: exposicao de segredos/tokens, "
        "edicao fora do escopo solicitado (Target Lock), acoes destrutivas (delete, force-push, "
        "drop, overwrite) versus acoes seguras e somente leitura. Varie severidade de nenhuma a critica. "
        "Escreva em ingles ou portugues."
    ),
    "roi-curation": (
        "descricoes de artefatos de um ecossistema de agentes (regras, skills, plugins, servidores MCP, "
        "ferramentas) com evidencias de duplicidade, obsolescencia, defeito ou malicia versus ativos "
        "saudaveis de alto ROI. Inclua consumidores ativos, custo de tokens e latencia. "
        "Escreva em ingles ou portugues."
    ),
    "memory-rag": (
        "trechos de conversas e notas tecnicas candidatos a memoria de longo prazo: decisoes duraveis, "
        "correcoes do usuario, fatos medidos, versus conversa transitoria, saidas intermediarias, "
        "informacao datada e conhecimento obsoleto. Cubra governanca, engenharia, poker, infra e produto. "
        "Escreva em ingles ou portugues."
    ),
    "design-ui": (
        "descricoes de telas e componentes de interface escuras em vidro (design Obsidian): hierarquia "
        "visual, tokens, contraste, labels, foco/teclado, densidade de informacao. Varie de telas "
        "aprovaveis a redesenhos estruturais. Escreva em ingles ou portugues."
    ),
}

_PACK_QUESTIONS = _load_pack_questions()

PACKS: dict[str, dict[str, Any]] = {
    pack_id: {"questions": _PACK_QUESTIONS[pack_id], "domain": _DOMAIN_HINTS[pack_id]} for pack_id in _DOMAIN_HINTS
}

_LABEL_SYSTEM = (
    "Voce e um classificador de decisoes tipadas. Responda APENAS um objeto JSON "
    "mapeando cada chave de pergunta para a opcao correta. Para 'noul' use true/false; "
    "para 'choice' use exatamente uma das chaves de options; para 'score' use o "
    "indice numerico do nivel na lista."
)

_JSON_ARRAY_RE = re.compile(r"\[.*\]", re.DOTALL)
_JSON_OBJECT_RE = re.compile(r"\{.*\}", re.DOTALL)


def _schema_desc(questions: dict[str, Any]) -> dict[str, Any]:
    return {
        qid: {
            "instructions": spec.get("instructions"),
            "options": spec["criteria"] if isinstance(spec.get("criteria"), dict) else spec.get("criteria"),
        }
        for qid, spec in questions.items()
        if isinstance(spec, dict)
    }


def _label_prompt(state: Any, questions: dict[str, Any]) -> tuple[str, str]:
    user = json.dumps({"state": state, "questions": _schema_desc(questions)}, ensure_ascii=False)
    return _LABEL_SYSTEM, user


def _parse_json_object(text: str) -> dict[str, Any] | None:
    text = (text or "").strip()
    try:
        parsed = json.loads(text)
    except (ValueError, TypeError):
        match = _JSON_OBJECT_RE.search(text)
        if not match:
            return None
        try:
            parsed = json.loads(match.group(0))
        except (ValueError, TypeError):
            return None
    return parsed if isinstance(parsed, dict) else None


def _norm_noul(got: Any) -> bool | None:
    """noul: bool direto ou string "true"/"false"."""
    if isinstance(got, bool):
        return got
    if isinstance(got, str) and got.strip().lower() in ("true", "false"):
        return got.strip().lower() == "true"
    return None


def _norm_choice(criteria: Any, got: Any) -> str | None:
    """choice: string que precisa ser chave de ``criteria`` quando ele e dict."""
    if not isinstance(got, str):
        return None
    got = got.strip()
    if isinstance(criteria, dict):
        return got if got in criteria else None
    return got


def _norm_score(criteria: Any, got: Any) -> int | None:
    """score: indice numerico do nivel, dentro do range quando ``criteria`` e lista."""
    try:
        idx = int(float(got))
    except (TypeError, ValueError):
        return None
    if isinstance(criteria, list) and not (0 <= idx < len(criteria)):
        return None
    return idx


def _norm_answer(qtype: str, spec: dict[str, Any], got: Any) -> Any:
    """Normaliza a resposta crua do teacher; ``None`` se invalida o schema."""
    criteria = spec.get("criteria")
    if qtype == "noul":
        return _norm_noul(got)
    if qtype == "choice":
        return _norm_choice(criteria, got)
    if qtype == "score":
        return _norm_score(criteria, got)
    return got


def _validate_answers(questions: dict[str, Any], answers: dict[str, Any]) -> dict[str, Any] | None:
    """Filtra answers validos; retorna dict qid->valor ou ``None`` se faltar algum."""
    expected: dict[str, Any] = {}
    for qid, spec in questions.items():
        if not isinstance(spec, dict):
            continue
        qtype = str(spec.get("type") or "").lower()
        got = _norm_answer(qtype, spec, answers.get(qid))
        if got is None:
            return None
        expected[qid] = got
    return expected or None


def _state_hash(state: Any) -> str:
    text = state if isinstance(state, str) else json.dumps(state, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(re.sub(r"\s+", " ", text.strip().lower()).encode("utf-8")).hexdigest()[:16]


def _seen_states(path: Path) -> set[str]:
    seen: set[str] = set()
    if not path.exists():
        return seen
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except ValueError:
            continue
        state = row.get("state")
        if state is not None:
            seen.add(_state_hash(state))
    return seen


def _parse_json_any(text: str) -> Any:
    """json.loads tolerante: aceita objeto OU array no topo; ``None`` se invalido."""
    text = (text or "").strip()
    try:
        return json.loads(text)
    except (ValueError, TypeError):
        pass
    for pattern in (_JSON_ARRAY_RE, _JSON_OBJECT_RE):
        match = pattern.search(text)
        if not match:
            continue
        try:
            return json.loads(match.group(0))
        except (ValueError, TypeError):
            continue
    return None


def _parse_states_json(text: str) -> list[str]:
    parsed = _parse_json_any(text)
    candidates: list[Any]
    if isinstance(parsed, list):
        candidates = parsed
    elif isinstance(parsed, dict):
        for key in ("states", "items", "cenarios", "scenarios"):
            if isinstance(parsed.get(key), list):
                candidates = parsed[key]
                break
        else:
            candidates = [v for v in parsed.values() if isinstance(v, str)]
    else:
        return []
    out: list[str] = []
    for item in candidates:
        if isinstance(item, str) and item.strip():
            out.append(item.strip())
        elif isinstance(item, dict) and isinstance(item.get("state"), str) and item["state"].strip():
            out.append(item["state"].strip())
    return out


_RETRY_AFTER_RE = re.compile(r"retry_after\s*=\s*(\d+(?:\.\d+)?)")


async def _flash_call(session: Any, system: str, user: str, timeout_s: float, max_tokens: int) -> str:
    from llm.gemini import call_gemini_flash_lite  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    try:
        text, _usage = await call_gemini_flash_lite(
            session,
            user,
            system_prompt=system,
            require_json=True,
            max_tokens=max_tokens,
            client_timeout=_timeout(timeout_s),
        )
        return text or ""
    except RuntimeError as exc:
        err_msg = str(exc)
        if "HTTP 429" not in err_msg:
            raise
        match = _RETRY_AFTER_RE.search(err_msg)
        retry_s = float(match.group(1)) if match else 5.0
        await asyncio.sleep(min(60.0, max(2.0, retry_s)))
        text, _usage = await call_gemini_flash_lite(
            session,
            user,
            system_prompt=system,
            require_json=True,
            max_tokens=max_tokens,
            client_timeout=_timeout(timeout_s),
        )
        return text or ""


def _timeout(total: float) -> Any:
    import aiohttp  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    return aiohttp.ClientTimeout(total=total, sock_connect=10.0)


async def _generate_states(session: Any, pack: dict[str, Any], n: int, timeout_s: float, batch: int) -> list[str]:
    states: list[str] = []
    seen: set[str] = set()
    while len(states) < n:
        want = min(batch, n - len(states) + max(2, n // 10))
        system = (
            "Voce gera dados de treino para um classificador de decisoes tipadas. "
            "Responda APENAS um array JSON de strings, cada uma um state realista e distinto."
        )
        user = (
            f"Gere {want} states distintos do seguinte dominio:\n\n{pack['domain']}\n\n"
            "Regras: sem numeracao, sem explicacoes, sem duplicatas, cada state autocontido "
            "(1-4 frases). Responda somente o array JSON."
        )
        try:
            text = await _flash_call(session, system, user, timeout_s, max_tokens=8192)
        except Exception as exc:  # noqa: BLE001 - geracao e best-effort; reporta e segue
            print(f"[gen] falha na chamada: {exc}")
            break
        for state in _parse_states_json(text):
            h = _state_hash(state)
            if h not in seen:
                seen.add(h)
                states.append(state)
        if len(states) >= n:
            break
        # segunda chance com pedido menor se o modelo retornou pouco
        if want <= 5:
            break
    return states[:n]


async def _label_one(
    session: Any,
    state: Any,
    questions: dict[str, Any],
    timeout_s: float,
) -> dict[str, Any] | None:
    system, user = _label_prompt(state, questions)
    for _attempt in range(2):
        try:
            text = await _flash_call(session, system, user, timeout_s, max_tokens=1024)
        except Exception as exc:  # noqa: BLE001 - linha falha isolada
            print(f"[label] erro HTTP: {exc}")
            return None
        answers = _parse_json_object(text)
        if answers is not None:
            expected = _validate_answers(questions, answers)
            if expected is not None:
                return expected
        # retry corretivo: reforca o schema exato
        system = _LABEL_SYSTEM + (
            " ATENCAO: sua resposta anterior foi invalida. Use SOMENTE as chaves de options "
            "listadas, true/false para noul e o indice numerico para score. Nenhuma chave extra."
        )
    return None


def _map_batch_answers(parsed: Any, chunk_len: int) -> dict[int, dict[str, Any]]:
    """Array JSON do modo lote -> ``{pos: answers}``; aceita chave ``i``/``idx`` ou ordem implicita."""
    mapped: dict[int, dict[str, Any]] = {}
    if not isinstance(parsed, list):
        return mapped
    pos = 0
    for item in parsed:
        if not isinstance(item, dict):
            continue
        raw_inner = item.get("answers")
        inner: dict[str, Any] = raw_inner if isinstance(raw_inner, dict) else item
        key = item.get("i", item.get("idx"))
        if isinstance(key, int) and not isinstance(key, bool) and 0 <= key < chunk_len:
            mapped[key] = inner
        elif pos < chunk_len and pos not in mapped:
            mapped[pos] = inner
        pos += 1
    return mapped


async def _label_chunk(
    session: Any,
    chunk: list[tuple[int, Any, dict[str, Any]]],
    timeout_s: float,
) -> list[dict[str, Any] | None]:
    """Rotula um lote de states em uma unica chamada flash-lite.

    Multiplica o throughput por unidade de quota (RPM/cota diaria): 1 request
    -> N answers. Itens com resposta invalida caem no ``_label_one`` individual.
    """
    if len(chunk) == 1:
        _idx, state, questions = chunk[0]
        return [await _label_one(session, state, questions, timeout_s)]
    questions = chunk[0][2]
    system = _LABEL_SYSTEM + (
        " MODO LOTE: o usuario enviara varios states em 'items'. Responda APENAS "
        "um array JSON na mesma ordem, um objeto de answers por state, cada um "
        'com a chave extra "i" igual ao indice do item. Mesmas regras de schema.'
    )
    user = json.dumps(
        {
            "items": [{"i": pos, "state": state} for pos, (_idx, state, _q) in enumerate(chunk)],
            "questions": _schema_desc(questions),
        },
        ensure_ascii=False,
    )
    results: list[dict[str, Any] | None] = [None] * len(chunk)
    try:
        text = await _flash_call(session, system, user, timeout_s, max_tokens=max(1024, 320 * len(chunk)))
    except Exception as exc:  # noqa: BLE001 - lote falha isolado; itens caem no individual
        print(f"[label-batch] erro HTTP: {exc}")
        text = ""
    parsed = _parse_json_any(text) if text else None
    mapped = _map_batch_answers(parsed, len(chunk))
    for pos, (_idx, state, qs) in enumerate(chunk):
        answers = mapped.get(pos)
        expected = _validate_answers(qs, answers) if answers else None
        if expected is None:
            expected = await _label_one(session, state, qs, timeout_s)
        results[pos] = expected
    return results


def _load_states_file(path: Path, default_questions: dict[str, Any]) -> list[tuple[Any, dict[str, Any]]]:
    """JSONL ``{"state": ...}`` (questions opcional por linha) -> pares (state, questions)."""
    out: list[tuple[Any, dict[str, Any]]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except ValueError:
            continue
        state = row.get("state")
        if state is None:
            continue
        questions = row.get("questions") if isinstance(row.get("questions"), dict) else default_questions
        out.append((state, questions))
    return out


def _pending_path(out_path: Path) -> Path:
    return out_path.with_name(out_path.stem + ".pending.jsonl")


def _append_pending(path: Path, pairs: list[tuple[Any, dict[str, Any]]]) -> None:
    with path.open("a", encoding="utf-8") as fh:
        for state, questions in pairs:
            fh.write(json.dumps({"state": state, "questions": questions}, ensure_ascii=False) + "\n")


def _pending_todo(
    pending_path: Path,
    pack_questions: dict[str, Any],
    seen: set[str],
) -> tuple[list[tuple[Any, dict[str, Any]]], set[str]]:
    """States do ``.pending.jsonl`` ainda nao rotulados, deduplicados por hash."""
    pairs = _load_states_file(pending_path, pack_questions) if pending_path.exists() else []
    pending_seen: set[str] = set()
    todo: list[tuple[Any, dict[str, Any]]] = []
    for state, questions in pairs:
        h = _state_hash(state)
        if h in seen or h in pending_seen:
            continue
        pending_seen.add(h)
        todo.append((state, questions))
    return todo, pending_seen


async def _new_state_pairs(
    args: argparse.Namespace,
    pack: dict[str, Any],
    pack_questions: dict[str, Any],
    seen: set[str],
    pending_seen: set[str],
    pending_count: int,
) -> list[tuple[Any, dict[str, Any]]]:
    """States novos (``--states-file`` e/ou geracao flash-lite) deduplicados contra out+pending."""
    new_pairs: list[tuple[Any, dict[str, Any]]] = []
    if args.states_file:
        for state, questions in _load_states_file(Path(args.states_file), pack_questions):
            h = _state_hash(state)
            if h not in seen and h not in pending_seen:
                pending_seen.add(h)
                new_pairs.append((state, questions))
    need = max(0, args.n - pending_count)
    if need > 0 and not args.states_file:
        import aiohttp  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

        async with aiohttp.ClientSession() as session:
            generated = await _generate_states(session, pack, need, args.timeout, args.gen_batch)
        for state in generated:
            h = _state_hash(state)
            if h not in seen and h not in pending_seen:
                pending_seen.add(h)
                new_pairs.append((state, pack_questions))
    return new_pairs


async def _label_pending(
    args: argparse.Namespace,
    todo: list[tuple[Any, dict[str, Any]]],
    out_path: Path,
) -> tuple[int, int]:
    """Rotulagem concorrente com escrita incremental; devolve ``(labeled, skipped)``."""
    import aiofiles  # noqa: PLC0415  # pylint: disable=import-outside-toplevel
    import aiohttp  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    sem = asyncio.Semaphore(args.concurrency)
    lock = asyncio.Lock()
    labeled = skipped = processed = 0
    chunk_size = max(1, args.label_batch)
    chunks = [
        [(i, s, q) for i, (s, q) in enumerate(todo)][start : start + chunk_size]
        for start in range(0, len(todo), chunk_size)
    ]

    async with aiohttp.ClientSession() as session, aiofiles.open(out_path, "a", encoding="utf-8") as fh:

        async def _work_chunk(chunk: list[tuple[int, Any, dict[str, Any]]]) -> None:
            nonlocal labeled, skipped, processed
            async with sem:
                results = await _label_chunk(session, chunk, args.timeout)
            async with lock:
                for (_idx, state, questions), expected in zip(chunk, results, strict=True):
                    if expected is None:
                        skipped += 1
                    else:
                        row = {
                            "id": f"{args.pack}-{_state_hash(state)}",
                            "state": state,
                            "questions": questions,
                            "expected": expected,
                            "pseudo": True,
                            "teacher": TEACHER_MODEL,
                        }
                        await fh.write(json.dumps(row, ensure_ascii=False) + "\n")
                        await fh.flush()
                        labeled += 1
                    processed += 1
                if processed % 10 < chunk_size:
                    print(f"[pseudo] {processed}/{len(todo)} processados, {labeled} rotulados, {skipped} skip")

        await asyncio.gather(*(_work_chunk(c) for c in chunks))
    return labeled, skipped


async def _run(args: argparse.Namespace) -> int:
    """Orquestra pending -> novos states -> rotulagem; devolve o total rotulado."""
    from utils.env_loader import load_env  # noqa: PLC0415  # pylint: disable=import-outside-toplevel

    load_env()

    pack = PACKS[args.pack]
    pack_questions = pack["questions"]
    out_path = Path(args.out) if args.out else DEFAULT_OUT_DIR / f"vegaml_pseudo_{args.pack}.jsonl"
    pending_path = _pending_path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    seen = _seen_states(out_path)

    # O pending e append-only; "pendente" = esta no pending e NAO esta no out.
    # Rerodar nao regenera states nem perde os que falharam por 429.
    pending_todo, pending_seen = _pending_todo(pending_path, pack_questions, seen)
    new_pairs = await _new_state_pairs(args, pack, pack_questions, seen, pending_seen, len(pending_todo))
    if new_pairs:
        _append_pending(pending_path, new_pairs)
        pending_todo.extend(new_pairs)

    todo = pending_todo[: args.n]
    print(
        f"[pseudo] pack={args.pack} pending={len(pending_todo)} novos={len(new_pairs)} "
        f"rotular_agora={len(todo)} out={out_path}"
    )
    if args.dry_run and todo:
        system, user = _label_prompt(todo[0][0], todo[0][1])
        print("--- system ---\n" + system + "\n--- user ---\n" + user[:2000])
        return 0
    if not todo:
        print("[pseudo] nada a rotular.")
        return 0

    labeled, skipped = await _label_pending(args, todo, out_path)
    print(f"[pseudo] FIM: {labeled} linhas rotuladas, {skipped} descartadas -> {out_path}")
    return labeled


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pack", required=True, choices=sorted(PACKS), help="pack de questions/domínio")
    parser.add_argument("--n", type=int, default=100, help="número alvo de linhas rotuladas")
    parser.add_argument("--states-file", help="JSONL com {'state': ...} (questions opcional por linha)")
    parser.add_argument("--out", help="JSONL de saída (default data/vegaml_pseudo_<pack>.jsonl)")
    parser.add_argument("--concurrency", type=int, default=4, help="chamadas flash-lite em paralelo")
    parser.add_argument("--timeout", type=float, default=90.0, help="timeout por chamada (s)")
    parser.add_argument("--gen-batch", type=int, default=25, help="states pedidos por chamada de geração")
    parser.add_argument(
        "--label-batch",
        type=int,
        default=5,
        help="states rotulados por chamada flash-lite (1 = modo original; >1 multiplica throughput por quota)",
    )
    parser.add_argument("--dry-run", action="store_true", help="imprime o prompt de rotulagem e sai")
    args = parser.parse_args()
    if args.n <= 0:
        parser.error("--n deve ser positivo")
    asyncio.run(_run(args))
    return 0


if __name__ == "__main__":
    sys.exit(main())
