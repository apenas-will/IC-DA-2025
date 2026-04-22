# Pipeline Differences: Previous Approach vs New LOSO Epoch-Based Benchmark

## 1. Core Differences Between the Approaches

### Unit of analysis
- Previous approach: one row per participant/recording, with features aggregated at subject level.
- New approach: one row per EEG epoch (4s windows with 50% overlap).

### Feature set
- Previous approach: broad handcrafted set (global/lobar means, variance, kurtosis, bandpowers, Hjorth, ratios, and window aggregations).
- New approach: only 5 Relative Band Power (RBP) features per epoch:
  - delta (0.5–4 Hz)
  - theta (4–8 Hz)
  - alpha (8–13 Hz)
  - beta (13–25 Hz)
  - gamma (25–45 Hz)

### Temporal segmentation
- Previous approach: primarily 8s windows with 50% overlap and then statistical aggregation across windows.
- New approach: 4s windows with 50% overlap, and epochs remain explicit samples for classification.

### Dimensionality reduction
- Previous approach: normalization + PCA (and benchmark over number of PCs).
- New approach: no PCA in the main benchmark; directly uses the 5 RBP features.

### Validation strategy
- Previous approach: standard K-Fold CV.
- New approach: LOSO (Leave-One-Subject-Out), where all epochs from one subject are test data in each fold.

### Classification tasks
- Previous approach: generic target handling depending on dataset.
- New approach: explicit binary tasks:
  - AD vs CN
  - FTD vs CN

### Metrics
- Previous approach: common ML metrics (e.g., accuracy, macro metrics).
- New approach: metrics aligned to the benchmark description:
  - ACC (accuracy)
  - SENS (sensitivity)
  - SPEC (specificity)
  - F1

### Physiological visualization
- Previous approach: exploratory signal/topomap views.
- New approach: topomaps tied to benchmark features (group-average RBP per band for AD/FTD/CN).

---

## 2. Is Classification Done Per Epoch?

Yes. In the new pipeline, each epoch is classified.

Label assignment is inherited from the participant:
1. Extract `participant_id` from each EEG file path.
2. Join with `participants.tsv`.
3. Map `Group` to diagnosis labels (`A -> AD`, `C -> CN`, `F -> FTD`).
4. All epochs from that participant receive the same group label.

---

## 3. How to Predict Group for a New Patient

A practical subject-level inference workflow is:
1. Segment EEG into 4s epochs with 50% overlap.
2. Compute the 5 RBP features for each epoch.
3. Predict each epoch with the trained model.
4. Aggregate epoch-level predictions into one subject-level decision (e.g., majority vote or probability averaging).

Important note:
- Current benchmark reports epoch-level LOSO performance.
- For deployment/clinical framing, subject-level aggregation and subject-level metrics should also be validated and reported.

---

## 4. Train/Validation Split for Model Comparison

Model comparison is performed with LOSO:
1. Select one subject as test subject.
2. Use all epochs from that subject as test set.
3. Use all epochs from all remaining subjects as training set.
4. Train and test.
5. Repeat for every subject.
6. Aggregate predictions across all folds and compute ACC/SENS/SPEC/F1.

Why this matters:
- It prevents leakage from having epochs of the same subject in both train and test.
- All models are evaluated on the same subject-wise folds, enabling fair comparison.

Caution on hyperparameter tuning:
- If model tuning is used (e.g., LightGBM + Hyperopt), the robust approach is nested tuning inside each training fold to avoid optimistic bias.
