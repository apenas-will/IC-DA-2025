# Stage 3.5: feasibility on permuted labels (Mac, 2026-12-01)

Run: `python -m adeeg task=benchmark experiment=feasibility`, which uses subject labels
**permuted** within AD×CN, 5 folds × 1 repetition, 58 pipelines (both spatial levels;
d ∈ {4, 8}).
- Outputs: `results/benchmark/feasibility-permuted/`.
- Machine: Apple M4, 8 workers, 1 BLAS thread each.
- Wall time: 18.8 min for 290 units.
- No real-label outer-fold result was computed.

## Mechanics under the null

- Pooled out-of-fold AUC across the 58 pipelines: mean 0.42 (range 0.30–0.57).
  - All pipelines share **one** permutation, so these values are correlated draws of a single
    null realization. The AUC standard error at n = 65 is ≈ 0.07.
- Independent check: 40 permutations of logistic regression (regime A, region level) with
  regenerated folds:
  - pooled AUC mean **0.497** (SE 0.016), SD 0.099, 95th percentile 0.63;
  - fold-level AUC mean 0.498 (SE 0.012).
  - The pipeline is unbiased under the null.
  - With 65 subjects and a single 5-fold CV, a pooled AUC must exceed about 0.63 to reach
    p < 0.05.
- `task=stats` ran end to end on these outputs. Every comparison is "inconclusive", as it
  should be under the null.

## Power (pre-freeze estimate)

- The SD of paired fold-level AUC differences under the null (5 folds; 12 configured pairs)
  is median **0.109** (range 0.06–0.19).
- The minimum detectable effect of the corrected repeated k-fold t-test at the 5 × 10 design
  is 1.49·σ_d (two-sided α = 0.05, power 0.8):

| σ_d | MDE (AUC) |
|---|---|
| 0.08 | 0.12 |
| 0.109 (null estimate) | 0.16 |
| 0.12 | 0.18 |

With real labels, paired models capture the same strong signal, so σ_d is expected to be
smaller. The observed σ_d and MDE will be reported next to every result. **Only large
quantum–classical differences (above about 0.12–0.16 AUC) are detectable. An equivalence
claim at ROPE ±0.05 needs small, consistent paired differences.**

## Cost per unit (seconds per outer fold, 8 parallel workers on the Mac)

| pipeline | region | channel |
|---|---|---|
| logreg, LDA, GNB, kNN, dummy (A) | 0.1–0.4 | 0.2–0.6 |
| SVM-RBF (A) | 2.0 | 4.3 |
| MLP (A) | 2.9 | 5.2 |
| LightGBM (A) | 8.9 | 31.8 |
| random forest (A) | 22.4 | 54.8 |
| Riemannian tangent space + LR (A, `cov` level) | 14.0 (separate run; null AUC 0.52) | n/a |
| SVM-RBF / Laplacian (B, d = 4 / 8) | 1.0–1.3 | 1.1–1.3 |
| QSVM IQP / product / projected (B, d = 4) | 2.2–4.5 | 2.2–4.5 |
| QSVM IQP / product / projected (B, d = 8) | 4.8–6.2 | 4.8–6.4 |
| MLP matched, Fourier surrogate (B) | 0.3–1.2 | 0.5–1.2 |
| VQC / VQC no-entanglement (B, d = 4) | 33–35 | 31–39 |
| VQC / VQC no-entanglement (B, d = 8) | 357–359 | 268–380 |

- The VQC timings are after the gate-fusion and CNOT-permutation optimization (commit
  `808fa0e`): 8 qubits take about 160 ms per training epoch on one CPU thread with
  n = 870.
- Quantum kernels at the tuned bandwidth, median over folds (null labels):

| kernel | off-diagonal mean, d = 8 (d = 4) | off-diagonal variance, d = 8 (d = 4) |
|---|---|---|
| IQP | 0.032 (0.087) | 0.0008 (0.0069) |
| product | 0.025 | 0.0048 |
| projected | 0.36 | 0.0031 |

## Budget of the full benchmark (3 tasks × 5 × 10 folds; VQC family 5 × 5)

| block | CPU-h (Mac) |
|---|---|
| regime A (9 models × 2 levels) | ~5.6 |
| regime B kernels + logreg (6 models × 2 levels × d ∈ {4, 6, 8, 10}) | ~12 (d = 10 extrapolated) |
| VQC + ablation (2 levels, d ∈ {4, 8}) | ~33 |
| MLP matched + surrogate | <1 |
| **total** | **~50 CPU-h ≈ 6–7 h on 8 workers** |

### Measured on the GPU server (2026-12-02, `queues/bootstrap.txt`)

Same design (AD_CN, permuted labels, 1 × 5 folds, 8 workers) on the server (28 threads,
RTX 4000 Ada; VQC and MLPs on CUDA, everything else on CPU): **9 min vs 18.8 min** on the Mac
(sum of unit times 4164 s vs 8537 s).

| block | s per fold, Mac | s per fold, server | speed-up |
|---|---|---|---|
| VQC / VQC no-ent., d = 8 | 268–380 | 124–143 | 2.1–2.7× |
| VQC / VQC no-ent., d = 4 | 31–39 | 29–47 | ~0.8–1.1× (too small for the GPU) |
| QSVM IQP (d = 4 / 8) | 2.8 / 6.2–6.4 | 1.0 / 3.2–3.6 | ~2× |
| random forest, LightGBM | 9–55 | 6–34 | 1.5–1.6× |
| MLP (A) | 2.9–5.2 | 1.3–1.4 | 2–4× |
| matched MLP (B) | 1.1–1.2 | 1.3–1.6 | 0.8× |
| Riemannian tangent space (cov) | 14 (separate run) | 9.1 | 1.5× |

Projected full benchmark on the server: about half the Mac's 50 CPU-h, i.e. **~3–4 h wall
time on 8 workers**, plus the permutation tests (2–4 h). It fits one afternoon/night batch.

Cross-machine agreement on this run (`scripts/compare_runs.py`): mean pooled AUC 0.423 on
both machines (largest per-pipeline difference 0.05); subject scores differ beyond 1e-6 and
~1.5 % of subject decisions flip. The inputs were not identical (aperiodic fits differ in
1–3 % of entries across platforms, `docs/reproducibility.md`), and models fitted to permuted
labels amplify small input differences. A model-level check on identical inputs
(`queues/crossmachine_macfeat.txt`) separates the two sources. The permutation tests add about
2–4 h for the quantum kernel (500 × 5 folds × ~6 s).
