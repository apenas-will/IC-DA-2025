# Results (draft; internal analysis on ds004504)

> Status: **partial draft, 2026-12-03** (autonomous session). Written from the main benchmark
> (`results/server/remote/benchmark/main/`, pulled from the server) and from `task=stats` run
> on the Mac on those pulled predictions (`results/stats/main-mac/comparisons.csv`; the
> server's own `task=stats` was still running when the morning window closed, and its copy is
> to be compared with this one). **Pending**: permutation tests (§7), robustness (§8),
> figures. Confound analyses (§9) were added post hoc on 2026-12-03. The external BrainLat test
> (protocol §12) is **not** run yet: authorized by the user on 2026-12-03, it runs in the next server window. Tables are
> generated with `python scripts/results_tables.py <results root> --run main`.

## 1. Provenance

- Code and configuration: git tag `protocol-v1.0` (commit `ea67b0b`); the queue
  `queues/benchmark_main.txt` refused to run on any other `src/` or `conf/`.
- Server batches: `results/server/main-20261202-103036` (interrupted when the shared server
  was shut down on 2026-12-02 at 14:47, with 4,180 of 12,450 units finished) and
  `results/server/main-20261203-094958` (the same queue relaunched on 2026-12-03 09:50; 8,270
  units computed, 4,180 skipped). Shards are written atomically, so every unit was computed
  once, by the frozen code. The benchmark finished at 10:52: 83 pipelines × 3 tasks × 50
  folds (10 × 5-fold), every pipeline with all 50 folds.
- Caches: ds004504 `prep-85b6a4ca9687` / `feat-3c4ad4ba6c34` (server copies are canonical:
  `feature_sha256` in the run manifests).

## 2. Classical baselines vs the literature (protocol §10)

Best pooled subject-level results per task (best of 83 pipelines, so optimistic: the
selection is made on the same outer folds):

| task | best AUC (pipeline) | best pooled BA (pipeline) | literature BA (R4) | majority |
|---|---|---|---|---|
| AD×CN | 0.885 (LDA, region, all features) | 0.840 (matched MLP, channel, d = 4) | 0.877 | 0.554 |
| FTD×CN | 0.818 (random forest, channel) | 0.741 (LDA, channel) | 0.827 | 0.558 |
| AD×FTD | 0.655 (Laplacian SVM, region, d = 4) | 0.671 (logistic regression, region, d = 4) | 0.780 | 0.610 |

- AD×CN is close to the subject-independent literature (BA 0.84 vs 0.88), with simple linear
  models (LDA, logistic regression) on the full region-level set at the top.
- FTD×CN reaches AUC ≈ 0.80–0.82 but BA ≈ 0.72–0.74, below the literature's 0.83 (the
  decision threshold is fixed at score 0 and never tuned, protocol §9).
- AD×FTD is the hard task, as the review anticipated: AUC ≈ 0.62–0.66 for the best
  pipelines and BA barely above the majority baseline (0.61). This matches the EDA (0/117
  region features differ at FDR < .05 between AD and FTD).
- The dummy classifier has BA 0.50 but pooled AUC 0.51–0.53: its constant score differs
  between folds (training class proportions), which pooling turns into a small spurious AUC.
  Fold-level AUC (the hypothesis metric) is exactly 0.5.

### Top pipelines per task

#### AD_CN (top 8; literature BA 0.877, majority 0.554)

| pipeline | family | fold AUC | pooled AUC | pooled BA | fold BA | epoch AUC | s/fold |
|---|---|---|---|---|---|---|---|
| lda-A-region-dall-a39bb45b | classical | 0.892 ± 0.072 | 0.885 | 0.836 | 0.838 | 0.847 | 0.100 |
| qsvm_iqp-B-channel-d10-c9f02a9c | quantum | 0.888 ± 0.064 | 0.883 | 0.811 | 0.812 | 0.829 | 21.400 |
| qsvm_projected-B-channel-d10-51acf768 | quantum | 0.876 ± 0.065 | 0.876 | 0.812 | 0.813 | 0.840 | 27.600 |
| lda-A-channel-dall-c79a9fae | classical | 0.877 ± 0.076 | 0.873 | 0.809 | 0.810 | 0.819 | 0.200 |
| mlp-A-region-dall-1c0b5e8b | classical | 0.881 ± 0.089 | 0.870 | 0.837 | 0.839 | 0.830 | 1.000 |
| logreg-A-region-dall-3fc7ec40 | classical | 0.882 ± 0.076 | 0.870 | 0.822 | 0.823 | 0.838 | 0.100 |
| gnb-A-channel-dall-e06c035b | classical | 0.877 ± 0.073 | 0.868 | 0.801 | 0.801 | 0.782 | 0.100 |
| rf-A-channel-dall-0997b273 | classical | 0.875 ± 0.071 | 0.866 | 0.813 | 0.813 | 0.845 | 31.500 |

