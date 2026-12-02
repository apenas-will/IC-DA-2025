# Reproducibility and execution

## 1. What makes a number traceable

Every `python -m adeeg task=...` run writes into `results/runs/<task>/<timestamp>/`:

| file | content |
|---|---|
| `resolved_config.yaml` | every config value as actually used |
| `.hydra/overrides.yaml` | exactly what was typed on the command line |
| `run_info.yaml` | git commit (and whether the tree was dirty), host, hardware (CPU, RAM, GPU, torch/CUDA), dataset name and version, start/end time, status |
| `env_freeze.txt` | `conda list` of the environment |
| `run.log` | the run's log |

To rerun, check out the recorded commit and call `python -m adeeg` with the
overrides file.

## 2. Data

- The dataset snapshot is pinned in `conf/dataset/ds004504.yaml` (`version: 1.0.9`).
- `task=download` fetches only what the analysis needs (the authors'
  preprocessed `derivatives/` plus participant metadata) and writes
  `data/raw/ds004504/MANIFEST.sha256`.
- Any later run, and any other machine, verifies the files against that
  manifest (`task=download download.verify_only=true`). A mismatch is an error,
  not a warning.
- BrainLat (external test, `conf/dataset/brainlat.yaml`) comes from Synapse, which has no
  snapshot tags: `task=download dataset=brainlat` pins the Synapse entity version and md5 of
  every file in `conf/manifests/brainlat-<date>.synapse.tsv` at the first download and
  downloads exactly those versions afterwards. It needs a personal access token in `.env`
  (`SYNAPSE_AUTH_TOKEN`, never versioned).

## 3. Randomness

- One base `seed` lives in `conf/config.yaml`.
- Every unit of work (subject, repetition, fold, model) derives its own seed
  from the base seed plus its identity (`adeeg.seeding.derive_seed`).
- Results therefore do not depend on worker count, execution order, or which
  units a resumed run skipped.

## 4. Environment

`environment.yml` pins minimum versions. The exact resolution of each machine
is frozen by `scripts/export_lock.sh` into:

- `locks/conda-<platform>.lock` (conda explicit spec, with md5)
- `locks/pip-<platform>.txt` (packages installed from PyPI)

Recreate it exactly with:

```bash
conda create -n ic-da-2025 --file locks/conda-<platform>.lock
conda activate ic-da-2025
pip install -r locks/pip-<platform>.txt
pip install -e . --no-deps
```

## 5. Two machines

| machine | role |
|---|---|
| Mac (Apple M4, 16 GB) | development, tests, smoke runs, EDA, statistics, figures; fallback for full runs |
| GPU server (`server-root`: 28 threads, 31 GB, RTX 4000 Ada 20 GB; Linux) | long batches (full benchmark, permutation tests, noise robustness) |

The server is reachable **only in a morning window**. Commands are sent during
the window. Heavy work runs detached and keeps going after the window closes;
it is checked the next morning.

### Morning-window routine (from the Mac)

```bash
scripts/remote.sh status                      # 1. how did last night's batch go?
scripts/remote.sh pull                        # 2. logs -> results/server/batches/, summaries -> results/server/remote/
scripts/remote.sh sync-code                   # 3. update code on the server (rsync, incl. .git; never while a batch runs)
scripts/remote.sh run 'bash scripts/server/status.sh'   # (optional) details
scripts/remote.sh launch queues/<next>.txt    # 4-5. preflight is the first step of each queue
scripts/remote.sh status                      # 6. confirm it is progressing before leaving
```

`ADEEG_REMOTE` (the ssh alias) and optionally `ADEEG_REMOTE_DIR` go in `.env`.

Notes:
- `sync-code` copies code and `.git` only, never `data/` or `results/`: Mac prediction
  shards on the server would make resumable runs skip their units. Running steps import the
  code at their start, so code is never synced while a batch runs.
- The server's conda env is named in its own (unsynced) `.env`: `ADEEG_ENV_NAME=adeeg`. An
  older, unrelated env called `ic-da-2025` exists there and is never touched.

### Queues

A queue (`queues/*.txt`) is one shell command per line. Two optional prefixes:

- `!` marks a critical step: if it fails, the rest of the queue is skipped.
- `@<hours>h` sets a wall-time limit for the step.

`scripts/server/launch.sh` starts the queue with `setsid nohup`, so the SSH
session can end without stopping it. It refuses to start a second batch while
one is still running. Progress is recorded in `results/server/<batch>/`:

- `status.json`: current step and counts.
- `heartbeat`: touched every minute.
- `steps.tsv`: exit code and duration of each step.
- `step-NN.log`: output of each step.
- A final marker: `DONE`, `DONE_WITH_FAILURES` or `ABORTED`.

Tasks that run for hours are resumable: each unit of work is written
atomically and skipped when it already exists. A batch killed overnight is
relaunched rather than restarted from scratch.

### Cross-machine check

Before the first full batch, the smoke experiment runs on both machines and
their predictions are compared at a tolerance of 1e-6. A difference that
changes decisions is investigated before anything long is launched.

Result of the first check (2026-12-02, Mac M4 / Accelerate vs server x86 / OpenBLAS, same
code and config): preprocessing and the cache keys are identical (same pool, same rejection);
every feature is bitwise identical (median relative difference 1e-16) **except the aperiodic
fits** (FOOOF's iterative peak/aperiodic optimization follows a slightly different path on
each LAPACK): 1–3 % of the `ap_exponent`/`ap_offset`/`ap_r2` entries differ, by up to
~0.3 SD, and 3 of 113,696 channel entries cross the R² = 0.5 NaN threshold. Hence the
feature cache of the machine that runs a benchmark is the canonical one for that run: its
content hashes are written to the run's `manifest.json` (`feature_sha256`), and a Mac
re-analysis of a server run uses the server's cache (rsync `data/features/<dataset>/<key>/`).

## 6. Autopilot (unattended continuation)

`HANDOFF.md` (repo root) holds the current state, the rules set by the user, the stop conditions
and the ordered next steps. Every session, interactive or not, reads it first and updates it
before ending.

`scripts/autopilot/run.sh` is run hourly by `scripts/autopilot/loop.sh`, started from an interactive
session (`nohup bash scripts/autopilot/loop.sh >/dev/null 2>&1 &`) so that it inherits that app's macOS
permission to read `~/Documents`. A launchd job (`scripts/autopilot/install.sh`) would survive
reboots but is denied access to `~/Documents` unless `/bin/bash` is granted Full Disk Access. The
runner starts a headless Claude Code session (permission mode
`auto`, project-command allowlist, `git push` denied) only when:

- `HANDOFF.md` says `AUTOPILOT: on` and the time is at or after its `NOT_BEFORE`;
- `logs/autopilot/PAUSE` does not exist;
- no other autopilot run holds the lock;
- no Claude session wrote to this project's transcripts in the last 20 minutes.

Autonomous sessions stop and set `AUTOPILOT: blocked` (questions in `HANDOFF.md`) before freezing
the protocol or evaluating anything on outer folds with real labels. Logs go to
`logs/autopilot/` (`runner.log`, one `run-*.log` per session).
