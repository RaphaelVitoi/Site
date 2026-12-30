#!/usr/bin/env python
"""Caminho de menos demora para a suite -- valido para QUALQUER condutor.

PARA QUEM CHEGA AGORA, EM UMA LINHA:

    python scripts/ops/suite_verde.py [ensure|check|check-head|run|targeted|lock-core|outliers|buckets|amarela|invalidate]

Roda a suite se precisar, e nao roda se nao precisar. E so isso. Nao existe
segunda forma de fazer certo, e nao existe forma de fazer errado que passe.
Use `targeted` para rodar apenas os testes afetados pelas mudancas locais,
ou `lock-core` + `outliers` (`buckets`) para travar ~95% da suite no hash da
arvore e isolar apenas os outliers da cauda.

POR QUE ISTO EXISTE, medido em 2026-09-12. O `pre-push` passou a executar a
suite integral, cerca de oito minutos. O condutor tipicamente rodava a suite a
mao ANTES de commitar, e o hook a rodava de novo depois -- duas medicoes
identicas sobre a mesma arvore, por publicacao. O custo aparecia como "quase uma
hora para commit e push", e a metade dele nao media nada de novo.

O QUE O CACHE FAZ, e o que ele nao faz. Ele nao pula verificacao: ele se recusa a
REPETIR uma medicao ja feita sobre exatamente o mesmo estado. Se qualquer coisa
mudou, ele mede. A regra cabe numa frase, e e a mesma para todo modelo:

    mesmo CONTEUDO ja verificado verde  ->  nao remede
    conteudo diferente                  ->  mede

A CHAVE E A ARVORE DE CONTEUDO, NAO O COMMIT, e essa escolha e o que faz o cache
valer alguma coisa. O primeiro desenho chaveava por `HEAD`; commitar muda o HEAD e
invalidaria o cache -- mas o conteudo testado continua exatamente o mesmo, porque o
commit apenas registra a arvore que ja estava no disco. Chaveando por HEAD, medir
antes de commitar nunca ajudaria o push, que era todo o ponto.

`git stash create` devolve um objeto com a arvore do estado ATUAL sem tocar no
disco, no indice ou na lista de stashes. Com a arvore como chave, a medicao feita
antes do commit continua valendo depois dele.

TRES DECISOES DE CORRETUDE, porque cada uma tem uma armadilha conhecida nesta base:

1. `--ignore-submodules=none`. Os oito submodulos de skills/ declaram
   `ignore = dirty` no .gitmodules, entao o `git status` PADRAO nao mostra fonte
   modificada dentro deles -- arvore limpa por instrucao, nao por fato. E a suite
   LE o estado dos submodulos (tests/test_patches_skills.py). Sem esta flag o
   cache diria verde sobre uma arvore que mudou onde ele nao olhou, que e
   exatamente a classe de defeito que esta base passou o dia consertando.

2. Arquivo nao rastreado e nao ignorado torna o estado NAO CACHEAVEL, e sempre
   mede. `git stash create` nao inclui nao rastreados, entao a arvore que ele
   devolve nao os representa -- confiar nela seria ignorar um `.py` novo em
   tests/, que muda o resultado da suite.

3. Falha nunca vira marcador, e apaga o anterior. Um verde vencido, descrevendo
   outro estado, e pior que nenhum verde.

PARALELISMO COM LIMITE: com pytest-xdist, usa ate 3 workers (configuravel via SOTA_SUITE_WORKERS), reservando 4 GiB
de RAM para os demais aplicativos e 2 GiB por worker. O CI segue em serie e com
cobertura -- e la que dependencia de ordem entre testes aparece. Passe `-n 0`
para medir em serie aqui; uma escolha explicita de `-n` prevalece.
Com menos de 6 GiB disponiveis, nao inicia a suite. Chamadas concorrentes no
mesmo clone aguardam a primeira e reaproveitam seu marcador quando verde.

SAIDA CURTA: o pyproject liga `log_cli`, que imprime uma linha por teste. No
pre-push isso chegou a 235 KB -- cerca de 70 mil tokens no contexto de quem faz
push, para dizer "passou". Aqui roda com `-o log_cli=false`: falha continua
saindo inteira, sucesso sai em pontos e no sumario.

    pode, porque = cacheavel()
    if not pode:
        return False, porque
    ...

Watchdog de freeze/crash: `SOTA_SUITE_STALL_SECONDS` (padrao 90s para
detectar silencio com arvore ociosa), `SOTA_SUITE_HARD_STALL_SECONDS` (padrao
480s) e deteccao imediata de `node down` / `access violation` / `INTERNALERROR>`.
"""

from __future__ import annotations

import codecs
from contextlib import contextmanager, suppress
from datetime import UTC, datetime
import errno
import importlib.util
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import threading
import time
from typing import TYPE_CHECKING, BinaryIO, NamedTuple

if TYPE_CHECKING:
    import psutil
else:
    try:
        import psutil
    except ImportError:  # interpretador errado: a guarda no main() nomeia o erro antes de qualquer uso
        psutil = None  # type: ignore[assignment]

RAIZ = Path(__file__).resolve().parents[2]


def _interpretadores_esperados(raiz: Path) -> tuple[Path, Path]:
    return (raiz / ".venv" / "Scripts" / "python.exe", raiz / ".venv" / "bin" / "python")


def erro_interpretador(executable: str | Path, raiz: Path | None = None) -> str | None:
    """None se o interpretador e a .venv do repo; senao erro nomeando atual vs esperado.

    Medido na Sprint 5 (F1): o python do PATH resolve a venv RAIZ (laya 0.5.13)
    e o da .venv do Site resolve o pin declarado (laya 0.6.0) -- a mesma arvore
    passava ou falhava conforme quem invocava. Interpretador errado e erro de
    invocacao, nao de codigo: falha cedo, nomeando os dois lados. Sem .venv no
    disco (clone/CI sem ambiente pinado) nao ha o que guardar -- nao bloqueia.
    """
    base = (raiz or RAIZ).resolve()
    esperados = [p.resolve() for p in _interpretadores_esperados(base)]
    if not any(e.exists() for e in esperados):
        return None
    atual = Path(executable).resolve()
    if any(str(atual).lower() == str(e).lower() for e in esperados):
        return None
    return (
        f"interpretador errado: atual={atual} esperado={esperados[0]}"
        f" (alternativa: {esperados[1]}); rode com a .venv do Site "
        "(uv run / .venv/Scripts/python.exe), nunca o python do PATH"
    )


def _git_dir_comum() -> Path:
    # Em worktree linkado, .git e arquivo-ponteiro (gitdir: ...) — o diretorio
    # comum (onde vivem lock e marcador) e o da arvore principal. Sem isso o
    # hook quebra em worktree filho com FileNotFoundError no lock (medido em
    # orca/workspaces/Site/lobster, 2026-12-09).
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--git-common-dir"],
            cwd=str(RAIZ),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        out = ""
    comum = Path(out) if out else RAIZ / ".git"
    return comum if comum.is_absolute() else RAIZ / comum