#### AD_FTD (top 8; literature BA 0.780, majority 0.610)

| pipeline | family | fold AUC | pooled AUC | pooled BA | fold BA | epoch AUC | s/fold |
|---|---|---|---|---|---|---|---|
| svm_laplacian-B-region-d4-bee9aa64 | classical | 0.668 ± 0.173 | 0.655 | 0.632 | 0.632 | 0.636 | 0.700 |
| qsvm_projected-B-channel-d4-3d3592aa | quantum | 0.680 ± 0.155 | 0.655 | 0.615 | 0.616 | 0.625 | 0.900 |
| gnb-A-channel-dall-e06c035b | classical | 0.664 ± 0.160 | 0.654 | 0.629 | 0.629 | 0.635 | 0.100 |
| svm_laplacian-B-channel-d4-530f5d90 | classical | 0.657 ± 0.181 | 0.652 | 0.636 | 0.635 | 0.632 | 0.700 |
| svm_rbf-B-channel-d4-245f1183 | classical | 0.667 ± 0.169 | 0.649 | 0.630 | 0.632 | 0.629 | 0.700 |
| qsvm_projected-B-region-d4-2b31de98 | quantum | 0.669 ± 0.165 | 0.646 | 0.614 | 0.617 | 0.621 | 0.900 |
| vqc-B-region-d4-87b76711 | quantum | 0.661 ± 0.163 | 0.645 | 0.630 | 0.633 | 0.624 | 20.200 |
| vqc_noent-B-channel-d4-98769219 | quantum | 0.663 ± 0.151 | 0.643 | 0.621 | 0.621 | 0.616 | 16.700 |

#### FTD_CN (top 8; literature BA 0.827, majority 0.558)

| pipeline | family | fold AUC | pooled AUC | pooled BA | fold BA | epoch AUC | s/fold |
|---|---|---|---|---|---|---|---|
| rf-A-channel-dall-0997b273 | classical | 0.830 ± 0.131 | 0.818 | 0.738 | 0.743 | 0.789 | 20.200 |
| lgbm-A-channel-dall-d6ce9c8a | classical | 0.823 ± 0.126 | 0.802 | 0.721 | 0.724 | 0.772 | 15.600 |
| mlp-A-region-dall-1c0b5e8b | classical | 0.809 ± 0.132 | 0.802 | 0.732 | 0.733 | 0.743 | 1.500 |
| rf-A-region-dall-e1c522dc | classical | 0.809 ± 0.130 | 0.800 | 0.704 | 0.707 | 0.768 | 8.600 |
| qsvm_iqp-B-channel-d8-6d7f127e | quantum | 0.827 ± 0.113 | 0.799 | 0.704 | 0.708 | 0.763 | 2.700 |
| knn-A-channel-dall-baa15503 | classical | 0.819 ± 0.124 | 0.796 | 0.718 | 0.720 | 0.757 | 0.200 |
| gnb-A-channel-dall-e06c035b | classical | 0.800 ± 0.129 | 0.796 | 0.711 | 0.711 | 0.710 | 0.100 |
| lda-A-channel-dall-c79a9fae | classical | 0.816 ± 0.134 | 0.795 | 0.741 | 0.740 | 0.736 | 0.200 |

## 3. H1: QSVM-IQP vs SVM-RBF (region, d = 8; Holm across 3 tasks)

