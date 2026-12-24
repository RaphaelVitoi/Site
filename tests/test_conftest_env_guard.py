"""Testes unitarios para a guarda de variaveis de ambiente longas no Windows (conftest.py)."""

from __future__ import annotations

from unittest.mock import patch

from tests.conftest import _WIN32_MAX_ENV_CHARS, _sanitizar_env_longas_windows


def test_sanitizar_env_longas_windows_remove_apenas_acima_do_limite() -> None:
    """No Windows, remove apenas variaveis > 32767 chars e preserva o limite exato."""
    fake_env = {
        "CURTA": "ok",
        "LIMITE_EXATO": "a" * _WIN32_MAX_ENV_CHARS,
        "CODEBUDDY_MCP_CONFIG": "x" * (_WIN32_MAX_ENV_CHARS + 1),
    }

    removidas = _sanitizar_env_longas_windows(fake_env, plataforma="win32")

    assert removidas == ["CODEBUDDY_MCP_CONFIG"]
    assert "CODEBUDDY_MCP_CONFIG" not in fake_env
    assert fake_env["CURTA"] == "ok"
    assert len(fake_env["LIMITE_EXATO"]) == _WIN32_MAX_ENV_CHARS


def test_sanitizar_env_longas_windows_noop_fora_do_windows() -> None:
    """Fora do Windows, nenhuma variavel e removida."""
    fake_env = {"CODEBUDDY_MCP_CONFIG": "x" * (_WIN32_MAX_ENV_CHARS + 500)}

    removidas = _sanitizar_env_longas_windows(fake_env, plataforma="linux")

    assert removidas == []
    assert "CODEBUDDY_MCP_CONFIG" in fake_env


def test_sanitizar_env_longas_windows_permite_patch_dict_clear_true() -> None:
    """Apos sanitizacao, patch.dict(..., clear=True) restaura o ambiente sem erro."""
    fake_env = {
        "STITCH_API_KEY": "chave-orig",
        "CODEBUDDY_MCP_CONFIG": "z" * (_WIN32_MAX_ENV_CHARS + 100),
    }
    _sanitizar_env_longas_windows(fake_env, plataforma="win32")

    with patch.dict(fake_env, {"STITCH_API_KEY": ""}, clear=True):
        assert fake_env == {"STITCH_API_KEY": ""}

    assert fake_env == {"STITCH_API_KEY": "chave-orig"}
