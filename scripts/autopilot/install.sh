#!/bin/bash
# Install (or reinstall) the hourly launchd job that runs scripts/autopilot/run.sh.
#   scripts/autopilot/install.sh            install / reload
#   scripts/autopilot/install.sh uninstall  remove the job
# Pause without uninstalling: touch logs/autopilot/PAUSE (remove it to resume),
# or set `AUTOPILOT: off` in HANDOFF.md.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
LABEL="com.ic-da-2025.autopilot"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
DOMAIN="gui/$(id -u)"

launchctl bootout "$DOMAIN/$LABEL" 2>/dev/null || true
if [[ "${1:-}" == "uninstall" ]]; then
    rm -f "$PLIST"; echo "removed $LABEL"; exit 0
fi

mkdir -p "$REPO_DIR/logs/autopilot" "$(dirname "$PLIST")"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array><string>/bin/bash</string><string>$REPO_DIR/scripts/autopilot/run.sh</string></array>
  <key>StartInterval</key><integer>3600</integer>
  <key>RunAtLoad</key><false/>
  <key>StandardOutPath</key><string>$REPO_DIR/logs/autopilot/launchd.out</string>
  <key>StandardErrorPath</key><string>$REPO_DIR/logs/autopilot/launchd.err</string>
</dict>
</plist>
EOF
plutil -lint "$PLIST"
launchctl bootstrap "$DOMAIN" "$PLIST"
launchctl print "$DOMAIN/$LABEL" | grep -E "state|run interval|program" | head -5
echo "installed $LABEL (hourly). Logs: $REPO_DIR/logs/autopilot/"
