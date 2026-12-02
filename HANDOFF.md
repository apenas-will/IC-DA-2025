# HANDOFF: state of the work and instructions for the next session

AUTOPILOT: on
<!-- on | off | blocked. `blocked` = waiting for the user (questions below). The autopilot
     runner (scripts/autopilot/run.sh) only starts a session when this says `on`. -->

Last updated: 2026-12-01 (interactive session, stages 3.5/4 implemented; feasibility run on the Mac)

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
  Feasibility run (permuted labels, AD_CN, 5 folds, 58 pipelines) launched on the Mac:
  `results/benchmark/feasibility-permuted/` (log `logs/feasibility_mac.log`). When it is done:
  check `summary.csv` (AUC must sit near 0.5), record seconds per fold per pipeline in
  `docs/protocol.md` §15 / a feasibility note, estimate the full-benchmark budget.
- Stage 4 draft done: `notebooks/01_eda.ipynb` (executed; outputs in `results/eda/`) and
  `docs/protocol.md` draft v0.9. EDA: sex differs AD vs CN (p = 0.02), age n.s.; AD vs CN 68/117
  region features FDR < .05, FTD vs CN 17/117, AD vs FTD 0/117; log10 reduces skew of all 51
  relpow/ratio features; 193 feature pairs |rho| > 0.9; ICC(1) median 0.69, AEC-c ~0.12-0.16.
- Server: not bootstrapped yet (first window: `scripts/remote.sh check`, `sync-code`,
  `launch queues/bootstrap.txt`; the queue ends with the feasibility run on the GPU).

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
- [~] **Stage 3.5: feasibility on permuted labels** (code done; Mac run in progress): protocol modules (`tasks`, `splits`,
      `subsample`, `inputs` with in-fold PCA chain), classical models, vectorized quantum
      simulator (`statevector`, IQP/product kernels, projected kernel, batched torch VQC) with
      PennyLane equivalence tests, resumable sharded runner, `experiment=smoke`; time per fold on
      **permuted labels only**.
- [ ] **Server window (09:00–11:45 only)**: `scripts/remote.sh check` → `sync-code` →
      `launch queues/bootstrap.txt`; next window: `status`, `pull`, cross-machine smoke check.
- [~] **Stage 4: EDA notebook + `docs/protocol.md` draft** (both drafted; finish after feasibility timings) → then STOP (`AUTOPILOT: blocked`)
      for the user to approve/freeze the protocol.

## Open questions for the user

- (none yet) Pending, not blocking: Synapse personal access token in `.env`
  (`SYNAPSE_AUTH_TOKEN`) for the BrainLat download (needed only at the end).

## Log (append one line per session)

- 2026-12-01 interactive: stages 0–1 done; checkpoint-1 decisions; autopilot configured
  (launchd hourly, `scripts/autopilot/`).