| comparison | task | A | B | delta [corrected t 95% CI] | p | p adj | P(B>A) / ROPE / P(A>B) | decision | boot delta pooled AUC [95% CI] | MDE |
|---|---|---|---|---|---|---|---|---|---|---|
| iqp_vs_rbf | AD_CN | 0.854 | 0.852 | +0.002 [-0.048, +0.052] | 0.928 | 1.000 | 0.02 / 0.95 / 0.03 | inconclusive | +0.008 [-0.010, +0.030] | 0.071 |
| iqp_vs_rbf | AD_FTD | 0.580 | 0.591 | -0.011 [-0.134, +0.112] | 0.859 | 1.000 | 0.26 / 0.58 / 0.16 | inconclusive | -0.014 [-0.058, +0.027] | 0.174 |
| iqp_vs_rbf | FTD_CN | 0.772 | 0.759 | +0.012 [-0.080, +0.104] | 0.789 | 1.000 | 0.09 / 0.70 / 0.21 | inconclusive | +0.008 [-0.021, +0.042] | 0.131 |

- No task shows a difference: |Δ| ≤ 0.012 AUC, all Holm-adjusted p = 1.
- AD×CN: P(ROPE) = 0.949, just below the pre-specified 0.95 threshold, so the result is
  **inconclusive by the protocol's rule**, although the corrected-t 95 % CI
  (−0.048, +0.052) lies essentially within ±0.05. MDE 0.07 AUC.
- FTD×CN and AD×FTD: inconclusive, with wide intervals (MDE 0.13 and 0.17).

## 4. H2: VQC vs Fourier surrogate and vs matched MLP (Holm within 6 tests)

| comparison | task | A | B | delta [corrected t 95% CI] | p | p adj | P(B>A) / ROPE / P(A>B) | decision | boot delta pooled AUC [95% CI] | MDE |
|---|---|---|---|---|---|---|---|---|---|---|
| vqc_vs_fourier | AD_CN | 0.817 | 0.837 | -0.020 [-0.125, +0.085] | 0.708 | 1.000 | 0.28 / 0.62 / 0.09 | inconclusive | -0.026 [-0.075, +0.018] | 0.150 |
| vqc_vs_fourier | AD_FTD | 0.603 | 0.534 | +0.070 [-0.098, +0.237] | 0.408 | 1.000 | 0.08 / 0.33 / 0.59 | inconclusive | +0.054 [-0.021, +0.127] | 0.238 |
| vqc_vs_fourier | FTD_CN | 0.716 | 0.733 | -0.017 [-0.177, +0.144] | 0.836 | 1.000 | 0.34 / 0.46 / 0.20 | inconclusive | -0.020 [-0.087, +0.043] | 0.228 |
| vqc_vs_mlp_matched | AD_CN | 0.817 | 0.837 | -0.019 [-0.096, +0.057] | 0.616 | 1.000 | 0.21 / 0.75 / 0.04 | inconclusive | -0.029 [-0.070, +0.005] | 0.109 |
| vqc_vs_mlp_matched | AD_FTD | 0.603 | 0.548 | +0.055 [-0.086, +0.197] | 0.436 | 1.000 | 0.07 / 0.40 / 0.53 | inconclusive | +0.054 [-0.016, +0.123] | 0.202 |
| vqc_vs_mlp_matched | FTD_CN | 0.716 | 0.750 | -0.034 [-0.154, +0.087] | 0.576 | 1.000 | 0.39 / 0.52 / 0.08 | inconclusive | -0.039 [-0.083, +0.006] | 0.171 |

- No difference in any of the six tests (Holm-adjusted p = 1); all inconclusive.
- The VQC is below both classical controls on AD×CN (−0.02) and FTD×CN (−0.02 to −0.03) and
  above them on AD×FTD (+0.06 to +0.07), where every model is close to chance and the
  intervals are widest (MDE 0.20–0.24).

## 5. Exploratory comparisons (BH within task)

