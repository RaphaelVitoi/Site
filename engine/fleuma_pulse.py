"""Motor de pulso efemero da Equipe Fleuma (Vermelho) -- o braco da casa Nod.

Contrato Vermelho (``.agents/skills/fleuma-dispatch/SKILL.md``):
  - pulso unico de ``10-90 s``, in-place, zero daemon, zero memoria persistente;
  - Target Lock rigido de ``1-4`` arquivos (caminhos relativos ao repo);
  - sequencia de seis nos: Phlegma -> Scintilla -> Acies -> Cauter -> Crux -> Cinis;
  - ``Cauter`` incide o menor diff SEARCH/REPLACE; ``Crux`` prova de forma
    independente (quem corta nao pontua) e emite veredito Tri-State
    ``SUCESSO`` / ``FRAGIL`` / ``FALHOU``;
  - ``Cinis`` dissolve o rastro e devolve o devolutorio comprimido
    (``mudou / verificado / nao verificado / resta``) mais a cinza fertil.

Regras de seguranca executaveis neste modulo:
  - toda escrita acontece apenas em arquivos do Target Lock, de forma atomica;
  - qualquer falha (prova vermelha, violacao de Target Lock, mudanca de
    assinatura Python, estouro de orcamento, resposta invalida) restaura o
    conteudo original -- nenhum pulso deixa edicao nao provada no repo;
  - assinaturas existentes de funcoes/classes Python sao preservadas;
  - nunca executa ``git commit``/``push``; a prova roda sem shell (``argv``);
  - lock efemero por repo (em diretorio temporario) impede dois pulsos
    concorrentes na mesma arvore, coerente com a Lei de Concorrencia da Malha.

O cliente LLM e injetavel (qualquer objeto com ``async def pulse(role, prompt,
system=..., **kwargs)``); em producao usa-se ``llm.client.fleuma_client``.
"""

from __future__ import annotations

import ast
import asyncio
from collections.abc import Callable, Generator
import contextlib
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
import time
from typing import Any, Literal

ROSTER: tuple[str, ...] = ("phlegma", "scintilla", "acies", "cauter", "crux", "cinis")
VERDICT_SUCESSO = "SUCESSO"
VERDICT_FRAGIL = "FRÁGIL"
VERDICT_FALHOU = "FALHOU"
DEFAULT_BUDGET_S = 90.0
MIN_BUDGET_S = 10.0
MAX_BUDGET_S = 90.0
MAX_TARGET_FILES = 4
MAX_FILE_CHARS = 65_536
MAX_TOTAL_CHARS = 120_000
# Prova vermelha devolve o erro ao Cauter antes do rollback. 1 reparo e o
# bastante para separar erro de digitacao de erro de compreensao; mais que isso
# vira laco pago dentro de um pulso de 90 s.
MAX_REPAROS_CAUTER = 1
DEFAULT_ANTECIPATION_MIN = 0.75
SCHEMA = "fleuma-pulse/v1"

# Teto por no (o orcamento total manda): evita que um unico no consuma o pulso.
NODE_CAPS_S: dict[str, float] = {
    "phlegma": 15.0,
    "scintilla": 15.0,
    "acies": 20.0,
    "cauter": 28.0,
    "crux": 20.0,
    "cinis": 12.0,
}
# O maxOutputTokens inclui os tokens de pensamento: com teto justo, o modelo
# raciocina e o JSON sai truncado (medido 2026-12-22: phlegma gastou 382 de 400
# em raciocinio e devolveu 14 tokens de saida). Os valores abaixo sao o necessario
# para o JSON + folga de raciocinio; o custo segue so os tokens gerados.
NODE_MAX_TOKENS: dict[str, int] = {
    "phlegma": 2048,
    "scintilla": 2048,
    "acies": 3072,
    "cauter": 8192,
    "crux": 2048,
    "cinis": 2048,
}

_CINZA_TIPOS = ("teste_regressao", "correcao_contrato", "emenda_cosmovisao", "nenhuma")


class PulseContractError(ValueError):
    """Target Lock, objetivo, prova ou orcamento invalidos."""


class PulseError(RuntimeError):
    """Falha localizada em um no do pulso."""

    def __init__(self, node: str, message: str) -> None:
        super().__init__(f"[{node}] {message}")
        self.node = node
        self.message = message


class PulseBudgetExceeded(PulseError):
    """Orcamento de tempo do pulso esgotado."""


class PulseBusyError(RuntimeError):
    """Outro pulso ja detem o lock efemero deste repo."""


def _normalize_rel(raw: str, repo_root: Path) -> str:
    if not isinstance(raw, str) or not raw.strip():
        raise PulseContractError("caminho vazio no Target Lock")
    candidate = raw.strip().replace("\\", "/")
    if "\x00" in candidate:
        raise PulseContractError(f"caminho com byte nulo: {raw!r}")
    if candidate.startswith(("/", "~")):
        raise PulseContractError(f"caminho absoluto proibido no Target Lock: {raw!r}")
    if len(candidate) >= 2 and candidate[1] == ":":
        raise PulseContractError(f"caminho com drive proibido no Target Lock: {raw!r}")
    parts = [p for p in candidate.split("/") if p not in ("", ".")]
    if not parts or any(p == ".." for p in parts):
        raise PulseContractError(f"caminho fora do repo ou com '..': {raw!r}")
    rel = "/".join(parts)
    resolved = (repo_root / rel).resolve()
    try:
        resolved.relative_to(repo_root.resolve())
    except ValueError as exc:
        raise PulseContractError(f"caminho escapa do repo (symlink?): {raw!r}") from exc
    if not resolved.is_file():
        raise PulseContractError(f"arquivo do Target Lock nao existe: {rel}")
    return rel


def validate_proof_argv(proof_argv: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    if not isinstance(proof_argv, (tuple, list)) or not proof_argv:
        raise PulseContractError("comando de prova vazio (use argv, sem shell)")
    argv: list[str] = []
    for part in proof_argv:
        if not isinstance(part, str) or not part.strip():
            raise PulseContractError("token vazio no comando de prova")
        if any(ch in part for ch in ("\n", "\r", "\x00")):
            raise PulseContractError("token com quebra de linha ou byte nulo no comando de prova")
        argv.append(part)
    return tuple(argv)


def _normaliza_target(files: list[str] | tuple[str, ...], root: Path) -> tuple[list[str], int]:
    normalized: list[str] = []
    total_chars = 0
    for raw in files:
        rel = _normalize_rel(raw, root)
        if rel in normalized:
            continue
        size = (root / rel).stat().st_size
        if size > MAX_FILE_CHARS * 4:
            raise PulseContractError(f"arquivo grande demais para pulso agudo: {rel} ({size} bytes)")
        text = _read_raw(root / rel)
        if len(text) > MAX_FILE_CHARS:
            raise PulseContractError(f"arquivo excede {MAX_FILE_CHARS} chars no pulso: {rel}")
        total_chars += len(text)
        normalized.append(rel)
    return normalized, total_chars


def _parse_float(value: Any, mensagem: str) -> float:
    try:
        return float(value)
    except (TypeError, ValueError) as exc:
        raise PulseContractError(mensagem) from exc


def build_target_lock(
    repo_root: str | Path,
    files: list[str] | tuple[str, ...],
    objective: str,
    proof_argv: list[str] | tuple[str, ...],
    *,
    budget_s: float = DEFAULT_BUDGET_S,
    anticipation_min: float = DEFAULT_ANTECIPATION_MIN,
) -> TargetLock:
    """Valida e congela o contrato minimo do pulso (sem chamar LLM)."""
    root = Path(repo_root).resolve()
    if not root.is_dir():
        raise PulseContractError(f"repo inexistente: {repo_root}")
    if isinstance(files, str) or not isinstance(files, (list, tuple)):
        raise PulseContractError("target_lock deve ser uma lista de caminhos relativos")
    if not files:
        raise PulseContractError("Target Lock vazio: informe 1 a 4 arquivos")
    if len(files) > MAX_TARGET_FILES:
        raise PulseContractError(
            f"Target Lock excede o contrato Fleuma: {len(files)} arquivos (maximo {MAX_TARGET_FILES})"
        )
    normalized, total_chars = _normaliza_target(files, root)
    if total_chars > MAX_TOTAL_CHARS:
        raise PulseContractError(
            f"Target Lock excede {MAX_TOTAL_CHARS} chars no total ({total_chars}); reduza o escopo"
        )
    obj_raw = objective or ""
    obj = obj_raw.strip() if isinstance(obj_raw, str) else str(obj_raw).strip()
    if not obj:
        raise PulseContractError("objetivo vazio")
    if len(obj) > 4000:
        raise PulseContractError("objetivo excede 4000 caracteres; comprima o pedido")
    budget = _parse_float(budget_s, f"orcamento invalido: {budget_s!r}")
    if not MIN_BUDGET_S <= budget <= MAX_BUDGET_S:
        raise PulseContractError(
            f"orcamento fora do contrato Vermelho: {budget}s (faixa {MIN_BUDGET_S:.0f}-{MAX_BUDGET_S:.0f}s)"
        )
    amin = _parse_float(anticipation_min, f"antevisao minima invalida: {anticipation_min!r}")
    if not 0.0 <= amin <= 1.0:
        raise PulseContractError("antevisao minima deve estar entre 0 e 1")
    return TargetLock(
        repo_root=root,
        files=tuple(normalized),
        objective=obj,
        proof_argv=validate_proof_argv(proof_argv),
        budget_s=budget,
        anticipation_min=amin,
    )


class TargetLock:
    """Contrato congelado de um pulso."""

    __slots__ = ("repo_root", "files", "objective", "proof_argv", "budget_s", "anticipation_min")

    def __init__(
        self,
        *,
        repo_root: Path,
        files: tuple[str, ...],
        objective: str,
        proof_argv: tuple[str, ...],
        budget_s: float,
        anticipation_min: float,
    ) -> None:
        self.repo_root = repo_root
        self.files = files
        self.objective = objective
        self.proof_argv = proof_argv
        self.budget_s = budget_s
        self.anticipation_min = anticipation_min

    def to_dict(self) -> dict[str, Any]:
        return {
            "objetivo": self.objective,
            "target_lock": list(self.files),
            "prova": list(self.proof_argv),
            "orcamento_s": self.budget_s,
            "antevisao_minima": self.anticipation_min,
        }


class PulseResult:
    """Resultado imutavel de um pulso (serializavel em JSON)."""

    __slots__ = (
        "verdict",
        "contract",
        "devolutorio",
        "cinza_fertil",
        "timeline",
        "changed_files",
        "rolled_back",
        "duration_ms",
        "budget_s",
        "nodes_called",
        "error",
        "uso",
    )

    def __init__(
        self,
        *,
        verdict: str,
        contract: dict[str, Any],
        devolutorio: dict[str, list[str]],
        cinza_fertil: dict[str, Any],
        timeline: list[dict[str, Any]],
        changed_files: list[str],
        rolled_back: bool,
        duration_ms: float,
        budget_s: float,
        nodes_called: list[str],
        error: str | None = None,
        uso: dict[str, Any] | None = None,
    ) -> None:
        self.verdict = verdict
        self.contract = contract
        self.devolutorio = devolutorio
        self.cinza_fertil = cinza_fertil
        self.timeline = timeline
        self.changed_files = changed_files
        self.rolled_back = rolled_back
        self.duration_ms = duration_ms
        self.budget_s = budget_s
        self.nodes_called = nodes_called
        self.error = error
        self.uso = uso or {}

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema": SCHEMA,
            "verdict": self.verdict,
            "contract": self.contract,
            "devolutorio": self.devolutorio,
            "cinza_fertil": self.cinza_fertil,
            "timeline": self.timeline,
            "changed_files": self.changed_files,
            "rolled_back": self.rolled_back,
            "duration_ms": self.duration_ms,
            "budget_s": self.budget_s,
            "nodes_called": self.nodes_called,
            "error": self.error,
            "uso": self.uso,
        }


