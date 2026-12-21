"""Testes de regressao da Onda 5: hardening de borda CORS/files/docker-compose."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from aiohttp.test_utils import make_mocked_request
import pytest

from api.v1 import handlers_files, middleware


class TestCorsCloudRunHardening:
    def test_allows_localhost_locally(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.delenv("K_SERVICE", raising=False)
        monkeypatch.delenv("CLOUD_RUN_JOB", raising=False)
        monkeypatch.delenv("NEXUS_ALLOW_LOCALHOST_CORS", raising=False)
        assert middleware._origin_is_trusted("http://localhost:3000") is True
        assert middleware._origin_is_trusted("http://127.0.0.1:3000") is True

    def test_blocks_localhost_in_cloud_run_by_default(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("K_SERVICE", "vitoi-nexus-api")
        monkeypatch.delenv("NEXUS_ALLOW_LOCALHOST_CORS", raising=False)
        monkeypatch.delenv("NEXUS_TRUSTED_ORIGINS", raising=False)
        assert middleware._origin_is_trusted("http://localhost:3000") is False
        assert middleware._origin_is_trusted("http://127.0.0.1:3000") is False
        assert middleware._origin_is_trusted("http://[::1]:3000") is False

    def test_allows_localhost_in_cloud_run_with_explicit_opt_in(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("CLOUD_RUN_JOB", "vitoi-job")
        monkeypatch.setenv("NEXUS_ALLOW_LOCALHOST_CORS", "1")
        assert middleware._origin_is_trusted("http://localhost:3000") is True

    def test_explicit_trusted_origins_still_accepted_in_cloud_run(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("K_SERVICE", "vitoi-nexus-api")
        monkeypatch.setenv("NEXUS_TRUSTED_ORIGINS", "https://app.vitoi.example")
        monkeypatch.delenv("NEXUS_ALLOW_LOCALHOST_CORS", raising=False)
        assert middleware._origin_is_trusted("https://app.vitoi.example") is True
        assert middleware._origin_is_trusted("http://localhost:3000") is False


class TestHandleFilesCreateBlocksBinaries:
    @pytest.mark.parametrize("ext", [".exe", ".pdf"])
    async def test_rejects_blocked_extension_with_415(self, tmp_path: Path, ext: str) -> None:
        target = tmp_path / f"payload{ext}"
        req = make_mocked_request("POST", "/api/files/create")

        async def _fake_json(_req: object) -> dict[str, str]:
            return {"path": str(target), "content": "x"}

        with (
            patch.object(handlers_files, "_read_json_object", _fake_json),
            patch.object(handlers_files, "_resolve_write_target", return_value=target),
        ):
            resp = await handlers_files.handle_files_create(req)

        assert resp.status == 415
        assert not target.exists()


def test_infra_docker_compose_pins_n8n_and_binds_loopback() -> None:
    compose = (Path(__file__).resolve().parent.parent / "infra" / "docker-compose.yml").read_text(encoding="utf-8")
    assert "n8nio/n8n:latest" not in compose
    assert "n8nio/n8n:${N8N_VERSION:-1.88.0}" in compose
    assert '"127.0.0.1:${N8N_PORT:-5678}:5678"' in compose
    assert '"127.0.0.1:${RAGFLOW_HTTP_PORT:-9382}:80"' in compose
    assert '"127.0.0.1:${RAGFLOW_API_PORT:-9380}:9380"' in compose
    assert '"127.0.0.1:${RAGFLOW_GRPC_PORT:-9381}:9381"' in compose
