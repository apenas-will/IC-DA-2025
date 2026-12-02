# HANDOFF: state of the work and instructions for the next session

AUTOPILOT: on
NOT_BEFORE: 2026-12-02 09:05
<!-- on | off | blocked. `blocked` = waiting for the user (questions below). The autopilot
     runner (scripts/autopilot/run.sh) only starts a session when this says `on` and the
     current time (America/Sao_Paulo) is at or after NOT_BEFORE. Autonomous sessions update
     NOT_BEFORE when the next step can only happen later (e.g. next morning's server window). -->

Last updated: 2026-12-02 morning (interactive session; server bootstrapped; BrainLat downloading; waiting for the freeze)

## Read first (every session, interactive or autonomous)

1. This file, top to bottom.
2. The approved plan: `/Users/will/.claude/plans/este-reposit-rio-implementa-um-luminous-frost-of-c05dbfbf-aba1-4dc0-9723-cfe86e43924c.md`
   (stages 0–8, checkpoint decisions, compute budget, server workflow).
3. `docs/literature_review.md` §"Conclusion and recommendations" (R1–R5), `docs/datasets.md`,
   `docs/reproducibility.md`.

## Rules (set by the user; do not relax them)

- Conversation with the user in Portuguese; code, docs and commit messages in English.
- **Commits: no `Co-Authored-By` or any Claude attribution.** Conventional commits, one per
  finished stage (or coherent sub-step) on branch `rework-v2`. **Never `git push`.**
- Never use MMSE as a feature. Never look at outer-fold results with real labels before the
  protocol is frozen (see Stop conditions).
- GPU server `10.140.0.19` (ssh config host; user `ictrojans`): **only between 09:00 and 11:45
  America/Sao_Paulo**, only through `scripts/remote.sh` (check, sync-code, launch, status, pull,
  run). Heavy work is launched detached (`queues/*.txt`) and checked the next morning. Repo on the
  server is `~/IC-DA-2025`; **never touch `~/Documents/IC-DA-2025`** (old checkout).
- Conda env `ic-da-2025` (`source /Users/will/miniconda3/etc/profile.d/conda.sh && conda activate ic-da-2025`).
  Conda needs `CONDA_CHANNELS=conda-forge CONDA_DEFAULT_CHANNELS=https://conda.anaconda.org/conda-forge`
  on this network.
- Keep `pytest` and `ruff check src tests` green before every commit.
- Be economical with usage: no research subagents unless indispensable; prefer writing code and
  running it.

## Stop conditions (autonomous sessions)

Set `AUTOPILOT: blocked`, write the questions under "Open questions for the user", commit, and
end the session when:
- the next step is **freezing `docs/protocol.md`** (end of stage 4) or anything that evaluates
  models on outer folds with real labels (stages 5–7). Stages 2, 3, 3.5 (permuted labels only)
  and 4 (EDA + protocol *draft*) may run autonomously;
- a decision belongs to the user and has no sensible pre-agreed default;
- something is broken in a way that risks data or results (e.g. manifest mismatch).

## Current state

- Stage 0 done (commit `9bdaf96`): `adeeg` package skeleton, Hydra CLI, preflight, download with
  sha256 manifest, env + locks, server queue tooling (`scripts/server/`, `scripts/remote.sh`).
- Stage 1 done (commit `3bd5eda`): literature review + matrix + BibTeX + datasets.
- Checkpoint 1 decisions (see plan): ds004504 = development, BrainLat = frozen external test;
  PCA in-fold primary reduction; review feature catalog (δ1–4, θ4–8, α1 8–10.5, α2 10.5–13,
  β1 13–20, β2 20–30 Hz relative to 1–40 Hz, no gamma; ratios, IAF, aperiodic, complexity,
  AEC-c α/β; no wPLI).
- Data: `data/raw/ds004504` (derivatives + metadata, 93 files, MANIFEST.sha256) on the Mac.
  Facts: 19 ch, 500 Hz, min duration 5.1 min (sub-003), `boundary` annotations (durations 1–4 s;
  median 2.5–4 per subject, max 56).
- Stage 2 done: `python -m adeeg task=preprocess` -> `data/interim/ds004504/prep-805c8685c4b3/`
  (cleaned raw FIFs + `epochs.parquet`), QC in `results/qc/prep-805c8685c4b3/`. 88 subjects in
  24 s. Pool M = 68 epochs/subject (policy global_min; limited by sub-003, 5.1 min). Rejection
  median 11-14 %, no group difference (Kruskal p = 0.40). Group PSD shows the expected AD slowing
  (theta up, alpha down and slower) and FTD intermediate. M = 68 is the proposed value for the
  protocol (user to confirm at the freeze).
- Stage 3 done: `python -m adeeg task=features` -> `data/features/ds004504/feat-37a6c251728d/`
  (`channel.parquet` 5984 x 380 features, `region.parquet` 5984 x 117; `features.csv` lists
  name/level/family). 3.5 min on the Mac (aperiodic dominates CPU). QC in
  `results/qc/feat-37a6c251728d/`. Aperiodic R^2 threshold lowered to 0.5 (single-epoch spectra are
  noisy; median R^2 0.85) -> NaN max 13.6 % (channel) / 1.3 % (region), imputed in-fold.
  Group medians match the literature (AD: theta up, alpha down, IAF 8.3 vs 9.8 Hz, steeper 1/f,
  lower posterior alpha AEC-c; FTD close to CN spectrally).
- Stage 3.5 code done (commits `028fbb0`, `808fa0e`): protocol modules, model registry with
  fixed grids, vectorized statevector simulator (validated vs PennyLane), batched torch VQC
  (fused gates + CNOT-ring permutation: 8 qubits ~160 ms/epoch, ~7 min per unit on 1 CPU
  thread; 4 qubits ~4.4 min), resumable runner, consolidation, `adeeg.stats`.
  Feasibility done (`docs/feasibility.md`, `results/benchmark/feasibility-permuted/`):
  18.8 min on the Mac; null check over 40 permutations unbiased (pooled AUC 0.497); `task=stats`
  and `task=permutation` work end to end; full benchmark ~50 CPU-h on the Mac (VQC 2/3);
  pre-freeze MDE ~0.16 AUC (null sigma_d 0.11).
- Riemannian tangent-space baseline added (`riemann_ts`, `cov` level, OAS covariances broadband/alpha/beta);
  features recomputed -> current cache `data/features/ds004504/feat-97189d71de99/` (3.4 min).
- Robustness models ready (`adeeg.models.quantum.noise`: binomial shot noise, local depolarizing
  density-matrix IQP validated vs PennyLane default.mixed, readout approximation) and
  `task=robustness` (rebuilds each fold exactly; the exact kernel reproduced the run's AUC on the
  feasibility outputs; ~2 h for the full design on 2 workers). Also `task=figures` (forest plot,
  fold AUC, ROC, AUC vs qubits, kernel concentration) verified on feasibility outputs.
- BrainLat harmonization ready (`adeeg.data.harmonize.nearest_channel_map`: Biosemi128 -> 19
  channels, one-to-one, <= ~16 mm). Download needs `synapseclient` (add to environment.yml) and
  the user's `SYNAPSE_AUTH_TOKEN`; dataset config + external-test task still to be written.
- Note: MNE 1.13 warns that montage `standard_1020` will be removed in 1.14 (use
  `colin27_1020`); the lock pins 1.13.2, so nothing breaks now.
- Stage 4 draft done: `notebooks/01_eda.ipynb` (executed; outputs in `results/eda/`) and
  `docs/protocol.md` draft v0.9. EDA: sex differs AD vs CN (p = 0.02), age n.s.; AD vs CN 68/117
  region features FDR < .05, FTD vs CN 17/117, AD vs FTD 0/117; log10 reduces skew of all 51
  relpow/ratio features; 193 feature pairs |rho| > 0.9; ICC(1) median 0.69, AEC-c ~0.12-0.16.
- 2026-12-02: **common 40-Hz low-pass** added to preprocessing (schema 2, both datasets;
  BrainLat's >50 Hz noise floor is 15-60 dB above ds004504's). New caches on the Mac:
  `data/interim/ds004504/prep-85b6a4ca9687` (M = 68 still; rejection Kruskal p = 0.37) and
  `data/features/ds004504/feat-d93b1fab9bc5` (complexity medians -2 to -4 %, spectral
  unchanged). The feasibility outputs in `results/benchmark/feasibility-*` were made with the
  previous caches (no low-pass); timings/null checks are unaffected.
- Server bootstrapped 2026-12-02 (host `server-root`, 28 threads, 31 GB, **RTX 4000 Ada 20 GB**,
  ~77 GB free disk; torch 2.15 CUDA 13.4). Server conda env is **`adeeg`** (set in the
  server-only `~/IC-DA-2025/.env`: `ADEEG_ENV_NAME=adeeg`); the server's `ic-da-2025` env
  belongs to the old project - never touch it. Batch `results/server/bootstrap-20261202-090806`
  runs on the code synced at 09:08 (commit `920f2b2`-era, **no low-pass**) so that its
  feasibility run is comparable with the Mac's. **Do not `sync-code` while a batch runs**
  (later steps would import the new code).
- The server is **shared** (other users run e.g. a Unity editor; free RAM can drop to ~6 GB).
  Our workers take ~1.5 GB each; keep `compute.n_jobs=8` at most and check `free -g` first.
- Cross-machine check 1 (features): identical except 1-3 % of aperiodic-fit entries (FOOOF
  optimizer path; `docs/reproducibility.md`). The server's feature cache is canonical for
  server runs; run manifests now store `feature_sha256`. Model-level check:
  `queues/crossmachine_macfeat.txt` (server feasibility on the Mac's features, copied to
  `~/IC-DA-2025/data/features_mac/`); launch it right after the bootstrap batch, BEFORE the
  next sync-code (it needs the old, no-low-pass code to find cache key feat-97189d71de99).
- BrainLat: `SYNAPSE_AUTH_TOKEN` is in the Mac `.env`. `python -m adeeg task=download
  dataset=brainlat` -> `data/raw/brainlat/` (AD 35, bvFTD 19, HC 46; ~10 GB), versions pinned in
  `conf/manifests/brainlat-2026-12-02.synapse.tsv`. Probe facts: Biosemi 128 (A1..D32), 512 Hz,
  average reference, no events, ~5-6 min, effective ~45 Hz edge. AD/FTD files are
  `s6_*_rs-HEP_eeg.set` (single file), HC files `s6_*_rs_eeg.set+.fdt`; the two probes differ
  ~3.7x in amplitude (AD 7.0 vs HC 1.9 uV median SD) -> check with
  `scripts/external_scale_qc.py`; only `ap_offset` (and the Riemannian covariances) are
  scale-dependent.
- `task=external` implemented (`adeeg.evaluation.external`, `conf/task/external.yaml`):
  real labels locked behind tag `protocol-v1.0` + `external.unlock=true`.

## Next steps (in order; tick when done, add a log line below)

- [x] **Stage 2: preprocessing** (`adeeg.data.bids`, `adeeg.preprocess.{load,epochs,qc}`,
      `task=preprocess`): derivatives → 19 ch in fixed order, montage standard_1020, `boundary`
      → `BAD_boundary` padded ±1 s, common average reference (harmonization with BrainLat),
      resample 250 Hz, store cleaned continuous raw per subject (needed for AEC-c band filtering
      before epoching) + `epochs_index.parquet` (non-overlapping 4-s candidate epochs not touching
      BAD, robust PTP rejection median + 5·MAD per subject/channel, absolute ceiling, flat floor,
      fixed evenly spaced pool of M epochs). Tests on synthetic data. Run on all 88. QC table +
      group PSD figure. Propose M (min valid epochs across subjects, target ≤ 75).
- [x] **Stage 3: features** (`adeeg.features.*`, `task=features`): Welch 2-s Hann 50% within
      4-s epochs; relative band power (bands above, denominator 1–40 Hz); ratios; IAF (peak and
      centre of gravity 6–14 Hz); aperiodic (fooof fixed, 2–35 Hz, R² kept, poor fits → NaN);
      complexity (antropy: SampEn m=2 r=0.2·SD, PermEn order 3, LZC median-binarized, Higuchi
      kmax 10); AEC-c α (8–13) and β (13–30) from band-filtered continuous signal, orthogonalized,
      symmetrized; aggregation `channel` and `region` (+ asymmetry); FEATURE_SCHEMA_VERSION in
      cache key. Tests on synthetic signals. Run on all 88. Report dims, NaN %, timings.
- [x] **Stage 3.5: feasibility on permuted labels** (`docs/feasibility.md`): protocol modules (`tasks`, `splits`,
      `subsample`, `inputs` with in-fold PCA chain), classical models, vectorized quantum
      simulator (`statevector`, IQP/product kernels, projected kernel, batched torch VQC) with
      PennyLane equivalence tests, resumable sharded runner, `experiment=smoke`; time per fold on
      **permuted labels only**.
- [x] **Stage 4 drafts**: EDA notebook executed (`results/eda/`), `docs/protocol.md` draft v0.9
      (section 15 = decisions for the user), `docs/feasibility.md`.
- [x] **Server window 1** (2026-12-02 09:05-09:10): check, sync-code, launch
      `queues/bootstrap.txt` (env, preflight cuda, pytest OK; download/preprocess/features/
      feasibility running).
- [ ] **Server window 2**: `status`, `pull`; `python scripts/compare_runs.py
      results/benchmark/feasibility-permuted results/<pulled>/benchmark/feasibility-permuted`
      (Mac vs server); record GPU VQC timings in `docs/feasibility.md`.
- [ ] **Protocol freeze (USER ONLY)**: the user reviews `docs/protocol.md` section 15 (M = 68,
      K = 20, region level, d = 8, log10, ROPE +-0.05 with MDE ~0.12-0.16, AUC as hypothesis
      metric) and approves. Then `git tag protocol-v1.0` and launch `queues/benchmark_main.txt`
      on the server. Autonomous sessions STOP here (set `AUTOPILOT: blocked`) once the server
      windows above are done.

## Open questions for the user

- Freeze `docs/protocol.md` (section 15): confirm or change M = 68, K = 20, region level as
  primary, d = 8 as primary, log10 of relative powers/ratios, ROPE +-0.05 AUC (MDE ~0.12-0.16),
  subject-level AUC as the hypothesis metric (BA co-primary).
- Pending, not blocking: Synapse personal access token in `.env` (`SYNAPSE_AUTH_TOKEN`) for the
  BrainLat download (needed only at the end).

## Log (append one line per session)

- 2026-12-01 interactive: stages 0–1 done; checkpoint-1 decisions; autopilot configured
  (launchd hourly, `scripts/autopilot/`); stages 2, 3, 3.5 done; stage 4 drafted (EDA,
  protocol v0.9, feasibility); stats + permutation tasks implemented. Next: server window 1.
