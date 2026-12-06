#!/usr/bin/env python3
# ruff: noqa: N999
"""Sync shared SOTA Trio Bus & Mesh Protocol into all three Chrome extensions.

Copies from extensions/_shared/sota-bus/:
  - sota-bus.js       -> sota-chrome-cockpit, tab-autocomplete-nano, promptive-sentry-1.1.20
  - mesh-protocol.js  -> shared/mesh-protocol.js in the same three extensions

Usage:
    python scripts/ops/sync-bus.py [--check]
"""

import argparse
import filecmp
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent.parent.parent.parent  # .gemini/ (parent of Site/)
SHARED_DIR = ROOT / "extensions" / "_shared" / "sota-bus"
TRIO_EXTENSIONS = (
    "sota-chrome-cockpit",
    "tab-autocomplete-nano",
    "promptive-sentry-1.1.20",
)
SYNC_SPECS: tuple[tuple[Path, list[Path]], ...] = (
    (
        SHARED_DIR / "sota-bus.js",
        [ROOT / "extensions" / ext / "sota-bus.js" for ext in TRIO_EXTENSIONS],
    ),
    (
        SHARED_DIR / "mesh-protocol.js",
        [ROOT / "extensions" / ext / "shared" / "mesh-protocol.js" for ext in TRIO_EXTENSIONS],
    ),
)


def sync(*, check: bool = False) -> bool:
    all_ok = True
    for shared, targets in SYNC_SPECS:
        if not shared.exists():
            print(f"[ERROR] Shared file not found: {shared}")
            return False

        for target in targets:
            if check:
                if not target.exists():
                    print(f"[MISSING] {target}")
                    all_ok = False
                elif not filecmp.cmp(shared, target, shallow=False):
                    print(f"[DRIFT] {target} differs from shared")
                    all_ok = False
                else:
                    print(f"[OK] {target} in sync")
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(shared, target)
                print(f"[SYNCED] {target}")

    return all_ok


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync SOTA Trio Bus & Mesh Protocol")
    parser.add_argument("--check", action="store_true", help="Check sync status without modifying")
    args = parser.parse_args()

    success = sync(check=args.check)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
