#!/usr/bin/env bash
# Freeze the active environment of this machine into locks/:
#   locks/conda-<platform>.lock   conda explicit spec (exact builds + md5)
#   locks/pip-<platform>.txt      pip-installed packages (excluding adeeg itself)
#
# Recreate bit-for-bit with:
#   conda create -n ic-da-2025 --file locks/conda-<platform>.lock
#   conda activate ic-da-2025 && pip install -r locks/pip-<platform>.txt && pip install -e .
set -euo pipefail
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"
mkdir -p locks

platform="$(python -c 'import platform,sys; print(f"{sys.platform}-{platform.machine()}")')"
conda list --explicit --md5 > "locks/conda-$platform.lock"
# Only what pip installed (conda marks those with the `pypi` channel); conda
# packages are already pinned by the explicit spec above.
conda list | awk '$4 == "pypi" && $1 != "adeeg" {print $1 "==" $2}' > "locks/pip-$platform.txt"
echo "wrote locks/conda-$platform.lock and locks/pip-$platform.txt"
