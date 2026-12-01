#!/usr/bin/env bash
# Start a queue of commands detached from the SSH session, so it keeps
# running after the morning access window closes.
#
#   scripts/server/launch.sh <queue_file> [batch_name]
#
# Creates results/server/<batch_name>-<timestamp>/ with a copy of the queue,
# then starts run_queue.sh with setsid + nohup (immune to hang-ups and to the
# SSH session ending). Prints the batch directory; check it later with
# scripts/server/status.sh.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_DIR"
# shellcheck source=common.sh
source scripts/server/common.sh

QUEUE_FILE="${1:?usage: launch.sh <queue_file> [batch_name]}"
NAME="${2:-$(basename "$QUEUE_FILE" .txt)}"
STAMP="$(date +%Y%m%d-%H%M%S)"
BATCH_DIR="$BATCHES_DIR/$NAME-$STAMP"

# Refuse to start a second batch while one is still running: two batches
# would compete for the same CPUs and GPU and both would miss their ETA.
for pidfile in "$BATCHES_DIR"/*/pid; do
    [[ -f "$pidfile" ]] || continue
    if kill -0 "$(cat "$pidfile")" 2>/dev/null; then
        echo "A batch is still running: $(dirname "$pidfile") (pid $(cat "$pidfile"))." >&2
        echo "Stop it first (kill -- -\$(cat $pidfile)) or wait for it to finish." >&2
        exit 1
    fi
done

mkdir -p "$BATCH_DIR"
cp "$QUEUE_FILE" "$BATCH_DIR/queue.txt"
git rev-parse HEAD > "$BATCH_DIR/commit.txt" 2>/dev/null || true
git status --porcelain > "$BATCH_DIR/git_status.txt" 2>/dev/null || true

setsid nohup bash scripts/server/run_queue.sh "$BATCH_DIR" \
    > "$BATCH_DIR/queue.log" 2>&1 < /dev/null &
echo $! > "$BATCH_DIR/pid"
ln -sfn "$(basename "$BATCH_DIR")" "$BATCHES_DIR/latest"

sleep 3
if kill -0 "$(cat "$BATCH_DIR/pid")" 2>/dev/null; then
    echo "launched: $BATCH_DIR (pid $(cat "$BATCH_DIR/pid"))"
elif [[ -f "$BATCH_DIR/DONE" ]]; then
    echo "batch already finished successfully: $BATCH_DIR"
else
    marker="no final marker"
    for m in DONE_WITH_FAILURES ABORTED; do [[ -f "$BATCH_DIR/$m" ]] && marker="$m"; done
    echo "batch stopped within seconds ($marker); see $BATCH_DIR/queue.log" >&2
    tail -n 20 "$BATCH_DIR/queue.log" >&2
    exit 1
fi
