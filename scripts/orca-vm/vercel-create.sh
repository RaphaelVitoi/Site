#!/usr/bin/env bash
# Orca recipe `create` (local side; on Windows launched via vercel-create.cmd
# -> Git Bash). Boots a per-workspace sandbox from the authenticated snapshot
# recorded in vercel-state.json, ensures the primary checkout, starts
# `orca-ide serve --recipe-json`, and prints ONE recipe-result JSON object.
# Progress/errors -> stderr only; stdout is reserved for the result.
set -euo pipefail
# MSYS2 (Git Bash on Windows) rewrites unix-path arguments (e.g. the
# ORCA_PROJECT_ROOT=/vercel/site env value) into Windows paths when spawning
# native binaries like vercel.cmd; that corruption breaks the sandbox build.
export MSYS_NO_PATHCONV=1

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STATE_FILE="${SCRIPT_DIR}/vercel-state.json"

native_path() {
  if command -v cygpath >/dev/null 2>&1; then cygpath -w "$1"; else printf '%s' "$1"; fi
}

state_value() {
  [ -f "$STATE_FILE" ] || { printf '%s' ""; return; }
  node -e 'const fs=require("node:fs");try{const d=JSON.parse(fs.readFileSync(process.argv[1],"utf8"));const v=d[process.argv[2]];process.stdout.write(v===undefined||v===null?"":String(v))}catch{process.stdout.write("")}' "$(native_path "$STATE_FILE")" "$1" 2>/dev/null || printf '%s' ""
}
pick() {
  if [ -n "${1:-}" ]; then printf '%s' "$1";
  elif v="$(state_value "$2")" && [ -n "$v" ]; then printf '%s' "$v";
  else printf '%s' "$3"; fi
}

scope="$(pick "${ORCA_VM_SCOPE:-}" scope raphael-vitois-projects)"
project="$(pick "${ORCA_VM_PROJECT:-}" project vercel-sandbox-default-project)"
port="$(pick "${ORCA_VM_PORT:-}" port 7331)"
repo_url="$(pick "${ORCA_VM_REPO_URL:-}" repoUrl https://github.com/RaphaelVitoi/Site.git)"
repo_ref="$(pick "${ORCA_REPO_REF:-${ORCA_VM_REPO_REF:-}}" repoRef master)"
project_root="$(pick "${ORCA_PROJECT_ROOT:-${ORCA_VM_PROJECT_ROOT:-}}" projectRoot /vercel/site)"
snapshot_id="$(state_value snapshotId)"
[ -n "$snapshot_id" ] || { echo "snapshotId missing in vercel-state.json - build the base and auth snapshots first" >&2; exit 1; }

gh_token="${GH_TOKEN:-${GITHUB_TOKEN:-}}"
if [ -z "$gh_token" ] && command -v gh >/dev/null 2>&1; then
  gh_token="$(gh auth token 2>/dev/null || true)"
fi

vercel_args=()
[ -n "$scope" ] && vercel_args+=(--scope "$scope")
[ -n "$project" ] && vercel_args+=(--project "$project")

