#!/bin/bash
# Autopilot: start a headless Claude Code session that continues the work
# described in HANDOFF.md. Called hourly by launchd (see install.sh); safe to
# call by hand. It exits immediately unless ALL of these hold:
#   - HANDOFF.md says `AUTOPILOT: on`
#   - no pause file (logs/autopilot/PAUSE)
#   - no other autopilot run holds the lock
#   - no Claude session has written to this project's transcripts in the
#     last ACTIVE_MINUTES (an interactive session is in progress)
set -uo pipefail

REPO_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
LOG_DIR="$REPO_DIR/logs/autopilot"
LOCK_DIR="$LOG_DIR/lock"
TRANSCRIPTS="$HOME/.claude/projects/$(echo "$REPO_DIR" | sed 's#[/ ]#-#g')"
ACTIVE_MINUTES="${ADEEG_AUTOPILOT_ACTIVE_MINUTES:-20}"
MAX_SECONDS="${ADEEG_AUTOPILOT_MAX_SECONDS:-14400}"   # 4 h hard cap per run
mkdir -p "$LOG_DIR"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
cd "$REPO_DIR"

note() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" >> "$LOG_DIR/runner.log"; }

grep -q '^AUTOPILOT: on' HANDOFF.md 2>/dev/null || { note "skip: HANDOFF.md not 'AUTOPILOT: on'"; exit 0; }
[[ -f "$LOG_DIR/PAUSE" ]] && { note "skip: paused"; exit 0; }

# Optional earliest start, e.g. "NOT_BEFORE: 2026-12-02 09:05" (America/Sao_Paulo), so that no
# session is spent while the next step can only happen later (e.g. the server window).
not_before="$(sed -n 's/^NOT_BEFORE: *//p' HANDOFF.md | head -1)"
if [[ -n "$not_before" ]]; then
    now_key="$(TZ=America/Sao_Paulo date '+%Y-%m-%d %H:%M')"
    if [[ "$now_key" < "$not_before" ]]; then note "skip: NOT_BEFORE $not_before"; exit 0; fi
fi

if [[ -d "$TRANSCRIPTS" ]] && \
   [[ -n "$(find "$TRANSCRIPTS" -maxdepth 1 -name '*.jsonl' -mmin -"$ACTIVE_MINUTES" 2>/dev/null | head -1)" ]]; then
    note "skip: a Claude session was active in the last ${ACTIVE_MINUTES} min"
    exit 0
fi

if ! mkdir "$LOCK_DIR" 2>/dev/null; then
    pid="$(cat "$LOCK_DIR/pid" 2>/dev/null)"
    if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then note "skip: run $pid in progress"; exit 0; fi
    note "removing stale lock (pid ${pid:-?})"
    rm -rf "$LOCK_DIR"; mkdir "$LOCK_DIR" || exit 1
fi
echo $$ > "$LOCK_DIR/pid"
trap 'rm -rf "$LOCK_DIR"' EXIT

STAMP="$(date +%Y%m%d-%H%M%S)"
LOG="$LOG_DIR/run-$STAMP.log"
NOW_BRT="$(TZ=America/Sao_Paulo date '+%Y-%m-%d %H:%M %Z')"
PROMPT="You are an autonomous continuation of the IC-DA-2025 rework (current time: $NOW_BRT).
Read HANDOFF.md first and follow its rules, stop conditions and next steps exactly; then read the
plan file it names. Work through the next unchecked steps, keeping tests and ruff green. Commit
finished work on branch rework-v2 with plain conventional-commit messages (no Co-Authored-By, no
Claude attribution) and never push. Use the GPU server only between 09:00 and 11:45
America/Sao_Paulo and only via scripts/remote.sh. Before you finish (or if you are about to run
out of budget), update HANDOFF.md: tick completed steps, refresh 'Current state', append one log
line, and set 'AUTOPILOT: blocked' with questions if a stop condition is reached; then commit it.
Nobody can answer questions during this run: do not wait for input."

ALLOWED=(Read Edit Write Glob Grep NotebookEdit
    "Bash(python *)" "Bash(source *)" "Bash(conda *)" "Bash(pytest *)" "Bash(ruff *)"
    "Bash(git add *)" "Bash(git commit *)" "Bash(git status*)" "Bash(git diff*)" "Bash(git log*)"
    "Bash(git show*)" "Bash(bash scripts/*)" "Bash(scripts/*)" "Bash(ls *)" "Bash(mkdir *)"
    "Bash(cat *)" "Bash(head *)" "Bash(tail *)" "Bash(wc *)" "Bash(grep *)" "Bash(find *)"
    "Bash(du *)" "Bash(date*)")
DENIED=("Bash(git push*)" "Bash(git reset --hard*)" "Bash(git clean*)" "Bash(sudo *)")

note "start run $STAMP (log: $LOG)"
perl -e 'alarm shift; exec @ARGV' "$MAX_SECONDS" \
    claude -p "$PROMPT" \
        --permission-mode auto \
        --model opus --effort high \
        --allowedTools "${ALLOWED[@]}" \
        --disallowedTools "${DENIED[@]}" \
        > "$LOG" 2>&1 < /dev/null
code=$?
note "end run $STAMP exit=$code"
exit 0
