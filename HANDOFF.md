# HANDOFF: state of the work and instructions for the next session

AUTOPILOT: on
NOT_BEFORE: 2026-12-04 09:05
<!-- on | off | blocked. `blocked` = waiting for the user (questions below). The autopilot
     runner (scripts/autopilot/run.sh) only starts a session when this says `on` and the
     current time (America/Sao_Paulo) is at or after NOT_BEFORE. Autonomous sessions update
     NOT_BEFORE when the next step can only happen later (e.g. next morning's server window). -->

Last updated: 2026-12-03 ~12:25 (autonomous session; main benchmark finished and pulled; Mac-side stats done; results.md partially drafted; permutations/robustness/figures running on the server)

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

The protocol was **frozen by the user on 2026-12-02** (tag `protocol-v1.0`); the main batch
(`queues/benchmark_main.txt`, real labels) was launched on the server the same morning.
Autonomous sessions may now: check/pull the server batch, run `task=stats`/`task=figures` on the
Mac from the pulled outputs, relaunch the same queue if it died (resumable), and draft
`docs/results.md`. Set `AUTOPILOT: blocked`, write the questions under "Open questions for the
user", commit, and end the session when:
- the internal results (benchmark + stats + permutations + robustness + figures) are pulled and
  drafted in `docs/results.md`: the **external test (`queues/external_main.txt`) waits for the
  user** to review the internal analysis;
- anything would change `src/` or `conf/` in a way that affects results (a protocol deviation:
  only the user decides; log it in protocol §14). Pure tooling/docs fixes are fine;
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
- **2026-12-03 (autonomous)**: main benchmark complete (`results/server/remote/benchmark/main/`).
  `task=stats` run on the Mac on the pulled predictions (54 min) ->
  `results/stats/main-mac/comparisons.csv` (committed; the server's copy, pulled to
  `results/server/remote/stats/main/`, should match it). Headline: H1 no difference in any
  task (|delta| <= 0.012 AUC, Holm p = 1; AD×CN P(ROPE) 0.949, just under 0.95 ->
  inconclusive); H2 all inconclusive; exploratory nothing survives BH, IQP vs product and
  IQP vs RBF d=10 equivalent on AD×CN; observed H1 MDE 0.07 / 0.13 / 0.17. Best AD×CN AUC
  0.885 (LDA), FTD×CN 0.818 (RF), AD×FTD 0.655. Draft in `docs/results.md` (§§1-6, 10);
  §§7-8 (permutations, robustness) and figures pending. New tool:
  `scripts/results_tables.py` (markdown tables from run outputs).
- **Decided (user, 2026-12-03 ~10:32, relayed from the interactive session)**: the
  confound analyses of protocol §11.6 (age+sex-only model, EEG+sex vs sex, EEG+age vs age,
  in-fold residualization, age-matched FTD×CN subset) are pre-specified but missing from the
  frozen code; they will be implemented **after** the user reviews the internal results and
  logged in protocol §14 as post hoc. Autonomous sessions: do not implement them, do not block
  on them.
- Note: MNE 1.13 warns that montage `standard_1020` will be removed in 1.14 (use
  `colin27_1020`); the lock pins 1.13.2, so nothing breaks now.
- Stage 4 draft done: `notebooks/01_eda.ipynb` (executed; outputs in `results/eda/`) and
  `docs/protocol.md` draft v0.9. EDA: sex differs AD vs CN (p = 0.02), age n.s.; AD vs CN 68/117
  region features FDR < .05, FTD vs CN 17/117, AD vs FTD 0/117; log10 reduces skew of all 51
  relpow/ratio features; 193 feature pairs |rho| > 0.9; ICC(1) median 0.69, AEC-c ~0.12-0.16.
- **2026-12-02 (interactive, server window 1+2)** - see `docs/feasibility.md`,
  `docs/reproducibility.md`, `docs/datasets.md` (BrainLat section) and protocol §§3, 4, 12, 15:
  - Preprocessing schema 2: **common 40-Hz low-pass** (both datasets). Features:
    **scale-free set** (`features.scale_free: true`: no aperiodic offset, trace-normalized
    covariances) because BrainLat's patient vs control files differ ~4x in amplitude by file
    type. Current caches (identical keys on Mac and server): ds004504
    `prep-85b6a4ca9687` / `feat-3c4ad4ba6c34`; BrainLat (Mac only) `prep-d0c92825a71d` /
    `feat-694b19e605f6` (pool policy fixed 68).
  - Server: host `server-root` (28 threads, 31 GB, RTX 4000 Ada 20 GB, ~75 GB free), conda env
    **`adeeg`** (server-only `.env`: `ADEEG_ENV_NAME=adeeg`; the server's `ic-da-2025` env is
    the old project's - never touch it). **Shared** with other users (free RAM can drop to
    ~6 GB; our workers ~1.5 GB each; n_jobs <= 8). Never `sync-code` while a batch runs.
  - Server feasibility (bootstrap batch): 9 min vs 18.8 on the Mac; VQC d=8 2.6x faster on GPU;
    full benchmark ~3-4 h on the server. Cross-machine: features identical except 1-3 % of
    aperiodic-fit entries (FOOOF/LAPACK); with identical inputs 27 pipelines agree to <= 1e-9
    and only 6/3770 subject decisions flip (torch models on GPU). The server's caches are
    canonical for server runs (`feature_sha256` in run manifests).
  - BrainLat downloaded and pinned (`conf/manifests/brainlat-2026-12-02.{synapse.tsv,sha256}`):
    86 usable subjects (AD 35, bvFTD 19, HC 32; 14 HC files have no data); AD older (+6.7 y) and
    less educated than HC; durations 1.2-11 min (inclusion >= 15 valid epochs; all pass).
    Raw copy rsynced to the server (`data/raw/brainlat`, verify with
    `task=download dataset=brainlat download.verify_only=true`).
  - `task=external` works end to end on permuted labels (`results/external/external-permuted-smoke`):
    AUC at chance, CI half-width ~0.13-0.15; age-matched, per-site and full-pool AUCs.
  - Queues: `queues/benchmark_main.txt` (after the freeze; refuses to run unless the code equals
    the tag) and `queues/external_main.txt` (after the internal analysis).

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
- [x] **Server window 2** (2026-12-02 09:40-10:15): pull, compare_runs (Mac vs server, and on
      identical inputs via `queues/crossmachine_macfeat.txt`), timings in `docs/feasibility.md`,
      low-passed scale-free caches prepared on the server (`queues/prepare_main.txt`).
- [x] **Protocol freeze** (user, 2026-12-02 ~10:30): all §15 proposals approved; protocol
      v1.0, tag `protocol-v1.0`; `queues/benchmark_main.txt` launched on the server.
- [x] **Server window (2026-12-03, 09:49-11:40)**: the batch had died (server shut down
      2026-12-02 14:47, rebooted 2026-12-03 09:25; 4,180 units done); same queue relaunched as
      `results/server/main-20261203-094958` (frozen-code checks OK; 8,270 units computed,
      4,180 skipped); **benchmark finished 10:52** (83 pipelines x 3 tasks x 50 folds, all
      complete) and pulled to `results/server/remote/benchmark/main/`. `task=stats` started on
      the server at 10:52 (single-threaded, ~1 h: 5000 cluster-bootstrap replicates x 48
      comparisons) and was still running at 11:34; then 6 permutation steps, robustness, figures.
- [ ] **Server window (2026-12-04, 09:00-11:45)**: `scripts/remote.sh status`; if the batch
      died, relaunch `queues/benchmark_main.txt` with name `main` (finished benchmark units and
      permutation shards are skipped; robustness restarts); `scripts/remote.sh pull` (stats,
      permutation `result.json`, robustness summary, figures). Compare the server's
      `stats/main/comparisons.csv` with the Mac copy (see Current state) before using it.
- [ ] **Stages 5-8 write-up** on the Mac (benchmark + stats sections drafted 2026-12-03;
      remaining: permutation and robustness sections, figures via `task=figures` on the
      pulled run, then re-check the stats copy from the server): check `stats` outputs (H1 Holm, H2 Holm,
      exploratory BH, ROPE posteriors, observed sigma_d and MDE), figures; draft
      `docs/results.md` (classical results vs literature, Q-vs-C pairs, channel vs region,
      robustness, limitations incl. power). Then STOP (blocked) for the user's review.
- [ ] **External test (USER decides when)**: `queues/external_main.txt` on the server after the
      user reviewed the internal results.

## Open questions for the user

- After the internal results: review `docs/results.md`, then authorize the external BrainLat
  test (`queues/external_main.txt`).
- The shared server was shut down on 2026-12-02 at 14:47 (by someone else) and only came back
  at 09:25 the next morning, killing the batch. If that is routine, long steps (permutations
  ~8 h) may need several mornings; relaunching the same queue each morning is enough (benchmark
  and permutation shards are resumable; `task=robustness`, ~2 h, restarts from scratch).

## Log (append one line per session)

- 2026-12-01 interactive: stages 0–1 done; checkpoint-1 decisions; autopilot configured
  (launchd hourly, `scripts/autopilot/`); stages 2, 3, 3.5 done; stage 4 drafted (EDA,
  protocol v0.9, feasibility); stats + permutation tasks implemented. Next: server window 1.
- 2026-12-02 interactive (09:05-10:20): server windows 1 and 2 done (bootstrap, feasibility on
  GPU, cross-machine checks); BrainLat downloaded, pinned, QC'd (14 HC without data; 4x
  amplitude gap by file type -> scale-free features); common 40-Hz low-pass; task=external
  with age-matched/per-site/full-pool analyses; protocol section 15 extended. Next: the freeze
  (user only).
- 2026-12-02 interactive (~10:30): user approved the freeze ("Pode seguir"); protocol v1.0 +
  stats config completed (exploratory IQP vs RBF at d = 6 and 10, as the protocol lists);
  tag `protocol-v1.0`; main batch launched on the server.
- 2026-12-03 autonomous (09:49-12:25): batch had died (server shut down 12-02 14:47); same
  queue relaunched, benchmark finished 10:52 and pulled; stats run on the Mac; results.md
  drafted (benchmark, H1, H2, exploratory, relevance, power); confound analyses recorded as
  post hoc (user decision relayed by the interactive session). Next: 12-04 window (pull
  stats/permutations/robustness/figures), finish results.md, then block for review.
