#!/usr/bin/env bash
# Mac-side helper for the GPU server's morning access windows.
#
#   scripts/remote.sh check               ssh reachable? host, GPU, disk, repo dir
#   scripts/remote.sh sync-code           rsync this repo (code + .git, no data/results) to the server
#   scripts/remote.sh launch <queue.txt>  start a detached batch on the server
#   scripts/remote.sh status              summary of the latest server batch
#   scripts/remote.sh pull                bring batch logs and result summaries back to the Mac
#   scripts/remote.sh run '<command>'     run one short command in the server repo dir
#
# Settings (in .env or the shell):
#   ADEEG_REMOTE      ssh host alias from ~/.ssh/config (required)
#   ADEEG_REMOTE_DIR  repo location on the server (default: ~/IC-DA-2025)
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"
if [[ -f .env ]]; then set -a; source <(grep -E '^ADEEG_REMOTE(_DIR)?=' .env); set +a; fi

REMOTE="${ADEEG_REMOTE:?set ADEEG_REMOTE (ssh alias) in .env}"
REMOTE_DIR="${ADEEG_REMOTE_DIR:-~/IC-DA-2025}"
SSH=(ssh -o ConnectTimeout=15 -o ServerAliveInterval=30 "$REMOTE")

remote() { "${SSH[@]}" "cd $REMOTE_DIR && $*"; }

case "${1:-}" in
    check)
        "${SSH[@]}" "hostname; uname -sr; nproc; free -g | head -2; \
            (nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv,noheader || echo 'no nvidia-smi'); \
            df -h ~ | tail -1; ls -d $REMOTE_DIR 2>/dev/null || echo 'repo dir missing'; \
            command -v conda || ls -d ~/miniconda3 ~/anaconda3 ~/miniforge3 2>/dev/null || echo 'conda not on PATH'"
        ;;
    sync-code)
        # Code and git history only. Data and results never travel this way;
        # --delete does not touch excluded paths on the server.
        "${SSH[@]}" "mkdir -p $REMOTE_DIR"
        rsync -az --delete \
            --exclude '/data/' --exclude '/results/runs/' --exclude '/results/server/' \
            --exclude '/logs/' --exclude '.env' --exclude '__pycache__/' \
            --exclude '.pytest_cache/' --exclude '.ruff_cache/' --exclude '.DS_Store' \
            ./ "$REMOTE:$REMOTE_DIR/"
        remote "git log -1 --oneline && git status --short | head"
        ;;
    launch)
        queue="${2:?usage: remote.sh launch <queue.txt> [name]}"
        remote "bash scripts/server/launch.sh $queue ${3:-}"
        ;;
    status)
        remote "bash scripts/server/status.sh ${2:-}"
        ;;
    pull)
        mkdir -p results/server
        rsync -az "$REMOTE:$REMOTE_DIR/results/server/" results/server/
        # Small summaries only; prediction shards stay on the server unless asked.
        rsync -az --prune-empty-dirs \
            --include '*/' --include 'stats/**' --include 'splits/**' \
            --include 'subject_predictions.parquet' --include 'run_info.yaml' \
            --include 'resolved_config.yaml' --include '*.json' --include '*.csv' \
            --include 'figures/**' --exclude '*' \
            "$REMOTE:$REMOTE_DIR/results/" results/ || true
        echo "pulled into results/"
        ;;
    run)
        shift; remote "$*"
        ;;
    *)
        sed -n '2,13p' "$0"; exit 1
        ;;
esac
