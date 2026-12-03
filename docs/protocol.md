# Analysis protocol: v1.0 (frozen 2026-12-02, git tag `protocol-v1.0`)

> Status: **frozen**. The user approved every proposal of §15 on 2026-12-02, before any model
> was evaluated on outer folds with real labels (the only model runs before the freeze were
> the feasibility checks on permuted labels, `docs/feasibility.md`). The code and
> configuration of the tag implement this document; `queues/benchmark_main.txt` refuses to
> run on any other `src/` or `conf/`. Every later change is logged in §14 with its date and
> whether it was made before or after seeing real outer-fold results.

- **2026-12-03, after seeing real outer-fold results: confound analyses implemented post hoc.**
  The analyses of §11.6 were pre-specified but missing from the frozen code. On 2026-12-03 the
  user decided to implement them after the internal results had been seen (the internal
  benchmark and its statistics had been computed and read). Implementation:
  `src/adeeg/evaluation/confounds.py` (new file; no frozen file changed), run with
  `python -m adeeg.evaluation.confounds`, outputs in `results/confounds/main/`. Choices made at
  implementation time, all fixed before the confound outputs were seen:
  - EEG model for the covariate pairs: logistic regression, regime A, region level; covariates
    (age; sex coded 1 = female) enter as extra columns, constant within subject.
  - Secondary tests (Holm over 5): EEG vs age+sex-only (3 tasks); EEG+sex vs sex (AD×CN);
    EEG+age vs age (FTD×CN).
  - Sensitivity (descriptive): EEG+age+sex vs EEG; features residualized on [1, age, sex] by
    OLS fitted on the training subjects' pool epochs of each outer fold (covariates only, no
    labels; the inner CV reuses the outer-fold fit) for logreg-A and for the H1 pair
    (QSVM-IQP and SVM-RBF, region, d = 8); the H1 pair in an age-matched FTD×CN subset (1:1,
    caliper 3 y, seeded) with its own 10×5 folds.
  - Run on the Mac with the Mac feature cache (same config key as the server; 1–3 % of
    aperiodic entries differ across LAPACK builds); every comparison is paired within this run.
  - The queues' frozen-code check now allows added files but no modified, deleted or renamed
    file in `src/`/`conf/` since the tag (`git diff --quiet --diff-filter=DMRT`).

## 1. Question and hypotheses

Does the quantum component of a classifier change subject-level detection of Alzheimer's disease
(AD) and frontotemporal dementia (FTD) from resting-state EEG features, when everything else is
identical? Everything else means: data, folds, training epochs, input vector, tuning budget,
aggregation rule and threshold.

- **H1 (primary, one per task t ∈ {AD×CN, FTD×CN, AD×FTD})**: compares QSVM with the IQP
  fidelity kernel at d = 8 qubits against SVM with the RBF kernel on the same
  X_d. Region-level features, PCA reduction, same 30-configuration grid.
  - H0: equal subject-level AUC.
  - Holm correction across the 3 tasks.
- **H2 (secondary, pre-specified, per task)**: compares the VQC (data re-uploading, d = 8)
  against (a) the Fourier surrogate with the same frequency spectrum and (b) an MLP with a
  matched number of parameters.
  - Holm correction within the H2 family (6 tests).
- **Exploratory (BH, q = 0.05)**: all other same-principle quantum–classical pairs:
  - product-RY QSVM (no entanglement, classically equivalent) vs IQP;
  - projected kernel vs RBF;
  - Laplacian control;
  - d ∈ {4, 6, 8, 10};
  - channel vs region level.
- **Practical relevance (descriptive, no causal claim)**: each quantum model vs the best
  regime-A classical model.

## 2. Data

- OpenNeuro ds004504 **v1.0.9**, authors' `derivatives/` (0.5–45 Hz, A1–A2, ASR, ICA).
  The bytes are pinned by `conf/manifests/ds004504-1.0.9.sha256` (93 files).
- 88 participants: AD 36, FTD 23, CN 29. No exclusions.
- MMSE is never a model input (all CN = 30). Age and sex are confounds (§11.6).
- External test: BrainLat (AD 35, bvFTD 19, HC 46; Synapse, CC0). Used once, at the end, with
  the frozen pipeline (§12).

