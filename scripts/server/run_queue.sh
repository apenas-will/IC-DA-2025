#!/usr/bin/env bash
# Run a queue of commands unattended, recording progress for the next
# morning's check. Started by launch.sh (detached from the SSH session);
# not meant to be called directly.
#
#   run_queue.sh <batch_dir>
#
# <batch_dir>/queue.txt holds one shell command per line. Blank lines and
# lines starting with '#' are skipped. Two optional prefixes:
#   !            critical step: if it fails, the rest of the queue is skipped
#   @<hours>h    wall-time limit for the step, e.g. "@6h python -m adeeg ..."
#
# Progress files written in <batch_dir>:
#   status.json   current state (step, command, counts, heartbeat), rewritten often
#   steps.tsv     one line per finished step: index, exit code, minutes, command
#   step-NN.log   stdout+stderr of each step
#   DONE | DONE_WITH_FAILURES | ABORTED   final marker
set -uo pipefail

BATCH_DIR="$(cd "$1" && pwd)"
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
QUEUE="$BATCH_DIR/queue.txt"
STATUS="$BATCH_DIR/status.json"
STEPS="$BATCH_DIR/steps.tsv"
cd "$REPO_DIR"

# shellcheck source=common.sh
source "$REPO_DIR/scripts/server/common.sh"
# The env may not exist yet (the bootstrap queue creates it in its first
# step), so activation is retried before every step instead of required here.
activate_env > /dev/null 2>&1 || true

mapfile -t LINES < <(grep -vE '^\s*(#|$)' "$QUEUE")
TOTAL=${#LINES[@]}
FAILED=0
DONE_COUNT=0
CURRENT_INDEX=0
CURRENT_CMD=""
STEP_STARTED=""
STATE="running"

write_status() {
    # Hand-rolled JSON (no jq dependency); commands are escaped for quotes.
    local cmd_escaped=${CURRENT_CMD//\\/\\\\}
    cmd_escaped=${cmd_escaped//\"/\\\"}
    cat > "$STATUS.tmp" <<EOF
{
  "state": "$STATE",
  "host": "$(hostname)",
  "pid": $$,
  "total_steps": $TOTAL,
  "finished_steps": $DONE_COUNT,
  "failed_steps": $FAILED,
  "current_step": $CURRENT_INDEX,
  "current_command": "$cmd_escaped",
  "step_started_at": "$STEP_STARTED",
  "heartbeat": "$(date -Iseconds)"
}
EOF
    mv "$STATUS.tmp" "$STATUS"
}

# Heartbeat: proves the batch is alive even during a step that runs for hours.
( while kill -0 $$ 2>/dev/null; do sleep 60; touch "$BATCH_DIR/heartbeat"; done ) &
HEARTBEAT_PID=$!
trap 'kill $HEARTBEAT_PID 2>/dev/null' EXIT

printf "index\texit_code\tminutes\tcommand\n" > "$STEPS"
write_status

for i in "${!LINES[@]}"; do
    line="${LINES[$i]}"
    critical=0
    limit=""
    if [[ "$line" == !* ]]; then critical=1; line="${line#!}"; fi
    if [[ "$line" =~ ^@([0-9.]+)h[[:space:]]+(.*)$ ]]; then
        limit="${BASH_REMATCH[1]}h"; line="${BASH_REMATCH[2]}"
    fi
    CURRENT_INDEX=$((i + 1))
    CURRENT_CMD="$line"
    STEP_STARTED="$(date -Iseconds)"
    write_status

    [[ "${CONDA_DEFAULT_ENV:-}" == "$ENV_NAME" ]] || activate_env > /dev/null 2>&1 || true
    log="$BATCH_DIR/step-$(printf '%02d' "$CURRENT_INDEX").log"
    echo "[$(date -Iseconds)] step $CURRENT_INDEX/$TOTAL: $line"
    t0=$(date +%s)
    if [[ -n "$limit" ]]; then
        timeout --signal=TERM --kill-after=5m "$limit" bash -c "$line" > "$log" 2>&1
    else
        bash -c "$line" > "$log" 2>&1
    fi
    code=$?
    minutes=$(( ($(date +%s) - t0) / 60 ))
    printf "%s\t%s\t%s\t%s\n" "$CURRENT_INDEX" "$code" "$minutes" "$line" >> "$STEPS"
    DONE_COUNT=$((DONE_COUNT + 1))
    echo "[$(date -Iseconds)] step $CURRENT_INDEX exit=$code (${minutes} min)"

    if [[ $code -ne 0 ]]; then
        FAILED=$((FAILED + 1))
        if [[ $critical -eq 1 ]]; then
            STATE="aborted"
            write_status
            touch "$BATCH_DIR/ABORTED"
            echo "[$(date -Iseconds)] critical step failed; skipping the rest of the queue"
            exit 1
        fi
    fi
    write_status
done

CURRENT_CMD=""
if [[ $FAILED -eq 0 ]]; then STATE="done"; touch "$BATCH_DIR/DONE";
else STATE="done_with_failures"; touch "$BATCH_DIR/DONE_WITH_FAILURES"; fi
write_status
echo "[$(date -Iseconds)] queue finished: $DONE_COUNT steps, $FAILED failed"
