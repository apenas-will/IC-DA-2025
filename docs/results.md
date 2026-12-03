# Results (draft; internal analysis on ds004504)

> Status: **skeleton**. Filled from the pulled outputs of the main batch
> (`results/server/remote/{benchmark,stats,permutation,robustness}/…`). Tables are generated with
> `python scripts/results_tables.py results/server/remote --run main` and pasted below. The
> external BrainLat test (protocol §12) is **not** run yet: it waits for the user's review of
> this document.

## 1. Provenance

- Code and configuration: git tag `protocol-v1.0` (commit `ea67b0b`); the queue
  `queues/benchmark_main.txt` refused to run on any other `src/` or `conf/`.
- Server batches: `results/server/main-20261202-103036` (12,450 units; interrupted when the
  shared server was shut down on 2026-12-02 at 14:47, with ~4,180 units finished) and
  `results/server/main-20261203-094958` (the same queue relaunched on 2026-12-03 09:50;
  finished units are skipped, so every unit was computed once, by the same code).
- Caches: ds004504 `prep-85b6a4ca9687` / `feat-3c4ad4ba6c34` (server copies are canonical:
  `feature_sha256` in the run manifests).

## 2. Classical baselines vs the literature (protocol §10)

Subject-level AUC and balanced accuracy of the regime-A classical models per task, against
the subject-independent references (BA ≈ 87.7 / 82.7 / 78.0 %) and the majority baselines
(55.4 / 55.8 / 61.0 %).

## 3. H1: QSVM-IQP vs SVM-RBF (region, d = 8; Holm across 3 tasks)

## 4. H2: VQC vs Fourier surrogate and vs matched MLP (Holm within 6 tests)

## 5. Exploratory comparisons (BH within task)

Product vs IQP, projected vs RBF, Laplacian control, VQC without entanglement, d ∈ {4, 6, 10},
channel vs region.

## 6. Practical relevance (descriptive)

Primary quantum model vs the regime-A classical models on the full feature set.

## 7. Above-chance permutation tests (protocol §11.4)

## 8. Robustness of the primary quantum configuration (protocol §13)

Shots (1024, 8192) and depolarizing + readout noise.

## 9. Confounds (protocol §11.6)

Pending, post hoc by user decision (2026-12-03): the pre-specified internal confound analyses
(EEG vs age+sex-only model; EEG+sex vs sex for AD×CN; EEG+age vs age for FTD×CN;
residualization on age and sex inside each fold; age-matched FTD×CN subset) are missing from
the frozen code. They will be implemented after the user reviews these internal results and
logged in protocol §14 as a post hoc implementation of pre-specified analyses.

## 10. Power and limitations

Observed σ_d and MDE per comparison (next to every result above); the pre-freeze estimate
was MDE ≈ 0.16 AUC.
