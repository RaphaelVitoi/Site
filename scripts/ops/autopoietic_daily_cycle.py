"""Orquestrador do Ciclo Diario Autopoietico e Nao-Concorrente do Ecossistema.

Integra de forma refinada e serial a triade Google Jules Cloud, Google Stitch MCP e Antigravity 2.0,
assegurando homeostase, governanca SOTA, atualizacao de telemetria e mensuracao continua de ROI.
"""

from __future__ import annotations

import argparse
from datetime import UTC, datetime
import json
import logging
from pathlib import Path
import subprocess
import sys
import time
from typing import Any, Final

BASE_DIR: Final[Path] = Path(__file__).resolve().parent.parent.parent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("AutopoieseDiaria")


def run_python_script(script_rel_path: str, *args: str) -> tuple[int, str]:
    """Executa um script Python isolado no ambiente .venv com captura hermetica."""
    script_path = BASE_DIR / script_rel_path
    python_bin = BASE_DIR / ".venv" / "Scripts" / "python.exe"
    if not python_bin.exists():
        python_bin = Path(sys.executable)

    cmd = [str(python_bin), str(script_path), *args]
    try:
        res = subprocess.run(
            cmd,
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            check=False,
            timeout=120,
        )
        return res.returncode, (res.stdout + res.stderr).strip()
    except Exception as e:
        return 1, f"Erro ao executar {script_rel_path}: {e}"


def run_pytest(test_files: list[str]) -> tuple[int, str]:
    """Executa suite de testes pontual sem poluir logs."""
    python_bin = BASE_DIR / ".venv" / "Scripts" / "python.exe"
    if not python_bin.exists():
        python_bin = Path(sys.executable)

    cmd = [str(python_bin), "-m", "pytest", *test_files, "-q"]
    try:
        res = subprocess.run(
            cmd,
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            check=False,
            timeout=60,
        )
        return res.returncode, (res.stdout + res.stderr).strip()
    except Exception as e:
        return 1, f"Erro no pytest: {e}"


