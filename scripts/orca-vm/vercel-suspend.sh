#!/usr/bin/env bash
# Orca recipe `suspend` (local side). Reads the lifecycle payload on stdin,
# stops the Vercel sandbox (stop auto-snapshots its filesystem).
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
[ -n "$resource_id" ] || { echo "No resource id in lifecycle payload" >&2; exit 1; }

scope="$(node -e 'const fs=require("node:fs");try{process.stdout.write(JSON.parse(fs.readFileSync(process.argv[1],"utf8")).scope??"")}catch{process.stdout.write("")}' "$STATE_NATIVE" 2>/dev/null || true)"
project="$(node -e 'const fs=require("node:fs");try{process.stdout.write(JSON.parse(fs.readFileSync(process.argv[1],"utf8")).project??"")}catch{process.stdout.write("")}' "$STATE_NATIVE" 2>/dev/null || true)"
vercel_args=()
[ -n "${ORCA_VM_SCOPE:-}" ] && scope="$ORCA_VM_SCOPE"
[ -n "${ORCA_VM_PROJECT:-}" ] && project="$ORCA_VM_PROJECT"
[ -n "$scope" ] && vercel_args+=(--scope "$scope")
[ -n "$project" ] && vercel_args+=(--project "$project")

vercel sandbox stop "$resource_id" ${vercel_args[@]+"${vercel_args[@]}"} >&2