## 3. Preprocessing (`task=preprocess`, `conf/preprocess/default.yaml`)

1. The 19 channels are put in a fixed order and given the standard 10-20 montage.
2. EEGLAB `boundary` events become `BAD_boundary` annotations covering onset ± 1 s.
3. Common average reference.
4. **Common low-pass**: zero-phase FIR (firwin), passband to 40 Hz, stopband from
   45 Hz, applied identically to every dataset. Both ds004504 and BrainLat arrive with an
   effective ~45 Hz edge, but BrainLat's noise floor above 50 Hz is 15–60 dB higher, which
   would shift the complexity features (computed on the full 0–125 Hz band at 250 Hz). No
   feature uses content above 40 Hz. The filter's half-length (~0.33 s) stays inside the
   ±1 s `BAD_boundary` margins.
5. Resampling to 250 Hz.
6. Non-overlapping 4-s epochs, greedily packed between BAD segments.
7. Rejection if any channel's peak-to-peak exceeds median + 5·MAD (per subject and channel),
   exceeds 500 µV, or falls below 1 µV.
8. **Fixed pool of M = 68 epochs per subject**, evenly spaced in time. M is the
   fewest valid epochs of any subject (sub-003, 5.1 min). External data use the same M
   (`preprocess.pool.policy=fixed`, target 68): min(68, valid epochs) per subject.

QC result: rejection median 11–14 % with no group difference (Kruskal–Wallis p = 0.40).

## 4. Features (`task=features`, `conf/features/default.yaml`, schema v1)

All features are computed per pool epoch.
- **Spectra**: Welch with 2-s Hann segments and 50 % overlap.
- **Relative band power**: δ 1–4, θ 4–8, α1 8–10.5, α2 10.5–13, β1 13–20 and β2 20–30 Hz, over
  the 1–40 Hz total. No gamma.
- **Ratios**: θ/α, (δ+θ)/(α+β), θ/β.
- **IAF**: peak and centre of gravity, 6–14 Hz.
- **Aperiodic**: FOOOF, fixed mode, 2–35 Hz. Exponent and R² are kept; fits with R² < 0.5
  become NaN. The offset is **not** used (scale-free feature set, below).
- **Complexity**: SampEn (m = 2, r = 0.2·SD), PermEn (order 3), Lempel–Ziv (median-binarized),
  Higuchi FD (kmax 10).
- **Connectivity**: AEC-c in α (8–13) and β (13–30 Hz), from the band-filtered continuous
  signal.
- **Levels**:
  - `channel`: 380 features.
  - `region`: 117 features, with 5 ROIs, hemispheric asymmetry and connectivity summaries.
  - `cov`: OAS covariance matrices per epoch (broadband, α, β), trace-normalized, for the
    Riemannian baseline only (regime A).
- **Scale-free feature set** (`features.scale_free: true`): no feature depends on
  the absolute amplitude, which is set by amplifier, electrodes and preprocessing. BrainLat's
  patient files and control files differ ~4× in amplitude (median channel SD 4.4–5.3 vs
  1.3 µV in both sites, aligned with file type and hence with group), while ds004504's AD and
  CN do not differ (7.4 vs 7.4 µV; `results/qc/external_scale/`). The aperiodic offset is
  dropped and covariance matrices are divided by their mean channel variance; every other
  feature is gain-invariant by construction (unit test with a ×4 gain). Relative spectra of
  both BrainLat groups are plausible (HC close to ds004504 CN).

## 5. Tasks

Primary: AD×CN (n = 65), FTD×CN (n = 52), AD×FTD (n = 59), positive class listed first.
Secondary, classical only: (AD+FTD)×CN, the 3-class problem (macro BA, one-vs-rest) and LOSO for
literature comparison.

## 6. Validation (`conf/protocol/default.yaml`)

- **Outer CV**: StratifiedKFold over subjects, 5 folds × 10 repetitions. The seed of each
  repetition is derived from (base seed, task, repetition).
  - Folds are saved in `results/splits/<task>-5x10.json` with a hash. Every model reads them.
