#!/usr/bin/env bash
# Create (or update) the conda environment on this machine and freeze it.
# Idempotent: safe to rerun after environment.yml changes.
#
#   scripts/server/bootstrap_env.sh
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_DIR"
# shellcheck source=common.sh
source scripts/server/common.sh

conda_sh="$(find_conda_sh)" || { echo "conda not found on this machine" >&2; exit 1; }
# shellcheck disable=SC1090
source "$conda_sh"

if conda env list | awk '{print $1}' | grep -qx "$ENV_NAME"; then
    echo "updating env $ENV_NAME"
    conda env update -n "$ENV_NAME" -f environment.yml --prune
else
    echo "creating env $ENV_NAME"
    conda env create -n "$ENV_NAME" -f environment.yml -y
fi

conda activate "$ENV_NAME"
python - <<'EOF'
import torch
print("torch", torch.__version__, "| cuda build:", torch.version.cuda,
      "| cuda available:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("gpu:", torch.cuda.get_device_name(0))
EOF
bash scripts/export_lock.sh
