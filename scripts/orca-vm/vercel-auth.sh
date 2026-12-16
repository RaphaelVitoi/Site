#!/usr/bin/env bash
# Hand-run in YOUR terminal (paid + interactive): boots a sandbox from the
# base snapshot, lets you sign OpenCode in interactively, verifies the login
# by parsing `opencode auth list --format json`, re-snapshots, and merges
# {snapshotId: <auth image>, authSourceSnapshotId: <base image>} into state.
#
#   Default (two TTY phases in one run):
#     scripts/orca-vm/vercel-auth.cmd        # or vercel-auth.sh under bash
#   If interrupted after login, finish without re-logging in:
#     ORCA_VM_AUTH_PHASE=finish scripts/orca-vm/vercel-auth.sh
#     (requires the "<baseName>-auth" sandbox to still exist)
#
# stdout: only the resulting state JSON. Prompts/progress -> stderr/TTY.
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

scope="$(pick "${ORCA_VM_SCOPE:-}" scope raphael-vitois-projects)"
project="$(pick "${ORCA_VM_PROJECT:-}" project vercel-sandbox-default-project)"
port="$(pick "${ORCA_VM_PORT:-}" port 7331)"
base_name="$(pick "${ORCA_VM_BASE_NAME:-}" baseName orca-site-vercel)"
source_snapshot="$(state_value snapshotId)"
[ -n "$source_snapshot" ] || { echo "state.snapshotId is empty; build the base snapshot first (vercel-base-snapshot.sh)" >&2; exit 1; }

vercel_args=()
[ -n "$scope" ] && vercel_args+=(--scope "$scope")
[ -n "$project" ] && vercel_args+=(--project "$project")

auth="${base_name}-auth"
phase="${ORCA_VM_AUTH_PHASE:-login}"

cleanup_snapshot() {
  snapshot_exit=$?
  trap - EXIT
  if ! vercel sandbox remove "$auth" ${vercel_args[@]+"${vercel_args[@]}"} >&2; then
    echo "Sandbox cleanup failed for $auth; inspect and remove it before continuing" >&2
    snapshot_exit=1
  fi
  exit "$snapshot_exit"
}

if [ "$phase" = "login" ]; then
  if [ ! -t 0 ] && [ "${ORCA_VM_ASSUME_TTY:-}" != "1" ]; then
    echo "Interactive login needs a terminal. Run this script from your own terminal:" >&2
    echo "  scripts/orca-vm/vercel-auth.cmd" >&2
    echo "If your terminal stdin is a console handle that bash sees as non-tty but" >&2
    echo "vercel can still drive interactively, retry with ORCA_VM_ASSUME_TTY=1." >&2
    exit 2
  fi
  trap cleanup_snapshot EXIT
  echo "Booting auth sandbox $auth from base snapshot $source_snapshot..." >&2
  vercel sandbox create --name "$auth" --snapshot "$source_snapshot" \
    --timeout 45m --vcpus 4 --publish-port "$port" \
    ${vercel_args[@]+"${vercel_args[@]}"} >&2
  echo "Now sign OpenCode in. Complete any URL/code the login prints on THIS host." >&2
  echo "Manual fallback (separate terminal): vercel sandbox exec --interactive --tty $auth -- opencode auth login" >&2
  vercel sandbox exec "$auth" ${vercel_args[@]+"${vercel_args[@]}"} \
    --interactive --tty -- bash -lc 'opencode auth login'
elif [ "$phase" = "finish" ]; then
  trap cleanup_snapshot EXIT
  echo "Finishing existing auth sandbox $auth (verify + snapshot + remove)..." >&2
else
  echo "unknown ORCA_VM_AUTH_PHASE=$phase (expected login|finish)" >&2
  exit 1
fi

# Verify by structured parse (never a bare grep for 'logged in'). Handles
# both credential stores: opencode v2 (`auth list --format json` array with
# connections) and the v1 line shipped in the sandbox image (auth.json
# object keyed by provider).
verdict="$(vercel sandbox exec "$auth" ${vercel_args[@]+"${vercel_args[@]}"} --timeout 60s \
  -- bash -lc '
    if opencode auth list --format json 2>/dev/null | node -e "let s=\"\";process.stdin.on(\"data\",d=>s+=d).on(\"end\",()=>{try{const a=JSON.parse(s);process.exit(Array.isArray(a)&&a.some(p=>Array.isArray(p.connections)&&p.connections.length>0)?0:1)}catch{process.exit(1)}})"; then
      echo ORCA_AGENT_LOGGED_IN
    elif [ -s "$HOME/.local/share/opencode/auth.json" ] && node -e "let s=\"\";process.stdin.on(\"data\",d=>s+=d).on(\"end\",()=>{try{const a=JSON.parse(s);process.exit(Object.keys(a).length>0?0:1)}catch{process.exit(1)}})" < "$HOME/.local/share/opencode/auth.json"; then
      echo ORCA_AGENT_LOGGED_IN
    else
      echo ORCA_AGENT_LOGGED_OUT
    fi')"
case "$verdict" in
  *ORCA_AGENT_LOGGED_IN*) ;;
  *) echo "agent not logged in; refusing to snapshot an unauthenticated machine" >&2; exit 1 ;;
esac

echo "Snapshotting authenticated sandbox..." >&2
snap_out="$(vercel sandbox snapshot "$auth" --stop --expiration 30d ${vercel_args[@]+"${vercel_args[@]}"} 2>&1)"
printf '%s\n' "$snap_out" >&2
new_id="$(printf '%s\n' "$snap_out" | sed -nE 's/.*(snap_[A-Za-z0-9]+).*/\1/p' | tail -1)"
[ -n "$new_id" ] || { echo "authenticated snapshot id missing" >&2; exit 1; }

node -e '
const fs=require("node:fs");
const file=process.argv[1];
let d={}; try{d=JSON.parse(fs.readFileSync(file,"utf8"))}catch{}
d.snapshotId=process.argv[2];
d.authSourceSnapshotId=process.argv[3];
d.authBuiltAt=new Date().toISOString();
fs.writeFileSync(file,JSON.stringify(d,null,2)+"\n");
process.stdout.write(JSON.stringify(d,null,2)+"\n");
' "$(native_path "$STATE_FILE")" "$new_id" "$source_snapshot"