def _read_raw(path: Path) -> str:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return handle.read()


def _normalize_newlines(text: str) -> tuple[str, str]:
    """Devolve (texto_normalizado_em_LF, estilo_de_quebra) preservando o arquivo."""
    if "\r\n" in text:
        return text.replace("\r\n", "\n"), "\r\n"
    if "\r" in text:
        return text.replace("\r", "\n"), "\r"
    return text, "\n"


def _restore_newlines(text: str, newline: str) -> str:
    return text if newline == "\n" else text.replace("\n", newline)


def _write_atomic(path: Path, content: str) -> None:
    fd, tmp_name = tempfile.mkstemp(prefix=".fleuma-tmp-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(content)
        os.replace(tmp_name, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp_name)
        raise


def _collect_signatures(parent: ast.AST, prefix: str, signatures: dict[str, str]) -> None:
    for child in ast.iter_child_nodes(parent):
        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
            qual = f"{prefix}{child.name}"
            ret = ast.unparse(child.returns) if child.returns is not None else ""
            kind = "async " if isinstance(child, ast.AsyncFunctionDef) else ""
            signatures[qual] = f"{kind}({ast.unparse(child.args)})->{ret}"
            _collect_signatures(child, f"{qual}.", signatures)
        elif isinstance(child, ast.ClassDef):
            qual = f"{prefix}{child.name}"
            bases = ",".join(ast.unparse(b) for b in child.bases)
            signatures[qual] = f"class({bases})"
            _collect_signatures(child, f"{qual}.", signatures)
        else:
            _collect_signatures(child, prefix, signatures)


def _python_signatures(source: str, node: str) -> dict[str, str]:
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        raise PulseError(node, f"Python invalido apos edicao: {exc}") from exc
    signatures: dict[str, str] = {}
    _collect_signatures(tree, "", signatures)
    return signatures


def _assert_signatures_preserved(rel: str, original: str, edited: str) -> None:
    if not rel.endswith(".py"):
        return
    before = _python_signatures(original, "cauter")
    after = _python_signatures(edited, "cauter")
    changed = [name for name, sig in before.items() if after.get(name) != sig]
    if changed:
        raise PulseError(
            "cauter",
            f"edicao alterou assinatura(s) em {rel}: {', '.join(sorted(changed)[:5])}",
        )


def _extract_json(text: str, node: str) -> dict[str, Any]:
    raw = (text or "").strip()
    if raw.startswith("```"):
        lines = raw.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        raw = "\n".join(lines).strip()
    start = raw.find("{")
    if start < 0:
        raise PulseError(node, "resposta sem objeto JSON")
    try:
        data, _ = json.JSONDecoder().raw_decode(raw[start:])
    except json.JSONDecodeError as exc:
        raise PulseError(node, f"JSON invalido: {exc}") from exc
    if not isinstance(data, dict):
        raise PulseError(node, "resposta JSON nao e objeto")
    return data


def _as_str_list(value: Any, limit: int) -> list[str]:
    if not isinstance(value, list):
        return []
    return [str(item)[:300] for item in value[:limit] if str(item).strip()]


def _files_block(contents: dict[str, str]) -> str:
    parts: list[str] = []
    for rel, content in contents.items():
        parts.append(f"### ARQUIVO: {rel}\n```\n{content}\n```")
    return "\n\n".join(parts)


class _PulseLock:
    """Lock exclusivo nao-bloqueante por repo, em diretorio temporario do SO."""

    def __init__(self, repo_root: Path) -> None:
        digest = hashlib.sha256(str(repo_root.resolve()).encode("utf-8")).hexdigest()[:12]
        self.path = Path(tempfile.gettempdir()) / f"fleuma-pulse-{digest}.lock"
        self._handle: Any = None

    def acquire(self) -> None:
        handle = self.path.open("a+b")
        try:
            handle.seek(0)
            if handle.read(1) == b"":
                handle.write(b"fleuma")
                handle.flush()
            handle.seek(0)
            if os.name == "nt":
                import msvcrt  # noqa: PLC0415  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl  # noqa: PLC0415  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            handle.close()
            raise PulseBusyError("outro pulso Fleuma detem o lock deste repo") from exc
        self._handle = handle

    def release(self) -> None:
        handle = self._handle
        if handle is None:
            return
        self._handle = None
        with contextlib.suppress(OSError):
            handle.seek(0)
            if os.name == "nt":
                import msvcrt  # noqa: PLC0415  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl  # noqa: PLC0415  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        with contextlib.suppress(OSError):
            handle.close()


@contextlib.contextmanager
def _pulse_lock(repo_root: Path) -> Generator[None, None, None]:
    lock = _PulseLock(repo_root)
    lock.acquire()
    try:
        yield
    finally:
        lock.release()


def _uso_consolidado(timeline: list[dict[str, Any]]) -> dict[str, Any]:
    """Tokens e hit de cache somados na SAIDA do pulso; cache_pct mede o reaproveitamento real."""
    entrada = sum(int((t.get("usage") or {}).get("entrada", 0)) for t in timeline)
    saida = sum(int((t.get("usage") or {}).get("saida", 0)) for t in timeline)
    cache = sum(int((t.get("usage") or {}).get("cache", 0)) for t in timeline)
    return {
        "entrada": entrada,
        "saida": saida,
        "cache": cache,
        "cache_pct": round(cache / entrada * 100, 1) if entrada else 0.0,
    }


def _trace(
    node: str,
    started: float,
    clock: Callable[[], float],
    *,
    response: Any = None,
    resumo: str = "",
    erro: str = "",
) -> dict[str, Any]:
    entry: dict[str, Any] = {
        "node": node,
        "ms": round((clock() - started) * 1000.0, 1),
        "resumo": resumo[:400],
    }
    if response is not None:
        entry["tier"] = getattr(response, "tier", "")
        entry["model"] = getattr(response, "model", "")
        entry["finish_reason"] = getattr(response, "finish_reason", "")
        entry["key_sha8"] = getattr(response, "key_sha8", "")
        uso = getattr(response, "usage", None)
        if isinstance(uso, dict) and uso:
            # cachedContentTokenCount e o hit real do context caching do Gemini;
            # sem registra-lo, "reaproveitou" seria fe, nao medida.
            entry["usage"] = {
                "entrada": int(uso.get("promptTokenCount") or uso.get("prompt_tokens") or 0),
                "saida": int(uso.get("candidatesTokenCount") or uso.get("completion_tokens") or 0),
                "pensamento": int(uso.get("thoughtsTokenCount") or 0),
                "cache": int(uso.get("cachedContentTokenCount") or uso.get("cached_tokens") or 0),
            }
    if erro:
        entry["erro"] = erro[:400]
    return entry


async def _call_node(
    client: Any,
    role: str,
    system: str,
    prompt: str,
    *,
    deadline: float,
    clock: Callable[[], float],
) -> tuple[Any, float]:
    remaining = deadline - clock()
    if remaining <= 0.5:
        raise PulseBudgetExceeded(role, "orcamento esgotado antes de chamar o no")
    timeout = max(1.0, min(NODE_CAPS_S[role], remaining))
    started = clock()
    call = client.pulse(
        role,
        prompt,
        system=system,
        max_tokens=NODE_MAX_TOKENS[role],
        temperature=0.1,
        require_json=True,
        timeout_s=timeout,
        max_key_tries=2,
    )
    try:
        response = await asyncio.wait_for(call, timeout=timeout + 0.75)
    except TimeoutError as exc:
        raise PulseBudgetExceeded(role, f"timeout de {timeout:.1f}s no no") from exc
    if clock() > deadline + 0.75:
        raise PulseBudgetExceeded(role, "orcamento estourado apos resposta do no")
    return response, started


async def _run_proof(proof_argv: tuple[str, ...], repo_root: Path, timeout_s: float) -> dict[str, Any]:
    started = time.monotonic()
    # Cache de bytecode descartavel por prova: edicao de mesmo tamanho no mesmo
    # segundo faz o Python reusar o .pyc antigo, e a prova mede o codigo velho
    # (falso vermelho medido 2026-12-22, com o diff correto reprovado). Prefixo
    # novo a cada execucao + sem escrita = sempre compila da fonte atual.
    cache_dir = Path(tempfile.mkdtemp(prefix="fleuma-pycache-"))
    ambiente = dict(os.environ)
    ambiente["PYTHONPYCACHEPREFIX"] = str(cache_dir)
    ambiente["PYTHONDONTWRITEBYTECODE"] = "1"
    proc = await asyncio.create_subprocess_exec(
        *proof_argv,
        cwd=str(repo_root),
        env=ambiente,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    timed_out = False
    try:
        stdout_b, stderr_b = await asyncio.wait_for(proc.communicate(), timeout=timeout_s)
    except TimeoutError:
        timed_out = True
        with contextlib.suppress(ProcessLookupError):
            proc.kill()
        stdout_b, stderr_b = await proc.communicate()
    exit_code = None if timed_out else proc.returncode
    with contextlib.suppress(OSError):
        shutil.rmtree(cache_dir)
    stdout = (stdout_b or b"").decode("utf-8", errors="replace")
    stderr = (stderr_b or b"").decode("utf-8", errors="replace")
    return {
        "prova": list(proof_argv),
        "exit_code": exit_code,
        "timeout": timed_out,
        "ms": round((time.monotonic() - started) * 1000.0, 1),
        "stdout_tail": stdout[-2000:],
        "stderr_tail": stderr[-1000:],
    }


def _proof_summary(proof: dict[str, Any] | None) -> str:
    if not proof:
        return "prova nao executada"
    if proof.get("timeout"):
        return f"prova excedeu o tempo: {' '.join(proof['prova'])}"
    return f"prova {' '.join(proof['prova'])} -> exit {proof.get('exit_code')}"


def _base_devolutorio(
    verdict: str,
    changed_files: list[str],
    proof: dict[str, Any] | None,
    *,
    rolled_back: bool,
    note: str = "",
) -> dict[str, list[str]]:
    mudou = list(changed_files) if verdict == VERDICT_SUCESSO else []
    verificado = [f"veredito Tri-State: {verdict}", _proof_summary(proof)]
    nao_verificado = ["arquivos fora do Target Lock nao foram auditados"]
    if verdict != VERDICT_SUCESSO:
        nao_verificado.append("nenhuma edicao permaneceu aplicada (rollback ou pulso sem incisao)")
    if rolled_back:
        nao_verificado.append("incisao tentada foi revertida ao estado original")
    resta: list[str] = []
    if note:
        resta.append(note)
    if verdict != VERDICT_SUCESSO:
        resta.append("escalar para Equipe Orca (Azul) ou Tier 1 se o objetivo seguir aberto")
    return {
        "mudou": mudou,
        "verificado": verificado,
        "nao_verificado": nao_verificado,
        "resta": resta,
    }


def _default_cinza(verdict: str, note: str = "") -> dict[str, Any]:
    if verdict == VERDICT_SUCESSO:
        return {
            "tipo": "teste_regressao",
            "resumo": "pulso provado; cinza estrutural a cargo do chamador",
            "conteudo": note or "Registre o caso como teste de regressao se ainda nao coberto.",
            "arquivo_sugerido": None,
        }
    return {
        "tipo": "nenhuma",
        "resumo": "pulso encerrado sem cinza destilada",
        "conteudo": note or "Sem aprendizado estrutural novo; escalar se necessario.",
        "arquivo_sugerido": None,
    }


def _cinza_da_resposta(data: dict[str, Any], verdict: str, note: str) -> dict[str, Any]:
    candidato = data.get("cinza_fertil")
    cinza_raw: dict[str, Any] = candidato if isinstance(candidato, dict) else {}
    tipo = str(cinza_raw.get("tipo", "nenhuma"))
    if tipo not in _CINZA_TIPOS:
        tipo = "nenhuma"
    return {
        "tipo": tipo,
        "resumo": str(cinza_raw.get("resumo", ""))[:600] or _default_cinza(verdict, note)["resumo"],
        "conteudo": str(cinza_raw.get("conteudo", ""))[:4000],
        "arquivo_sugerido": (str(cinza_raw["arquivo_sugerido"])[:300] if cinza_raw.get("arquivo_sugerido") else None),
    }


def _merge_lista(base: list[str], extra: Any) -> list[str]:
    values = list(base)
    if isinstance(extra, list):
        for item in extra:
            text = str(item).strip()
            if text and text not in values:
                values.append(text[:300])
    return values


def _merge_devolutorio(base: dict[str, list[str]], dev_raw: dict[str, Any]) -> dict[str, list[str]]:
    return {
        "mudou": list(base["mudou"]),
        "verificado": _merge_lista(base["verificado"], dev_raw.get("verificado", [])),
        "nao_verificado": _merge_lista(base["nao_verificado"], dev_raw.get("nao_verificado", [])),
        "resta": _merge_lista(base["resta"], dev_raw.get("resta", [])),
    }


async def _cinis(
    client: Any,
    contract: TargetLock,
    *,
    verdict: str,
    changed_files: list[str],
    proof: dict[str, Any] | None,
    diagnosis: dict[str, Any] | None,
    rolled_back: bool,
    note: str,
    deadline: float,
    clock: Callable[[], float],
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
) -> tuple[dict[str, list[str]], dict[str, Any]]:
    base = _base_devolutorio(verdict, changed_files, proof, rolled_back=rolled_back, note=note)
    system = (
        "Voce e Cinis (V6 Dissolucao & Cinza Fertil) da Equipe Fleuma. "
        "Nao edite arquivos. Destile o aprendizado estrutural em cinza fertil e comprima o devolutorio. "
        "Responda SOMENTE JSON valido no formato: "
        '{"cinza_fertil": {"tipo": "teste_regressao|correcao_contrato|emenda_cosmovisao|nenhuma", '
        '"resumo": "...", "conteudo": "...", "arquivo_sugerido": null}, '
        '"devolutorio": {"mudou": ["..."], "verificado": ["..."], '
        '"nao_verificado": ["..."], "resta": ["..."]}}'
    )
    prompt = (
        f"Objetivo: {contract.objective}\n"
        f"Veredito: {verdict}\n"
        f"Arquivos alterados: {changed_files or 'nenhum'}\n"
        f"Prova: {_proof_summary(proof)}\n"
        f"Diagnostico: {json.dumps(diagnosis or {}, ensure_ascii=False)[:1500]}\n"
        f"Nota: {note or 'nenhuma'}\n"
        f"Devolutorio base: {json.dumps(base, ensure_ascii=False)}"
    )
    started = clock()
    try:
        response, _ = await _call_node(client, "cinis", system, prompt, deadline=deadline, clock=clock)
        data = _extract_json(getattr(response, "text", ""), "cinis")
        cinza = _cinza_da_resposta(data, verdict, note)
        candidato = data.get("devolutorio")
        dev_raw: dict[str, Any] = candidato if isinstance(candidato, dict) else {}
        devolutorio = _merge_devolutorio(base, dev_raw)
        timeline.append(_trace("cinis", started, clock, response=response, resumo=cinza["resumo"]))
        nodes_called.append("cinis")
        return devolutorio, cinza
    except PulseError as exc:
        timeline.append(_trace("cinis", started, clock, erro=exc.message))
        nodes_called.append("cinis")
        return base, _default_cinza(verdict, note)


def _rollback(originals: dict[str, str], repo_root: Path, touched: list[str]) -> bool:
    restored = False
    for rel in touched:
        with contextlib.suppress(OSError):
            _write_atomic(repo_root / rel, originals[rel])
            restored = True
    return restored


def _reverte(originals: dict[str, str], repo_root: Path, touched: list[str], rolled_back: bool) -> bool:
    return _rollback(originals, repo_root, touched) or rolled_back


def _entregues(verdict: str, changed_files: list[str]) -> list[str]:
    return changed_files if verdict == VERDICT_SUCESSO else []


def _erro_final(verdict: str, note: str) -> str | None:
    return None if verdict == VERDICT_SUCESSO else note


def _resultado_pulso(
    *,
    verdict: str,
    contract_dict: dict[str, Any],
    devolutorio: dict[str, list[str]],
    cinza_fertil: dict[str, Any],
    timeline: list[dict[str, Any]],
    changed_files: list[str],
    rolled_back: bool,
    duration_ms: float,
    budget_s: float,
    nodes_called: list[str],
    error: str | None = None,
) -> PulseResult:
    return PulseResult(
        verdict=verdict,
        contract=contract_dict,
        devolutorio=devolutorio,
        cinza_fertil=cinza_fertil,
        timeline=timeline,
        changed_files=changed_files,
        rolled_back=rolled_back,
        duration_ms=duration_ms,
        budget_s=budget_s,
        nodes_called=nodes_called,
        error=error,
        uso=_uso_consolidado(timeline),
    )


async def _encerra_cinis(
    client: Any,
    contract: TargetLock,
    *,
    verdict: str,
    changed_files: list[str],
    proof: dict[str, Any] | None,
    diagnosis: dict[str, Any] | None,
    rolled_back: bool,
    note: str,
    clock: Callable[[], float],
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
    start: float,
    error: str | None = None,
) -> PulseResult:
    deadline = start + contract.budget_s
    devolutorio, cinza = await _cinis(
        client,
        contract,
        verdict=verdict,
        changed_files=changed_files,
        proof=proof,
        diagnosis=diagnosis,
        rolled_back=rolled_back,
        note=note,
        deadline=deadline,
        clock=clock,
        timeline=timeline,
        nodes_called=nodes_called,
    )
    return _resultado_pulso(
        verdict=verdict,
        contract_dict=contract.to_dict(),
        devolutorio=devolutorio,
        cinza_fertil=cinza,
        timeline=timeline,
        changed_files=changed_files,
        rolled_back=rolled_back,
        duration_ms=round((clock() - start) * 1000.0, 1),
        budget_s=contract.budget_s,
        nodes_called=nodes_called,
        error=error,
    )


def _carrega_originais(
    contract: TargetLock,
    originals: dict[str, str],
    normalized: dict[str, str],
    newlines: dict[str, str],
) -> None:
    for rel in contract.files:
        raw = _read_raw(contract.repo_root / rel)
        norm, nl = _normalize_newlines(raw)
        originals[rel] = raw
        normalized[rel] = norm
        newlines[rel] = nl


async def _node_phlegma(
    client: Any,
    contract: TargetLock,
    *,
    deadline: float,
    clock: Callable[[], float],
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
) -> tuple[str, str]:
    started = clock()
    system = (
        "Voce e Phlegma (V1 Contencao) da Equipe Fleuma (Vermelho), pulso efemero in-place. "
        "Fixe o contrato minimo do pulso sem expandir o escopo. "
        'Responda SOMENTE JSON valido: {"invariante": "...", "criterio_de_sucesso": "..."}'
    )
    prompt = (
        f"Objetivo: {contract.objective}\n"
        f"Target Lock ({len(contract.files)} arquivo(s)): {', '.join(contract.files)}\n"
        f"Prova: {' '.join(contract.proof_argv)}\n"
        f"Orcamento: {contract.budget_s:.0f}s | Antevisao minima: {contract.anticipation_min:.2f}\n"
        "Nao escolha implementacao; apenas invariante e criterio verificavel."
    )
    response, _ = await _call_node(client, "phlegma", system, prompt, deadline=deadline, clock=clock)
    nodes_called.append("phlegma")
    data = _extract_json(getattr(response, "text", ""), "phlegma")
    invariante = str(data.get("invariante", "")).strip()
    criterio = str(data.get("criterio_de_sucesso", "")).strip()
    if not invariante or not criterio:
        raise PulseError("phlegma", "contrato minimo sem invariante ou criterio")
    timeline.append(_trace("phlegma", started, clock, response=response, resumo=invariante))
    return invariante, criterio


async def _node_scintilla(
    client: Any,
    contract: TargetLock,
    invariante: str,
    normalized: dict[str, str],
    *,
    deadline: float,
    clock: Callable[[], float],
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
) -> list[Any]:
    started = clock()
    system = (
        "Voce e Scintilla (V2 Foco) da Equipe Fleuma. Somente leitura, nunca edita. "
        "Localize linhas, simbolos, callers e testes afetados dentro do Target Lock. "
        'Responda SOMENTE JSON valido: {"foco": [{"arquivo": "rel", "linhas": [ini, fim], '
        '"simbolos": ["..."], "callers": ["..."], "testes": ["..."]}], "resumo": "..."}'
    )
    prompt = (
        f"Objetivo: {contract.objective}\n"
        f"Invariante: {invariante}\n"
        f"Target Lock: {', '.join(contract.files)}\n\n"
        f"{_files_block({r: normalized[r] for r in contract.files})}"
    )
    response, _ = await _call_node(client, "scintilla", system, prompt, deadline=deadline, clock=clock)
    nodes_called.append("scintilla")
    data = _extract_json(getattr(response, "text", ""), "scintilla")
    candidato = data.get("foco")
    foco: list[Any] = candidato if isinstance(candidato, list) else []
    for item in foco:
        if (
            isinstance(item, dict)
            and item.get("arquivo")
            and str(item["arquivo"]).replace("\\", "/") not in contract.files
        ):
            raise PulseError("scintilla", f"foco aponta para fora do Target Lock: {item['arquivo']}")
    timeline.append(
        _trace(
            "scintilla",
            started,
            clock,
            response=response,
            resumo=str(data.get("resumo", "")) or f"{len(foco)} coordenada(s)",
        )
    )
    return foco


async def _node_acies(
    client: Any,
    contract: TargetLock,
    invariante: str,
    criterio: str,
    foco: list[Any],
    normalized: dict[str, str],
    *,
    deadline: float,
    clock: Callable[[], float],
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
) -> tuple[float, dict[str, Any]]:
    started = clock()
    system = (
        "Voce e Acies (V3 Rigor & Antevisao) da Equipe Fleuma. Diagnostique causa raiz, "
        "invariantes, edge cases e antevisao A (0..1) de que a correcao resolve o objetivo "
        "sem regressao dentro do Target Lock. Nao edite arquivos. "
        'Responda SOMENTE JSON valido: {"diagnostico": "...", "causa_raiz": "...", '
        '"edge_cases": ["..."], "invariantes": ["..."], "antevisao": 0.0, "plano": "..."}'
    )
    prompt = (
        f"Objetivo: {contract.objective}\n"
        f"Contrato minimo: invariante={invariante} | criterio={criterio}\n"
        f"Mapa de foco: {json.dumps(foco, ensure_ascii=False)[:2000]}\n\n"
        f"{_files_block({r: normalized[r] for r in contract.files})}"
    )
    response, _ = await _call_node(client, "acies", system, prompt, deadline=deadline, clock=clock)
    nodes_called.append("acies")
    data = _extract_json(getattr(response, "text", ""), "acies")
    bruto = data.get("antevisao")
    if bruto is None:
        raise PulseError("acies", "campo 'antevisao' ausente ou nao numerico")
    try:
        antevisao = float(bruto)
    except (TypeError, ValueError) as exc:
        raise PulseError("acies", "campo 'antevisao' ausente ou nao numerico") from exc
    if not 0.0 <= antevisao <= 1.0:
        raise PulseError("acies", f"antevisao fora de [0,1]: {antevisao}")
    diagnosis = {
        "diagnostico": str(data.get("diagnostico", ""))[:1200],
        "causa_raiz": str(data.get("causa_raiz", ""))[:800],
        "edge_cases": _as_str_list(data.get("edge_cases"), 12),
        "invariantes": _as_str_list(data.get("invariantes"), 12),
        "antevisao": antevisao,
        "plano": str(data.get("plano", ""))[:1200],
    }
    timeline.append(
        _trace(
            "acies",
            started,
            clock,
            response=response,
            resumo=f"antevisao={antevisao:.2f}; {diagnosis['causa_raiz']}",
        )
    )
    return antevisao, diagnosis


async def _node_cauter(
    client: Any,
    contract: TargetLock,
    invariante: str,
    diagnosis: dict[str, Any],
    foco: list[Any],
    normalized: dict[str, str],
    *,
    deadline: float,
    clock: Callable[[], float],
    nodes_called: list[str],
    conteudo: dict[str, str] | None = None,
    falha_prova: dict[str, Any] | None = None,
) -> tuple[Any, list[Any]]:
    system = (
        "Voce e Cauter (V4 Incisao) da Equipe Fleuma. Aplique o MENOR diff cirurgico "
        "possivel para satisfazer o plano, somente nos arquivos do Target Lock. "
        "Preserve 100% das assinaturas/interfaces existentes; nao refatore, nao renomeie, "
        "nao toque linhas fora do necessario (anti-Boy Scout estrito). "
        "Cada 'search' deve aparecer EXATAMENTE uma vez no arquivo. "
        'Responda SOMENTE JSON valido: {"edits": [{"arquivo": "rel", "search": "...", '
        '"replace": "..."}], "resumo": "..."}'
    )
    arquivos = conteudo if conteudo is not None else normalized
    prompt = (
        f"Objetivo: {contract.objective}\n"
        f"Invariante: {invariante}\n"
        f"Diagnostico: {json.dumps(diagnosis, ensure_ascii=False)}\n"
        f"Mapa de foco: {json.dumps(foco, ensure_ascii=False)[:1500]}\n\n"
        f"{_files_block({r: arquivos[r] for r in contract.files})}"
    )
    if falha_prova is not None:
        prompt += (
            "\n\nA prova independente FALHOU na tentativa anterior. O conteudo acima JA inclui "
            "aquela tentativa: emita edits sobre ESTE conteudo, corrigindo o defeito real.\n"
            f"{_proof_summary(falha_prova)}\n"
            f"stdout (cauda): {str(falha_prova.get('stdout_tail') or '')[-600:]}\n"
            f"stderr (cauda): {str(falha_prova.get('stderr_tail') or '')[-400:]}"
        )
    response, _ = await _call_node(client, "cauter", system, prompt, deadline=deadline, clock=clock)
    nodes_called.append("cauter")
    try:
        data = _extract_json(getattr(response, "text", ""), "cauter")
    except PulseError:
        if deadline - clock() <= 4.0:
            raise
        compact_system = (
            "Emita APENAS um objeto JSON valido e compacto, sem markdown, sem comentarios e sem prosa. "
            "Preserve todas as assinaturas Python e aplique somente o diff minimo no Target Lock. "
            'Esquema exato: {"edits": [{"arquivo": "rel", "search": "...", "replace": "..."}], "resumo": "..."}'
        )
        compact_prompt = (
            "A tentativa anterior retornou JSON truncado ou invalido. "
            "Reemita apenas o menor conjunto de edits SEARCH/REPLACE em JSON estrito.\n"
            f"Objetivo: {contract.objective}\n"
            f"Invariante: {invariante}\n"
            f"Plano: {diagnosis.get('plano', '')}\n\n"
            f"{_files_block({r: arquivos[r] for r in contract.files})}"
        )
        response, _ = await _call_node(client, "cauter", compact_system, compact_prompt, deadline=deadline, clock=clock)
        data = _extract_json(getattr(response, "text", ""), "cauter")
    edits = data.get("edits")
    return response, edits if isinstance(edits, list) else []


def _aplica_edits(edits: list[Any], working: dict[str, str]) -> None:
    for idx, edit in enumerate(edits, 1):
        if not isinstance(edit, dict):
            raise PulseError("cauter", f"edit #{idx} nao e objeto")
        rel_raw = str(edit.get("arquivo", "")).replace("\\", "/").removeprefix("./")
        if rel_raw not in working:
            raise PulseError("cauter", f"edit #{idx} fora do Target Lock: {rel_raw!r}")
        search = edit.get("search")
        replace = edit.get("replace")
        if not isinstance(search, str) or not search or not isinstance(replace, str):
            raise PulseError("cauter", f"edit #{idx} sem search/replace validos")
        occurrences = working[rel_raw].count(search)
        if occurrences != 1:
            raise PulseError(
                "cauter",
                f"edit #{idx} em {rel_raw}: search ocorre {occurrences}x (exige exatamente 1)",
            )
        working[rel_raw] = working[rel_raw].replace(search, replace, 1)


def _grava_edits(
    contract: TargetLock,
    normalized: dict[str, str],
    working: dict[str, str],
    newlines: dict[str, str],
    touched: list[str],
    changed_files: list[str],
) -> None:
    for rel in changed_files:
        _assert_signatures_preserved(rel, normalized[rel], working[rel])
    for rel in changed_files:
        _write_atomic(contract.repo_root / rel, _restore_newlines(working[rel], newlines[rel]))
        touched.append(rel)


def _diff_text(changed_files: list[str], normalized: dict[str, str], working: dict[str, str]) -> str:
    diff = ""
    for rel in changed_files:
        diff += "".join(
            difflib.unified_diff(
                normalized[rel].splitlines(keepends=True),
                working[rel].splitlines(keepends=True),
                fromfile=f"a/{rel}",
                tofile=f"b/{rel}",
                n=2,
            )
        )
    return diff[:12_000]


def _prova_ok(proof: dict[str, Any]) -> bool:
    return proof["exit_code"] == 0 and not proof["timeout"]


async def _node_crux(
    client: Any,
    contract: TargetLock,
    invariante: str,
    criterio: str,
    proof: dict[str, Any],
    diff_text: str,
    *,
    started: float,
    deadline: float,
    clock: Callable[[], float],
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
) -> tuple[bool, str]:
    system = (
        "Voce e Crux (V5 Prova Independente) da Equipe Fleuma. Quem corta nao pontua: "
        "audite o diff contra o Target Lock e o resultado da prova deterministica. "
        "Nao edite arquivos. Veto bloqueante se o diff sair do escopo ou nao provar o objetivo. "
        'Responda SOMENTE JSON valido: {"aprova": true, "veredito_sugerido": '
        '"SUCESSO|FRAGIL|FALHOU", "motivo": "..."}'
    )
    prompt = (
        f"Objetivo: {contract.objective}\n"
        f"Target Lock: {', '.join(contract.files)}\n"
        f"Invariante: {invariante} | Criterio: {criterio}\n"
        f"Prova deterministica: {_proof_summary(proof)}\n"
        f"stdout (tail):\n{proof['stdout_tail'][-1200:]}\n"
        f"stderr (tail):\n{proof['stderr_tail'][-600:]}\n\n"
        f"DIFF:\n{diff_text}"
    )
    response, _ = await _call_node(client, "crux", system, prompt, deadline=deadline, clock=clock)
    nodes_called.append("crux")
    data = _extract_json(getattr(response, "text", ""), "crux")
    aprova = data.get("aprova")
    if not isinstance(aprova, bool):
        raise PulseError("crux", "campo 'aprova' booleano ausente")
    motivo = str(data.get("motivo", ""))[:600]
    if aprova:
        timeline.append(_trace("crux", started, clock, response=response, resumo=motivo or "prova aceita"))
    else:
        timeline.append(
            _trace(
                "crux", started, clock, response=response, erro=f"crux vetou o diff: {motivo or 'sem motivo declarado'}"
            )
        )
    return aprova, motivo


def _resultado_lock_ocupado(
    contract: TargetLock,
    contract_dict: dict[str, Any],
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
    clock: Callable[[], float],
    start: float,
    exc: PulseBusyError,
) -> PulseResult:
    return _resultado_pulso(
        verdict=VERDICT_FRAGIL,
        contract_dict=contract_dict,
        devolutorio=_base_devolutorio(VERDICT_FRAGIL, [], None, rolled_back=False, note=str(exc)),
        cinza_fertil=_default_cinza(VERDICT_FRAGIL, str(exc)),
        timeline=timeline,
        changed_files=[],
        rolled_back=False,
        duration_ms=round((clock() - start) * 1000.0, 1),
        budget_s=contract.budget_s,
        nodes_called=nodes_called,
        error=str(exc),
    )


async def _executar_cauter_com_reparo(
    client: Any,
    contract: TargetLock,
    *,
    invariante: str,
    diagnosis: dict[str, Any],
    foco: list[dict[str, Any]],
    originals: dict[str, str],
    normalized: dict[str, str],
    newlines: dict[str, str],
    touched: list[str],
    deadline: float,
    clock: Callable[[], float],
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
    start: float,
) -> tuple[dict[str, str], list[str], dict[str, Any] | None, float, PulseResult | None]:
    working = dict(normalized)
    falha_prova: dict[str, Any] | None = None
    changed_files: list[str] = []
    rolled_back = False
    started = clock()
    proof: dict[str, Any] | None = None

    for reparo in range(MAX_REPAROS_CAUTER + 1):
        started = clock()
        resp_cauter, edits = await _node_cauter(
            client,
            contract,
            invariante,
            diagnosis,
            foco,
            normalized,
            conteudo=working if reparo else None,
            falha_prova=falha_prova,
            deadline=deadline,
            clock=clock,
            nodes_called=nodes_called,
        )
        if not edits:
            note = "cauter nao propos incisao (lista de edits vazia); pulso sem mudanca"
            timeline.append(_trace("cauter", started, clock, response=resp_cauter, resumo=note))
            if reparo:
                note = f"reparo sem edits apos prova vermelha ({_proof_summary(falha_prova)})"
                rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)
                early = await _encerra_cinis(
                    client,
                    contract,
                    verdict=VERDICT_FALHOU,
                    changed_files=[],
                    proof=falha_prova,
                    diagnosis=diagnosis,
                    rolled_back=rolled_back,
                    note=note,
                    clock=clock,
                    timeline=timeline,
                    nodes_called=nodes_called,
                    start=start,
                    error=note,
                )
                return working, changed_files, proof, started, early
            early = await _encerra_cinis(
                client,
                contract,
                verdict=VERDICT_FRAGIL,
                changed_files=[],
                proof=None,
                diagnosis=diagnosis,
                rolled_back=False,
                note=note,
                clock=clock,
                timeline=timeline,
                nodes_called=nodes_called,
                start=start,
            )
            return working, changed_files, proof, started, early

        _aplica_edits(edits, working)
        changed_files = [rel for rel in contract.files if working[rel] != normalized[rel]]
        _grava_edits(contract, normalized, working, newlines, touched, changed_files)
        timeline.append(
            _trace(
                "cauter",
                started,
                clock,
                response=resp_cauter,
                resumo=f"{len(changed_files)} arquivo(s): {', '.join(changed_files)}"
                + (f" (reparo {reparo})" if reparo else ""),
            )
        )
        if not changed_files:
            if reparo:
                note = _proof_summary(falha_prova)
                rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)
                early = await _encerra_cinis(
                    client,
                    contract,
                    verdict=VERDICT_FALHOU,
                    changed_files=[],
                    proof=falha_prova,
                    diagnosis=diagnosis,
                    rolled_back=rolled_back,
                    note=note,
                    clock=clock,
                    timeline=timeline,
                    nodes_called=nodes_called,
                    start=start,
                    error=note,
                )
                return working, changed_files, proof, started, early
            note = "edits de cauter nao mudaram nenhum arquivo; pulso sem incisao efetiva"
            early = await _encerra_cinis(
                client,
                contract,
                verdict=VERDICT_FRAGIL,
                changed_files=[],
                proof=None,
                diagnosis=diagnosis,
                rolled_back=False,
                note=note,
                clock=clock,
                timeline=timeline,
                nodes_called=nodes_called,
                start=start,
            )
            return working, changed_files, proof, started, early

        started = clock()
        remaining = max(1.0, deadline - clock())
        proof = await _run_proof(contract.proof_argv, contract.repo_root, min(remaining, 60.0))
        if _prova_ok(proof):
            break
        if reparo >= MAX_REPAROS_CAUTER or deadline - clock() < 10.0:
            tentado = _diff_text(changed_files, normalized, working)
            note = f"{_proof_summary(proof)}; diff tentado: {tentado[:400]}"
            timeline.append(_trace("crux", started, clock, resumo=f"prova vermelha: {_proof_summary(proof)}"))
            rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)
            early = await _encerra_cinis(
                client,
                contract,
                verdict=VERDICT_FALHOU,
                changed_files=[],
                proof=proof,
                diagnosis=diagnosis,
                rolled_back=rolled_back,
                note=note,
                clock=clock,
                timeline=timeline,
                nodes_called=nodes_called,
                start=start,
                error=note,
            )
            return working, changed_files, proof, started, early
        falha_prova = proof

    return working, changed_files, proof, started, None