- **Inner CV**: 3 stratified folds over the training subjects.
  - Selection criterion: pooled inner-OOF subject-level AUC. Ties go to the earliest (most
    regularized) configuration.
- **Training epochs**:
  - K = 20 per subject, class-balanced: K_c = round(K·n_max/n_c), with no class
    weights.
  - The draw is seeded by (subject, repetition), so it is identical across tasks, folds and
    models.
- **Test**: all M pool epochs of each test subject.

## 7. Input chain (fitted on training epochs only; refitted in every inner fold)

1. Median imputation.
2. log10 of relative powers and ratios.
3. StandardScaler.
4. Regime B only:
   - PCA(d);
   - StandardScaler;
   - clip to [−3, 3].

In regime B, all models of a fold receive the identical X_d.

## 8. Models (`adeeg.models.registry`; fixed grids, ordered most→least regularized)

| model | family | principle | grid size |
|---|---|---|---|
| dummy (prior) | classical | baseline | 1 |
| logistic regression | classical | linear discriminative | 4 (C) |
| LDA, shrinkage | classical | linear generative | 1 |
| Gaussian NB | classical | probabilistic | 3 |
| k-NN | classical | instance-based | 4 (k = 101…11) |
| SVM-RBF / SVM-Laplacian | classical | kernel | 30 (6 bandwidth × 5 C) |
| random forest (300 trees) | classical | bagged trees | 4 |
| LightGBM (200 trees) | classical | boosted trees | 4 |
| MLP (32 tanh) / MLP matched to VQC | classical | neural | 4 (lr × epochs) |
| Riemannian tangent space + LR (OAS covariances: broadband, α, β; `cov` level) | classical | EEG-specific | 4 (C) |
| Fourier surrogate (200 RFF, integer spectrum ≤ L) | classical | Fourier | 4 |
| QSVM-IQP (reps 2, all-to-all, RZ(λx), MultiRZ(λ²xᵢxⱼ)) | quantum | kernel | 30 |
| QSVM product-RY (= product-cosine kernel) | quantum | kernel, no entanglement | 30 |
| projected quantum kernel (1-RDMs of IQP(λ₀)) | quantum | kernel | 30 |
| VQC (L = 3 re-uploading layers, CNOT ring, mean ⟨Z⟩ readout) | quantum | variational | 4 |
| VQC without entanglement | quantum | variational | 4 |

- **Kernel bandwidth**: anchored on each training fold at a median off-diagonal kernel value
  of 0.5. Grid factors are 0.25–8 (applied to λ² for the quantum kernels).
- **Simulation**: exact statevector (`adeeg.models.quantum.statevector`, torch for the VQC),
  validated against PennyLane to 1e-10 (`tests/test_quantum.py`, `tests/test_protocol.py`).
- **Regimes**: regime A uses all features of a level (classical models). Regime B uses X_d with
  d ∈ {4, 6, 8, 10} (VQC and its pairs: d ∈ {4, 8}).

## 9. Scores, aggregation, threshold

- Each model outputs a per-epoch score on the logit scale.
- A subject's score is the mean of its epoch scores, and the label is 1[score > 0]. The
  threshold is never tuned.
- No `probability=True` anywhere. Calibration (Brier) is computed only after Platt scaling
  fitted within folds with subject grouping, identically for all models.

## 10. Metrics

- **Subject level**:
  - AUC: the hypothesis metric.
  - Balanced accuracy: co-primary, for literature comparison.
  - Accuracy, sensitivity, specificity, F1, MCC.
- **Epoch level**: the same metrics, descriptive only.
- **Reporting**: per fold, and pooled out-of-fold per repetition.
- **Reference numbers** (subject-independent, `docs/literature_review.md` R4):
  - AD×CN ≈ 87.7 %, FTD×CN ≈ 82.7 %, AD×FTD ≈ 78.0 %.
  - Majority baselines: 55.4 / 55.8 / 61.0 %.

## 11. Statistics (`adeeg.stats`, computed only from `subject_predictions.parquet`)

