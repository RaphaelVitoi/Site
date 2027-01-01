"""Build the network-isolated Code Mode sandbox image declared in code_mode/Dockerfile.sandbox."""

from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DOCKERFILE = ROOT / "code_mode" / "Dockerfile.sandbox"
DEFAULT_CONTEXT = ROOT / "code_mode"
DEFAULT_IMAGE = "nexus-codemode-sandbox:py312"


def build_command(
    image: str = DEFAULT_IMAGE,
    dockerfile: Path = DEFAULT_DOCKERFILE,
    context: Path = DEFAULT_CONTEXT,
) -> list[str]:
    return ["docker", "build", "--file", str(dockerfile), "--tag", image, str(context)]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--image", default=DEFAULT_IMAGE, help="Tag da imagem sandbox")
    ap.add_argument("--dry-run", action="store_true", help="Imprime o comando sem executar")
    args = ap.parse_args(argv)
    cmd = build_command(image=args.image)
    print(" ".join(cmd))
    if args.dry_run:
        return 0
    return subprocess.run(cmd, check=False).returncode


if __name__ == "__main__":
    sys.exit(main())