| comparison | task | A | B | delta [corrected t 95% CI] | p | p adj | P(B>A) / ROPE / P(A>B) | decision | boot delta pooled AUC [95% CI] | MDE |
|---|---|---|---|---|---|---|---|---|---|---|
| iqp_vs_product | AD_CN | 0.854 | 0.850 | +0.004 [-0.040, +0.048] | 0.865 | 0.953 | 0.01 / 0.97 / 0.02 | equivalent | +0.006 [-0.010, +0.024] | 0.063 |
| iqp_vs_product | AD_FTD | 0.580 | 0.568 | +0.012 [-0.115, +0.138] | 0.853 | 0.995 | 0.17 / 0.56 / 0.27 | inconclusive | -0.001 [-0.046, +0.042] | 0.180 |
| iqp_vs_product | FTD_CN | 0.772 | 0.752 | +0.019 [-0.080, +0.119] | 0.695 | 0.916 | 0.08 / 0.65 / 0.27 | inconclusive | +0.011 [-0.015, +0.040] | 0.141 |
| projected_vs_rbf | AD_CN | 0.847 | 0.852 | -0.005 [-0.065, +0.055] | 0.872 | 0.953 | 0.07 / 0.90 / 0.04 | inconclusive | -0.000 [-0.036, +0.036] | 0.085 |
| projected_vs_rbf | AD_FTD | 0.619 | 0.591 | +0.029 [-0.069, +0.126] | 0.556 | 0.995 | 0.06 / 0.61 / 0.33 | inconclusive | +0.018 [-0.016, +0.051] | 0.139 |
| projected_vs_rbf | FTD_CN | 0.755 | 0.759 | -0.005 [-0.094, +0.085] | 0.916 | 0.916 | 0.16 / 0.73 / 0.11 | inconclusive | +0.000 [-0.037, +0.042] | 0.127 |
| iqp_vs_laplacian | AD_CN | 0.854 | 0.840 | +0.014 [-0.040, +0.068] | 0.610 | 0.953 | 0.01 / 0.90 / 0.09 | inconclusive | +0.018 [-0.007, +0.047] | 0.077 |
| iqp_vs_laplacian | AD_FTD | 0.580 | 0.625 | -0.045 [-0.183, +0.093] | 0.515 | 0.995 | 0.47 / 0.44 / 0.09 | inconclusive | -0.054 [-0.101, -0.009] | 0.197 |
| iqp_vs_laplacian | FTD_CN | 0.772 | 0.782 | -0.010 [-0.115, +0.095] | 0.849 | 0.916 | 0.22 / 0.65 / 0.13 | inconclusive | +0.006 [-0.019, +0.030] | 0.150 |
| vqc_vs_noent | AD_CN | 0.817 | 0.821 | -0.004 [-0.123, +0.116] | 0.953 | 0.953 | 0.22 / 0.59 / 0.19 | inconclusive | -0.029 [-0.087, +0.023] | 0.170 |
| vqc_vs_noent | AD_FTD | 0.603 | 0.609 | -0.006 [-0.176, +0.164] | 0.947 | 0.995 | 0.30 / 0.44 / 0.26 | inconclusive | -0.013 [-0.092, +0.067] | 0.242 |
| vqc_vs_noent | FTD_CN | 0.716 | 0.736 | -0.020 [-0.178, +0.138] | 0.801 | 0.916 | 0.35 / 0.46 / 0.19 | inconclusive | -0.029 [-0.085, +0.030] | 0.225 |
| iqp_vs_rbf_d4 | AD_CN | 0.840 | 0.852 | -0.012 [-0.079, +0.054] | 0.713 | 0.953 | 0.13 / 0.84 / 0.03 | inconclusive | -0.008 [-0.031, +0.012] | 0.095 |
| iqp_vs_rbf_d4 | AD_FTD | 0.656 | 0.653 | +0.003 [-0.119, +0.126] | 0.957 | 0.995 | 0.19 / 0.58 / 0.22 | inconclusive | -0.009 [-0.048, +0.028] | 0.175 |
| iqp_vs_rbf_d4 | FTD_CN | 0.787 | 0.760 | +0.027 [-0.056, +0.110] | 0.513 | 0.916 | 0.03 / 0.67 / 0.29 | inconclusive | +0.019 [-0.028, +0.065] | 0.118 |
| iqp_vs_rbf_d6 | AD_CN | 0.866 | 0.860 | +0.006 [-0.043, +0.056] | 0.793 | 0.953 | 0.01 / 0.95 / 0.04 | inconclusive | +0.010 [-0.010, +0.032] | 0.070 |
| iqp_vs_rbf_d6 | AD_FTD | 0.601 | 0.630 | -0.029 [-0.162, +0.104] | 0.664 | 0.995 | 0.38 / 0.50 / 0.12 | inconclusive | -0.014 [-0.042, +0.015] | 0.190 |
| iqp_vs_rbf_d6 | FTD_CN | 0.768 | 0.749 | +0.018 [-0.108, +0.145] | 0.772 | 0.916 | 0.14 / 0.55 / 0.31 | inconclusive | +0.017 [-0.027, +0.076] | 0.180 |
| iqp_vs_rbf_d10 | AD_CN | 0.864 | 0.856 | +0.008 [-0.038, +0.053] | 0.739 | 0.953 | 0.01 / 0.96 / 0.03 | equivalent | +0.012 [-0.009, +0.036] | 0.065 |
| iqp_vs_rbf_d10 | AD_FTD | 0.598 | 0.598 | -0.000 [-0.147, +0.146] | 0.995 | 0.995 | 0.25 / 0.50 / 0.25 | inconclusive | +0.005 [-0.031, +0.041] | 0.208 |
| iqp_vs_rbf_d10 | FTD_CN | 0.800 | 0.796 | +0.004 [-0.064, +0.073] | 0.899 | 0.916 | 0.06 / 0.85 / 0.09 | inconclusive | +0.003 [-0.017, +0.025] | 0.098 |
| iqp_vs_rbf_channel | AD_CN | 0.855 | 0.843 | +0.012 [-0.045, +0.068] | 0.684 | 0.953 | 0.02 / 0.89 / 0.09 | inconclusive | +0.013 [-0.016, +0.045] | 0.081 |
| iqp_vs_rbf_channel | AD_FTD | 0.612 | 0.611 | +0.001 [-0.136, +0.139] | 0.985 | 0.995 | 0.23 / 0.53 / 0.24 | inconclusive | -0.023 [-0.056, +0.011] | 0.196 |
| iqp_vs_rbf_channel | FTD_CN | 0.827 | 0.792 | +0.035 [-0.067, +0.137] | 0.490 | 0.916 | 0.05 / 0.57 / 0.39 | inconclusive | +0.026 [-0.002, +0.055] | 0.145 |
| rbf_channel_vs_region | AD_CN | 0.843 | 0.852 | -0.009 [-0.067, +0.049] | 0.763 | 0.953 | 0.08 / 0.90 / 0.02 | inconclusive | -0.009 [-0.032, +0.010] | 0.082 |
| rbf_channel_vs_region | AD_FTD | 0.611 | 0.591 | +0.020 [-0.104, +0.144] | 0.745 | 0.995 | 0.13 / 0.55 / 0.32 | inconclusive | +0.016 [-0.043, +0.081] | 0.177 |
| rbf_channel_vs_region | FTD_CN | 0.792 | 0.759 | +0.033 [-0.067, +0.133] | 0.511 | 0.916 | 0.05 / 0.58 / 0.37 | inconclusive | +0.033 [-0.015, +0.085] | 0.143 |