recipe_id="${ORCA_RECIPE_ID:-vercel-sandbox-site}"
recipe_id="${recipe_id//./-}"
instance_id="${ORCA_VM_INSTANCE_ID:-local-$(date +%s)}"
max_recipe_id_length=$((128 - ${#instance_id} - 6))
[ "$max_recipe_id_length" -gt 0 ] || { echo "ORCA_VM_INSTANCE_ID is too long for a Vercel sandbox name" >&2; exit 1; }
name="orca-${recipe_id:0:max_recipe_id_length}-${instance_id}"

# Arm cleanup BEFORE create so a failing create cannot leak a paid sandbox.
cleanup_on_error() {
  if [ "$?" -ne 0 ]; then
    vercel sandbox remove "$name" ${vercel_args[@]+"${vercel_args[@]}"} >/dev/null 2>&1 || true
  fi
}
trap cleanup_on_error EXIT

echo "Creating sandbox $name from snapshot $snapshot_id..." >&2
# Log file, not $(...): command substitution waits for pipe EOF, which a
# detached CLI helper can hold open long after create itself finished
# (observed hang; the same create uncaptured returns in seconds).
create_log="$(mktemp)"
if ! vercel sandbox create --name "$name" --snapshot "$snapshot_id" \
      --timeout 45m --vcpus 4 --publish-port "$port" \
      --tag "orca-recipe=$recipe_id" --tag "orca-instance=$instance_id" \
      ${vercel_args[@]+"${vercel_args[@]}"} >"$create_log" 2>&1; then
  cat "$create_log" >&2
  echo "sandbox create failed" >&2
  exit 1
fi
create_output="$(cat "$create_log")"
printf '%s\n' "$create_output" >&2

public_url="$(vercel sandbox domain "$name" "$port" ${vercel_args[@]+"${vercel_args[@]}"} 2>/dev/null \
  | grep -oE 'https://[^[:space:]]+' | head -1 || true)"
if [ -z "$public_url" ]; then
  public_url="$(printf '%s\n' "$create_output" | sed -nE 's#.*(https://[^[:space:]]+\.vercel\.run).*#\1#p' | head -1)"
fi
[ -n "$public_url" ] || { echo "no published URL for sandbox $name" >&2; exit 1; }
pairing_ws="wss://${public_url#https://}"
pairing_ws="${pairing_ws%/}"

vercel sandbox write "$name" /tmp/orca-ensure-repo.sh --mode 755 \
  ${vercel_args[@]+"${vercel_args[@]}"} < "${SCRIPT_DIR}/remote/ensure-repo.sh" >&2
vercel sandbox write "$name" /tmp/orca-start-serve.sh --mode 755 \
  ${vercel_args[@]+"${vercel_args[@]}"} < "${SCRIPT_DIR}/remote/start-serve.sh" >&2

echo "Ensuring checkout at $repo_ref (deps reinstall only on commit change)..." >&2
ensure_log="$(mktemp)"
if ! ensure_out="$(vercel sandbox exec "$name" ${vercel_args[@]+"${vercel_args[@]}"} --timeout 20m \
      --env "GH_TOKEN=$gh_token" \
      --env "ORCA_REPO_URL=$repo_url" \
      --env "ORCA_REPO_REF=$repo_ref" \
      --env "ORCA_PROJECT_ROOT=$project_root" \
      -- bash /tmp/orca-ensure-repo.sh 2>"$ensure_log")"; then
  tail -80 "$ensure_log" >&2
  echo "ensure-repo failed" >&2
  exit 1
fi
case "$ensure_out" in
  *ORCA_ENSURE_OK*) ;;
  *) tail -80 "$ensure_log" >&2; echo "ensure-repo sentinel missing" >&2; exit 1 ;;
esac

echo "Starting headless Orca runtime..." >&2
serve_log="$(mktemp)"
if ! recipe_json="$(vercel sandbox exec "$name" ${vercel_args[@]+"${vercel_args[@]}"} --timeout 90s \
      --env "GH_TOKEN=$gh_token" \
      --env "ORCA_PORT=$port" \
      --env "ORCA_PROJECT_ROOT=$project_root" \
      --env "ORCA_PAIRING_ADDRESS=$pairing_ws" \
      --env "ORCA_INSTANCE_ID=$instance_id" \
      -- bash /tmp/orca-start-serve.sh 2>"$serve_log")"; then
  tail -80 "$serve_log" >&2
  echo "orca serve failed to start" >&2
  exit 1
fi

node -e 'const p=JSON.parse(process.argv[1]);console.log(JSON.stringify({...p,schemaVersion:1,userData:{...p.userData,provider:"vercel-sandbox",resourceId:process.argv[2],snapshotId:process.argv[3]}}))' \
  "$recipe_json" "$name" "$snapshot_id"
trap - EXIT