1. **Primary test**: Bouckaert–Frank corrected repeated k-fold t-test on the 50 paired
   fold-level differences in subject-level AUC.
   - Variance factor 1/50 + n_test/n_train, df = 49.
   - Estimate: mean Δ with its corrected t interval.
2. **Bayesian reading of the same model** (`baycomp`): P(Q > C), P(ROPE), P(C > Q), with
   **ROPE ±0.05 AUC**.
   - Equivalence is claimed only if P(ROPE) ≥ 0.95; otherwise the result is "inconclusive".
3. **Secondary uncertainty**: stratified subject-cluster bootstrap (≥ 5000 replicates), with
   metrics computed per repetition and then averaged.
4. **Above chance**: subject-level label permutation of the full nested pipeline (1 × 5 folds).
   - p = (b+1)/(m+1).
   - m = 1000 for the classical member of H1 (SVM-RBF, region, d = 8) and 500 for the
     primary quantum model (QSVM-IQP, region, d = 8), per task. A "best
     classical model" cannot be picked without outer results (the inner CV selects
     hyperparameters within a model, not across models), so the permuted pipelines are the
     pre-specified H1 pair.
5. **Power**:
   - Minimum detectable effect ≈ 1.49·σ_d.
   - Pre-freeze estimate from the feasibility run (`docs/feasibility.md`): null σ_d ≈ 0.11, so
     MDE ≈ 0.16 AUC. With σ_d of 0.08–0.12 the MDE is 0.12–0.18.
   - The observed σ_d and MDE are reported next to every result.
6. **Confounds**:
   - Pre-specified secondary paired tests: EEG vs age+sex-only model; EEG+sex vs sex (AD×CN);
     EEG+age vs age (FTD×CN).
   - Sensitivity analyses: residualizing features on age and sex inside each fold; an
     age-matched FTD×CN subset.
7. **Not used inferentially**: Friedman/Nemenyi (tasks share subjects). Rank and critical
   difference plots are labelled descriptive.
8. **Pairing guard**: the statistics refuse to pair rows whose `split_hash` or
   `subsample_hash` differ.

## 12. External test (BrainLat)

- **Data**: BrainLat EEG (Synapse `syn53972960`): AD 35, bvFTD 19, HC 46 folders (sites AR
  and CL), Biosemi 128 channels, 512 Hz, released preprocessed (average reference, no
  boundary events, 1.2–9.8 min). 14 HC recordings (CL) were released as `.set` headers
  without their `.fdt` data and cannot be used, so the external cohort is **AD 35, bvFTD 19,
  HC 32 (86 subjects)**: AD vs CN 67, FTD vs CN 51, AD vs FTD 54. File versions pinned in `conf/manifests/brainlat-2026-12-02.synapse.tsv`, bytes
  in `MANIFEST.sha256`.
- **Harmonization**, decided before any external result (`conf/dataset/brainlat.yaml`):
  - 128 → 19 electrodes, nearest Biosemi electrode of each 10-20 position, one-to-one
    (≤ ~16 mm; `adeeg.data.harmonize`);
  - the development preprocessing unchanged: common average reference of the 19 channels,
    common 40-Hz low-pass (§3.4), 250 Hz, 4-s epochs, rejection;
  - pool: the development M (68), `min(68, valid epochs)` per subject. BrainLat recordings
    are short and uneven (AD AR median 5.6 min, minimum 2.4 min; bvFTD minimum 1.2 min), so
    an external subject enters the test only with **≥ 15 valid epochs (60 s)**;
    exclusions are listed in `external_exclusions.json`. Sensitivity: subjects with the full
    pool of 68 epochs only;
  - the same features (schema and parameters).
- **Final models** (`task=external`): for each task, pipeline and repetition r = 0…9, the
  training set is all ds004504 subjects of the task, with the same K-epoch subsample (seeded by
  subject and r), inner 3-fold CV for the hyperparameters, input chain and refit as in an outer
  fold. The BrainLat subjects of the task are the test set. No recalibration; threshold 0.
