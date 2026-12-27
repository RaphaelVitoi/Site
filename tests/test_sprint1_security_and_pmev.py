"""Testes de regressao do Sprint 1: seguranca (SSRF/fleuma_bridge) e 3 bugs PMev Python."""

from __future__ import annotations

from pathlib import Path

import pytest

from engine.fleuma_bridge import BridgePolicyError, validate_proof_argv
from engine.pmev_falsification import evaluate_late_registration_utility
from engine.pmev_mfg_1d import Mfg1DConfig, solve_pmev_mfg_1d
from engine.pmev_spec import TournamentState
from engine.vitoi_perspective_engine import VitoiPerspectiveEngine
from httpmesh.bridge import _validate_outbound_url


class TestHttpMeshSSRFGuard:
    @pytest.mark.parametrize(
        "url",
        [
            "http://169.254.169.254/computeMetadata/v1/",
            "http://metadata.google.internal/computeMetadata/v1/instance/",
            "http://metadata.goog/",
            "file:///etc/passwd",
            "ftp://example.com/data",
            "http://10.0.0.5/internal",
            "http://192.168.1.1/admin",
            "http://169.254.10.20/",
        ],
    )
    def test_rejects_metadata_private_and_non_http(self, url: str) -> None:
        with pytest.raises(ValueError, match=r"bloqueado|nao permitido"):
            _validate_outbound_url(url)

    def test_allows_loopback_and_public_https(self, monkeypatch: pytest.MonkeyPatch) -> None:
        import ipaddress

        from httpmesh import bridge as httpmesh_bridge

        monkeypatch.delenv("HTTPMESH_ALLOW_LOOPBACK", raising=False)
        monkeypatch.delenv("K_SERVICE", raising=False)
        monkeypatch.delenv("CLOUD_RUN_JOB", raising=False)
        monkeypatch.setattr(httpmesh_bridge, "_resolve_host_ips", lambda _h: [ipaddress.ip_address("93.184.216.34")])
        assert _validate_outbound_url("http://127.0.0.1:17042/health") == "http://127.0.0.1:17042/health"
        assert _validate_outbound_url("http://localhost:8731/ping") == "http://localhost:8731/ping"
        assert _validate_outbound_url("https://api.example.com/hook") == "https://api.example.com/hook"

    def test_rejects_dns_rebinding_ipv4_mapped_and_cloud_run_loopback(self, monkeypatch: pytest.MonkeyPatch) -> None:
        import ipaddress

        from httpmesh import bridge as httpmesh_bridge

        monkeypatch.setattr(httpmesh_bridge, "_resolve_host_ips", lambda _h: [ipaddress.ip_address("169.254.169.254")])
        with pytest.raises(ValueError, match="bloqueado"):
            _validate_outbound_url("http://169.254.169.254.nip.io/computeMetadata/v1/")

        with pytest.raises(ValueError, match="bloqueado"):
            _validate_outbound_url("http://[::ffff:169.254.169.254]/computeMetadata/v1/")

        monkeypatch.delenv("HTTPMESH_ALLOW_LOOPBACK", raising=False)
        monkeypatch.setenv("K_SERVICE", "vitoi-nexus-api")
        with pytest.raises(ValueError, match="loopback bloqueado"):
            _validate_outbound_url("http://127.0.0.1:17042/health")

    def test_allows_explicit_env_allowlist(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setenv("HTTPMESH_ALLOWED_HOSTS", "10.20.30.40")
        assert _validate_outbound_url("http://10.20.30.40:8080/ok") == "http://10.20.30.40:8080/ok"

    def test_clients_disables_follow_redirects(self) -> None:
        clients_src = (Path(__file__).resolve().parent.parent / "httpmesh" / "clients.py").read_text(encoding="utf-8")
        assert "follow_redirects=False" in clients_src
        assert "follow_redirects=True" not in clients_src


class TestFleumaBridgeHardening:
    def test_rejects_pytest_override_ini_flag(self, tmp_path: Path) -> None:
        (tmp_path / "tests").mkdir()
        (tmp_path / "tests" / "test_ok.py").write_text("def test_ok(): pass\n", encoding="utf-8")
        with pytest.raises(BridgePolicyError):
            validate_proof_argv(["pytest", "-o", "addopts=-p", "tests/test_ok.py"], tmp_path)

    def test_rejects_executable_path_outside_venv(self, tmp_path: Path) -> None:
        (tmp_path / "tests").mkdir()
        (tmp_path / "tests" / "test_ok.py").write_text("def test_ok(): pass\n", encoding="utf-8")
        with pytest.raises(BridgePolicyError, match="fora de .venv"):
            validate_proof_argv(["C:/Windows/System32/python.exe", "-m", "pytest", "tests/test_ok.py"], tmp_path)
        with pytest.raises(BridgePolicyError, match="fora de .venv"):
            validate_proof_argv(["/tmp/pytest", "tests/test_ok.py"], tmp_path)

    def test_allows_executable_inside_venv(self, tmp_path: Path) -> None:
        venv_bin = tmp_path / ".venv" / "Scripts"
        venv_bin.mkdir(parents=True)
        py = venv_bin / "python.exe"
        py.write_bytes(b"")
        (tmp_path / "tests").mkdir()
        (tmp_path / "tests" / "test_ok.py").write_text("def test_ok(): pass\n", encoding="utf-8")
        tokens = validate_proof_argv([str(py), "-m", "pytest", "-q", "tests/test_ok.py"], tmp_path)
        assert tokens[0] == str(py)


class TestPmevSprint1Fixes:
    def test_mdf_pmev_chipev_nesting_and_monotonicity(self) -> None:
        chipev = VitoiPerspectiveEngine.calculate_janda_vitoi_defense(pot_size=100.0, bet_size=100.0, bubble_factor=1.0)
        assert chipev["mdf_pmev"] == chipev["mdf_chipev"] == 0.5000

        icm = VitoiPerspectiveEngine.calculate_janda_vitoi_defense(pot_size=100.0, bet_size=100.0, bubble_factor=1.5)
        assert icm["mdf_pmev"] < icm["mdf_chipev"]

    def test_h9_late_registration_measures_icm_redistribution_even_zero_rake(self) -> None:
        state = TournamentState(stacks=(5000.0, 2000.0, 1000.0), payouts=(60.0, 30.0, 10.0))
        res = evaluate_late_registration_utility(
            before_state=state,
            entrant_stack=1000.0,
            buy_in=10.0,
            rake_pct=0.0,
        )
        assert res.is_non_conserved_in_utility is True
        assert res.conservation_error_t_dollars > 0.0

    def test_mfg_fpk_coupled_to_prior_kappa(self) -> None:
        base_cfg = Mfg1DConfig(edge_drift=40.0, prior_kappa=None)
        scaled_cfg = Mfg1DConfig(edge_drift=40.0, prior_kappa=0.5)
        res_base = solve_pmev_mfg_1d(base_cfg)
        res_scaled = solve_pmev_mfg_1d(scaled_cfg)
        assert res_base.bust_mass_curve[-1] != res_scaled.bust_mass_curve[-1]
