#!/usr/bin/env bash
# Runs INSIDE a per-workspace sandbox (from the authenticated snapshot).
# Ensures the primary checkout is at ORCA_REPO_REF and deps are installed
# for that commit (marker .orca-env-built; reinstall only on change).
# Stdout stays clean except the ORCA_ENSURE_OK sentinel; progress -> stderr.
set -euo pipefail
umask 077
trap 'rm -f /tmp/askpass.sh' EXIT
if [ -z "${GH_TOKEN:-}" ] && [ ! -t 0 ]; then
  IFS= read -r GH_TOKEN || true
  export GH_TOKEN
fi

case "${ORCA_PROJECT_ROOT:-}" in
  /*) ;;
  *) echo "ORCA_PROJECT_ROOT must be an absolute path, got: ${ORCA_PROJECT_ROOT:-<empty>}" >&2; exit 1 ;;
esac
case "$ORCA_PROJECT_ROOT" in
  *:* | *" "*) echo "ORCA_PROJECT_ROOT looks mangled by local path conversion: $ORCA_PROJECT_ROOT" >&2; exit 1 ;;
esac

# Credential helper that reads GH_TOKEN from the environment at git runtime
# (the token itself is never written anywhere). Single-quoted on purpose: the
# $GH_TOKEN reference must land literally in the config, not expand now.
git config --global credential.helper '!f() { if [ -n "$GH_TOKEN" ]; then echo username=x-access-token; echo "password=$GH_TOKEN"; fi; }; f'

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

if [ ! -d "${ORCA_PROJECT_ROOT}/.git" ]; then
  mkdir -p "$(dirname "$ORCA_PROJECT_ROOT")"
  setup_askpass
  git clone "$ORCA_REPO_URL" "$ORCA_PROJECT_ROOT"
  rm -f /tmp/askpass.sh
fi

cd "$ORCA_PROJECT_ROOT"
setup_askpass
git fetch origin "$ORCA_REPO_REF"
target="$(git rev-parse FETCH_HEAD)"
current="$(git rev-parse HEAD 2>/dev/null || true)"
if [ "$current" != "$target" ]; then
  git checkout -B "$ORCA_REPO_REF" FETCH_HEAD
fi
rm -f /tmp/askpass.sh

if [ ! -f .orca-env-built ] || [ "$(cat .orca-env-built)" != "$target" ]; then
  python3 scripts/ops/orca_worktree_bootstrap.py --install --json >&2
  printf '%s' "$target" > .orca-env-built
fi

echo "ORCA_ENSURE_OK"