async def _run_pulse_legacy(
    contract: TargetLock,
    client: Any,
    *,
    clock: Callable[[], float] = time.monotonic,
) -> PulseResult:
    """Executa um pulso Fleuma completo sobre o contrato congelado."""
    start = clock()
    deadline = start + contract.budget_s
    contract_dict = contract.to_dict()
    timeline: list[dict[str, Any]] = []
    nodes_called: list[str] = []

    try:
        lock_ctx: Any = _pulse_lock(contract.repo_root)
        lock_ctx.__enter__()
    except PulseBusyError as exc:
        timeline.append({"node": "phlegma", "ms": 0.0, "resumo": "pulso recusado: lock ocupado"})
        return _resultado_lock_ocupado(contract, contract_dict, timeline, [], clock, start, exc)

    originals: dict[str, str] = {}
    normalized: dict[str, str] = {}
    newlines: dict[str, str] = {}
    touched: list[str] = []
    changed_files: list[str] = []
    rolled_back = False
    error: str | None = None
    proof: dict[str, Any] | None = None
    diagnosis: dict[str, Any] | None = None
    note = ""

    try:
        _carrega_originais(contract, originals, normalized, newlines)

        # 1-3. Phlegma -> Scintilla -> Acies.
        invariante, criterio = await _node_phlegma(
            client,
            contract,
            deadline=deadline,
            clock=clock,
            timeline=timeline,
            nodes_called=nodes_called,
        )
        foco = await _node_scintilla(
            client,
            contract,
            invariante,
            normalized,
            deadline=deadline,
            clock=clock,
            timeline=timeline,
            nodes_called=nodes_called,
        )
        antevisao, diagnosis = await _node_acies(
            client,
            contract,
            invariante,
            criterio,
            foco,
            normalized,
            deadline=deadline,
            clock=clock,
            timeline=timeline,
            nodes_called=nodes_called,
        )
        if antevisao < contract.anticipation_min:
            return await _encerra_cinis(
                client,
                contract,
                verdict=VERDICT_FRAGIL,
                changed_files=[],
                proof=None,
                diagnosis=diagnosis,
                rolled_back=False,
                note=f"antevisao {antevisao:.2f} abaixo do limiar {contract.anticipation_min:.2f}; pulso sem incisao",
                clock=clock,
                timeline=timeline,
                nodes_called=nodes_called,
                start=start,
            )

        # 4-5. Cauter com reparo + prova deterministica.
        working, changed_files, proof, started, early = await _executar_cauter_com_reparo(
            client,
            contract,
            invariante=invariante,
            diagnosis=diagnosis,
            foco=foco,
            originals=originals,
            normalized=normalized,
            newlines=newlines,
            touched=touched,
            deadline=deadline,
            clock=clock,
            timeline=timeline,
            nodes_called=nodes_called,
            start=start,
        )
        if early is not None:
            return early
        if proof is None:
            raise PulseError("crux", "prova ausente apos laco de reparo")
        diff_text = _diff_text(changed_files, normalized, working)

        aprova, motivo = await _node_crux(
            client,
            contract,
            invariante,
            criterio,
            proof,
            diff_text,
            started=started,
            deadline=deadline,
            clock=clock,
            timeline=timeline,
            nodes_called=nodes_called,
        )
        if aprova:
            verdict = VERDICT_SUCESSO
        else:
            verdict = VERDICT_FRAGIL
            note = f"crux vetou o diff: {motivo or 'sem motivo declarado'}"
            rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)

        # 6. CINIS -- cinza fertil, devolutorio comprimido e dissolucao.
        return await _encerra_cinis(
            client,
            contract,
            verdict=verdict,
            changed_files=_entregues(verdict, changed_files),
            proof=proof,
            diagnosis=diagnosis,
            rolled_back=rolled_back,
            note=note,
            clock=clock,
            timeline=timeline,
            nodes_called=nodes_called,
            start=start,
            error=_erro_final(verdict, note),
        )

    except PulseError as exc:
        error = str(exc)
        node = exc.node
        timeline.append({"node": node, "ms": 0.0, "erro": exc.message[:400]})
        if node not in nodes_called:
            nodes_called.append(node)
        rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)
        return await _encerra_cinis(
            client,
            contract,
            verdict=VERDICT_FALHOU,
            changed_files=[],
            proof=proof,
            diagnosis=diagnosis,
            rolled_back=rolled_back,
            note=error,
            clock=clock,
            timeline=timeline,
            nodes_called=nodes_called,
            start=start,
            error=error,
        )
    except Exception as exc:  # noqa: BLE001 -- dissolucao garantida mesmo em falha inesperada  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso
        error = f"{type(exc).__name__}: {exc}"
        timeline.append({"node": "pulso", "ms": 0.0, "erro": error[:400]})
        rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)
        return _resultado_pulso(
            verdict=VERDICT_FALHOU,
            contract_dict=contract_dict,
            devolutorio=_base_devolutorio(VERDICT_FALHOU, [], proof, rolled_back=rolled_back, note=error),
            cinza_fertil=_default_cinza(VERDICT_FALHOU, error),
            timeline=timeline,
            changed_files=[],
            rolled_back=rolled_back,
            duration_ms=round((clock() - start) * 1000.0, 1),
            budget_s=contract.budget_s,
            nodes_called=nodes_called,
            error=error,
        )
    finally:
        with contextlib.suppress(Exception):
            lock_ctx.__exit__(None, None, None)