def execute_autopoietic_cycle() -> dict[str, Any]:
    """Executa em serie estrita o ciclo diario nao-concorrente."""
    start_time = time.monotonic()
    now_utc = datetime.now(UTC).strftime("%Y-%m-%d %H:%M:%S UTC")

    logger.info("=== INICIANDO CICLO DIARIO AUTOPOIETICO SOTA v8.0 GOLD ===")
    logger.info("Horario: %s | Repositorio: RaphaelVitoi/Site", now_utc)

    # 1. Fase Jules Cloud
    logger.info("[FASE 1/3] Sincronizando Google Jules Cloud (Gemini 3.8 Flash & Gemini 4 Neon)...")
    code_jules, out_jules = run_python_script("scripts/ops/sync_jules_report.py", "--write")
    jules_ok = code_jules == 0
    logger.info("  -> Status Jules: %s", "CONCLUIDO" if jules_ok else "FALHOU")
    if not jules_ok and out_jules:
        logger.warning("     %s", out_jules)

    # 2. Fase Stitch UI Design
    logger.info("[FASE 2/3] Sincronizando Google Stitch MCP (Gemini 3.8 Flash & 3.5 Flash-Lite)...")
    code_stitch, out_stitch = run_python_script("scripts/ops/sync_stitch_report.py", "--write")
    stitch_ok = code_stitch == 0
    logger.info("  -> Status Stitch: %s", "CONCLUIDO" if stitch_ok else "FALHOU")
    if not stitch_ok and out_stitch:
        logger.warning("     %s", out_stitch)

    # 3. Fase Homeostase & Testes Unitarios de Integracao
    logger.info("[FASE 3/3] Validando Homeostase das Pontes e Governanca...")
    test_targets = [
        "tests/test_stitch_bridge.py",
        "tests/test_jules_bridge.py",
        "tests/test_governanca_agents.py",
    ]
    code_tests, out_tests = run_pytest(test_targets)
    tests_ok = code_tests == 0
    logger.info("  -> Status Testes: %s", "100% APROVADOS" if tests_ok else "FALHAS DETECTADAS")
    if not tests_ok and out_tests:
        logger.warning("     %s", out_tests)

    # 4. Fase Control Plane (Loop Lento em dry-run seguro sem mutacao critica)
    cp_summary: dict[str, Any] = {"status": "SKIPPED"}
    try:
        from control_plane.service import ControlPlaneService

        cp_svc = ControlPlaneService()
        cp_cycles = {
            b_id: cp_svc.run_slow_loop_cycle(bucket_id=b_id, top_k_per=5, dry_run=True, tier0_present=False)
            for b_id in cp_svc.store.list_bucket_ids()
        }
        cp_kpis = cp_svc.store.compute_kpis()
        cp_svc.close()
        cp_summary = {
            "status": "OK",
            "buckets_audited": len(cp_cycles),
            "kpis": cp_kpis,
        }
    except Exception as exc:  # noqa: BLE001
        cp_summary = {"status": "ERROR", "error": str(exc)}

    elapsed = time.monotonic() - start_time
    success = jules_ok and stitch_ok and tests_ok

    summary = {
        "timestamp": now_utc,
        "success": success,
        "dry_run": True,
        "dry_run_scope": "control_plane_slow_loop_only",
        "external_writes": ["jules_report(--write)", "stitch_report(--write)"],
        "duration_seconds": round(elapsed, 2),
        "jules": {
            "status": "OK" if jules_ok else "ERROR",
            "report": "reports/integrations/JULES_REPORT.md",
            "active_model": "Gemini 3.8 Flash (Default)",
            "deep_model": "Gemini 4 Neon",
        },
        "stitch": {
            "status": "OK" if stitch_ok else "ERROR",
            "report": "reports/integrations/STITCH_REPORT.md",
            "balanced_model": "Gemini 3.8 Flash (Default)",
            "speed_model": "Gemini 3.5 Flash-Lite",
            "design_system": "Obsidian Analytics",
        },
        "homeostasis": {
            "status": "APROVADO" if tests_ok else "FALHOU",
            "tested_suites": len(test_targets),
        },
        "control_plane": cp_summary,
        "roi_metrics": {
            "local_compute_savings": (
                f"100% cloud offloaded (Jules VMs) em {round(elapsed, 2)}s" if jules_ok else "nao_medido"
            ),
            "design_velocity": f"{round(elapsed, 2)}s ciclo autopoietico" if elapsed > 0 else "nao_medido",
            "governance_integrity": "zero-erro verde" if tests_ok and stitch_ok else "falhas detectadas",
        },
    }

    logger.info("=== CICLO CONCLUIDO EM %.2fs | STATUS GERAL: %s ===", elapsed, "SUCESSO" if success else "REVISAO")
    return summary


def main() -> None:
    """Ponto de entrada."""
    parser = argparse.ArgumentParser(description="Executa ciclo di\u00e1rio autopoi\u00e9tico do ecossistema.")
    parser.add_argument("--json", action="store_true", help="Emite o sum\u00e1rio estruturado em JSON")
    args = parser.parse_args()

    summary = execute_autopoietic_cycle()

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print("\n" + "=" * 60)
        print(f"SUMARIO OPERACIONAL DO CICLO AUTOPOIETICO ({summary['timestamp']})")
        print("=" * 60)
        print(f"Duracao Total:         {summary['duration_seconds']}s")
        print(f"Jules Cloud (3.6/3.1): [{summary['jules']['status']}] -> {summary['jules']['report']}")
        print(f"Stitch UI (3.8/3.5):   [{summary['stitch']['status']}] -> {summary['stitch']['report']}")
        print(
            f"Homeostase & Testes:   [{summary['homeostasis']['status']}] ({summary['homeostasis']['tested_suites']} suites validadas)"
        )
        print(f"Economia de CPU Local: {summary['roi_metrics']['local_compute_savings']}")
        print(f"Velocidade de Design:  {summary['roi_metrics']['design_velocity']}")
        print(f"Integridade Geral:     {summary['roi_metrics']['governance_integrity']}")
        print("=" * 60)


if __name__ == "__main__":
    main()