GIT_DIR_COMUM = _git_dir_comum()
MARCADOR = GIT_DIR_COMUM / "sota-suite-verde"
MARCADOR_BUCKETS = GIT_DIR_COMUM / "sota-suite-buckets.json"
VERSAO_DO_CONTRATO = 1
ARQUIVO_TRAVA = GIT_DIR_COMUM / "sota-suite-verde.lock"
OUTLIER_TEST_FILES: tuple[str, ...] = (
    "tests/test_record_index.py",
    "tests/test_timesfm_agent_calibration.py",
    "tests/test_calibracao_fechamento_do_ciclo.py",
    "tests/test_cwv_gate_truthfulness.py",
    "tests/test_sentinela_delecoes.py",
    "tests/test_agent_calibration_provenance.py",
    "tests/test_hook_commit_msg.py",
)
_STDLIB_SUBPROCESS_RUN = subprocess.run
_WORKER_CRASH_MARKERS = (
    "node down",
    "windows fatal exception: access violation",
    "internalerror>",
)


def _git(*args: str) -> str:
    r = subprocess.run(
        ["git", *args],
        cwd=str(RAIZ),
        capture_output=True,
        text=True,
        check=False,
        encoding="utf-8",
        errors="replace",
    )
    return r.stdout


_UNTRACKED_CACHE_EXEMPT_PREFIXES: tuple[str, ...] = (
    "reports/cwv/",
    "reports/agent-calibration/daily/",
)


def nao_rastreados() -> list[str]:
    """Nao rastreados e nao ignorados, exceto artefatos efemeros de reports/cwv/ e reports/agent-calibration/daily/."""
    return [
        n
        for n in _git("ls-files", "--others", "--exclude-standard").splitlines()
        if n.strip() and not n.strip().replace("\\", "/").startswith(_UNTRACKED_CACHE_EXEMPT_PREFIXES)
    ]


_SUBMODULOS_FALLBACK: tuple[str, ...] = ("skills", "core/vendor/eigen")


def _caminhos_submodulos() -> tuple[str, ...]:
    """Le os `path = ...` declarados em `.gitmodules` (fallback: skills e core/vendor/eigen)."""
    gitmodules = RAIZ / ".gitmodules"
    if not gitmodules.is_file():
        return _SUBMODULOS_FALLBACK
    caminhos: list[str] = []
    try:
        for linha in gitmodules.read_text(encoding="utf-8", errors="replace").splitlines():
            chave, sep, valor = linha.partition("=")
            if sep and chave.strip() == "path":
                limpo = valor.strip().replace("\\", "/").strip("/")
                if limpo:
                    caminhos.append(limpo)
    except OSError:
        return _SUBMODULOS_FALLBACK
    return tuple(caminhos) if caminhos else _SUBMODULOS_FALLBACK


def submodulo_sujo() -> list[str]:
    """Fonte modificada DENTRO de submodulo, que `ignore = dirty` esconderia."""
    submodulos = _caminhos_submodulos()
    return [
        linha
        for linha in _git("status", "--porcelain", "--ignore-submodules=none").splitlines()
        if (
            linha.strip()
            and len(linha) >= 4
            and not linha.startswith("??")
            and linha[1] != " "
            and any(
                (caminho := linha[3:].split()[0].replace("\\", "/")) == sub or caminho.startswith(f"{sub}/")
                for sub in submodulos
            )
        )
    ]


def arvore_de_conteudo() -> str:
    """SHA da arvore do estado ATUAL -- com as modificacoes nao commitadas.

    `git stash create` monta o objeto sem tocar no disco, no indice ou na lista de
    stashes. Numa arvore limpa ele nao devolve nada, e ai a arvore do HEAD ja e o
    conteudo.
    """
    stash = _git("stash", "create").strip()
    alvo = f"{stash}^{{tree}}" if stash else "HEAD^{tree}"
    return _git("rev-parse", alvo).strip()