# ---------------------------------------------------------------------------
# Pulso fluido (Sistole -> Barreira -> Diastole) sobre ancora P0 + Prefix-Forking
# ---------------------------------------------------------------------------

CruxMode = Literal["auto", "fork", "deterministic"]
PulseMode = Literal["fluid", "legacy"]

FLUID_THINKING_LEVEL = "low"
FLUID_IDA_MAX_TOKENS = 6144
FLUID_REPARO_MAX_TOKENS = FLUID_IDA_MAX_TOKENS
FLUID_VOLTA_MAX_TOKENS = FLUID_IDA_MAX_TOKENS
MICRO_PATCH_MAX_LINHAS = 30
_FLUID_TIMEOUT_S: dict[str, float] = {"phlegma": 45.0, "crux": 20.0}

_FOCO_ITEM_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "arquivo": {"type": "string"},
        "linhas": {"type": "array", "items": {"type": "integer"}},
        "simbolos": {"type": "array", "items": {"type": "string"}},
        "callers": {"type": "array", "items": {"type": "string"}},
        "testes": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["arquivo"],
    "propertyOrdering": ["arquivo", "linhas", "simbolos", "callers", "testes"],
}

_EDITS_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "edits": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "arquivo": {"type": "string"},
                    "search": {"type": "string"},
                    "replace": {"type": "string"},
                },
                "required": ["arquivo", "search", "replace"],
                "propertyOrdering": ["arquivo", "search", "replace"],
            },
        },
        "resumo": {"type": "string"},
    },
    "required": ["edits"],
    "propertyOrdering": ["edits", "resumo"],
}

