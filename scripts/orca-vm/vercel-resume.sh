#!/usr/bin/env bash
# Orca recipe `resume` (local side). Reads the lifecycle payload on stdin,
# revives the stopped sandbox (a plain exec restarts its session; measured),
# re-ensures the checkout, restarts `orca-ide serve`, and prints FRESH
# recipe JSON (the pairing address may have changed while stopped).
set -euo pipefail
# MSYS2 (Git Bash on Windows) rewrites unix-path arguments when spawning
# native binaries like vercel.cmd; keep sandbox-side paths byte-exact.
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

payload="$(cat)"
resource_id="$(printf '%s' "$payload" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{const d=JSON.parse(s);process.stdout.write(d.recipeResult?.userData?.resourceId??"")}catch{process.stdout.write("")}})')"
orig_user_data="$(printf '%s' "$payload" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{const d=JSON.parse(s);process.stdout.write(JSON.stringify(d.recipeResult?.userData??{}))}catch{process.stdout.write("{}")}})')"
[ -n "$resource_id" ] || { echo "No resource id in lifecycle payload" >&2; exit 1; }

scope="$(pick "${ORCA_VM_SCOPE:-}" scope raphael-vitois-projects)"
project="$(pick "${ORCA_VM_PROJECT:-}" project vercel-sandbox-default-project)"
port="$(pick "${ORCA_VM_PORT:-}" port 7331)"
repo_url="$(pick "${ORCA_VM_REPO_URL:-}" repoUrl https://github.com/RaphaelVitoi/Site.git)"
repo_ref="$(pick "${ORCA_REPO_REF:-${ORCA_VM_REPO_REF:-}}" repoRef master)"
project_root="$(pick "${ORCA_PROJECT_ROOT:-${ORCA_VM_PROJECT_ROOT:-}}" projectRoot /vercel/site)"
snapshot_id="$(state_value snapshotId)"

gh_token="${GH_TOKEN:-${GITHUB_TOKEN:-}}"
if [ -z "$gh_token" ] && command -v gh >/dev/null 2>&1; then
  gh_token="$(gh auth token 2>/dev/null || true)"
fi

vercel_args=()
[ -n "$scope" ] && vercel_args+=(--scope "$scope")
[ -n "$project" ] && vercel_args+=(--project "$project")

echo "Reviving sandbox $resource_id..." >&2
vercel sandbox exec "$resource_id" ${vercel_args[@]+"${vercel_args[@]}"} --timeout 60s \
  -- bash -lc 'true' >&2 \
  || { echo "could not revive sandbox $resource_id; remove it and recreate the workspace" >&2; exit 1; }

public_url="$(vercel sandbox domain "$resource_id" "$port" ${vercel_args[@]+"${vercel_args[@]}"} 2>/dev/null \
  | grep -oE 'https://[^[:space:]]+' | head -1 || true)"
[ -n "$public_url" ] || { echo "no published URL for sandbox $resource_id after revive" >&2; exit 1; }
pairing_ws="wss://${public_url#https://}"
pairing_ws="${pairing_ws%/}"

vercel sandbox write "$resource_id" /tmp/orca-ensure-repo.sh --mode 755 \
  ${vercel_args[@]+"${vercel_args[@]}"} < "${SCRIPT_DIR}/remote/ensure-repo.sh" >&2
vercel sandbox write "$resource_id" /tmp/orca-start-serve.sh --mode 755 \
  ${vercel_args[@]+"${vercel_args[@]}"} < "${SCRIPT_DIR}/remote/start-serve.sh" >&2

ensure_log="$(mktemp)"
if ! ensure_out="$(vercel sandbox exec "$resource_id" ${vercel_args[@]+"${vercel_args[@]}"} --timeout 20m \
      --env "GH_TOKEN=$gh_token" \
      --env "ORCA_REPO_URL=$repo_url" \
      --env "ORCA_REPO_REF=$repo_ref" \
      --env "ORCA_PROJECT_ROOT=$project_root" \
      -- bash /tmp/orca-ensure-repo.sh 2>"$ensure_log")"; then
  tail -80 "$ensure_log" >&2
  echo "ensure-repo failed on resume" >&2
  exit 1
fi
case "$ensure_out" in
  *ORCA_ENSURE_OK*) ;;
  *) tail -80 "$ensure_log" >&2; echo "ensure-repo sentinel missing on resume" >&2; exit 1 ;;
esac

serve_log="$(mktemp)"
if ! recipe_json="$(vercel sandbox exec "$resource_id" ${vercel_args[@]+"${vercel_args[@]}"} --timeout 90s \
      --env "GH_TOKEN=$gh_token" \
      --env "ORCA_PORT=$port" \
      --env "ORCA_PROJECT_ROOT=$project_root" \
      --env "ORCA_PAIRING_ADDRESS=$pairing_ws" \
      --env "ORCA_INSTANCE_ID=$resource_id" \
      -- bash /tmp/orca-start-serve.sh 2>"$serve_log")"; then
  tail -80 "$serve_log" >&2
  echo "orca serve failed to restart on resume" >&2
  exit 1
fi

node -e 'const p=JSON.parse(process.argv[1]);const u=JSON.parse(process.argv[3]);console.log(JSON.stringify({...p,schemaVersion:1,userData:{...u,...p.userData,provider:"vercel-sandbox",resourceId:process.argv[2],snapshotId:u.snapshotId||process.argv[4]}}))' \
  "$recipe_json" "$resource_id" "$orig_user_data" "$snapshot_id"
