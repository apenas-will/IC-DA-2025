#!/usr/bin/env bash
# Shared settings for the server scripts. Sourced, not executed.

# The env name can be set per machine in the repo's .env (never synced), e.g. to
# avoid an older env of the same name on the server.
if [[ -z "${ADEEG_ENV_NAME:-}" && -f .env ]]; then
    ADEEG_ENV_NAME="$(sed -n 's/^ADEEG_ENV_NAME=//p' .env | tail -n 1)"
fi
ENV_NAME="${ADEEG_ENV_NAME:-ic-da-2025}"
BATCHES_DIR="${ADEEG_BATCHES_DIR:-results/server}"

# Some networks block repo.anaconda.com (the `defaults` channels). Point
# `defaults` at conda-forge for every conda call made by these scripts,
# without touching the machine's global .condarc.
export CONDA_CHANNELS=conda-forge
export CONDA_DEFAULT_CHANNELS=https://conda.anaconda.org/conda-forge

find_conda_sh() {
    local base
    for base in "${CONDA_PREFIX_1:-}" "$(conda_exe="${CONDA_EXE:-}"; echo "${conda_exe%/bin/conda}")" \
                "$HOME/miniconda3" "$HOME/anaconda3" "$HOME/miniforge3" "$HOME/mambaforge" \
                /opt/conda /opt/miniconda3; do
        [[ -n "$base" && -f "$base/etc/profile.d/conda.sh" ]] && { echo "$base/etc/profile.d/conda.sh"; return 0; }
    done
    return 1
}

activate_env() {
    local conda_sh
    conda_sh="$(find_conda_sh)" || { echo "conda not found" >&2; return 1; }
    # shellcheck disable=SC1090
    source "$conda_sh"
    conda activate "$ENV_NAME" || return 1
    # One BLAS thread per process: parallelism comes from the pipeline's own
    # workers (compute.n_jobs), never from nested thread pools.
    export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
}