_CINZA_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "tipo": {"type": "string", "enum": list(_CINZA_TIPOS)},
        "resumo": {"type": "string"},
        "conteudo": {"type": "string"},
        "arquivo_sugerido": {"type": "string"},
    },
    "required": ["tipo"],
    "propertyOrdering": ["tipo", "resumo", "conteudo", "arquivo_sugerido"],
}

_CRUX_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "aprova": {"type": "boolean"},
        "veredito_sugerido": {"type": "string"},
        "motivo": {"type": "string"},
    },
    "required": ["aprova", "motivo"],
    "propertyOrdering": ["aprova", "veredito_sugerido", "motivo"],
}

_DEVOLUTORIO_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "mudou": {"type": "array", "items": {"type": "string"}},
        "verificado": {"type": "array", "items": {"type": "string"}},
        "nao_verificado": {"type": "array", "items": {"type": "string"}},
        "resta": {"type": "array", "items": {"type": "string"}},
    },
    "propertyOrdering": ["mudou", "verificado", "nao_verificado", "resta"],
}

_V6_CINIS_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {"cinza_fertil": _CINZA_SCHEMA, "devolutorio": _DEVOLUTORIO_SCHEMA},
    "required": ["cinza_fertil", "devolutorio"],
    "propertyOrdering": ["cinza_fertil", "devolutorio"],
}