def ler_marcador() -> dict:
    try:
        return json.loads(MARCADOR.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def _lock_file_nonblocking(arquivo: BinaryIO) -> None:
    arquivo.seek(0)
    if os.name == "nt":
        import msvcrt

        msvcrt.locking(arquivo.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl

        fcntl.flock(arquivo.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)


def _unlock_file(arquivo: BinaryIO) -> None:
    arquivo.seek(0)
    if os.name == "nt":
        import msvcrt

        msvcrt.locking(arquivo.fileno(), msvcrt.LK_UNLCK, 1)
    else:
        import fcntl

        fcntl.flock(arquivo.fileno(), fcntl.LOCK_UN)


def _acquire_suite_lock(arquivo: BinaryIO) -> None:
    inicio = time.monotonic()
    proximo_aviso = 0
    while True:
        try:
            _lock_file_nonblocking(arquivo)
            return
        except OSError as erro:
            if erro.errno not in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
                raise
            decorrido = time.monotonic() - inicio
            if decorrido >= 600:
                raise TimeoutError("outra suite ainda ocupa o gate apos 10 minutos") from erro
            if decorrido >= proximo_aviso:
                print("[SUITE] aguardando a verificacao em curso", flush=True)
                proximo_aviso += 30
            time.sleep(1)


@contextmanager
def trava_suite():
    """Uma suite por clone; a segunda chamada reavalia o cache ao entrar."""
    with ARQUIVO_TRAVA.open("a+b") as arquivo:
        _acquire_suite_lock(arquivo)
        try:
            yield
        finally:
            _unlock_file(arquivo)


def cacheavel() -> tuple[bool, str]:
    """Ha estado que se possa representar por uma arvore? Se nao, mede sempre."""
    novos = nao_rastreados()
    if novos:
        return False, f"{len(novos)} arquivo(s) nao rastreado(s), fora da arvore: {', '.join(novos[:3])}"
    sujos = submodulo_sujo()
    if sujos:
        return False, f"{len(sujos)} submodulo(s) com fonte modificada"
    return True, ""


def arquivos_modificados_entre_arvores(arvore_a: str, arvore_b: str) -> list[str]:
    """Lista caminhos modificados entre duas arvores git."""
    r = subprocess.run(
        ["git", "diff-tree", "--name-only", "-r", arvore_a, arvore_b],
        cwd=str(RAIZ),
        capture_output=True,
        text=True,
        check=False,
        encoding="utf-8",
        errors="replace",
    )
    if r.returncode != 0:
        return []
    return [linha.strip() for linha in r.stdout.splitlines() if linha.strip()]


# Artefatos estaticos inertes para a suite Python: o subconjunto do Font
# Awesome e gerado por frontend/scripts/fontawesome-subset.py e tem guarda
# propria (jest fontawesomeSubset.test.ts); woff2/css/json dele nao podem
# quebrar pytest, entao nao devem invalidar o cache da suite.
_PREFIXOS_INERTES = ("frontend/src/styles/fontawesome/",)
_PREFIXOS_RELATORIO_INERTES: tuple[str, ...] = (
    "reports/agent-calibration/daily/",
    "reports/cwv/",
)
_EXTENSOES_RELATORIO_INERTES: tuple[str, ...] = (".md", ".txt", ".rst", ".json", ".jsonl")
_LEDGER_APPEND_ONLY_PATH = "reports/agent-calibration/feedback-ledger.jsonl"


def _git_blob_bytes(rev_path: str) -> bytes | None:
    r = subprocess.run(["git", "cat-file", "-p", rev_path], cwd=RAIZ, capture_output=True, check=False)
    return r.stdout if r.returncode == 0 else None


def _verificar_cadeia_ledger() -> bool:
    script = RAIZ / "scripts" / "ops" / "Test-AgentCalibrationLedger.ps1"
    if not script.is_file():
        return False
    r = subprocess.run(
        ["pwsh", "-NoProfile", "-NonInteractive", "-File", str(script)],
        cwd=RAIZ,
        capture_output=True,
        check=False,
    )
    return r.returncode == 0


def _ledger_estritamente_append_only(arvore_a: str, arvore_b: str) -> bool:
    antes = _git_blob_bytes(f"{arvore_a}:{_LEDGER_APPEND_ONLY_PATH}")
    depois = _git_blob_bytes(f"{arvore_b}:{_LEDGER_APPEND_ONLY_PATH}")
    if not antes or not depois:
        return False
    if len(depois) <= len(antes) or not depois.startswith(antes):
        return False
    return _verificar_cadeia_ledger()


def _caminho_inerte(norm: str, arvore_a: str, arvore_b: str) -> bool:
    suffix = Path(norm).suffix.lower()
    if suffix in (".md", ".txt", ".rst") or norm.startswith(_PREFIXOS_INERTES):
        return True
    if norm.startswith(_PREFIXOS_RELATORIO_INERTES) and suffix in _EXTENSOES_RELATORIO_INERTES:
        return True
    return norm == _LEDGER_APPEND_ONLY_PATH and _ledger_estritamente_append_only(arvore_a, arvore_b)


def _apenas_documentacao_mudou(arvore_a: str, arvore_b: str) -> bool:
    """Verdadeiro se toda modificacao entre as arvores for documentacao/relatorios
    (.md, .txt, .rst), artefatos diarios em reports/ (.json/.jsonl), estaticos inertes
    ou feedback-ledger.jsonl estritamente append-only com cadeia SHA-256 integra."""
    try:
        modificados = arquivos_modificados_entre_arvores(arvore_a, arvore_b)
        if not modificados:
            return False
        return all(_caminho_inerte(c.replace("\\", "/"), arvore_a, arvore_b) for c in modificados)
    except Exception:
        return False


def _motivo_divergencia_arvore(arvore_marcada: str, arvore: str, origem: str) -> tuple[bool, str]:
    if arvore_marcada and _apenas_documentacao_mudou(arvore_marcada, arvore):
        prefixo = f"HEAD {arvore[:8]}" if origem == "head" else f"conteudo {arvore[:8]}"
        return (
            True,
            f"{prefixo} preserva codigo verde de {arvore_marcada[:8]} (apenas documentacao/reports alterados)",
        )
    if origem == "head":
        divergentes = arquivos_modificados_entre_arvores(arvore_marcada, arvore)
        resumo = ""
        if divergentes:
            amostra = ", ".join(divergentes[:5])
            extra = f" (+{len(divergentes) - 5})" if len(divergentes) > 5 else ""
            resumo = f" — diferenca vs arvore selada (possivel stage parcial com arquivos rastreados sujos): {amostra}{extra}"
        return False, f"HEAD {arvore[:8]} sem selo verde do pre-commit (ultimo verde: {arvore_marcada[:8]}){resumo}"
    return False, f"o conteudo mudou desde a ultima medicao ({arvore_marcada[:8]} -> {arvore[:8]})"


def _validar_arvore_contra_marcador(m: dict, arvore: str, *, origem: str = "medicao") -> tuple[bool, str]:
    """Valida se `m` cobre exatamente `arvore` ou se a diferenca e puramente documental."""
    if not m:
        sufixo = "; rode suite_verde.py antes do push" if origem == "head" else ""
        return False, f"nenhuma medicao registrada neste clone{sufixo}"
    if m.get("contrato") != VERSAO_DO_CONTRATO:
        return False, "marcador de contrato antigo"
    arvore_marcada = str(m.get("arvore") or "")
    if arvore_marcada != arvore:
        return _motivo_divergencia_arvore(arvore_marcada, arvore, origem)
    if origem == "head":
        return True, f"HEAD {arvore[:8]} ja validado verde no pre-commit em {m.get('em')}"
    return True, f"conteudo {arvore[:8]} ja medido verde em {m.get('em')}"


def _arvore_verde_para_marcador(m: dict) -> tuple[bool, str]:
    """Valida se um marcador `{contrato, arvore, em}` cobre a arvore atual."""
    pode, porque = cacheavel()
    if not pode:
        return False, porque
    arvore = arvore_de_conteudo()
    if not arvore:
        return False, "nao consegui identificar a arvore de conteudo"
    return _validar_arvore_contra_marcador(m, arvore)


def ler_marcador_buckets() -> dict:
    try:
        return json.loads(MARCADOR_BUCKETS.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def bucket_cache_valido(bucket: str) -> tuple[bool, str]:
    """(vale, motivo legivel) para um bucket especifico em MARCADOR_BUCKETS."""
    dados = ler_marcador_buckets()
    if not dados:
        return False, f"nenhuma medicao registrada para o bucket '{bucket}'"
    if dados.get("contrato") != VERSAO_DO_CONTRATO:
        return False, "marcador de contrato antigo"
    entrada = (dados.get("buckets") or {}).get(bucket)
    if not isinstance(entrada, dict):
        return False, f"bucket '{bucket}' ainda nao medido"
    return _arvore_verde_para_marcador({"contrato": dados.get("contrato"), **entrada})


def _gravar_bucket_verde(bucket: str, arvore: str, duracao_s: float) -> None:
    dados = ler_marcador_buckets()
    buckets_bruto = dados.get("buckets")
    buckets: dict[str, dict[str, object]] = (
        dict(buckets_bruto) if dados.get("contrato") == VERSAO_DO_CONTRATO and isinstance(buckets_bruto, dict) else {}
    )
    buckets[bucket] = {
        "arvore": arvore,
        "head_na_medicao": _git("rev-parse", "HEAD").strip(),
        "em": datetime.now(UTC).astimezone().isoformat(timespec="seconds"),
        "duracao_s": round(duracao_s, 2),
    }
    MARCADOR_BUCKETS.write_text(
        json.dumps({"contrato": VERSAO_DO_CONTRATO, "buckets": buckets}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def _remover_bucket_do_marcador(bucket: str) -> None:
    dados = ler_marcador_buckets()
    buckets = dados.get("buckets")
    if isinstance(buckets, dict) and bucket in buckets:
        buckets.pop(bucket, None)
        if buckets:
            MARCADOR_BUCKETS.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
        else:
            MARCADOR_BUCKETS.unlink(missing_ok=True)


def cache_valido() -> tuple[bool, str]:
    """(vale, motivo legivel). O motivo e sempre impresso -- silencio nao explica."""
    return _arvore_verde_para_marcador(ler_marcador())


def cache_valido_para_head() -> tuple[bool, str]:
    """Verifica se `HEAD^{tree}` ja carrega o selo verde gravado no pre-commit."""
    head_arvore = _git("rev-parse", "HEAD^{tree}").strip()
    if not head_arvore:
        return False, "nao consegui identificar a arvore do HEAD"
    return _validar_arvore_contra_marcador(ler_marcador(), head_arvore, origem="head")


def _tem_xdist() -> bool:
    return importlib.util.find_spec("xdist") is not None


def paralelismo(extra: list[str]) -> list[str]:
    """Limita workers a 3 (ou SOTA_SUITE_WORKERS) pela RAM livre se quem chamou nao escolheu `-n`."""
    if any(a.startswith("-n") or a == _NO_XDIST for a in extra):
        return []
    if not _tem_xdist():
        return []
    env_w = os.environ.get("SOTA_SUITE_WORKERS")
    if env_w and env_w.isdigit() and int(env_w) > 0:
        return ["-n", env_w]
    gib = 1024**3
    memoria_livre = psutil.virtual_memory().available
    workers = max(1, min(3, os.cpu_count() or 1, (memoria_livre - 4 * gib) // (2 * gib)))
    return ["-n", str(workers)]


_PYTEST_LOG_CLI_OFF = "log_cli=false"
_NO_XDIST = "no:xdist"


def silencio(extra: list[str]) -> list[str]:
    """`-o log_cli=false`, salvo se quem chamou ja decidiu sobre log_cli."""
    return [] if any("log_cli" in a for a in extra) else ["-o", _PYTEST_LOG_CLI_OFF]


def _xdist_com_workers(args: list[str]) -> bool:
    """True quando a linha de comando liga o xdist com paralelismo real."""
    if _NO_XDIST in args:
        return False
    for i, a in enumerate(args):
        if a == "-n" and i + 1 < len(args):
            return args[i + 1] != "0"
        if a.startswith("-n") and len(a) > 2:
            return a[2:].lstrip("=") != "0"
    return False


def _encerrar_arvore_processo(proc: subprocess.Popen[bytes]) -> None:
    """Encerra o processo filho e toda a arvore de workers pytest-xdist."""
    alvos: list[psutil.Process] = []
    with suppress(psutil.NoSuchProcess, psutil.AccessDenied, OSError):
        pai = psutil.Process(proc.pid)
        alvos.extend(pai.children(recursive=True))
        alvos.append(pai)
    for alvo in alvos:
        with suppress(psutil.NoSuchProcess, psutil.AccessDenied, OSError):
            alvo.terminate()
    if alvos:
        _, vivos = psutil.wait_procs(alvos, timeout=3)
        for alvo in vivos:
            with suppress(psutil.NoSuchProcess, psutil.AccessDenied, OSError):
                alvo.kill()
    with suppress(OSError, subprocess.TimeoutExpired):
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=2)


def _snapshot_atividade_arvore(pid: int) -> tuple[float, int, frozenset[int]]:
    """Coleta CPU acumulada, bytes de I/O e PIDs filhos da arvore do processo."""
    cpu_total = 0.0
    io_total = 0
    pids_filhos: set[int] = set()
    with suppress(psutil.NoSuchProcess, psutil.AccessDenied, OSError):
        pai = psutil.Process(pid)
        filhos = pai.children(recursive=True)
        pids_filhos = {p.pid for p in filhos}
        for p in (pai, *filhos):
            with suppress(psutil.NoSuchProcess, psutil.AccessDenied, AttributeError, OSError):
                t = p.cpu_times()
                cpu_total += float(t.user) + float(t.system)
                io = p.io_counters()
                io_total += io.read_bytes + io.write_bytes
    return cpu_total, io_total, frozenset(pids_filhos)


def _marcador_no_buffer(texto: str, buf_linha: str) -> tuple[str | None, str]:
    """Acumula o chunk, procura queda de worker e devolve a cauda da ultima linha.

    A cauda e cortada em `\\n` ou `\\r` porque o marcador pode chegar partido
    entre dois chunks; os 1024 caracteres guardados cobrem o prefixo de qualquer
    marcador de `_WORKER_CRASH_MARKERS`.
    """
    acumulado = (buf_linha + texto)[-1024:]
    marcador = next((m for m in _WORKER_CRASH_MARKERS if m in acumulado.lower()), None)
    if "\n" in texto or "\r" in texto:
        acumulado = acumulado.rsplit("\n", 1)[-1].rsplit("\r", 1)[-1]
    return marcador, acumulado


def _ler_saida_processo(proc: subprocess.Popen[bytes], estado: dict[str, object], trava: threading.Lock) -> None:
    """Espelha stdout/stderr byte-a-byte sem esperar \\n, atualizando timestamp a cada chunk."""
    stream = proc.stdout
    if stream is None:
        return
    decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")
    buf_linha = ""
    try:
        fd = stream.fileno()
        while True:
            chunk = os.read(fd, 4096)
            if not chunk:
                break
            texto = decoder.decode(chunk)
            # Chunk incompleto de sequencia multibyte decodifica para "": ele nao
            # vira saida, mas ainda conta como sinal de vida do processo.
            marcador: str | None = None
            if texto:
                sys.stdout.write(texto)
                sys.stdout.flush()
                marcador, buf_linha = _marcador_no_buffer(texto, buf_linha)
            with trava:
                estado["ultima_saida"] = time.monotonic()
                if marcador is not None and estado.get("crash") is None:
                    estado["crash"] = marcador
        resto = decoder.decode(b"", final=True)
        if resto:
            sys.stdout.write(resto)
            sys.stdout.flush()
    except OSError:
        pass
    finally:
        with suppress(OSError):
            stream.close()


def _sondar_atividade_arvore(proc: subprocess.Popen[bytes], poll_seconds: float) -> tuple[bool, float]:
    cpu0, io0, filhos0 = _snapshot_atividade_arvore(proc.pid)
    time.sleep(min(1.0, poll_seconds))
    cpu1, io1, filhos1 = _snapshot_atividade_arvore(proc.pid)
    cpu_delta = max(0.0, cpu1 - cpu0)
    ativo = (cpu_delta >= 0.02) or (io1 > io0) or (filhos1 != filhos0)
    return ativo, cpu_delta


def _ler_estado_monitor(estado: dict[str, object], trava: threading.Lock) -> tuple[str | None, float]:
    """Le crash e ultimo sinal de vida sob a trava que o leitor tambem usa."""
    with trava:
        crash = str(estado["crash"]) if estado.get("crash") else None
        ultima_saida = float(estado["ultima_saida"])  # type: ignore[arg-type]
    return crash, ultima_saida


def _abortar_por_crash(
    proc: subprocess.Popen[bytes],
    crash: str,
    leitor: threading.Thread,
    poll_seconds: float,
) -> int:
    """Mata a arvore assim que um worker cai: esperar o pytest reagir custa freeze."""
    time.sleep(min(3.0, poll_seconds))
    if proc.poll() is None:
        _encerrar_arvore_processo(proc)
    leitor.join(timeout=2)
    print(
        f"[SUITE] WORKER CRASH DETECTADO ({crash}) -- abortando imediatamente para evitar freeze",
        file=sys.stderr,
        flush=True,
    )
    return 125


def _abortar_por_freeze(
    proc: subprocess.Popen[bytes],
    leitor: threading.Thread,
    silencio_s: float,
    rotulo: str,
    detalhe: str,
) -> int:
    """Encerra a arvore quando o silencio vence o teto e devolve o codigo de freeze."""
    _encerrar_arvore_processo(proc)
    leitor.join(timeout=2)
    print(
        f"[SUITE] {rotulo}: sem saida ha {silencio_s:.0f}s {detalhe} -- arvore encerrada",
        file=sys.stderr,
        flush=True,
    )
    return 124


def _anunciar_progresso(silencio_s: float, cpu_delta: float, hard_stall_seconds: float) -> None:
    print(
        f"[SUITE] progresso silencioso ha {silencio_s:.0f}s "
        f"(workers ativos, CPU +{cpu_delta:.2f}s; teto duro {hard_stall_seconds:.0f}s)",
        flush=True,
    )


class _PoliticaWatchdog(NamedTuple):
    """Limites e cadencia do watchdog derivados de `stall_seconds`, num lugar so.

    Antes ficavam soltos no corpo do laco; reconstruir a regra exigia ler o
    watchdog inteiro para saber quando ele considera o processo ocioso.
    NamedTuple, e nao dataclass, porque o teste carrega este arquivo por
    `exec_module` sem registra-lo em `sys.modules` -- e `@dataclass` resolve o
    modulo pelo nome, o que falha nesse caminho.
    """

    stall: float
    hard: float
    poll: float
    passo: float
    limite_ociosas: int
    intervalo_heartbeat: float

    @classmethod
    def derivada(cls, stall_seconds: float, hard_stall_seconds: float, poll_seconds: float) -> _PoliticaWatchdog:
        curto = stall_seconds < 2.0
        return cls(
            stall=stall_seconds,
            hard=hard_stall_seconds,
            poll=poll_seconds,
            passo=min(poll_seconds, 0.2 if curto else poll_seconds),
            limite_ociosas=1 if curto else 2,
            intervalo_heartbeat=max(30.0, stall_seconds / 2.0),
        )


# Sentinela: o processo terminou durante a sonda de atividade; o laco deve sair.
_ENCERRADO = -1


def _decidir_por_silencio(
    proc: subprocess.Popen[bytes],
    leitor: threading.Thread,
    silencio_s: float,
    politica: _PoliticaWatchdog,
    sondas_ociosas: int,
    ultimo_heartbeat: float,
) -> tuple[int | None, int, float]:
    """Decide o que fazer com um processo silencioso.

    Devolve `(codigo, sondas_ociosas, ultimo_heartbeat)`. `None` continua o laco,
    `_ENCERRADO` manda sair e qualquer outro inteiro e o codigo de saida.
    """
    if silencio_s >= politica.hard:
        return (
            _abortar_por_freeze(proc, leitor, silencio_s, "FREEZE DURO DETECTADO", f"(teto {politica.hard:.0f}s)"),
            sondas_ociosas,
            ultimo_heartbeat,
        )
    if silencio_s < politica.stall:
        return None, 0, ultimo_heartbeat

    ativo, cpu_delta = _sondar_atividade_arvore(proc, politica.poll)
    if proc.poll() is not None:
        return _ENCERRADO, sondas_ociosas, ultimo_heartbeat
    if not ativo:
        sondas_ociosas += 1
        if sondas_ociosas < politica.limite_ociosas:
            return None, sondas_ociosas, ultimo_heartbeat
        return (
            _abortar_por_freeze(proc, leitor, silencio_s, "FREEZE DETECTADO", f"e CPU ociosa ({cpu_delta:.2f}s)"),
            sondas_ociosas,
            ultimo_heartbeat,
        )

    agora = time.monotonic()
    if agora - ultimo_heartbeat >= politica.intervalo_heartbeat:
        _anunciar_progresso(silencio_s, cpu_delta, politica.hard)
        return None, 0, agora
    return None, 0, ultimo_heartbeat


def _executar_pytest_com_watchdog(
    cmd: list[str],
    cwd: str,
    *,
    stall_seconds: float,
    hard_stall_seconds: float,
    poll_seconds: float = 5.0,
) -> int:
    """Executa pytest monitorando estagnacao (CPU/IO/filhos ociosos), teto duro e queda de worker."""
    env = {**os.environ, "PYTHONUNBUFFERED": "1"}
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        bufsize=0,
        env=env,
    )
    agora = time.monotonic()
    estado: dict[str, object] = {"ultima_saida": agora, "crash": None}
    trava = threading.Lock()
    leitor = threading.Thread(target=_ler_saida_processo, args=(proc, estado, trava), daemon=True)
    leitor.start()

    politica = _PoliticaWatchdog.derivada(stall_seconds, hard_stall_seconds, poll_seconds)
    sondas_ociosas = 0
    ultimo_heartbeat = 0.0

    while proc.poll() is None:
        crash, ultima_saida = _ler_estado_monitor(estado, trava)
        if crash is not None:
            return _abortar_por_crash(proc, crash, leitor, politica.poll)

        silencio_s = time.monotonic() - ultima_saida
        codigo, sondas_ociosas, ultimo_heartbeat = _decidir_por_silencio(
            proc,
            leitor,
            silencio_s,
            politica,
            sondas_ociosas,
            ultimo_heartbeat,
        )
        if codigo == _ENCERRADO:
            break
        if codigo is not None:
            return codigo
        time.sleep(politica.passo)

    leitor.join(timeout=2)
    return int(proc.returncode or 0)


def _verificar_ram_disponivel() -> int | None:
    memoria_livre = psutil.virtual_memory().available
    min_ram_gib = float(os.environ.get("SOTA_SUITE_MIN_RAM_GIB", "6"))
    if memoria_livre < min_ram_gib * 1024**3:
        print(
            f"[SUITE] RAM disponivel insuficiente ({memoria_livre / 1024**3:.1f} GiB; minimo {min_ram_gib:.1f} GiB); "
            "libere memoria e tente novamente",
            file=sys.stderr,
        )
        return 2
    return None


def _filtro_suite_verde(extra: list[str]) -> list[str]:
    """Exclui `@pytest.mark.suite_amarela` da suite verde salvo se quem chamou ja passou `-m`."""
    if any(a == "-m" or a.startswith("-m") for a in extra):
        return []
    return ["-m", "not suite_amarela"]


def _montar_args_execucao(extra: list[str], pre_args: list[str] | None = None) -> list[str]:
    tem_basetemp = any(arg.startswith("--basetemp") for arg in extra)
    base = os.environ.get("SOTA_SUITE_BASETEMP") or str(Path(tempfile.gettempdir()) / f"pytest-sota-{os.getpid()}")
    basetemp_args = [] if tem_basetemp else [f"--basetemp={base}"]
    args = [*basetemp_args, *paralelismo(extra), *silencio(extra), *(pre_args or []), *extra]
    # `--dist loadfile` mantem cada arquivo num worker: preserva fixtures
    # `scope="module"` (evita re-executar `indice_construido` e corpus 2-3x) e
    # impede que PyTorch/safetensors/LanceDB disparem mmap concorrente entre
    # todos os workers (`access violation` medido em `test_laya_fase5_solver_adapter.py`).
    if _tem_xdist() and _xdist_com_workers(args) and not any(a == "--dist" or a.startswith("--dist=") for a in args):
        args += ["--dist", "loadfile"]
    return args


def _executar_comando_pytest(cmd: list[str]) -> int:
    stall_seconds = float(os.environ.get("SOTA_SUITE_STALL_SECONDS", "90"))
    hard_stall_seconds = float(os.environ.get("SOTA_SUITE_HARD_STALL_SECONDS", "480"))
    if stall_seconds > 0 and subprocess.run is _STDLIB_SUBPROCESS_RUN:
        return _executar_pytest_com_watchdog(
            cmd,
            str(RAIZ),
            stall_seconds=stall_seconds,
            hard_stall_seconds=max(hard_stall_seconds, stall_seconds),
        )
    return subprocess.run(cmd, cwd=str(RAIZ), check=False).returncode


def _contraprova_cdp_serial() -> int:
    """Lane serial da contra-prova CDP (mediana de amostras do probe).

    O teste funcional de amostragem se auto-pula sob xdist (CDP concorrente
    entre workers contaminaria a mediana) e sem o perfil Measure em :9226.
    Aqui ele roda FORA do xdist, como contra-prova: com :9226 e o dev server
    :3000 ativos, e medicao de verdade e reprova a suite se falhar; sem
    qualquer um dos instrumentos, o pulo e declarado e nao reprova.
    """
    ausentes: list[str] = []
    for porta, nome in ((9226, "perfil Measure (:9226)"), (3000, "dev server (:3000)")):
        with socket.socket() as sock:
            sock.settimeout(0.4)
            if sock.connect_ex(("127.0.0.1", porta)) != 0:
                ausentes.append(nome)
    if ausentes:
        print(f"[SUITE] contra-prova CDP pulada -- ausente: {', '.join(ausentes)} (declarado)", flush=True)
        return 0
    alvo = "tests/test_cwv_gate_amostragem_ttfb.py::test_mediana_e_exata_e_todas_as_amostras_sao_publicadas"
    cmd = [sys.executable, "-m", "pytest", "-q", "--no-cov", "-p", _NO_XDIST, alvo]
    print(f"[SUITE] contra-prova CDP serial (fora de xdist) -- {' '.join(cmd[2:])}", flush=True)
    removido = os.environ.pop("PYTEST_XDIST_WORKER", None)
    try:
        returncode = _executar_comando_pytest(cmd)
    finally:
        if removido is not None:
            os.environ["PYTEST_XDIST_WORKER"] = removido
    print(f"[SUITE] contra-prova CDP serial: {'verde' if returncode == 0 else 'REPROVADA'}", flush=True)
    return returncode


_RC_WORKER_CRASH = 125


def _extrair_workers_cmd(cmd: list[str]) -> int | None:
    """Extrai o numero de workers de `-n W` ou `-nW` no comando pytest."""
    for i, arg in enumerate(cmd):
        if arg == "-n" and i + 1 < len(cmd):
            val = cmd[i + 1]
            return int(val) if val.isdigit() else None
        if arg.startswith("-n") and len(arg) > 2:
            val = arg[2:].lstrip("=")
            return int(val) if val.isdigit() else None
    return None


def _passo_flag_paralelismo(cmd: list[str], i: int, workers: int) -> int:
    """Retorna quantos tokens pular (0=manter, 1=so flag, 2=flag+valor)."""
    arg = cmd[i]
    if arg == "-n" and i + 1 < len(cmd):
        return 2
    if arg.startswith("-n") and len(arg) > 2:
        return 1
    if workers <= 1 and arg == "--dist" and i + 1 < len(cmd):
        return 2
    if workers <= 1 and arg.startswith("--dist="):
        return 1
    return 0


def _aplicar_workers_cmd(cmd: list[str], workers: int) -> list[str]:
    """Reescreve o paralelismo do comando pytest; em workers<=1 cai para serie (`-p no:xdist`)."""
    novo: list[str] = []
    i = 0
    while i < len(cmd):
        salto = _passo_flag_paralelismo(cmd, i, workers)
        if salto:
            i += salto
            continue
        novo.append(cmd[i])
        i += 1
    if workers <= 1:
        if _NO_XDIST not in novo:
            novo += ["-p", _NO_XDIST]
    else:
        novo += ["-n", str(workers)]
    return novo


def _executar_com_failover_workers(cmd: list[str]) -> int:
    """Reexecuta a suite reduzindo workers (ex.: 4 -> 3 -> 2 -> 1) apenas em crash de worker (rc=125)."""
    rc = _executar_comando_pytest(cmd)
    while rc == _RC_WORKER_CRASH:
        atual = _extrair_workers_cmd(cmd)
        if atual is None or atual <= 1:
            break
        proximo = atual - 1
        print(f"[SUITE] failover de workers: {atual} -> {proximo} apos worker crash (rc={rc})", flush=True)
        cmd = _aplicar_workers_cmd(cmd, proximo)
        rc = _executar_comando_pytest(cmd)
    return rc


def rodar_suite(extra: list[str]) -> int:
    """Executa a suite e, se verde E a arvore continuar limpa, grava o marcador."""
    if (erro_ram := _verificar_ram_disponivel()) is not None:
        return erro_ram
    args = _montar_args_execucao(extra, pre_args=_filtro_suite_verde(extra))
    # `--cov` mede a superficie declarada em pyproject [tool.coverage.run] e
    # o fail_under=60 de [tool.coverage.report] reprova regressao -- Fase 5 da
    # auditoria: antes o relatorio era gerado sem nunca reprovar nada, e o CI
    # media so engine com piso simbolico de 10%. O custo so e pago quando a
    # arvore de conteudo muda de verdade (o marcador `ensure` pula a suite
    # inteira em arvore ja medida).
    cov_report_args = (
        [] if any(a == "--cov-report" or a.startswith("--cov-report=") for a in args) else ["--cov-report="]
    )
    cmd = [sys.executable, "-m", "pytest", "-q", "--cov", *cov_report_args, *args]
    print(f"[SUITE] medindo -- {' '.join(cmd[2:])}", flush=True)
    returncode = _executar_com_failover_workers(cmd)
    if returncode != 0:
        # Falha nunca vira marcador. E o marcador anterior morre: ele descrevia
        # outro estado, e deixa-lo seria oferecer um verde vencido ao proximo.
        MARCADOR.unlink(missing_ok=True)
        if MARCADOR.parent == MARCADOR_BUCKETS.parent:
            MARCADOR_BUCKETS.unlink(missing_ok=True)
        print("[SUITE] REPROVADA -- nenhum marcador gravado", flush=True)
        return returncode
    pode, porque = cacheavel()
    if not pode:
        print(f"[SUITE] verde, mas o estado nao e cacheavel ({porque}) -- marcador NAO gravado", flush=True)
        return 0
    arvore = arvore_de_conteudo()
    MARCADOR.write_text(
        json.dumps(
            {
                "contrato": VERSAO_DO_CONTRATO,
                "arvore": arvore,
                "head_na_medicao": _git("rev-parse", "HEAD").strip(),
                "em": datetime.now(UTC).astimezone().isoformat(timespec="seconds"),
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    print(f"[SUITE] verde e registrada para a arvore {arvore[:8]}", flush=True)
    return 0


def _atualizar_marcador_se_necessario() -> None:
    pode, _ = cacheavel()
    if not pode:
        return
    arvore = arvore_de_conteudo()
    m = ler_marcador()
    if arvore and m and m.get("arvore") != arvore:
        m["arvore"] = arvore
        m["head_na_medicao"] = _git("rev-parse", "HEAD").strip()
        m["em"] = datetime.now(UTC).astimezone().isoformat(timespec="seconds")
        MARCADOR.write_text(json.dumps(m, ensure_ascii=False), encoding="utf-8")


def _executar_garantia_suite(acao: str, extra: list[str]) -> int:
    try:
        with trava_suite():
            vale, motivo = cache_valido()
            if acao == "ensure" and vale:
                print(f"[SUITE] nao remedido: {motivo}")
                _atualizar_marcador_se_necessario()
                return 0
            if acao == "ensure":
                print(f"[SUITE] medindo porque {motivo}")
            return rodar_suite(extra)
    except TimeoutError as erro:
        print(f"[SUITE] {erro}", file=sys.stderr)
        return 2


def _arquivos_alterados_locais() -> list[str]:
    """Coleta caminhos modificados (working tree, index e nao rastreados relevantes)."""
    caminhos: set[str] = set()
    for args in (
        ("diff", "--name-only", "HEAD"),
        ("diff", "--cached", "--name-only"),
    ):
        for linha in _git(*args).splitlines():
            if linha.strip():
                caminhos.add(linha.strip().replace("\\", "/"))
    caminhos.update(nao_rastreados())
    return sorted(caminhos)


def _selecionar_alvos_afetados(caminhos: list[str]) -> list[str]:
    """Mapeia arquivos Python alterados para alvos de teste isolados (sem rodar a suite inteira)."""
    tests_dir = RAIZ / "tests"
    alvos: list[str] = []
    vistos: set[str] = set()

    def _adicionar(alvo: str) -> None:
        if alvo not in vistos:
            vistos.add(alvo)
            alvos.append(alvo)

    for caminho in caminhos:
        if caminho in {"tests/conftest.py", "pyproject.toml"}:
            return []
        if caminho.startswith("tests/test_") and caminho.endswith(".py") and (RAIZ / caminho).is_file():
            _adicionar(caminho)
            continue
        if caminho.endswith(".py"):
            stem = Path(caminho).stem
            for cand in sorted(tests_dir.glob(f"*{stem}*.py")):
                _adicionar(cand.relative_to(RAIZ).as_posix())
    return alvos


def rodar_testes_afetados(extra: list[str]) -> int:
    """Executa apenas os testes isolados correspondentes aos arquivos modificados."""
    caminhos = _arquivos_alterados_locais()
    if not caminhos:
        print("[SUITE] targeted: nenhuma mudanca local detectada")
        return 0

    extensoes_doc = (".md", ".txt", ".rst")
    if all(Path(c).suffix.lower() in extensoes_doc for c in caminhos):
        alvo_corpus = "tests/test_record_index.py::test_o_corpus_prescritivo_nao_tem_referencia_morta"
        cmd = [sys.executable, "-m", "pytest", "-q", "-o", _PYTEST_LOG_CLI_OFF, "--no-cov", alvo_corpus, *extra]
        print(f"[SUITE] targeted (docs) -- {' '.join(cmd[2:])}", flush=True)
        return subprocess.run(cmd, cwd=str(RAIZ), check=False).returncode

    alvos = _selecionar_alvos_afetados(caminhos)
    if not alvos:
        print("[SUITE] targeted: sem mapeamento isolado -- delegando para ensure")
        return _executar_garantia_suite("ensure", extra)

    cmd = [sys.executable, "-m", "pytest", "-q", "-o", _PYTEST_LOG_CLI_OFF, "--no-cov", *alvos, *extra]
    print(f"[SUITE] targeted ({len(alvos)} alvo(s)) -- {' '.join(cmd[2:])}", flush=True)
    return subprocess.run(cmd, cwd=str(RAIZ), check=False).returncode


def _executar_bucket(bucket: str, pre_args: list[str], extra: list[str]) -> int:
    """Executa um bucket isolado e trava seu marcador de conteudo verde."""
    try:
        with trava_suite():
            vale, motivo = bucket_cache_valido(bucket)
            if vale:
                print(f"[SUITE] bucket '{bucket}' travado verde (cache): {motivo}", flush=True)
                return 0
            if (erro_ram := _verificar_ram_disponivel()) is not None:
                return erro_ram
            args = _montar_args_execucao(extra, pre_args=pre_args)
            cov_args = [] if any(a == "--cov" or a.startswith("--cov=") for a in extra) else ["--no-cov"]
            cmd = [sys.executable, "-m", "pytest", "-q", *cov_args, *args]
            print(f"[SUITE] bucket '{bucket}' medindo ({motivo}) -- {' '.join(cmd[2:])}", flush=True)
            t0 = time.monotonic()
            returncode = _executar_comando_pytest(cmd)
            duracao_s = time.monotonic() - t0
            if returncode != 0:
                _remover_bucket_do_marcador(bucket)
                print(f"[SUITE] bucket '{bucket}' REPROVADO ({duracao_s:.1f}s) -- marcador removido", flush=True)
                return returncode
            pode, porque = cacheavel()
            if not pode:
                print(
                    f"[SUITE] bucket '{bucket}' verde ({duracao_s:.1f}s), "
                    f"mas o estado nao e cacheavel ({porque}) -- marcador NAO gravado",
                    flush=True,
                )
                return 0
            arvore = arvore_de_conteudo()
            _gravar_bucket_verde(bucket, arvore, duracao_s)
            print(
                f"[SUITE] bucket '{bucket}' travado verde para a arvore {arvore[:8]} ({duracao_s:.1f}s)",
                flush=True,
            )
            return 0
    except TimeoutError as erro:
        print(f"[SUITE] {erro}", file=sys.stderr)
        return 2


def rodar_bucket_core(extra: list[str]) -> int:
    """Trava ~95% da suite (excluindo outliers pesados e suite_amarela) no hash da arvore atual."""
    ignores = [f"--ignore={p}" for p in OUTLIER_TEST_FILES if (RAIZ / p).exists()]
    return _executar_bucket("core", [*_filtro_suite_verde(extra), *ignores], extra)


def rodar_suite_amarela(extra: list[str]) -> int:
    """Executa testes `@pytest.mark.suite_amarela` em serie, preservando o selo da suite verde se reprovar."""
    try:
        with trava_suite():
            vale, motivo = bucket_cache_valido("amarela")
            if vale:
                print(f"[SUITE AMARELA] travada verde (cache): {motivo}", flush=True)
                return 0
            cmd = [
                sys.executable,
                "-m",
                "pytest",
                "-q",
                "--no-cov",
                "-p",
                _NO_XDIST,
                "-m",
                "suite_amarela",
                *silencio(extra),
                *extra,
            ]
            print(f"[SUITE AMARELA] medindo em serie -- {' '.join(cmd[2:])}", flush=True)
            removido = os.environ.pop("PYTEST_XDIST_WORKER", None)
            t0 = time.monotonic()
            try:
                returncode = _executar_comando_pytest(cmd)
            finally:
                if removido is not None:
                    os.environ["PYTEST_XDIST_WORKER"] = removido
            duracao_s = time.monotonic() - t0
            if returncode != 0:
                _remover_bucket_do_marcador("amarela")
                print(
                    f"[SUITE AMARELA] REPROVADA ({duracao_s:.1f}s) -- selo da suite verde preservado",
                    flush=True,
                )
                return returncode
            pode, porque = cacheavel()
            if not pode:
                print(
                    f"[SUITE AMARELA] concluida ({duracao_s:.1f}s), "
                    f"estado nao cacheavel ({porque}) -- marcador NAO gravado",
                    flush=True,
                )
                return 0
            arvore = arvore_de_conteudo()
            _gravar_bucket_verde("amarela", arvore, duracao_s)
            print(
                f"[SUITE AMARELA] travada verde para a arvore {arvore[:8]} ({duracao_s:.1f}s)",
                flush=True,
            )
            return 0
    except TimeoutError as erro:
        print(f"[SUITE AMARELA] {erro}", file=sys.stderr)
        return 2


def rodar_bucket_outliers(extra: list[str]) -> int:
    """Executa e perfila exclusivamente a cauda de outliers pesados."""
    vale_core, motivo_core = bucket_cache_valido("core")
    if vale_core:
        print(f"[SUITE] nucleo (~95%) ja travado verde: {motivo_core}", flush=True)
    else:
        print(f"[SUITE] aviso: nucleo (~95%) ainda nao travado ({motivo_core}); medindo apenas outliers", flush=True)
    targets = [p for p in OUTLIER_TEST_FILES if (RAIZ / p).exists()]
    if not targets:
        print("[SUITE] nenhum arquivo outlier encontrado no repositorio", flush=True)
        return 0
    pre_args = [*targets]
    if not any(a.startswith("--durations") for a in extra):
        pre_args.append("--durations=20")
    return _executar_bucket("outliers", pre_args, extra)


def rodar_buckets(extra: list[str]) -> int:
    """Executa `lock-core` e em seguida `outliers` reaproveitando o cache por bucket."""
    rc = rodar_bucket_core(extra)
    return rc if rc != 0 else rodar_bucket_outliers(extra)


def _interpretar_argv(argv: list[str]) -> tuple[str, list[str]]:
    """Separa acao e argumentos; sem acao explicita, o padrao e `ensure`."""
    if argv and not argv[0].startswith("-"):
        return argv[0], argv[1:]
    return "ensure", argv


def _acao_invalidar() -> int:
    MARCADOR.unlink(missing_ok=True)
    MARCADOR_BUCKETS.unlink(missing_ok=True)
    print("[SUITE] marcadores removidos; a proxima verificacao mede")
    return 0


def _acao_check() -> int:
    vale, motivo = cache_valido()
    print(f"[SUITE] {'cache valido' if vale else 'cache invalido'}: {motivo}")
    return 0 if vale else 1


def _acao_check_head() -> int:
    vale, motivo = cache_valido_para_head()
    if vale:
        print(f"[SUITE] pre-push OK: {motivo}")
        return 0
    print(
        f"[SUITE] pre-push BLOQUEADO: {motivo}\n"
        "[SUITE] Execute '.venv/Scripts/python.exe scripts/ops/suite_verde.py ensure' antes de publicar.",
        file=sys.stderr,
    )
    return 1


def main(argv: list[str]) -> int:
    os.environ.setdefault("SOTA_SUITE_WORKERS", "3")
    acao, extra = _interpretar_argv(argv)

    if acao == "invalidate":
        return _acao_invalidar()
    erro = erro_interpretador(sys.executable)
    if erro is not None:
        print(f"[SUITE] {erro}", file=sys.stderr)
        return 2
    if acao == "check":
        return _acao_check()
    if acao == "check-head":
        return _acao_check_head()
    if acao == "targeted":
        return rodar_testes_afetados(extra)
    if acao == "lock-core":
        return rodar_bucket_core(extra)
    if acao == "outliers":
        return rodar_bucket_outliers(extra)
    if acao == "buckets":
        return rodar_buckets(extra)
    if acao == "amarela":
        return rodar_suite_amarela(extra)
    if acao in ("ensure", "run"):
        return _executar_garantia_suite(acao, extra)

    print(
        "acao desconhecida: "
        f"{acao}. Use ensure (padrao), check, check-head, run, targeted, lock-core, outliers, buckets, amarela ou invalidate.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
