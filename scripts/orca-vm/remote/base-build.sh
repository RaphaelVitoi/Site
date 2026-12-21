#!/usr/bin/env bash
# Runs INSIDE a fresh Vercel Sandbox. Builds the base image layer:
# apt tools, Orca headless server (official tarball, sha256-verified),
# Site clone at ORCA_REPO_REF, deps installed via the same bootstrap that
# scripts.setup runs, dev.db seeded. Local wrapper captures stdout; the
# last stdout line must be the ORCA_BASE_BUILD_OK sentinel. Progress -> stderr.
set -euo pipefail
umask 077
trap 'rm -f /tmp/askpass.sh' EXIT
if [ -z "${GH_TOKEN:-}" ] && [ ! -t 0 ]; then
  IFS= read -r GH_TOKEN || true
  export GH_TOKEN
fi

# Fail fast with a readable message if the local Windows shell mangled the
# sandbox path (MSYS2 conversion turns /vercel/site into C:/.../vercel/site,
# whose embedded colon/space then breaks npm script resolution downstream).
case "${ORCA_PROJECT_ROOT:-}" in
  /*) ;;
  *) echo "ORCA_PROJECT_ROOT must be an absolute path, got: ${ORCA_PROJECT_ROOT:-<empty>}" >&2; exit 1 ;;
esac
case "$ORCA_PROJECT_ROOT" in
  *:* | *" "*) echo "ORCA_PROJECT_ROOT looks mangled by local path conversion: $ORCA_PROJECT_ROOT" >&2; exit 1 ;;
esac

SUDO=""
if [ "$(id -u)" -ne 0 ]; then SUDO="sudo"; fi

export DEBIAN_FRONTEND=noninteractive
$SUDO apt-get update -qq
$SUDO apt-get install -y -qq \
  ca-certificates curl git gnupg jq python3 python-is-python3 \
  build-essential pkg-config > /tmp/orca-apt.log 2>&1 \
  || { tail -50 /tmp/orca-apt.log >&2; exit 1; }

# --- Toolchain present in the universal image; install only what is missing.
if ! command -v node >/dev/null 2>&1; then
  curl -fsSL https://deb.nodesource.com/setup_24.x | $SUDO -E bash - >/dev/null 2>&1
  $SUDO apt-get install -y -qq nodejs >> /tmp/orca-apt.log 2>&1
fi
if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null 2>&1
  $SUDO ln -sf "$HOME/.local/bin/uv" /usr/local/bin/uv
fi
if ! command -v gh >/dev/null 2>&1; then
  $SUDO mkdir -p -m755 /usr/share/keyrings
  curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg \
    | $SUDO dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg status=none
  $SUDO chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" \
    | $SUDO tee /etc/apt/sources.list.d/github-cli.list >/dev/null
  $SUDO apt-get update -qq && $SUDO apt-get install -y -qq gh >> /tmp/orca-apt.log 2>&1
fi
if ! command -v opencode >/dev/null 2>&1; then
  curl -fsSL https://opencode.ai/install | bash >/dev/null 2>&1
  $SUDO ln -sf "$HOME/.opencode/bin/opencode" /usr/local/bin/opencode
fi

# --- Orca headless server from the official release tarball (version-matched
# to the desktop build in state; never improvise the serve flags downstream).
case "$(uname -m)" in
  x86_64) label="x64"; sha="${ORCA_SERVER_SHA256_X64:?}" ;;
  aarch64 | arm64) label="arm64"; sha="${ORCA_SERVER_SHA256_ARM64:?}" ;;
  *) echo "unsupported arch: $(uname -m)" >&2; exit 1 ;;
esac
asset="orca-server-linux-${label}.tar.gz"
url="https://github.com/stablyai/orca/releases/download/v${ORCA_SERVER_VERSION}/${asset}"
curl -fsSL -o "/tmp/${asset}" "$url"
printf '%s  %s\n' "$sha" "/tmp/${asset}" | sha256sum -c - >&2
$SUDO rm -rf "/opt/orca-server-${ORCA_SERVER_VERSION}-linux-${label}"
$SUDO tar -xzf "/tmp/${asset}" -C /opt
bindir="/opt/orca-server-${ORCA_SERVER_VERSION}-linux-${label}/bin"
$SUDO ln -sf "${bindir}/orca-ide" /usr/local/bin/orca-ide
$SUDO ln -sf "${bindir}/orca-ide" /usr/local/bin/orca
orca-ide serve --help >/dev/null 2>&1 || { echo "orca-ide serve smoke check failed" >&2; exit 1; }

# --- Clone / fetch Site with the ephemeral token via GIT_ASKPASS (the helper
# references $GH_TOKEN at git runtime; the token itself is never written).
setup_askpass() {
  rm -f /tmp/askpass.sh
  if [ -n "${GH_TOKEN:-}" ]; then
    cat > /tmp/askpass.sh <<'EOS'
#!/usr/bin/env bash
case "$1" in
  *Username*) echo x-access-token ;;
  *Password*) echo "$GH_TOKEN" ;;
esac
EOS
    chmod 700 /tmp/askpass.sh
    export GIT_ASKPASS=/tmp/askpass.sh
  fi
  export GIT_TERMINAL_PROMPT=0
}

setup_askpass
if [ -d "${ORCA_PROJECT_ROOT}/.git" ]; then
  cd "$ORCA_PROJECT_ROOT"
  git fetch origin "$ORCA_REPO_REF"
  git checkout -B "$ORCA_REPO_REF" FETCH_HEAD
else
  mkdir -p "$(dirname "$ORCA_PROJECT_ROOT")"
  git clone "$ORCA_REPO_URL" "$ORCA_PROJECT_ROOT"
  cd "$ORCA_PROJECT_ROOT"
  git checkout -B "$ORCA_REPO_REF" "origin/${ORCA_REPO_REF}"
fi
rm -f /tmp/askpass.sh

# --- Deps + seeded dev.db, through the exact path scripts.setup will run.
python3 scripts/ops/orca_worktree_bootstrap.py --install --json >&2
git rev-parse HEAD > .orca-env-built

for c in git node npm uv gh python3 python opencode orca-ide; do
  printf '%s=%s\n' "$c" "$(command -v "$c" || echo MISSING)" >&2
done
printf 'ORCA_BASE_COMMIT=%s\n' "$(git rev-parse HEAD)"
printf 'ORCA_OPENCODE_VERSION=%s\n' "$(opencode --version 2>/dev/null | head -1)"
echo "ORCA_BASE_BUILD_OK"