# Schema UNICO do pulso: identico em Sistole, Reparo e Diastole. E o que mantem
# generationConfig bit-a-bit estavel entre as fases (o unico delta e o turno user),
# deixando P0 elegivel ao KV cache. Cada fase preenche so os blocos que lhe
# pertencem; os required internos de cada bloco continuam intactos e a raiz nao
# exige nenhum (a validacao por fase e feita em Python).
SCHEMA_PHLEGMA_UNIFICADO: dict[str, Any] = {
    "type": "object",
    "properties": {
        "v1_phlegma": {
            "type": "object",
            "properties": {
                "invariante": {"type": "string"},
                "criterio_de_sucesso": {"type": "string"},
            },
            "required": ["invariante", "criterio_de_sucesso"],
            "propertyOrdering": ["invariante", "criterio_de_sucesso"],
        },
        "v2_scintilla": {
            "type": "object",
            "properties": {
                "foco": {"type": "array", "items": _FOCO_ITEM_SCHEMA},
                "resumo": {"type": "string"},
            },
            "required": ["foco"],
            "propertyOrdering": ["foco", "resumo"],
        },
        "v3_acies": {
            "type": "object",
            "properties": {
                "diagnostico": {"type": "string"},
                "causa_raiz": {"type": "string"},
                "edge_cases": {"type": "array", "items": {"type": "string"}},
                "invariantes": {"type": "array", "items": {"type": "string"}},
                "antevisao": {"type": "number"},
                "plano": {"type": "string"},
            },
            "required": ["causa_raiz", "antevisao", "plano"],
            "propertyOrdering": ["diagnostico", "causa_raiz", "edge_cases", "invariantes", "antevisao", "plano"],
        },
        "v4_cauter": _EDITS_SCHEMA,
        "v5_crux": _CRUX_SCHEMA,
        "v6_cinis": _V6_CINIS_SCHEMA,
        "v6_cinis_candidata": _CINZA_SCHEMA,
    },
    "required": [],
    "propertyOrdering": [
        "v1_phlegma",
        "v2_scintilla",
        "v3_acies",
        "v4_cauter",
        "v5_crux",
        "v6_cinis",
        "v6_cinis_candidata",
    ],
}


def _build_p0_anchor(contract: TargetLock, normalized: dict[str, str]) -> str:
    """Prefixo imutavel do pulso: canone das 6 lentes + Target Lock em ordem lexicografica.

    Vai em ``systemInstruction`` e precisa sair byte-a-byte identico entre Sistole, Reparo e
    Diastole: qualquer campo volatil (objetivo, prova, orcamento, timestamp, tentativa) no
    prefixo invalida o KV cache a partir do token 0.
    """
    canone = (
        "Voce e o motor do pulso fluido da Equipe Fleuma (Vermelho), ramo efemero do Coletivo "
        "MAVERICK sob o CHICO (Tier 1) e o Tier 0. Pulso unico, in-place, 10-90 s, zero daemon, "
        "zero memoria persistente. As seis lentes, na ordem causal: "
        "V1 Phlegma (contencao e contrato minimo), "
        "V2 Scintilla (foco: linhas, simbolos, callers e testes), "
        "V3 Acies (rigor: causa raiz, edge cases, invariantes e antevisao A), "
        "V4 Cauter (incisao: o MENOR diff SEARCH/REPLACE), "
        "V5 Crux (prova independente; quem corta nao pontua), "
        "V6 Cinis (dissolucao e cinza fertil). "
        "Regras: anti-Boy-Scout estrito; preserve 100% das assinaturas e interfaces; nunca "
        "toque arquivo fora do Target Lock; search unico por arquivo. Responda SOMENTE JSON "
        "valido, sem markdown, sem comentarios e sem prosa."
    )
    bloco = _files_block({rel: normalized[rel] for rel in sorted(contract.files)})
    return f"{canone}\n\n## Target Lock (imutavel durante o pulso)\n{bloco}"


def _campo_dict(data: dict[str, Any], nome: str) -> dict[str, Any]:
    valor = data.get(nome)
    return valor if isinstance(valor, dict) else {}


def _net_changed_lines(diff_text: str) -> int:
    return sum(
        1 for linha in diff_text.splitlines() if linha[:1] in {"+", "-"} and not linha.startswith(("+++", "---"))
    )


def _is_test_file(rel: str) -> bool:
    nome = Path(rel).name.lower()
    return (
        rel.lower().startswith("tests/")
        or "/tests/" in f"/{rel.lower()}/"
        or nome.startswith("test_")
        or nome.endswith("_test.py")
    )


