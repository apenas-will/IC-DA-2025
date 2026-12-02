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
# Read the two settings literally: no `source` (bash 3.2 cannot source a process
# substitution) and no tilde expansion (~ must expand on the server, not here).
if [[ -f .env ]]; then
    while IFS='=' read -r key value; do
        case "$key" in
            ADEEG_REMOTE) [[ -n "${ADEEG_REMOTE:-}" ]] || ADEEG_REMOTE="$value" ;;
            ADEEG_REMOTE_DIR) [[ -n "${ADEEG_REMOTE_DIR:-}" ]] || ADEEG_REMOTE_DIR="$value" ;;
        esac
    done < <(grep -E '^ADEEG_REMOTE(_DIR)?=' .env)
fi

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
        # Code and git history only. Data and results never travel this way (Mac
        # shards on the server would make resumable runs skip their units);
        # --delete does not touch excluded paths on the server.
        "${SSH[@]}" "mkdir -p $REMOTE_DIR"
        rsync -az --delete \
            --exclude '/data/' --exclude '/results/' \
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
        # Into results/server/ only, never over the Mac's own results: batch logs
        # in results/server/batches/, a mirror of the server's results/ summaries in
        # results/server/remote/ (compare with scripts/compare_runs.py).
        mkdir -p results/server/batches results/server/remote
        rsync -az "$REMOTE:$REMOTE_DIR/results/server/" results/server/batches/
        # Small summaries only; prediction shards stay on the server unless asked.
        rsync -az --prune-empty-dirs --exclude '/server/' \
            --include '*/' --include 'stats/**' --include 'splits/**' \
            --include 'subject_predictions.parquet' --include 'run_info.yaml' \
            --include 'resolved_config.yaml' --include '*.json' --include '*.csv' \
            --include 'figures/**' --exclude '*' \
            "$REMOTE:$REMOTE_DIR/results/" results/server/remote/ || true
        echo "pulled into results/server/{batches,remote}/"
        ;;
    run)
        shift; remote "$*"
        ;;
    *)
        sed -n '2,13p' "$0"; exit 1
        ;;
esac
