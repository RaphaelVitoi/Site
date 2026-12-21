#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re

SOTA_BLOCK = """# ==============================================================================
# SOTA ENVIRONMENT & INTEROP CONFIGURATION
# ==============================================================================
# Correct PATH additions
if [ -d "$HOME/.local/bin" ] ; then
    case ":${PATH}:" in
        *:"$HOME/.local/bin":*) ;;
        *) export PATH="$HOME/.local/bin:$PATH" ;;
    esac
fi

# Environment optimizations
export UV_PROJECT_ENVIRONMENT=.venv-wsl
export PYTHONDONTWRITEBYTECODE=1
export NODE_OPTIONS="--max-old-space-size=4096"

# SOTA Interop: Symmetrical command wrappers for Windows Host
win-powershell() { powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "$*"; }
win-nexus() { powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "uv run nexus $*"; }
win-python() { python.exe "$@"; }
win-uv() { uv.exe "$@"; }
win-npm() { npm.cmd "$@"; }
win-npx() { npx.cmd "$@"; }
# ==============================================================================
"""


def update_root_bashrc(root_home: Path) -> None:
    path = root_home / ".bashrc"
    print(f"Updating {path}...")
    content = (
        """# ~/.bashrc: executed by bash(1) for non-login shells.

# Note: PS1 is set in /etc/profile, and the default umask is defined
# in /etc/login.defs. You should not need this unless you want different
# defaults for root.
# PS1='${debian_chroot:+($debian_chroot)}\\h:\\w\\$ '
# umask 022

# You may uncomment the following lines if you want `ls' to be colorized:
# export LS_OPTIONS='--color=auto'
# eval "$(dircolors)"
# alias ls='ls $LS_OPTIONS'
# alias ll='ls $LS_OPTIONS -l'
# alias l='ls $LS_OPTIONS -lA'

# Some more alias to avoid making mistakes:
# alias rm='rm -i'
# alias cp='cp -i'
# alias mv='mv -i'

"""
        + SOTA_BLOCK
    )
    path.write_text(content, encoding="utf-8")


def update_root_profile(root_home: Path) -> None:
    path = root_home / ".profile"
    print(f"Updating {path}...")
    content = """# ~/.profile: executed by Bourne-compatible login shells.

if [ "$BASH" ]; then
  if [ -f ~/.bashrc ]; then
    . ~/.bashrc
  fi
fi

# Environment optimizations
export UV_PROJECT_ENVIRONMENT=.venv-wsl
export PYTHONDONTWRITEBYTECODE=1
export NODE_OPTIONS="--max-old-space-size=4096"
"""
    path.write_text(content, encoding="utf-8")


def update_user_bashrc(user_home: Path) -> None:
    path = user_home / ".bashrc"
    print(f"Updating {path}...")
    lines = path.read_text(encoding="utf-8")

    # Locate where the early return is, and insert SOTA_BLOCK before it
    interactive_regex = re.compile(
        r"(# If not running interactively, don't do anything\s+case \$- in.*?esac)", re.DOTALL
    )

    # Strip any existing SOTA blocks to avoid duplicates
    lines = re.sub(
        r"# ==============================================================================.*?# ==============================================================================\n",
        "",
        lines,
        flags=re.DOTALL,
    )
    # Remove any existing exports that match our optimized ones
    lines = re.sub(r"export UV_PROJECT_ENVIRONMENT=.venv-wsl\n?", "", lines)

    match = interactive_regex.search(lines)
    if match:
        idx = match.start()
        new_content = lines[:idx] + SOTA_BLOCK + "\n" + lines[idx:]
    else:
        # Fallback to appending at the top
        new_content = SOTA_BLOCK + "\n" + lines

    path.write_text(new_content, encoding="utf-8")


def update_user_profile(user_home: Path) -> None:
    path = user_home / ".profile"
    print(f"Updating {path}...")
    content = path.read_text(encoding="utf-8")

    # Strip existing SOTA variables
    content = re.sub(r"export UV_PROJECT_ENVIRONMENT=.venv-wsl\n?", "", content)
    content = re.sub(r"export PYTHONDONTWRITEBYTECODE=1\n?", "", content)
    content = re.sub(r"export NODE_OPTIONS=[^\n]*\n?", "", content)

    # Append environment optimizations at the end
    content = (
        content.rstrip()
        + '\n\n# Environment optimizations\nexport UV_PROJECT_ENVIRONMENT=.venv-wsl\nexport PYTHONDONTWRITEBYTECODE=1\nexport NODE_OPTIONS="--max-old-space-size=4096"\n'
    )

    path.write_text(content, encoding="utf-8")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Atualiza perfis .bashrc/.profile do ambiente WSL.")
    parser.add_argument(
        "--root-home",
        type=Path,
        default=Path(os.environ["WSL_ROOT_HOME"]) if os.environ.get("WSL_ROOT_HOME") else Path("/", "root"),
        help="Diretorio home do usuario root (ou env WSL_ROOT_HOME).",
    )
    parser.add_argument(
        "--user-home",
        type=Path,
        default=Path(os.environ["WSL_USER_HOME"]) if os.environ.get("WSL_USER_HOME") else Path.home(),
        help="Diretorio home do usuario (ou env WSL_USER_HOME).",
    )
    return parser.parse_args(argv)


if __name__ == "__main__":
    args = parse_args()
    update_root_bashrc(args.root_home)
    update_root_profile(args.root_home)
    update_user_bashrc(args.user_home)
    update_user_profile(args.user_home)
    print("WSL profiles updated successfully.")