def _assert_no_test_weakening(
    changed_files: list[str], normalized: dict[str, str], working: dict[str, str], objective: str
) -> None:
    """Guarda deterministica: arquivo de teste editado nao pode perder poder de prova."""
    justificado = any(m in objective.lower() for m in ("skip", "xfail", "remover teste", "desativar teste"))
    for rel in changed_files:
        if not _is_test_file(rel):
            continue
        antes, depois = normalized[rel], working[rel]
        assert_antes = len(re.findall(r"\bassert\b", antes))
        assert_depois = len(re.findall(r"\bassert\b", depois))
        raises_antes = antes.count("pytest.raises")
        raises_depois = depois.count("pytest.raises")
        skips_antes = len(re.findall(r"pytest\.(?:mark\.)?(?:skip|xfail)", antes))
        skips_depois = len(re.findall(r"pytest\.(?:mark\.)?(?:skip|xfail)", depois))
        if (
            assert_depois < assert_antes
            or raises_depois < raises_antes
            or (skips_depois > skips_antes and not justificado)
        ):
            raise PulseError(
                "barreira",
                f"edicao enfraquece o teste {rel}: assert {assert_antes}->{assert_depois}, "
                f"pytest.raises {raises_antes}->{raises_depois}, skip/xfail {skips_antes}->{skips_depois}",
            )


async def _chamada_fluida(
    client: Any,
    role: str,
    prompt: str,
    *,
    system: str,
    deadline: float,
    clock: Callable[[], float],
    max_tokens: int,
    schema: dict[str, Any],
    thinking_level: str,
    sticky_key: str | None = None,
    contents: list[dict[str, Any]] | None = None,
) -> Any:
    restante = deadline - clock()
    if restante <= 1.0:
        raise PulseBudgetExceeded(role, "orcamento esgotado antes da chamada fluida")
    timeout = max(1.0, min(_FLUID_TIMEOUT_S[role], restante))
    try:
        return await asyncio.wait_for(
            client.pulse(
                role,
                prompt,
                system=system,
                max_tokens=max_tokens,
                temperature=0.1,
                require_json=True,
                timeout_s=timeout,
                max_key_tries=2,
                response_schema=schema,
                thinking_level=thinking_level,
                sticky_key=sticky_key,
                contents=contents,
            ),
            timeout=timeout + 0.75,
        )
    except TimeoutError as exc:
        raise PulseBudgetExceeded(role, f"timeout de {timeout:.1f}s na chamada fluida") from exc


def _validar_sistole_ida(
    data_ida: dict[str, Any],
    invariante: str,
    criterio: str,
    foco: list[Any],
    antevisao: float,
    edits: list[Any],
    contract: TargetLock,
) -> str | None:
    faltando = [
        nome
        for nome in ("v1_phlegma", "v2_scintilla", "v3_acies", "v4_cauter", "v6_cinis_candidata")
        if not _campo_dict(data_ida, nome)
    ]
    if faltando:
        return f"sistole omitiu bloco(s) obrigatorio(s): {', '.join(faltando)}"
    if not invariante or not criterio:
        return "sistole sem invariante ou criterio de sucesso"
    for item in foco:
        if (
            isinstance(item, dict)
            and item.get("arquivo")
            and str(item["arquivo"]).replace("\\", "/") not in contract.files
        ):
            return f"foco fora do Target Lock: {item['arquivo']}"
    if not 0.0 <= antevisao <= 1.0:
        return f"antevisao invalida na sistole: {antevisao}"
    if antevisao < contract.anticipation_min:
        return f"antevisao {antevisao:.2f} abaixo do limiar {contract.anticipation_min:.2f}; pulso sem incisao"
    if not edits:
        return "sistole sem edits; pulso sem incisao"
    return None


async def _executar_reparos_fluidos(
    client: Any,
    contract: TargetLock,
    *,
    prompt_ida: str,
    resp_ida: Any,
    p0: str,
    invariante: str,
    normalized: dict[str, str],
    working: dict[str, str],
    newlines: dict[str, str],
    touched: list[str],
    changed_files: list[str],
    proof: dict[str, Any],
    deadline: float,
    clock: Callable[[], float],
    thinking_level: str,
    sticky: str | None,
    timeline: list[dict[str, Any]],
) -> tuple[dict[str, Any], list[str], int]:
    reparos = 0
    while not _prova_ok(proof) and reparos < MAX_REPAROS_CAUTER:
        reparos += 1
        prompt_reparo = (
            "FASE=REPARO\n"
            "A prova deterministica FALHOU depois da incisao. O conteudo abaixo e o estado "
            "ATUAL em disco (pos-incisao): emita SEARCH/REPLACE sobre ELE, sem reverter a "
            "tentativa anterior, salvo se o search nao existir.\n"
            "Preencha SOMENTE o bloco v4_cauter e omita os demais campos do schema.\n"
            f"Objetivo: {contract.objective}\n"
            f"Invariante: {invariante}\n"
            f"{_proof_summary(proof)}\n"
            f"stdout (cauda): {str(proof.get('stdout_tail') or '')[-1200:]}\n"
            f"stderr (cauda): {str(proof.get('stderr_tail') or '')[-600:]}\n\n"
            f"{_files_block({rel: working[rel] for rel in contract.files})}"
        )
        contents: list[dict[str, Any]] | None = None
        if resp_ida.tier == "gemini" and resp_ida.raw_parts:
            contents = [
                {"role": "user", "parts": [{"text": prompt_ida}]},
                {"role": "model", "parts": resp_ida.raw_parts},
                {"role": "user", "parts": [{"text": prompt_reparo}]},
            ]
        started = clock()
        resp_reparo = await _chamada_fluida(
            client,
            "phlegma",
            prompt_reparo,
            system=p0,
            deadline=deadline,
            clock=clock,
            max_tokens=FLUID_REPARO_MAX_TOKENS,
            schema=SCHEMA_PHLEGMA_UNIFICADO,
            thinking_level=thinking_level,
            sticky_key=sticky,
            contents=contents,
        )
        data_reparo = _extract_json(resp_reparo.text, "phlegma")
        v4r = _campo_dict(data_reparo, "v4_cauter")
        raw_edits_r = v4r.get("edits")
        edits_r: list[Any] = raw_edits_r if isinstance(raw_edits_r, list) else []
        entrada_rep = _trace(
            "phlegma:reparo",
            started,
            clock,
            response=resp_reparo,
            resumo=f"{len(edits_r)} edit(s); multi_turn={bool(contents)}",
        )
        entrada_rep["http_calls"] = 1
        timeline.append(entrada_rep)
        if not edits_r:
            break
        _aplica_edits(edits_r, working)
        changed_files = [rel for rel in contract.files if working[rel] != normalized[rel]]
        _assert_no_test_weakening(changed_files, normalized, working, contract.objective)
        _grava_edits(contract, normalized, working, newlines, touched, changed_files)
        started = clock()
        restante = max(1.0, deadline - clock())
        proof = await _run_proof(contract.proof_argv, contract.repo_root, min(restante, 60.0))
        timeline.append(
            {
                "node": "crux:prova_reparo",
                "ms": round((clock() - started) * 1000.0, 1),
                "resumo": _proof_summary(proof),
                "http_calls": 0,
            }
        )
    return proof, changed_files, reparos


def _eh_via_seca(crux_mode: CruxMode, reparos: int, changed_files: list[str], diff_text: str) -> bool:
    if crux_mode == "deterministic":
        return True
    teste_tocado = any(_is_test_file(rel) for rel in changed_files)
    return (
        crux_mode == "auto"
        and reparos == 0
        and not teste_tocado
        and len(changed_files) == 1
        and _net_changed_lines(diff_text) <= MICRO_PATCH_MAX_LINHAS
    )


async def _executar_diastole_fluida(
    client: Any,
    contract: TargetLock,
    *,
    p0: str,
    invariante: str,
    criterio: str,
    v6_candidata: dict[str, Any],
    originals: dict[str, str],
    touched: list[str],
    changed_files: list[str],
    diff_text: str,
    proof: dict[str, Any],
    reparos: int,
    deadline: float,
    clock: Callable[[], float],
    crux_mode: CruxMode,
    thinking_level: str,
    sticky: str | None,
    timeline: list[dict[str, Any]],
    nodes_called: list[str],
    fecha: Callable[..., PulseResult],
) -> tuple[PulseResult, bool]:
    if _eh_via_seca(crux_mode, reparos, changed_files, diff_text):
        timeline.append(
            {
                "node": "crux:via_seca",
                "ms": 0.0,
                "resumo": "micro-patch limpo; 0 chamada extra",
                "http_calls": 0,
                "crux_mode": crux_mode,
            }
        )
        cinza = _cinza_da_resposta({"cinza_fertil": v6_candidata}, VERDICT_SUCESSO, "")
        return fecha(VERDICT_SUCESSO, note="via seca (deterministica)", cinza=cinza, prova=proof), False

    prompt_volta = (
        "FASE=VOLTA\n"
        f"Objetivo: {contract.objective}\n"
        f"Invariante: {invariante}\n"
        f"Criterio: {criterio}\n"
        f"{_proof_summary(proof)}\n"
        f"stdout (cauda): {str(proof.get('stdout_tail') or '')[-1200:]}\n"
        f"stderr (cauda): {str(proof.get('stderr_tail') or '')[-600:]}\n"
        "Preencha SOMENTE os blocos v5_crux e v6_cinis e omita os demais campos do schema.\n\n"
        f"DIFF:\n{diff_text}"
    )
    started = clock()
    resp_volta = await _chamada_fluida(
        client,
        "crux",
        prompt_volta,
        system=p0,
        deadline=deadline,
        clock=clock,
        max_tokens=FLUID_VOLTA_MAX_TOKENS,
        schema=SCHEMA_PHLEGMA_UNIFICADO,
        thinking_level=thinking_level,
        sticky_key=sticky,
    )
    nodes_called.append("crux")
    entrada_volta = _trace(
        "phlegma:volta",
        started,
        clock,
        response=resp_volta,
        resumo="bifurcacao limpa a partir de P0 (sem historico de Cauter)",
    )
    entrada_volta.update({"http_calls": 1, "crux_mode": crux_mode})
    timeline.append(entrada_volta)
    data_volta = _extract_json(resp_volta.text, "crux")
    v5 = _campo_dict(data_volta, "v5_crux")
    v6 = _campo_dict(data_volta, "v6_cinis")
    if not v5 or not v6:
        note = "diastole omitiu v5_crux ou v6_cinis"
        rolled_back = _reverte(originals, contract.repo_root, touched, False)
        return (
            fecha(
                VERDICT_FRAGIL,
                note=note,
                cinza=_default_cinza(VERDICT_FRAGIL, note),
                prova=proof,
                rolled_back_override=rolled_back,
            ),
            rolled_back,
        )
    if not bool(v5.get("aprova")):
        motivo = str(v5.get("motivo", ""))[:600] or "sem motivo declarado"
        note = f"crux vetou o diff: {motivo}"
        rolled_back = _reverte(originals, contract.repo_root, touched, False)
        return (
            fecha(
                VERDICT_FRAGIL,
                note=note,
                cinza=_default_cinza(VERDICT_FRAGIL, note),
                prova=proof,
                rolled_back_override=rolled_back,
            ),
            rolled_back,
        )
    raw_dev = v6.get("devolutorio")
    dev_raw: dict[str, Any] = raw_dev if isinstance(raw_dev, dict) else {}
    devolutorio = _merge_devolutorio(
        _base_devolutorio(VERDICT_SUCESSO, changed_files, proof, rolled_back=False), dev_raw
    )
    cinza = _cinza_da_resposta(v6, VERDICT_SUCESSO, "")
    return fecha(VERDICT_SUCESSO, note="volta aprovada", cinza=cinza, devolutorio=devolutorio, prova=proof), False


