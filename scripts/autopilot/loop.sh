#!/bin/bash
# Hourly autopilot loop, started from an interactive session (Terminal / VS Code) so that it
# inherits that app's macOS privacy permissions for ~/Documents. (launchd jobs are denied
# access to ~/Documents unless /bin/bash is given Full Disk Access.) Single instance; stops
# on reboot/logout; restart with: nohup bash scripts/autopilot/loop.sh >/dev/null 2>&1 &
REPO_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
LOG_DIR="$REPO_DIR/logs/autopilot"
PIDFILE="$LOG_DIR/loop.pid"
mkdir -p "$LOG_DIR"
if [[ -f "$PIDFILE" ]] && kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then
    echo "autopilot loop already running (pid $(cat "$PIDFILE"))"; exit 0
fi
echo $$ > "$PIDFILE"
trap 'rm -f "$PIDFILE"' EXIT
echo "[$(date '+%Y-%m-%d %H:%M:%S')] loop started (pid $$)" >> "$LOG_DIR/runner.log"
while true; do
    bash "$REPO_DIR/scripts/autopilot/run.sh"
    sleep "${ADEEG_AUTOPILOT_INTERVAL:-3600}"
done
