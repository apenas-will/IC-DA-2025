#!/usr/bin/env bash
# Summary of a server batch: state, finished/failed steps, recent log lines,
# GPU and disk. The first thing to run in every morning window.
#
#   scripts/server/status.sh            # latest batch
#   scripts/server/status.sh <batch_dir>
set -uo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_DIR"
# shellcheck source=common.sh
source scripts/server/common.sh

BATCH_DIR="${1:-$BATCHES_DIR/latest}"
if [[ ! -d "$BATCH_DIR" ]]; then
    echo "no batch found at $BATCH_DIR"; exit 0
fi
BATCH_DIR="$(cd "$BATCH_DIR" && pwd -P)"

echo "== batch: $BATCH_DIR"
pid="$(cat "$BATCH_DIR/pid" 2>/dev/null || echo)"
if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then alive="yes (pid $pid)"; else alive="no"; fi
echo "process alive: $alive"
for marker in DONE DONE_WITH_FAILURES ABORTED; do
    [[ -f "$BATCH_DIR/$marker" ]] && echo "final marker: $marker"
done
[[ -f "$BATCH_DIR/heartbeat" ]] && echo "last heartbeat: $(date -r "$BATCH_DIR/heartbeat" -Iseconds)"
echo; echo "== status.json"; cat "$BATCH_DIR/status.json" 2>/dev/null
echo; echo "== finished steps"
if command -v column >/dev/null; then column -t -s $'\t' "$BATCH_DIR/steps.tsv" 2>/dev/null
else cat "$BATCH_DIR/steps.tsv" 2>/dev/null; fi
echo; echo "== queue.log (last 15 lines)"; tail -n 15 "$BATCH_DIR/queue.log" 2>/dev/null
last_step="$(ls "$BATCH_DIR"/step-*.log 2>/dev/null | tail -n 1)"
if [[ -n "$last_step" ]]; then
    echo; echo "== $(basename "$last_step") (last 15 lines)"; tail -n 15 "$last_step"
fi
if command -v nvidia-smi >/dev/null; then
    echo; echo "== GPU"
    nvidia-smi --query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu \
        --format=csv,noheader
fi
echo; echo "== disk"; df -h "$REPO_DIR" | tail -n 1
