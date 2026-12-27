"""Testes deterministicos do cliente e sonda TTL de llama-server (:9931)."""

from __future__ import annotations

import json
from typing import Any

import pytest

from engine.inference import llama_server_client as lsc
from engine.inference.ollama_client import ProviderStreamError


class _FakeResp:
    def __init__(self, status: int, lines: list[bytes] | None = None, text_body: str = "") -> None:
        self.status = status
        self._lines = lines or []
        self._text_body = text_body
        self.content = self._iter_lines()

    async def _iter_lines(self):
        for ln in self._lines:
            yield ln

    async def text(self) -> str:
        return self._text_body

    async def __aenter__(self) -> _FakeResp:
        return self

    async def __aexit__(self, *_args: Any) -> None:
        return None


class _FakeSession:
    def __init__(self, resp: _FakeResp | Exception) -> None:
        self._resp = resp
        self.calls: list[tuple[str, str]] = []

    def get(self, url: str, **_kwargs: Any) -> Any:
        self.calls.append(("GET", url))
        if isinstance(self._resp, Exception):
            raise self._resp
        return self._resp

    def post(self, url: str, **_kwargs: Any) -> Any:
        self.calls.append(("POST", url))
        if isinstance(self._resp, Exception):
            raise self._resp
        return self._resp


@pytest.mark.asyncio
async def test_llama_server_health_probe_ttl_e_invalidate() -> None:
    now = [100.0]
    probe = lsc.LlamaServerHealthProbe(probe_ttl_s=5.0, clock=lambda: now[0])
    session = _FakeSession(_FakeResp(200))

    r1 = await probe.check(session, "http://127.0.0.1:9931")  # type: ignore[arg-type]
    assert r1.online is True
    assert r1.cached is False
    assert len(session.calls) == 1

    now[0] = 102.0
    r2 = await probe.check(session, "http://127.0.0.1:9931")  # type: ignore[arg-type]
    assert r2.online is True
    assert r2.cached is True
    assert len(session.calls) == 1

    probe.invalidate_probe()
    r3 = await probe.check(session, "http://127.0.0.1:9931")  # type: ignore[arg-type]
    assert r3.cached is False
    assert len(session.calls) == 2


@pytest.mark.asyncio
async def test_llama_server_stream_sse_tokens_e_erro_pre_token() -> None:
    lines = [
        (f"data: {json.dumps({'choices': [{'delta': {'content': 'Ola '}}]})}\n").encode(),
        (f"data: {json.dumps({'choices': [{'delta': {'content': 'SOTA'}}]})}\n").encode(),
        b"data: [DONE]\n",
    ]
    session = _FakeSession(_FakeResp(200, lines=lines))
    chunks = [
        c
        async for c in lsc.stream_llama_server(
            session,  # type: ignore[arg-type]
            [{"role": "user", "content": "oi"}],
            "e4b",
        )
    ]
    assert "".join(chunks) == "Ola SOTA"

    bad_session = _FakeSession(_FakeResp(503, text_body="model loading"))
    with pytest.raises(ProviderStreamError) as exc_info:
        async for _ in lsc.stream_llama_server(
            bad_session,  # type: ignore[arg-type]
            [{"role": "user", "content": "oi"}],
            "e4b",
        ):
            pass
    assert exc_info.value.provider == "llama-server"
    assert exc_info.value.status_code == 503


def test_iter_candidates_respeita_enable_e_prefer_llama_server(monkeypatch: pytest.MonkeyPatch) -> None:
    from engine import gemma_server  # noqa: PLC0415

    def _labels(enable: bool, prefer: bool) -> tuple[list[str], list[str]]:
        monkeypatch.setattr(gemma_server, "ENABLE_LLAMA_SERVER", enable)
        monkeypatch.setattr(gemma_server, "PREFER_LLAMA_SERVER", prefer)
        local = [
            lbl
            for lbl, _f, _w in gemma_server._iter_local_candidates(  # noqa: SLF001
                None,  # type: ignore[arg-type]
                None,  # type: ignore[arg-type]
                None,  # type: ignore[arg-type]
                [{"role": "user", "content": "oi"}],
                ["e4b"],
                False,
            )
        ]
        cloud = [
            lbl
            for lbl, _f, _w in gemma_server._iter_cloud_candidates(  # noqa: SLF001
                None,  # type: ignore[arg-type]
                None,  # type: ignore[arg-type]
                None,  # type: ignore[arg-type]
                [{"role": "user", "content": "oi"}],
                effective_cloud="gemma-4-e4b-it",
                local_failover_alias="e4b",
                target_model="e4b",
                gemini_key=None,
                openrouter_key=None,
            )
        ]
        return local, cloud

    local, cloud = _labels(enable=False, prefer=True)
    assert not any(lbl.startswith("llama-server:") for lbl in local)
    assert not any(lbl.startswith("llama-server:") for lbl in cloud)

    local, cloud = _labels(enable=True, prefer=True)
    assert local == ["llama-server:e4b", "ollama:e4b"]
    assert not any(lbl.startswith("llama-server:") for lbl in cloud)

    local, cloud = _labels(enable=True, prefer=False)
    assert local == ["ollama:e4b"]
    assert cloud[0] == "llama-server:e4b"
    assert cloud[1] == "gemini:gemma-4-e4b-it"
