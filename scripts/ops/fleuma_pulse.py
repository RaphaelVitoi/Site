#!/usr/bin/env python3
"""CLI do pulso efemero da Equipe Fleuma (Vermelho) -- braco da casa Nod.

Uso:
  python scripts/ops/fleuma_pulse.py \
      --objective "corrigir X sem tocar fora do contrato" \
      --target-lock engine/exemplo.py tests/test_exemplo.py \
      --proof-cmd "python -m pytest tests/test_exemplo.py -q"

Contrato: 10-90 s, in-place, zero daemon, zero memoria persistente, Target Lock
de 1-4 arquivos, prova independente em Crux (Tri-State) e cinza fertil em Cinis.
Nunca faz commit/push. Em falha, reverte as edicoes (rollback).

Exit codes: 0 SUCESSO | 2 FRAGIL | 3 FALHOU | 4 contrato invalido.
"""

from __future__ import annotations

import argparse
import asyncio
from collections.abc import Generator
import contextlib
import json
from pathlib import Path
import shlex
import sys
from typing import Any

SITE_ROOT = Path(__file__).resolve().parents[2]
if str(SITE_ROOT) not in sys.path:
    sys.path.insert(0, str(SITE_ROOT))

from engine.fleuma_bridge import BridgePolicyError, validate_proof_argv  # noqa: E402  # Record-Id: registro-2026-12-18-fleuma-pulso-real-e-cascata
from engine.fleuma_pulse import (  # noqa: E402  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso
    DEFAULT_ANTECIPATION_MIN,
    DEFAULT_BUDGET_S,
    FLUID_THINKING_LEVEL,
    VERDICT_FRAGIL,
    VERDICT_SUCESSO,
    CruxMode,
    PulseContractError,
    build_target_lock,
    run_pulse,
)

EXIT_CODES = {VERDICT_SUCESSO: 0, VERDICT_FRAGIL: 2, "FALHOU": 3}


async def _run_pulse_async(
    contract: Any,
    client: Any,
    *,
    crux_mode: CruxMode = "auto",
    thinking_level: str = FLUID_THINKING_LEVEL,
) -> Any:
    from llm.session import close_all_http_sessions  # noqa: PLC0415  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

    try:
        return await run_pulse(contract, client, crux_mode=crux_mode, thinking_level=thinking_level)
    finally:
        await close_all_http_sessions()


def parse_proof_cmd(raw: str) -> list[str]:
    text = (raw or "").strip()
    if not text:
        return []
    if text.startswith("["):
        data = json.loads(text)
        if not isinstance(data, list) or not all(isinstance(x, str) for x in data):
            raise PulseContractError("--proof-cmd em JSON precisa ser lista de strings")
        return data
    return shlex.split(text, posix=True)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Pulso cirurgico efemero da Equipe Fleuma (Vermelho) -- casa Nod, braco Fleuma.",
        epilog=(
            "Exemplo de prova: --proof-cmd 'python -m pytest tests/test_x.py -q' "
            'ou --proof-cmd \'["python","-m","pytest","tests/test_x.py","-q"]\'. '
            "Use barras '/' em caminhos Windows para evitar escape do shlex."
        ),
    )
    parser.add_argument("--repo", default=str(SITE_ROOT), help="raiz do repositorio (default: Site)")
    parser.add_argument("--objective", required=True, help="objetivo cirurgico do pulso")
    parser.add_argument(
        "--target-lock",
        nargs="+",
        required=True,
        metavar="ARQUIVO",
        help="1 a 4 arquivos relativos ao repo que o pulso pode tocar",
    )
    parser.add_argument("--proof-cmd", required=True, help="comando de prova independente (argv)")
    parser.add_argument(
        "--budget",
        type=float,
        default=DEFAULT_BUDGET_S,
        help=f"orcamento em segundos ({DEFAULT_BUDGET_S:.0f} default; faixa 10-90)",
    )
    parser.add_argument(
        "--antevisao-min",
        type=float,
        default=DEFAULT_ANTECIPATION_MIN,
        help="limiar minimo de antevisao A de Acies (0..1; default 0.75)",
    )
    parser.add_argument(
        "--crux-mode",
        choices=("auto", "fork", "deterministic"),
        default="auto",
        help="modo da Diastole/Crux no pulso fluido (default: auto)",
    )
    parser.add_argument(
        "--thinking-level",
        choices=("low", "medium", "high"),
        default=FLUID_THINKING_LEVEL,
        help=f"nivel de raciocinio do pulso fluido (default: {FLUID_THINKING_LEVEL})",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="apenas valida o Target Lock e imprime o contrato congelado (sem chamar LLM)",
    )
    parser.add_argument("--json", action="store_true", help="imprime o resultado completo em JSON")
    return parser


def _render_human(result: dict) -> str:
    dev = result.get("devolutorio", {})
    cinza = result.get("cinza_fertil", {})
    lines = [
        f"FLEUMA PULSE -- {result.get('verdict')} "
        f"({result.get('duration_ms', 0):.0f} ms de {result.get('budget_s', 0):.0f} s)",
    ]
    if result.get("error"):
        lines.append(f"erro: {result['error']}")
    for label, key in (
        ("mudou", "mudou"),
        ("verificado", "verificado"),
        ("nao verificado", "nao_verificado"),
        ("resta", "resta"),
    ):
        items = dev.get(key) or []
        lines.append(f"{label}: " + ("; ".join(items) if items else "-"))
    lines.append(f"cinza fertil: {cinza.get('tipo', 'nenhuma')} -- {cinza.get('resumo', '')}")
    if result.get("rolled_back"):
        lines.append("rollback: edicoes revertidas ao estado original")
    return "\n".join(lines)


@contextlib.contextmanager
def _stdio_utf8() -> Generator[None]:
    """Garante UTF-8 no stdout/stderr do console Windows."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            with contextlib.suppress(ValueError, OSError):
                reconfigure(encoding="utf-8", errors="replace")
    yield


def main(argv: list[str] | None = None) -> int:
    with _stdio_utf8():
        parser = _build_parser()
        args = parser.parse_args(argv)
        try:
            proof_argv = parse_proof_cmd(args.proof_cmd)
            validate_proof_argv(proof_argv, args.repo)
            contract = build_target_lock(
                args.repo,
                args.target_lock,
                args.objective,
                proof_argv,
                budget_s=args.budget,
                anticipation_min=args.antevisao_min,
            )
        except (PulseContractError, BridgePolicyError, json.JSONDecodeError) as exc:
            sys.stderr.write(f"contrato invalido: {exc}\n")
            return 4
        if args.check:
            text = json.dumps(contract.to_dict(), ensure_ascii=False, indent=2)
            sys.stdout.write(text + "\n")
            return 0
        from llm.client import fleuma_client  # noqa: PLC0415  # Record-Id: registro-2026-12-17-fleuma-casa-nod-e-pulso

        result = asyncio.run(
            _run_pulse_async(
                contract,
                fleuma_client,
                crux_mode=args.crux_mode,
                thinking_level=args.thinking_level,
            )
        )
        data = result.to_dict()
        if args.json:
            sys.stdout.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        else:
            sys.stdout.write(_render_human(data) + "\n")
        return EXIT_CODES.get(result.verdict, 3)


if __name__ == "__main__":
    raise SystemExit(main())