- Nothing survives BH (smallest adjusted p 0.92).
- Two pairs meet the equivalence rule (P(ROPE) ≥ 0.95), both on AD×CN: IQP vs product-RY
  (no entanglement, classically simulable; P(ROPE) 0.97) and IQP vs RBF at d = 10 (0.96).
  The entangling IQP feature map therefore adds nothing measurable over its product
  counterpart where the data are informative.
- Qubit count: the IQP − RBF difference stays within ±0.03 at every d ∈ {4, 6, 8, 10}.
- Channel vs region: no difference for SVM-RBF (|Δ| ≤ 0.03).
- The only bootstrap interval excluding 0 is IQP vs Laplacian on AD×FTD (−0.054
  [−0.101, −0.009]); the primary corrected t-test is not significant (p = 0.52), and this is
  one interval among 27.

## 6. Practical relevance (descriptive)

| comparison | task | A | B | delta [corrected t 95% CI] | p | p adj | P(B>A) / ROPE / P(A>B) | decision | boot delta pooled AUC [95% CI] | MDE |
|---|---|---|---|---|---|---|---|---|---|---|
| iqp_vs_lgbm_full | AD_CN | 0.854 | 0.849 | +0.005 [-0.069, +0.078] | 0.897 |  | 0.07 / 0.82 / 0.11 | inconclusive | +0.007 [-0.033, +0.052] | 0.105 |
| iqp_vs_lgbm_full | AD_FTD | 0.580 | 0.637 | -0.057 [-0.201, +0.087] | 0.428 |  | 0.54 / 0.39 / 0.07 | inconclusive | -0.061 [-0.146, +0.021] | 0.205 |
| iqp_vs_lgbm_full | FTD_CN | 0.772 | 0.811 | -0.039 [-0.167, +0.088] | 0.540 |  | 0.43 / 0.48 / 0.08 | inconclusive | -0.026 [-0.096, +0.037] | 0.182 |
| iqp_vs_logreg_full | AD_CN | 0.854 | 0.882 | -0.028 [-0.103, +0.048] | 0.462 |  | 0.28 / 0.70 / 0.02 | inconclusive | -0.020 [-0.069, +0.035] | 0.108 |
| iqp_vs_logreg_full | AD_FTD | 0.580 | 0.610 | -0.030 [-0.174, +0.115] | 0.681 |  | 0.39 / 0.47 / 0.14 | inconclusive | -0.034 [-0.125, +0.057] | 0.206 |
| iqp_vs_logreg_full | FTD_CN | 0.772 | 0.767 | +0.005 [-0.150, +0.160] | 0.949 |  | 0.24 / 0.48 / 0.28 | inconclusive | -0.008 [-0.100, +0.087] | 0.221 |

