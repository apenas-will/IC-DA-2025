# IC-DA-2025: EEG-based Alzheimer's / FTD detection, classical vs quantum ML

Undergraduate research project comparing classical and quantum machine-learning
pipelines for detecting Alzheimer's disease (AD) and frontotemporal dementia
(FTD) from resting-state EEG (OpenNeuro [ds004504](https://openneuro.org/datasets/ds004504),
snapshot 1.0.9).

The study is being rebuilt from scratch (branch `rework-v2`) as the Python
package `adeeg`, with a protocol designed so that classical and quantum models
share exactly the same data, folds, inputs, tuning budget and aggregation rule.
A difference in performance can then be attributed to the quantum component.
The previous notebook-based pipeline is frozen under the git tag `legacy-v0`
and in `legacy/`. Its results are not valid (data leakage, an unfair comparison
protocol) and are not reused.

## Status

| stage | content | status |
|---|---|---|
| 0 | scaffolding, environment, server tooling, autopilot | done |
| 1 | literature review (`docs/literature_review.md`, matrix, BibTeX, datasets) | done |
| 2 | download (pinned manifest) + preprocessing + QC | done |
| 3 | features (spectral, aperiodic, complexity, AEC-c; channel and region level) | done |
| 3.5 | protocol/runner/models/quantum simulator; feasibility on permuted labels | code done, timing run |
| 4 | EDA notebook + `docs/protocol.md` draft | draft, awaiting the freeze |
| 5-8 | benchmarks with real labels, statistics, figures, external test | after the freeze |

## Setup

```bash
# Some networks block the `defaults` channels; these two variables point
# conda at conda-forge for this command only (no change to ~/.condarc).
CONDA_CHANNELS=conda-forge CONDA_DEFAULT_CHANNELS=https://conda.anaconda.org/conda-forge \
    conda env create -f environment.yml
conda activate ic-da-2025
python -m adeeg task=preflight      # environment / hardware / disk / dataset check
python -m pytest                    # unit + end-to-end tests
```

An exact, per-machine environment can be recreated from `locks/`
(see [docs/reproducibility.md](docs/reproducibility.md)).

## Running the pipeline

```bash
python -m adeeg --help              # tasks and options
python -m adeeg task=download       # ds004504@1.0.9 derivatives, checked against conf/manifests
python -m adeeg task=preprocess     # cleaned recordings, epoch pool, QC (results/qc/)
python -m adeeg task=features       # per-epoch features, channel + region level
python -m adeeg task=benchmark experiment=feasibility   # permuted labels: timing + mechanics
python -m adeeg task=stats          # pre-specified comparisons (after a real-label run)
python -m adeeg task=permutation    # subject-level permutation test of one pipeline
```

Every run writes its resolved config, git commit, hardware and environment
next to its results, under `results/runs/<task>/<timestamp>/`.

Long batches run on a GPU server that is reachable only in a morning window.
They are launched detached and checked the next morning (`scripts/remote.sh`,
`scripts/server/`; see [docs/reproducibility.md](docs/reproducibility.md)).

## Layout

```
conf/            Hydra configuration (dataset, tasks, experiments)
src/adeeg/       the package (data, preprocessing, features, protocol, models, evaluation, stats)
tests/           pytest suite
scripts/         remote.sh (Mac side), server/ (queue runner), autopilot/, export_lock.sh
queues/          command queues for the server batches
docs/            literature review, protocol, reproducibility, results
HANDOFF.md       current state, rules and next steps for the next (possibly autonomous) session
locks/           exact environment per machine
legacy/          frozen pre-rework notebooks (reference only)
data/, results/  not versioned (except small result summaries)
```