- **Reported**: subject-level AUC and BA averaged over the 10 repetitions, 95 % CI from a
  stratified subject bootstrap (2000 draws; the repetitions are averaged inside each draw),
  and the internal (pooled outer-fold) → external drop per pipeline and model family.
  Precision: on permuted labels the CI half-width is ~0.13–0.15 AUC, so the external test
  detects only large losses of performance; it is descriptive, without hypothesis tests.
- **Confounds (secondary, pre-specified)**: BrainLat's AD group is older and less educated
  than its HC group (CSV metadata: age 76.5 vs 71.4 y, education 9.3 vs 14.7 y), a larger
  imbalance than in ds004504. The external AUC is also reported (a) on an age-matched subset
  (1:1 nearest-neighbour matching on age within ±3 y, without replacement, made from the
  metadata only, before scoring) and (b) by site (AR, CL). Demographics come from the
  per-group CSVs; BrainLat's bvFTD CSV lists sub-20009 twice with different values and omits
  sub-20011, so ambiguous rows are left missing (`adeeg.data.synapse.brainlat_participants`);
  labels come from the recording folders and are unaffected.
- **Lock**: real labels require the git tag `protocol-v1.0` and `external.unlock=true`; the
  external test runs once, after the internal analysis (stages 5–7).

## 13. Robustness (primary quantum configuration only, q ≤ 8; `task=robustness`)

Each fold's chosen hyperparameters, training subsample and input chain are rebuilt exactly.
The exact kernel must reproduce the run's own AUC; the feasibility check gave 0.486 vs
0.486. Shots are applied on all repetitions and density-matrix noise on the first 2.

- **Shots**: 1024 and 8192, using Binomial(s, K_ij)/s on the exact kernel. This is the
  distribution of the compute–uncompute estimator.
- **Depolarizing noise**: p ∈ {1e-3, 5e-3, 1e-2} plus readout error, with K = Tr(ρᵢρⱼ) from
  per-sample density matrices.

## 14. Deviations

Any change after the freeze is logged here with its date, reason and whether it was made
before or after seeing real outer-fold results.

## 15. Decisions confirmed at the freeze (2026-12-02)

| item | proposal | rationale |
|---|---|---|
| pool M | 68 epochs/subject | fewest valid epochs (sub-003); equal weight per subject |
| K (training epochs per subject) | 20 | ~1.1k training epochs per fold; full benchmark ≈ 50 CPU-h on the Mac, VQC two-thirds of it (`docs/feasibility.md`) |
| primary level for H1/H2 | region | PCA on 380 channel features is dominated by redundant power features |
| primary d | 8 qubits | middle of {4, 6, 8, 10}; typical of the QML literature |
| log10 transform | relative powers and ratios | right-skewed; log10 reduced the skew of all 51 relpow/ratio features (EDA) |
| ROPE | ±0.05 AUC | the practically relevant difference; ±0.02 is unreachable at n ≈ 52–65. Note: the MDE is ≈ 0.12–0.16, so equivalence at ±0.05 needs small, consistent paired differences |
| hypothesis metric | subject-level AUC (BA co-primary) | threshold-free; fold-level BA moves in coarse ~7-point steps |
| common low-pass | FIR, pass 40 Hz / stop 45 Hz, both datasets (§3.4) | BrainLat's noise floor above 50 Hz is 15–60 dB above ds004504's; complexity features would differ by device, not by diagnosis. Effect on ds004504: complexity medians −2 to −4 %, spectral features unchanged |
| external pool | min(68, valid epochs) per BrainLat subject; inclusion ≥ 15 valid epochs (60 s); full-pool subset as sensitivity | BrainLat recordings are short and uneven (1.2–9 min) |
| permutation tests | the H1 pair: SVM-RBF (1000) and QSVM-IQP (500), region, d = 8, per task | a "best classical model" cannot be chosen without outer results |
| scale-free features | no aperiodic offset; trace-normalized covariances (§4) | BrainLat's patient and control files differ ~4× in amplitude by file type; a scale-dependent feature would separate them by artefact |
| external confounds | age-matched subset (±3 y) and per-site AUC as secondary external results | BrainLat AD is ~5 y older and ~5 y less educated than its HC |
