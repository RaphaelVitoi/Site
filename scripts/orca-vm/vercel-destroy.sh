#!/usr/bin/env bash
# Orca recipe `destroy` (local side). Reads the lifecycle payload on stdin
# and removes the Vercel sandbox. The shared base/auth snapshot is NEVER
# deleted here (no --delete-orphan-snapshots). When create died before
# returning a result the payload has an instanceId but no recipeResult;
# the sandbox name is reconstructed with the create script's algorithm.
set -euo pipefail
export MSYS_NO_PATHCONV=1

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
STATE_FILE="${SCRIPT_DIR}/vercel-state.json"

native_path() {
  if command -v cygpath >/dev/null 2>&1; then cygpath -w "$1"; else printf '%s' "$1"; fi
}

STATE_NATIVE="$(native_path "$STATE_FILE")"

payload="$(cat)"
resource_id="$(printf '%s' "$payload" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{const d=JSON.parse(s);process.stdout.write(d.recipeResult?.userData?.resourceId??"")}catch{process.stdout.write("")}})')"

if [ -z "$resource_id" ]; then
  instance_id="$(printf '%s' "$payload" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{try{const d=JSON.parse(s);process.stdout.write(d.instanceId??d.instance_id??"")}catch{process.stdout.write("")}})')"
  [ -n "${instance_id:-}" ] || instance_id="${ORCA_VM_INSTANCE_ID:-}"
  if [ -n "${instance_id:-}" ]; then
    recipe_id="${ORCA_RECIPE_ID:-vercel-sandbox-site}"
    recipe_id="${recipe_id//./-}"
    max_recipe_id_length=$((128 - ${#instance_id} - 6))
    if [ "$max_recipe_id_length" -gt 0 ]; then
      resource_id="orca-${recipe_id:0:max_recipe_id_length}-${instance_id}"
    fi
  fi
fi
[ -n "$resource_id" ] || { echo "No resource id in lifecycle payload" >&2; exit 1; }

scope="$(node -e 'const fs=require("node:fs");try{process.stdout.write(JSON.parse(fs.readFileSync(process.argv[1],"utf8")).scope??"")}catch{process.stdout.write("")}' "$STATE_NATIVE" 2>/dev/null || true)"
project="$(node -e 'const fs=require("node:fs");try{process.stdout.write(JSON.parse(fs.readFileSync(process.argv[1],"utf8")).project??"")}catch{process.stdout.write("")}' "$STATE_NATIVE" 2>/dev/null || true)"
[ -n "${ORCA_VM_SCOPE:-}" ] && scope="$ORCA_VM_SCOPE"
[ -n "${ORCA_VM_PROJECT:-}" ] && project="$ORCA_VM_PROJECT"
vercel_args=()
[ -n "$scope" ] && vercel_args+=(--scope "$scope")
[ -n "$project" ] && vercel_args+=(--project "$project")

destroy_log="$(mktemp)"
if vercel sandbox remove "$resource_id" ${vercel_args[@]+"${vercel_args[@]}"} >"$destroy_log" 2>&1; then
  cat "$destroy_log" >&2
  exit 0
fi
cat "$destroy_log" >&2
if grep -qiE 'not found|does not exist|no such sandbox' "$destroy_log"; then
  echo "sandbox $resource_id already gone; treating destroy as done" >&2
  exit 0
fi
exit 1
