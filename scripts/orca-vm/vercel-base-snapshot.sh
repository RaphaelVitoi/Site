#!/usr/bin/env bash
# Hand-run (paid): builds the base snapshot layer for the Vercel recipe.
# Boots a fresh sandbox, uploads remote/base-build.sh, snapshots the stopped
# sandbox, and merges {snapshotId, ...} into vercel-state.json.
# stdout: only the resulting state JSON. Progress/errors -> stderr.
# Inputs (env -> state -> fallback): ORCA_VM_SCOPE, ORCA_VM_PROJECT,
# ORCA_VM_PORT, ORCA_VM_REPO_URL, ORCA_VM_REPO_REF, ORCA_VM_PROJECT_ROOT,
# ORCA_VM_BASE_NAME, GH_TOKEN | GITHUB_TOKEN | `gh auth token`.
set -euo pipefail
# MSYS2 (Git Bash on Windows) rewrites unix-path arguments (e.g. the
# ORCA_PROJECT_ROOT=/vercel/site env value) into Windows paths when spawning
# native binaries like vercel.cmd; that corruption breaks the sandbox build.
export MSYS_NO_PATHCONV=1

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STATE_FILE="${SCRIPT_DIR}/vercel-state.json"

native_path() {
  # node.exe (native Windows) cannot open MSYS paths like /c/Users/...;
  # MSYS_NO_PATHCONV stops automatic conversion, so convert explicitly.
  if command -v cygpath >/dev/null 2>&1; then cygpath -w "$1"; else printf '%s' "$1"; fi
}

state_value() {
  [ -f "$STATE_FILE" ] || { printf '%s' ""; return; }
  node -e 'const fs=require("node:fs");try{const d=JSON.parse(fs.readFileSync(process.argv[1],"utf8"));const v=d[process.argv[2]];process.stdout.write(v===undefined||v===null?"":String(v))}catch{process.stdout.write("")}' "$(native_path "$STATE_FILE")" "$1" 2>/dev/null || printf '%s' ""
}
pick() { # $1 env value, $2 state key, $3 fallback
  if [ -n "${1:-}" ]; then printf '%s' "$1";
  elif v="$(state_value "$2")" && [ -n "$v" ]; then printf '%s' "$v";
  else printf '%s' "$3"; fi
}

scope="$(pick "${ORCA_VM_SCOPE:-}" scope raphael-vitois-projects)"
project="$(pick "${ORCA_VM_PROJECT:-}" project vercel-sandbox-default-project)"
port="$(pick "${ORCA_VM_PORT:-}" port 7331)"
repo_url="$(pick "${ORCA_VM_REPO_URL:-}" repoUrl https://github.com/RaphaelVitoi/Site.git)"
repo_ref="$(pick "${ORCA_VM_REPO_REF:-}" repoRef master)"
project_root="$(pick "${ORCA_VM_PROJECT_ROOT:-}" projectRoot /vercel/site)"
base_name="$(pick "${ORCA_VM_BASE_NAME:-}" baseName orca-site-vercel)"
server_version="$(pick "${ORCA_VM_ORCA_SERVER_VERSION:-}" orcaServerVersion 1.4.311)"
sha_x64="$(state_value orcaServerSha256X64)"
sha_arm64="$(state_value orcaServerSha256Arm64)"

gh_token="${GH_TOKEN:-${GITHUB_TOKEN:-}}"
if [ -z "$gh_token" ] && command -v gh >/dev/null 2>&1; then
  gh_token="$(gh auth token 2>/dev/null || true)"
fi

vercel_args=()
[ -n "$scope" ] && vercel_args+=(--scope "$scope")
[ -n "$project" ] && vercel_args+=(--project "$project")

base="${base_name}-base-$(date +%s)"
cleanup_snapshot() {
  snapshot_exit=$?
  trap - EXIT
  if ! vercel sandbox remove "$base" ${vercel_args[@]+"${vercel_args[@]}"} >&2; then
    echo "Sandbox cleanup failed for $base; inspect and remove it before continuing" >&2
    snapshot_exit=1
  fi
  exit "$snapshot_exit"
}
trap cleanup_snapshot EXIT

echo "Creating base sandbox $base (scope=$scope project=$project)..." >&2
vercel sandbox create --name "$base" --timeout 45m --vcpus 4 --publish-port "$port" \
  --snapshot-expiration 30d --keep-last-snapshots 2 \
  ${vercel_args[@]+"${vercel_args[@]}"} >&2

vercel sandbox write "$base" /tmp/orca-base-build.sh --mode 755 \
  ${vercel_args[@]+"${vercel_args[@]}"} < "${SCRIPT_DIR}/remote/base-build.sh" >&2

echo "Running base build (apt, Orca server, clone, npm ci, uv sync, seed)..." >&2
build_log="$(mktemp)"
if ! build_out="$(vercel sandbox exec "$base" ${vercel_args[@]+"${vercel_args[@]}"} \
      --timeout 40m \
      --env "GH_TOKEN=$gh_token" \
      --env "ORCA_REPO_URL=$repo_url" \
      --env "ORCA_REPO_REF=$repo_ref" \
      --env "ORCA_PROJECT_ROOT=$project_root" \
      --env "ORCA_SERVER_VERSION=$server_version" \
      --env "ORCA_SERVER_SHA256_X64=$sha_x64" \
      --env "ORCA_SERVER_SHA256_ARM64=$sha_arm64" \
      -- bash /tmp/orca-base-build.sh 2>"$build_log")"; then
  tail -80 "$build_log" >&2
  echo "base build failed" >&2
  exit 1
fi
case "$build_out" in
  *ORCA_BASE_BUILD_OK*) ;;
  *) tail -80 "$build_log" >&2; echo "base build sentinel missing" >&2; exit 1 ;;
esac
base_commit="$(printf '%s\n' "$build_out" | sed -nE 's/.*ORCA_BASE_COMMIT=([0-9a-f]{40}).*/\1/p' | tail -1)"
opencode_version="$(printf '%s\n' "$build_out" | sed -nE 's/.*ORCA_OPENCODE_VERSION=(.*)/\1/p' | tail -1 | tr -d '\r')"

echo "Snapshotting stopped sandbox..." >&2
snap_out="$(vercel sandbox snapshot "$base" --stop --expiration 30d ${vercel_args[@]+"${vercel_args[@]}"} 2>&1)"
printf '%s\n' "$snap_out" >&2
snapshot_id="$(printf '%s\n' "$snap_out" | sed -nE 's/.*(snap_[A-Za-z0-9]+).*/\1/p' | tail -1)"
[ -n "$snapshot_id" ] || { echo "snapshot id missing" >&2; exit 1; }

node -e '
const fs=require("node:fs");
const file=process.argv[1];
const patch={baseName:process.argv[2],snapshotId:process.argv[3],scope:process.argv[4],
  project:process.argv[5],port:Number(process.argv[6]),repoUrl:process.argv[7],
  repoRef:process.argv[8],projectRoot:process.argv[9],baseCommit:process.argv[10],
  opencodeVersion:process.argv[11],baseBuiltAt:new Date().toISOString()};
let d={}; try{d=JSON.parse(fs.readFileSync(file,"utf8"))}catch{}
Object.assign(d,patch);
fs.writeFileSync(file,JSON.stringify(d,null,2)+"\n");
process.stdout.write(JSON.stringify(d,null,2)+"\n");
' "$(native_path "$STATE_FILE")" "$base_name" "$snapshot_id" "$scope" "$project" "$port" \
  "$repo_url" "$repo_ref" "$project_root" "$base_commit" "$opencode_version"
