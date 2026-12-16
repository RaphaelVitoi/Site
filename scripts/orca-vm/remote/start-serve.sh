#!/usr/bin/env bash
# Runs INSIDE a per-workspace sandbox. Starts the headless Orca runtime in
# the background and prints its --recipe-json output (the ONLY stdout).
# serve flags are the verified recipe invocation; do not improvise them.
set -euo pipefail

cd "${ORCA_PROJECT_ROOT:?}"
rm -f /tmp/orca-recipe.json /tmp/orca-serve.log
# Copies of one machine image share a pairing identity unless the instance
# id is unique per boot; the recipe passes ORCA_VM_INSTANCE_ID through.
export ORCA_INSTANCE_ID="${ORCA_INSTANCE_ID:?ORCA_INSTANCE_ID is required}"

nohup orca-ide serve \
  --port "$ORCA_PORT" \
  --project-root "$ORCA_PROJECT_ROOT" \
  --pairing-address "$ORCA_PAIRING_ADDRESS" \
  --recipe-json \
  > /tmp/orca-recipe.json 2> /tmp/orca-serve.log < /dev/null &
pid=$!

for _ in $(seq 1 120); do
  if node -e 'JSON.parse(require("node:fs").readFileSync("/tmp/orca-recipe.json","utf8"))' >/dev/null 2>&1; then
    cat /tmp/orca-recipe.json
    exit 0
  fi
  if ! kill -0 "$pid" 2>/dev/null; then
    cat /tmp/orca-serve.log >&2
    exit 1
  fi
  sleep 0.5
done

cat /tmp/orca-serve.log >&2
echo "serve recipe JSON timed out" >&2
exit 1