The primary quantum model (QSVM-IQP, region, d = 8) is within ±0.06 AUC of the best
full-feature classical models, but it is below logistic regression on AD×CN (0.854 vs 0.882)
and below LightGBM on AD×FTD and FTD×CN. None of these differences is tested (descriptive
family).

## 7. Above-chance permutation tests (protocol §11.4)

Pending (server queue steps 10–15).

## 8. Robustness of the primary quantum configuration (protocol §13)

Pending (server queue step 16): shots (1024, 8192) and depolarizing + readout noise.

## 9. Confounds (protocol §11.6; implemented post hoc, protocol §14)

The analyses were pre-specified but missing from the frozen code. They were implemented
post hoc on 2026-12-03, after the internal results had been seen, by user decision.
- Code: `src/adeeg/evaluation/confounds.py`, new file only. Outputs:
  `results/confounds/main/comparisons.csv`.
- Machine: run on the Mac with the Mac feature cache. The recomputed EEG logistic regression
  reproduces the main run: fold AUC 0.879 / 0.767 / 0.607 vs 0.882 / 0.767 / 0.610.
- Models: the EEG model is logistic regression (regime A, region level). The covariate-only
  models are logistic regressions on age and/or sex (sex coded 1 = female).

| family | comparison | task | A | B | delta [corrected t 95% CI] | p (Holm) | P(ROPE) | decision | MDE |
|---|---|---|---|---|---|---|---|---|---|
| secondary | EEG − age+sex only | AD×CN | 0.879 | 0.652 | +0.227 [+0.069, +0.385] | 0.006 (0.023) | 0.01 | A better | 0.225 |
| secondary | EEG − age+sex only | FTD×CN | 0.767 | 0.584 | +0.183 [−0.100, +0.465] | 0.200 (0.411) | 0.12 | inconclusive | 0.402 |
| secondary | EEG − age+sex only | AD×FTD | 0.607 | 0.655 | −0.048 [−0.298, +0.201] | 0.698 (0.698) | 0.29 | inconclusive | 0.355 |
| secondary | EEG+sex − sex only | AD×CN | 0.866 | 0.641 | +0.225 [+0.099, +0.352] | 0.001 (0.004) | 0.00 | A better | 0.180 |
| secondary | EEG+age − age only | FTD×CN | 0.786 | 0.643 | +0.143 [−0.047, +0.334] | 0.137 (0.411) | 0.14 | inconclusive | 0.271 |
| sensitivity | EEG+age+sex − EEG | AD×CN | 0.852 | 0.879 | −0.027 [−0.084, +0.029] | 0.334 | 0.78 | inconclusive | 0.080 |
| sensitivity | EEG+age+sex − EEG | FTD×CN | 0.766 | 0.767 | −0.001 [−0.127, +0.125] | 0.992 | 0.57 | inconclusive | 0.179 |
| sensitivity | EEG+age+sex − EEG | AD×FTD | 0.636 | 0.607 | +0.029 [−0.089, +0.147] | 0.622 | 0.55 | inconclusive | 0.168 |
| sensitivity | LR residualized − original | AD×CN | 0.850 | 0.879 | −0.029 [−0.109, +0.050] | 0.465 | 0.68 | inconclusive | 0.113 |
| sensitivity | LR residualized − original | FTD×CN | 0.736 | 0.767 | −0.031 [−0.141, +0.079] | 0.578 | 0.56 | inconclusive | 0.156 |
| sensitivity | LR residualized − original | AD×FTD | 0.611 | 0.607 | +0.004 [−0.125, +0.132] | 0.953 | 0.56 | inconclusive | 0.183 |
| sensitivity | SVM-RBF residualized − original | AD×CN | 0.812 | 0.852 | −0.039 [−0.116, +0.037] | 0.303 | 0.60 | inconclusive | 0.108 |
| sensitivity | SVM-RBF residualized − original | FTD×CN | 0.780 | 0.760 | +0.020 [−0.087, +0.127] | 0.712 | 0.62 | inconclusive | 0.152 |
| sensitivity | SVM-RBF residualized − original | AD×FTD | 0.576 | 0.591 | −0.015 [−0.163, +0.133] | 0.841 | 0.49 | inconclusive | 0.210 |
| sensitivity | QSVM-IQP residualized − original | AD×CN | 0.796 | 0.853 | −0.057 [−0.149, +0.034] | 0.213 | 0.42 | inconclusive | 0.130 |
| sensitivity | QSVM-IQP residualized − original | FTD×CN | 0.770 | 0.771 | −0.001 [−0.112, +0.111] | 0.991 | 0.63 | inconclusive | 0.159 |
| sensitivity | QSVM-IQP residualized − original | AD×FTD | 0.617 | 0.579 | +0.038 [−0.108, +0.184] | 0.605 | 0.45 | inconclusive | 0.208 |
| sensitivity | IQP − RBF, residualized | AD×CN | 0.796 | 0.812 | −0.016 [−0.090, +0.058] | 0.661 | 0.78 | inconclusive | 0.105 |
| sensitivity | IQP − RBF, residualized | FTD×CN | 0.770 | 0.780 | −0.010 [−0.103, +0.083] | 0.835 | 0.70 | inconclusive | 0.132 |
| sensitivity | IQP − RBF, residualized | AD×FTD | 0.617 | 0.576 | +0.041 [−0.130, +0.213] | 0.631 | 0.40 | inconclusive | 0.244 |
| sensitivity | IQP − RBF, age-matched FTD×CN (n = 38) | FTD×CN | 0.770 | 0.765 | +0.005 [−0.112, +0.121] | 0.937 | 0.61 | inconclusive | 0.166 |