async def _run_pulse_fluid(
    contract: TargetLock,
    client: Any,
    *,
    clock: Callable[[], float],
    crux_mode: CruxMode = "auto",
    thinking_level: str = FLUID_THINKING_LEVEL,
) -> PulseResult:
    """Sistole (1 chamada) -> barreira fisica local -> Diastole (0 ou 1 chamada sobre P0)."""
    start = clock()
    deadline = start + contract.budget_s
    contract_dict = contract.to_dict()
    timeline: list[dict[str, Any]] = []
    nodes_called: list[str] = []
    originals: dict[str, str] = {}
    normalized: dict[str, str] = {}
    newlines: dict[str, str] = {}
    touched: list[str] = []
    working: dict[str, str] = {}
    changed_files: list[str] = []
    rolled_back = False
    proof: dict[str, Any] | None = None

    def _fecha(
        verdict: str,
        *,
        note: str = "",
        cinza: dict[str, Any] | None = None,
        devolutorio: dict[str, list[str]] | None = None,
        erro: str | None = None,
        prova: dict[str, Any] | None = None,
        rolled_back_override: bool | None = None,
    ) -> PulseResult:
        efetivo_rb = rolled_back if rolled_back_override is None else rolled_back_override
        timeline.append({"node": "cinis:deterministico", "ms": 0.0, "resumo": note or verdict, "http_calls": 0})
        return _resultado_pulso(
            verdict=verdict,
            contract_dict=contract_dict,
            devolutorio=devolutorio or _base_devolutorio(verdict, [], prova, rolled_back=efetivo_rb, note=note),
            cinza_fertil=cinza or _default_cinza(verdict, note),
            timeline=timeline,
            changed_files=_entregues(verdict, changed_files),
            rolled_back=efetivo_rb,
            duration_ms=round((clock() - start) * 1000.0, 1),
            budget_s=contract.budget_s,
            nodes_called=nodes_called,
            error=erro,
        )

    try:
        lock_ctx: Any = _pulse_lock(contract.repo_root)
        lock_ctx.__enter__()
    except PulseBusyError as exc:
        timeline.append({"node": "phlegma", "ms": 0.0, "resumo": "pulso recusado: lock ocupado"})
        return _resultado_lock_ocupado(contract, contract_dict, timeline, nodes_called, clock, start, exc)

    try:
        _carrega_originais(contract, originals, normalized, newlines)
        working = dict(normalized)
        p0 = _build_p0_anchor(contract, normalized)

        # --- SISTOLE: uma chamada HTTP com V1 -> V2 -> V3 -> V4 + V6 candidata ---
        prompt_ida = (
            "FASE=IDA\n"
            f"Objetivo: {contract.objective}\n"
            f"Prova: {' '.join(contract.proof_argv)}\n"
            f"Antevisao minima: {contract.anticipation_min:.2f}\n"
            "Execute as lentes V1 -> V2 -> V3 -> V4 e entregue a V6 candidata no MESMO JSON.\n"
            "Preencha SOMENTE os blocos desta fase (v1_phlegma, v2_scintilla, v3_acies, "
            "v4_cauter, v6_cinis_candidata) e omita os demais campos do schema."
        )
        started = clock()
        resp_ida = await _chamada_fluida(
            client,
            "phlegma",
            prompt_ida,
            system=p0,
            deadline=deadline,
            clock=clock,
            max_tokens=FLUID_IDA_MAX_TOKENS,
            schema=SCHEMA_PHLEGMA_UNIFICADO,
            thinking_level=thinking_level,
        )
        nodes_called.append("phlegma")
        sticky: str | None = resp_ida.key_sha8 or None
        data_ida = _extract_json(resp_ida.text, "phlegma")
        v1 = _campo_dict(data_ida, "v1_phlegma")
        v2 = _campo_dict(data_ida, "v2_scintilla")
        v3 = _campo_dict(data_ida, "v3_acies")
        v4 = _campo_dict(data_ida, "v4_cauter")
        v6_candidata = _campo_dict(data_ida, "v6_cinis_candidata")
        invariante = str(v1.get("invariante", "")).strip()
        criterio = str(v1.get("criterio_de_sucesso", "")).strip()
        raw_foco = v2.get("foco")
        foco: list[Any] = raw_foco if isinstance(raw_foco, list) else []
        raw_edits = v4.get("edits")
        edits: list[Any] = raw_edits if isinstance(raw_edits, list) else []
        raw_antevisao = v3.get("antevisao")
        try:
            antevisao = float(raw_antevisao) if isinstance(raw_antevisao, (int, float, str)) else -1.0
        except ValueError:
            antevisao = -1.0
        entrada_ida = _trace(
            "phlegma:ida",
            started,
            clock,
            response=resp_ida,
            resumo=f"A={antevisao:.2f}; {len(foco)} coordenada(s); {len(edits)} edit(s)",
        )
        entrada_ida.update({"http_calls": 1, "lentes": ["V1", "V2", "V3", "V4", "V6"]})
        timeline.append(entrada_ida)

        erro_ida = _validar_sistole_ida(data_ida, invariante, criterio, foco, antevisao, edits, contract)
        if erro_ida:
            return _fecha(VERDICT_FRAGIL, note=erro_ida)

        # --- BARREIRA FISICA LOCAL (zero LLM) ---
        _aplica_edits(edits, working)
        changed_files = [rel for rel in contract.files if working[rel] != normalized[rel]]
        if not changed_files:
            return _fecha(VERDICT_FRAGIL, note="edits da sistole nao mudaram nenhum arquivo")
        _assert_no_test_weakening(changed_files, normalized, working, contract.objective)
        _grava_edits(contract, normalized, working, newlines, touched, changed_files)

        started = clock()
        restante = max(1.0, deadline - clock())
        proof = await _run_proof(contract.proof_argv, contract.repo_root, min(restante, 60.0))
        timeline.append(
            {
                "node": "crux:prova_deterministica",
                "ms": round((clock() - started) * 1000.0, 1),
                "resumo": _proof_summary(proof),
                "http_calls": 0,
            }
        )

        # --- RAMO REPARO ---
        proof, changed_files, reparos = await _executar_reparos_fluidos(
            client,
            contract,
            prompt_ida=prompt_ida,
            resp_ida=resp_ida,
            p0=p0,
            invariante=invariante,
            normalized=normalized,
            working=working,
            newlines=newlines,
            touched=touched,
            changed_files=changed_files,
            proof=proof,
            deadline=deadline,
            clock=clock,
            thinking_level=thinking_level,
            sticky=sticky,
            timeline=timeline,
        )
        if not _prova_ok(proof):
            tentado = _diff_text(changed_files, normalized, working)
            note = f"{_proof_summary(proof)}; diff tentado: {tentado[:400]}"
            rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)
            return _fecha(VERDICT_FALHOU, note=note, erro=note, prova=proof)

        # --- DIASTOLE ---
        diff_text = _diff_text(changed_files, normalized, working)
        resultado, rolled_back = await _executar_diastole_fluida(
            client,
            contract,
            p0=p0,
            invariante=invariante,
            criterio=criterio,
            v6_candidata=v6_candidata,
            originals=originals,
            touched=touched,
            changed_files=changed_files,
            diff_text=diff_text,
            proof=proof,
            reparos=reparos,
            deadline=deadline,
            clock=clock,
            crux_mode=crux_mode,
            thinking_level=thinking_level,
            sticky=sticky,
            timeline=timeline,
            nodes_called=nodes_called,
            fecha=_fecha,
        )
        return resultado

    except PulseError as exc:
        timeline.append({"node": exc.node, "ms": 0.0, "erro": exc.message[:400]})
        if exc.node not in nodes_called:
            nodes_called.append(exc.node)
        rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)
        return _fecha(VERDICT_FALHOU, note=str(exc), erro=str(exc), prova=proof)
    except Exception as exc:  # noqa: BLE001 -- fechamento deterministico garantido mesmo em falha inesperada
        error = f"{type(exc).__name__}: {exc}"
        timeline.append({"node": "pulso", "ms": 0.0, "erro": error[:400]})
        rolled_back = _reverte(originals, contract.repo_root, touched, rolled_back)
        return _fecha(VERDICT_FALHOU, note=error, erro=error, prova=proof)
    finally:
        with contextlib.suppress(Exception):
            lock_ctx.__exit__(None, None, None)


async def run_pulse(
    contract: TargetLock,
    client: Any,
    *,
    clock: Callable[[], float] = time.monotonic,
    mode: PulseMode = "fluid",
    crux_mode: CruxMode = "auto",
    thinking_level: str = FLUID_THINKING_LEVEL,
) -> PulseResult:
    """Pulso Fleuma: fluido (Sistole/Diastole + Prefix-Forking) ou legado (6 nos)."""
    if mode == "legacy":
        return await _run_pulse_legacy(contract, client, clock=clock)
    return await _run_pulse_fluid(contract, client, clock=clock, crux_mode=crux_mode, thinking_level=thinking_level)
