"""Testes unitarios para scripts/ops/commit_sota.py (fail-fast via .husky/commit-msg)."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import time

import pytest

from scripts.ops import commit_sota
from scripts.ops.commit_sota import (
    _garantir_pwsh_no_path,
    carregar_identidade,
    localizar_sh,
    main,
    montar_mensagem_commit,
    validar_com_hook_commit_msg,
)

RAIZ = Path(__file__).resolve().parent.parent
SH = localizar_sh()


def _tree_sha() -> str:
    res = subprocess.run(
        ["git", "write-tree"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return res.stdout.strip()


@pytest.mark.unit
def test_carregar_identidade_por_nome_e_modelo() -> None:
    por_nome = carregar_identidade("Gemini 4 Helium")
    por_modelo = carregar_identidade("gemini-4-helium")
    assert por_nome == por_modelo
    assert por_nome["nome"] == "Gemini 4 Helium"
    assert por_nome["veiculo"] == "antigravity"
    assert por_nome["tier"] == "1"

    with pytest.raises(ValueError, match="nao encontrada"):
        carregar_identidade("agente-inexistente-xyz")


@pytest.mark.unit
def test_montar_mensagem_commit_formato_canonico() -> None:
    autor = carregar_identidade("Gemini 4 Helium")
    coautor = carregar_identidade("Gemini 4 Neon")
    sha = "a" * 40
    ts = "2026-12-28T14:00:00-03:00"

    msg = montar_mensagem_commit(
        titulo="chore(ops): add fail-fast commit helper",
        identidade=autor,
        sessao="sess-123",
        tree_sha=sha,
        supervisao="assistida",
        corpo="Corpo de teste.",
        coautor=coautor,
        ts=ts,
    )
    assert msg.startswith("chore(ops): add fail-fast commit helper\n\nCorpo de teste.\n\n")
    assert (
        f"Assinatura: Gemini 4 Helium [Tier 1] -- modelo=gemini-4-helium condutor=antigravity "
        f"ts={ts} sha={sha} supervisao=assistida sessao=sess-123"
    ) in msg
    assert "Co-authored-by: Gemini 4 Neon <noreply@google.com>" in msg


@pytest.mark.unit
@pytest.mark.skipif(SH is None, reason="interpretador POSIX sh/bash indisponivel")
def test_validar_com_hook_commit_msg_aprova_e_rejeita_rapido() -> None:
    autor = carregar_identidade("Gemini 4 Helium")
    sha = _tree_sha()

    msg_ok = montar_mensagem_commit(
        titulo="chore(ops): add fail-fast commit helper",
        identidade=autor,
        sessao="sess-123",
        tree_sha=sha,
        ts="2026-12-28T14:00:00-03:00",
    )
    t0 = time.monotonic()
    ok, saida, msg_final = validar_com_hook_commit_msg(
        msg_ok,
        autor_nome=autor["nome"],
        autor_email=autor["email"],
        repo_root=RAIZ,
    )
    assert ok is True, saida
    assert msg_final == msg_ok
    assert (time.monotonic() - t0) < 5.0

    msg_sem_tipo = montar_mensagem_commit(
        titulo="update stuff",
        identidade=autor,
        sessao="sess-123",
        tree_sha=sha,
        ts="2026-12-28T14:00:00-03:00",
    )
    t1 = time.monotonic()
    ok_bad, saida_bad, _ = validar_com_hook_commit_msg(
        msg_sem_tipo,
        autor_nome=autor["nome"],
        autor_email=autor["email"],
        repo_root=RAIZ,
    )
    assert ok_bad is False
    assert "titulo fora do padrao" in saida_bad
    assert (time.monotonic() - t1) < 5.0

    msg_longa = montar_mensagem_commit(
        titulo="chore(ops): " + ("x" * 100),
        identidade=autor,
        sessao="sess-123",
        tree_sha=sha,
        ts="2026-12-28T14:00:00-03:00",
    )
    t2 = time.monotonic()
    ok_longa, saida_longa, _ = validar_com_hook_commit_msg(
        msg_longa,
        autor_nome=autor["nome"],
        autor_email=autor["email"],
        repo_root=RAIZ,
    )
    assert ok_longa is False
    assert "maximo 100" in saida_longa
    assert (time.monotonic() - t2) < 5.0


@pytest.mark.unit
@pytest.mark.skipif(SH is None, reason="interpretador POSIX sh/bash indisponivel")
def test_main_rejeita_fail_fast_sem_invocar_git_commit(monkeypatch: pytest.MonkeyPatch) -> None:
    chamadas: list[list[str]] = []
    real_run = subprocess.run

    def _spy(cmd: list[str], *args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        chamadas.append(list(cmd))
        return real_run(cmd, *args, **kwargs)  # type: ignore[call-overload]

    monkeypatch.setattr(commit_sota, "_tem_mudancas_staged", lambda _raiz: True)
    monkeypatch.setattr(subprocess, "run", _spy)
    rc = main(
        [
            "--agente",
            "Gemini 4 Helium",
            "--sessao",
            "test-123",
            "--titulo",
            "invalido sem tipo",
            "--executar",
        ]
    )
    assert rc != 0
    assert not any("commit" in cmd for cmd in chamadas)


@pytest.mark.unit
def test_carregar_identidade_modelo_ambiguo_rejeita(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(ValueError, match="ambiguo"):
        carregar_identidade("indeterminado")

    virtus = carregar_identidade("VirtusOrca")
    assert virtus["nome"] == "VirtusOrca"

    if SH is not None:
        rc = main(
            [
                "--agente",
                "VirtusOrca",
                "--modelo",
                "gemini-4-neon",
                "--sessao",
                "sess-virtus",
                "--titulo",
                "chore(ops): test modelo override",
            ]
        )
        assert rc == 0
        out = capsys.readouterr().out
        assert "modelo=gemini-4-neon" in out


@pytest.mark.unit
@pytest.mark.skipif(SH is None, reason="interpretador POSIX sh/bash indisponivel")
def test_executar_sobrescreve_git_author_herdado(monkeypatch: pytest.MonkeyPatch) -> None:
    capturado_env: dict[str, str] = {}
    real_run = subprocess.run

    def _spy(cmd: list[str], *args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        if "commit" in cmd:
            env = kwargs.get("env")
            if isinstance(env, dict):
                capturado_env.update(env)
            return subprocess.CompletedProcess(cmd, 0, "", "")
        return real_run(cmd, *args, **kwargs)  # type: ignore[call-overload]

    monkeypatch.setenv("GIT_AUTHOR_NAME", "Outro Agente")
    monkeypatch.setenv("GIT_AUTHOR_EMAIL", "outro@example.com")
    monkeypatch.setattr(commit_sota, "_tem_mudancas_staged", lambda _raiz: True)
    monkeypatch.setattr(subprocess, "run", _spy)

    rc = main(
        [
            "--agente",
            "Gemini 4 Helium",
            "--sessao",
            "sess-env",
            "--titulo",
            "chore(ops): test git author override",
            "--executar",
        ]
    )
    assert rc == 0
    assert capturado_env["GIT_AUTHOR_NAME"] == "Gemini 4 Helium"
    assert capturado_env["GIT_AUTHOR_EMAIL"] == "noreply@google.com"
    assert capturado_env["GIT_COMMITTER_NAME"] == "Gemini 4 Helium"
    assert capturado_env["GIT_COMMITTER_EMAIL"] == "noreply@google.com"


@pytest.mark.unit
def test_executar_rejeita_stage_vazio_sem_chamar_git_commit(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    chamadas: list[list[str]] = []

    def _spy(cmd: list[str], *args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        chamadas.append(list(cmd))
        return subprocess.CompletedProcess(cmd, 0, "", "")

    monkeypatch.setattr(commit_sota, "_tem_mudancas_staged", lambda _raiz: False)
    monkeypatch.setattr(subprocess, "run", _spy)

    rc = main(
        [
            "--agente",
            "Gemini 4 Helium",
            "--sessao",
            "sess-empty",
            "--titulo",
            "chore(ops): empty stage check",
            "--executar",
        ]
    )
    assert rc == 1
    assert "Nenhuma mudanca em stage" in capsys.readouterr().err
    assert not any("commit" in cmd for cmd in chamadas)


@pytest.mark.unit
@pytest.mark.skipif(SH is None, reason="interpretador POSIX sh/bash indisponivel")
def test_msg_arquivo_rejeita_coautor_e_preserva_ts_injetado(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    msg_file = tmp_path / "msg.txt"
    sha = _tree_sha()
    msg_sem_ts = (
        "chore(ops): preserve injected ts\n\n"
        f"Assinatura: Gemini 4 Helium [Tier 1] -- modelo=gemini-4-helium condutor=antigravity "
        f"sha={sha} supervisao=assistida sessao=sess-ts\n"
    )
    msg_file.write_text(msg_sem_ts, encoding="utf-8")

    rc_coautor = main(
        [
            "--agente",
            "Gemini 4 Helium",
            "--coautor",
            "Gemini 4 Neon",
            "--sessao",
            "sess-ts",
            "--msg-arquivo",
            str(msg_file),
        ]
    )
    assert rc_coautor == 1
    assert "--coautor" in capsys.readouterr().err

    rc_ok = main(
        [
            "--agente",
            "Gemini 4 Helium",
            "--sessao",
            "sess-ts",
            "--msg-arquivo",
            str(msg_file),
        ]
    )
    assert rc_ok == 0
    out = capsys.readouterr().out
    assert "ts=" in out


@pytest.mark.unit
def test_garantir_pwsh_no_path_fallback_program_files(tmp_path: Path) -> None:
    local_dir = tmp_path / "local"
    pf_dir = tmp_path / "pf"
    pwsh_sys = pf_dir / "PowerShell" / "7"
    pwsh_sys.mkdir(parents=True)

    base_bin = str(tmp_path / "sysbin")
    env = {
        "LOCALAPPDATA": str(local_dir),
        "PROGRAMFILES": str(pf_dir),
        "PROGRAMW6432": str(pf_dir),
        "PATH": base_bin,
    }
    res = _garantir_pwsh_no_path(env)
    partes = res["PATH"].split(os.pathsep)
    assert str(pwsh_sys) in partes
    assert partes.index(str(pwsh_sys)) < partes.index(base_bin)