**AD×CN: the EEG signal is not explained by age or sex.**
- EEG beats the age+sex model by +0.23 AUC (Holm p = 0.023).
- EEG+sex beats the sex-only model by +0.23 (Holm p = 0.004).
- Adding the covariates to EEG does not help (−0.03).
- Residualizing the features on age and sex lowers the AUC by 0.03–0.06, which is not
  significant.

**FTD×CN: inconclusive.** EEG exceeds the covariate-only models by +0.14 to +0.18, but the
intervals are wide: the age-only model varies a lot between folds, with MDE 0.27–0.40.

**AD×FTD: EEG does not beat age+sex.**
- The age+sex-only model (fold AUC 0.655) is at least as good as EEG (0.607), since FTD is
  younger.
- So EEG-based AD×FTD discrimination on this dataset is not separable from demographics.
  This is a limitation for that task.

**H1 under the confound controls.** The QSVM-IQP vs SVM-RBF pair still shows no difference,
both after residualization (|Δ| ≤ 0.04) and in the age-matched FTD×CN subset (+0.005;
19 FTD and 19 CN, mean age 66.5 vs 66.8). The quantum–classical parity is therefore not an
artefact of the confounds.

## 10. Power and limitations

- Observed MDE for H1: 0.07 (AD×CN), 0.13 (FTD×CN), 0.17 (AD×FTD) AUC, against the
  pre-freeze estimate of 0.16. AD×CN is better powered than planned; AD×FTD is at the
  planned level. Across all comparisons the MDE ranges from 0.06 to 0.24.
- Equivalence (ROPE ±0.05) is reachable only for AD×CN; on the other tasks a null result
  means "inconclusive", not "equal".
- The "best pipeline" numbers of §2 are selected post hoc on the outer folds and are
  optimistic; the pre-specified comparisons (§§3–6) are not affected by this selection.
- Single development dataset (88 subjects; 65 / 52 / 59 per task for AD×CN / FTD×CN / AD×FTD); external validity is the
  object of the BrainLat test.
