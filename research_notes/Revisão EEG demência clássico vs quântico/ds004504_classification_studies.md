# Classification studies on OpenNeuro ds004504 (AHEPA / "ADFTD" / Miltiadous dataset): per-study extraction table

Scope: EEG classification studies that use ds004504 (88 subjects: 36 AD, 23 FTD, 29 CN; 19 ch; 500 Hz; eyes-closed resting state; AHEPA University Hospital, Thessaloniki; Miltiadous et al.), including the same cohort under other names ("ADFTD", "AHEPA dataset") and the dataset authors' own papers. The companion eyes-open/photic dataset ds006036 is noted where relevant. Search date: 2026-12-01.

## How were studies identified? (PRISMA-inspired log)

### Takeaway
The descriptor of the dataset (Data 2023, DOI 10.3390/data8060095) had 360 citing records on Semantic Scholar on 2026-12-01, and the 2021 Diagnostics paper had 162 (465 unique after deduplication). About 250 look like EEG classification papers that probably use ds004504. I extracted ~20 key studies in full and logged ~25 more from abstracts or from the dataset authors' 2026 scoping review. That review, which classed 46 studies by validation rigour, is the best existing secondary source.

### Cited Findings
- **Search log (engine | query | results | action):**
  1. Semantic Scholar Graph API | `paper/DOI:10.3390/data8060095/citations` (fields: title, year, venue, externalIds, abstract, authors) | 360 citing records (all downloaded; `citationCount`=360) | screened all titles. Abstracts were screened with a regex triage for dataset mentions (ds004504/OpenNeuro/88 subjects/36 AD/AHEPA), validation keywords (LOSO, k-fold, subject-wise, hold-out…) and reported percentages. — [Semantic Scholar API](https://api.semanticscholar.org/graph/v1/paper/DOI:10.3390/data8060095)
  2. Semantic Scholar Graph API | `paper/DOI:10.3390/diagnostics11081437/citations` | 162 citing records | merged with (1) → **465 unique records** — [Semantic Scholar API](https://api.semanticscholar.org/graph/v1/paper/DOI:10.3390/diagnostics11081437)
  3. Semantic Scholar keyword search ("ADFTD EEG", "ds004504", RG seed title, "Miltiadous EEG", "OpenNeuro Alzheimer frontotemporal EEG deep learning") | **failed (HTTP 429 rate limit)**. These were not re-run, so papers that use the dataset without citing either descriptor may be missing.
  4. WebSearch | exact title of the ResearchGate seed paper (RG 373302163) | 10 results, none matching (closest: Diagnostics 2021; Ajra et al. 2023 Front Neurol) | RG page fetch → HTTP 403.
  5. WebSearch | title variant ("Control Normal" "Frontotemporal Dementia" EEG "Supervised Machine Learning" "Frequency Bands") | 10 results, no match.
  6. NCBI PMC ID converter | 79 DOIs of priority candidates | 49 with PMCID → BioC full text downloaded for 39. The others failed (rate limit or not in the OA subset).
  7. Full-text fetches: PMC8391578 (Diagnostics 2021), MDPI Data 8(6):95, MDPI Data 10(5):64, arXiv 2405.19363v2 (Medformer), arXiv 2502.01678 (LEAD), arXiv 2409.00032 (ADformer), arXiv 2609.22092v1 (leakage-safe benchmark), PMC13184051 (AHEPA scoping review, BioC).
- **Screening flow (this review):** 465 unique records → excluded at title/abstract level: ~21 reviews/surveys/bibliometrics. Also excluded: ~60 non-EEG or other-modality records (MRI, eye-tracking, speech, PET, nursing beds, VR stress, emotion, epilepsy, Parkinson-only), 1 retracted article (Esteve et al. 2025 Sci Rep, "RETRACTED ARTICLE"), and EEG papers on other datasets that only cite the descriptor (e.g., sleep apnea, BrainLat-only, IITD-AIIA, Figshare AD/MCI). Roughly **250 records remained as probable ds004504 classification studies**. Of these, **full text** was read for 33 and **abstract only** for the rest. Structured records were written for the ~20 most relevant (dataset authors, foundation models, highly cited, or informative about leakage). About 25 more are logged in a compact table, using abstract-only or secondary (scoping-review) data.
- **Exclusion reasons used:** (R1) review/survey; (R2) not EEG; (R3) EEG but a different dataset (descriptor cited only as background); (R4) no classification (pure biomarker statistics, e.g., Chang 2023 Medicina spectral ratios, Sink-index 2025, microstate statistics); (R5) retracted; (R6) duplicate preprint/journal version (e.g., EEG-FM-Bench listed twice; Entropy-based PD arXiv vs Sensors).
- **Existing systematic reviews of ds004504 (secondary sources):** Miltiadous, Ntetska et al. 2026, *Cognitive Neurodynamics*, "The AHEPA EEG benchmark…" (scoping review, PRISMA). They searched Scopus citations of the descriptor on 2025-08-26: "The initial search yielded 112 studies… Conference papers, reviews, and book chapters were removed, leaving a total of 75 records… Finally, the remaining 46 papers were included." — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/). A second review, "EEG-based Machine and Deep Learning Approaches for Alzheimer's and Frontotemporal Dementia: A Systematic Review of the OpenNeuro ds004504 Dataset" (IRASET 2026, DOI 10.1109/IRASET68627.2026.11538471), was seen only as a title in the citation list and not read.
- **Validity tiers used by the scoping review (adopted here as a cross-check):** "Validity 1 refers to studies that used appropriate epoching of EEG data and subject-level validation (e.g. LOSO-CV)… Validity 2 includes studies that used train–test splits where subjects were not in both groups… but did not perform repeated resampling… Validity 3 encompasses studies where methodological concerns led to data leakage… k-fold cross validation at the epoch level… or… feature/channel selection… outside of a nested validation." Reviewers' agreement: Cohen's κ = 0.79. — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)

### Inferences
- Citation counts grew from 112 Scopus citations (Aug 2025) to 360 Semantic Scholar citations (Dec 2026), so the 46-study scoping review now covers well under half of the classification literature on ds004504. Its 2025-era benchmark numbers are still the best published tiering. Many 2026 papers are not covered.
- Per-study tiering here follows the same logic as the review: subject-independent (Y), leaky (N), or unclear.

### Gaps
- The Semantic Scholar keyword search was rate-limited, so papers that use "ADFTD" (e.g., time-series/Medformer-style benchmarks) without citing the descriptor may be under-counted. Many such papers do cite it (Medformer, LEAD, ADformer, MedGNN-type works appear in the citation list).
- Google Scholar, Scopus and Web of Science were not queried directly.
- About 200 probable users were screened only at title/abstract level. Their validation schemes were not extracted.

## Dataset authors' papers (AHEPA group): what exactly did they report?

### Takeaway
Under subject-independent LOSO, the dataset authors themselves report AD-CN accuracy of about 76–83% and FTD-CN of about 72–86%. Their 2021 paper is the cleanest within-paper demonstration of leakage: on the same features and classifiers, epoch-level 10-fold CV gives 95–99% while leave-one-person-out gives 60–86%.

### Cited Findings

#### Record 1 — Miltiadous et al. 2021 (Diagnostics), earlier subset of the same AHEPA cohort
- **citation:** Miltiadous A, Tzimourta KD, Giannakeas N, Tsipouras MG, Afrantou T, Ioannidis P, Tzallas AT. "Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification Method of EEG Signals and a Comparison of Validation Methods." *Diagnostics* 2021;11(8):1437. DOI 10.3390/diagnostics11081437 — [PMC8391578](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **dataset(s):** AHEPA clinical EEG (Nihon Kohden 2100, 19 electrodes, 500 Hz, eyes closed). This predates the public release and is a subset of the cohort, not ds004504 itself. The paper mentions "17 montaged channels" (double-banana bipolar) without explaining the change from 19 electrodes.
- **n per class:** AD 10, FTD 10, CN 8 (N = 28).
- **task(s):** AD-CN, FTD-CN, AD-FTD.
- **epoch length/overlap:** 5 s epochs with 2.5 s overlap. 2/5/10 s were tested and 5 s was "chosen based on accuracy results", which is a design choice tuned on outcome.
- **preprocessing:** artifact rejection (device-flagged and manual), downsampling to 250 Hz, Butterworth band-pass 0.5–48 Hz.
- **features:** per channel, band energy for δ (0.5–4), θ (4–8), α (8–12), β (12–25), γ (25–48), plus mean, variance and IQR (8 features × channels).
- **classifier(s):** C4.5 decision tree, random forest, MLP (ANN), SVM, naïve Bayes, kNN (Weka 3.8.5).
- **validation scheme:** both 10-fold CV on epochs and leave-one-person-out (LOPO).
- **subject_independent:** 10-fold = **N** ("epochs of the same subject were both in the test set and the training set"); LOPO = **Y** ("no same-subject epochs were in both the training and in the test set at the same time"). — [PMC8391578](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **metric_level:** epoch (accuracy computed over test epochs; LOPO reported as mean (SD) across held-out persons).
- **reported metrics (Table 2, 10-fold CV, ACC %):** AD/CN DT 96, RF 99.1, ANN 95, SVM 96.2, NB 80, kNN 96. FTD/CN DT 94.2, RF 98, ANN 98, SVM 97, NB 77, kNN 97. AD/FTD DT 93.8, RF 97.7, ANN 90, SVM 91, NB 69, kNN 95. **Table 3, LOPO ACC mean % (SD):** AD/CN DT 78.50 (5.8), RF 77.07 (7.1), ANN 73 (9.4), SVM 68.00 (11.1), NB 63 (14), kNN 60 (11.3). FTD/CN DT 79.60 (11.2), RF 86.30 (7.1), ANN 69.20 (14.1), SVM 75 (12.6), NB 73.80 (25), kNN 67.30 (9.8). AD/FTD DT 73 (11), RF 64 (12.6), ANN 61 (15.89), SVM 68 (18), NB 52 (21.3), kNN 51 (18.2). **Table 4 LOPO:** AD/CN DT sens 82.40 / spec 74; RF 78.70 / 76. FTD/CN DT 82.20 / 77.45; RF 87 / 83. Abstract: "78.5% for AD detection with decision trees and 86.3% for FTD detection with random forests." — [PMC8391578](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **leakage notes:** this is the canonical within-paper leakage demonstration: RF AD/CN falls from 99.1% (10-fold) to 77.07% (LOPO), a gap of about 22 pp. Epoch length was selected on accuracy, so it is not nested. The Discussion gives kNN FTD/CN as 69.7% while Table 3 gives 67.30% (internal inconsistency).

#### Record 2 — Miltiadous et al. 2023 (Data), dataset descriptor and benchmark
- **citation:** Miltiadous A, Tzimourta KD, Afrantou T, Ioannidis P, Grigoriadis N, Tsalikakis DG, Angelidis P, Tsipouras MG, Glavas E, Giannakeas N, Tzallas AT. "A Dataset of Scalp EEG Recordings of Alzheimer's Disease, Frontotemporal Dementia and Healthy Subjects from Routine EEG." *Data* 2023;8(6):95. DOI 10.3390/data8060095 — [MDPI](https://www.mdpi.com/2306-5729/8/6/95)
- **dataset(s):** ds004504 (CC0).
- **n per class:** AD 36 (MMSE 17.75 ± 4.5; age 66.4 ± 7.9), FTD 23 (MMSE 22.17 ± 8.22; age 63.6 ± 8.2), CN 29 (MMSE 30; age 67.9 ± 5.4). Recording minutes: AD 485.5, FTD 276.5, CN 402.
- **task(s):** AD-CN, FTD-CN (no 3-class or AD-FTD benchmark).
- **epoch length/overlap:** 4 s, 50% overlap.
- **preprocessing (derivatives):** Butterworth 0.5–45 Hz, re-reference to A1–A2 average, ASR, ICA (RunICA) with ICLabel removal of "eye"/"jaw" components.
- **features:** relative band power (Welch PSD), δ 0.5–4, θ 4–8, α 8–13, β 13–25, γ 25–45 Hz.
- **classifier(s):** LightGBM (Hyperopt-tuned), MLP (1 hidden layer, 3 neurons), RF, SVM (polynomial), kNN (k = 3).
- **validation scheme:** LOSO ("All epochs of one subject form the test set in each iteration").
- **subject_independent:** **Y** (LOSO).
- **metric_level:** unclear, probably epoch-level. Metrics come from confusion matrices of epoch predictions averaged across subjects. The paper does not state subject-level aggregation.
- **reported metrics (Table 2, AD vs CN; ACC/SENS/SPEC/F1 %):** LightGBM 76.43/76.01/76.16/76.12; SVM 73.14/71.89/75.98/73.74; kNN 71.23/69.67/74.19/72.81; MLP 73.12/73.00/74.63/74.82; RF 77.01/78.32/80.94/75.31. **Table 3 (FTD vs CN):** LightGBM 72.43/61.13/80.74/67.32; SVM 70.14/62.41/75.98/68.32; kNN 67.34/59.67/76.13/70.81; MLP 73.12/63.00/78.63/72.82; RF 72.01/72.32/80.94/66.31. — [MDPI](https://www.mdpi.com/2306-5729/8/6/95)
- **leakage notes:** subject-independent, but the LightGBM hyperparameter tuning (Hyperopt) is not described as nested inside LOSO. Internal oddities (my check of the published values): RF AD-CN ACC 77.01% lies outside the [SENS 78.32, SPEC 80.94] interval, which is impossible for binary accuracy. SPEC 80.94% (RF) and 75.98% (SVM) are identical across both tasks. The paper calls the benchmark "a simple baseline". These are the reference numbers most later papers compare against (e.g., an APSCON 2025 paper cites "lightGBM (76.12%), SVM (73.74%), KNN (72.81%), MLP (74.82%) and Random Forest (75.31%)" as F1 baselines).

#### Record 3 — Miltiadous et al. 2023 (IEEE Access), DICE-Net
- **citation:** Miltiadous A, Gionanidis E, Tzimourta KD, Giannakeas N, Tzallas AT. "DICE-Net: A Novel Convolution-Transformer Architecture for Alzheimer Detection in EEG Signals." *IEEE Access* 2023;11. DOI 10.1109/ACCESS.2023.3294618 — [DOI](https://doi.org/10.1109/ACCESS.2023.3294618). The author list comes from Semantic Scholar metadata. Page numbers were not verified.
- **dataset(s):** ds004504.
- **n per class:** AD 36, CN 29 (AD-CN).
- **task(s):** AD-CN.
- **epoch length/overlap:** 30 s windows, 15 s overlap — UNVERIFIED (secondary: scoping review).
- **preprocessing:** 0.5–45 Hz band-pass, ASR, ICA (secondary).
- **features:** relative band power (δ–γ) plus spectral coherence connectivity across 19 channels (secondary).
- **classifier(s):** DICE-Net (dual-input convolution plus Transformer encoder plus FFN).
- **validation scheme:** LOSO.
- **subject_independent:** **Y**. Abstract: "DICE-net achieved an accuracy of 83.28% in the AD-CN problem using Leave-One-Subject-Out validation" — [abstract via Semantic Scholar/DOI](https://doi.org/10.1109/ACCESS.2023.3294618)
- **metric_level:** unclear (probably epoch-level).
- **reported metrics:** ACC 83.28% (abstract). F1 84.12% — UNVERIFIED (secondary: scoping review Table 4, [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)). Rated Validity 1 by the review ("Proper LOSO-CV in subject level").
- **leakage notes:** subject-independent. Hyperparameter tuning details were not verified. The full text was not accessible (IEEE).

#### Record 4 — Ntetska et al. 2025 (Data), companion eyes-open/photic dataset ds006036
- **citation:** Ntetska A, Miltiadous A, Tsipouras MG, Tzimourta KD, Afrantou T, Ioannidis P, Tsalikakis DG, Sakkas K, Oikonomou ED, Grigoriadis N, Angelidis P, Giannakeas N, Tzallas AT. "A Complementary Dataset of Scalp EEG Recordings Featuring Participants with Alzheimer's Disease, Frontotemporal Dementia, and Healthy Controls, Obtained from Photostimulation EEG." *Data* 2025;10(5):64. DOI 10.3390/data10050064 — [MDPI](https://www.mdpi.com/2306-5729/10/5/64). The author list was checked against Semantic Scholar metadata.
- **dataset(s):** ds006036 (eyes-open intermittent photic stimulation at 5–30 Hz). It uses the same 88 participants as ds004504: "participant numbering and order are identical", and the eyes-open recording followed the eyes-closed one in the same routine EEG.
- **n per class:** AD 36, FTD 23, CN 29. Minutes: AD 174.94, FTD 101.56, CN 186.50.
- **task(s):** AD-CN, FTD-CN, plus combined eyes-closed + eyes-open.
- **epoch length/overlap:** 4 s, 50%.
- **preprocessing:** A1–A2 re-reference, FIR 0.5–45 Hz, ASR, ICA with ICLabel (eye/jaw > 90%).
- **features:** Welch PSD → relative band power (5 bands).
- **classifier(s):** LightGBM, SVM, MLP, PCA + kNN (k = 19 for AD-CN, 14 for FTD-CN), Hyperopt-tuned.
- **validation scheme:** LOSO.
- **subject_independent:** **Y** (LOSO).
- **metric_level:** unclear (epoch predictions, probably epoch-level).
- **reported metrics (Table 1, AD-CN; Acc/Prec/Recall/F1/Spec):** LightGBM 0.604/0.579/0.599/0.589/0.608; SVM 0.625/0.576/0.796/0.668/0.472; MLP 0.604/0.580/0.599/0.589/0.609; PCA+kNN 0.603/0.580/0.588/0.584/0.616. **Table 2 (FTD-CN):** LightGBM 0.710/0.605/0.680/0.673/0.833; SVM 0.702/0.584/0.735/0.709/0.794; MLP 0.650/0.580/0.721/0.669/0.735; PCA+kNN 0.685/0.571/0.651/0.624/0.721. **Table 3 (eyes-closed + eyes-open combined):** AD-CN SVM Acc 0.687, F1 0.730; FTD-CN LightGBM Acc 0.764, F1 0.722. — [MDPI](https://www.mdpi.com/2306-5729/10/5/64)
- **leakage notes:** the text claims FTD-CN "83.3% the highest achieved F1 score (by LightGBM)", but 0.833 is LightGBM's *specificity* in Table 2 (internal error). The k of kNN differs per task, so it was tuned, and it is unclear whether that tuning was nested. Important for "ADFTD" benchmarks: LEAD/ADformer-style "ADFTD" can **merge** ds004504 (RS) and ds006036 (PS) recordings of the same subjects (see Record 8).

#### Record 5 — Stefanou et al. 2025 (J Pers Med), same research group (Univ. Ioannina/AHEPA)
- **citation:** Stefanou K, Tzimourta KD, Bellos C, Stergios G, Markoglou K, Gionanidis E, Tsipouras MG, Giannakeas N, Tzallas AT, Miltiadous A. "A Novel CNN-Based Framework for Alzheimer's Disease Detection Using EEG Spectrogram Representations." *J Pers Med* 2025;15(1):27. DOI 10.3390/jpm15010027 — [PMC11766904](https://pmc.ncbi.nlm.nih.gov/articles/PMC11766904/). The author list was checked against Semantic Scholar metadata.
- **dataset(s):** ds004504.
- **n per class:** 36/23/29.
- **task(s):** AD/CN, FTD/CN, AD+FTD/CN, 3-class.
- **epoch length/overlap:** 30 s epochs (secondary: scoping review). Baselines use 2 s epochs.
- **preprocessing:** derivative pipeline (ASR + ICA).
- **features:** FFT spectrograms (0.5–45 Hz) rendered as 150×150 RGB images.
- **classifier(s):** custom CNN. Baselines: LightGBM, SVM-PCA, MLP, and EEG-specific networks (on raw EEG).
- **validation scheme:** leave-N-subjects-out (LNSO, 5 folds). Baselines use LOSO.
- **subject_independent:** **Y**. "LNSO (and generally LOSO validation) ensures that each subject is fully separated between training and validation" — [PMC11766904](https://pmc.ncbi.nlm.nih.gov/articles/PMC11766904/)
- **metric_level:** unclear (probably epoch-level).
- **reported metrics:** ACC 79.45% AD/CN, 80.69% AD+FTD/CN (abstract). FTD/CN precision/recall/F1 67.85–71.33%. 3-class accuracy 54.28%, with FTD class precision 33.74%, recall 19.55%, F1 23.54%. Best baseline LightGBM AD/CN ACC 76.28%, F1 75.83% — [PMC11766904](https://pmc.ncbi.nlm.nih.gov/articles/PMC11766904/). FTD/CN ACC 72.85%, F1 67.85%. AD/CN F1 77.60%, precision 77.32%, recall 76.06% — secondary (scoping review Table 4/5, [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)).
- **leakage notes:** "Every algorithm had its hyperparameters optimized through the Python library Hyperopt", and the architecture was set "after extensive experimentation… in a series of ablation studies". Nesting is not described, so there is a mild optimistic bias. Rated Validity 1 by the review.

#### Record 5b — Miltiadous et al. 2023, IEEE CBMS (LightGBM + complexity features); Miltiadous et al. 2025, IEEE CBMS (deep learning)
- **citations:** Miltiadous A, Tzimourta KD, Aspiotis V, Afrantou T, Tsipouras MG, Giannakeas N, Glavas E, Tzallas AT. "Enhanced Alzheimer's disease and Frontotemporal Dementia EEG Detection: Combining lightGBM Gradient Boosting with Complexity Features." 2023 IEEE 36th CBMS. DOI 10.1109/CBMS58004.2023.00335. Miltiadous A, Sakkas K, Oikonomou ED, Ntetska A, Giannakeas N, Tzallas AT. "Neurodegenerative Disease Classification with EEG: A Deep Learning Approach for Dementia Diagnosis." 2025 IEEE 38th CBMS. DOI 10.1109/CBMS65348.2025.00160.
- **reported metrics (CBMS 2023, abstract only):** "92.27% F1 score in the Dementia versus Control problem, 83.06% in the AD versus Control and 80.67% in the FTD versus Control" — UNVERIFIED (abstract only), [DOI](https://doi.org/10.1109/CBMS58004.2023.00335). The validation scheme is not stated in the abstract, so subject_independent is **unclear**.
- **CBMS 2025:** the abstract mentions Leave-One-Subject-Out, but no numbers were found in the abstract — UNVERIFIED, [DOI](https://doi.org/10.1109/CBMS65348.2025.00160).

### Inferences
- The dataset authors' own LOSO numbers (AD-CN ≈ 76–83%, FTD-CN ≈ 72–86%) are the credible floor/reference. Their 2021 within-paper comparison shows a gap of roughly 15–35 pp between epoch-level 10-fold and LOPO for the same features and classifier.
- For the eyes-open photic data (ds006036) alone, LOSO AD-CN falls to ~60–63%, while FTD-CN stays ~70%. Combining EC and EO helps (AD-CN 68.7%, FTD-CN 76.4%).

### Gaps
- DICE-Net full text (SENS/SPEC, epoch- vs subject-level metric, tuning protocol) and CBMS 2023/2025 full texts were not accessible.
- I could not determine whether any of the authors' LOSO metrics are subject-level (majority vote) or epoch-level.

## Foundation/transformer models on "ADFTD": what setups and numbers?

### Takeaway
The time-series/foundation-model papers (Medformer, ADformer, LEAD) use subject-independent Monte Carlo splits (60/20/20 or 80/10/10 by subject, 5 seeds). Under these splits, 3-class ADFTD accuracy is only about 50–53% at sample level and 55–61% at subject level for supervised models trained from scratch. Medformer's subject-*dependent* split gives 97.6% on the same data, a gap of about 44 pp. LEAD's high numbers (subject-level F1 ≈ 94%) come from a version of "ADFTD" that **adds the photic-stimulation recordings (ds006036)** of the same subjects. On resting state alone, LEAD's subject-level F1 is ≈ 52%.

### Cited Findings

#### Record 6 — Medformer (Wang Y. et al., NeurIPS 2024)
- **citation:** Wang Y, Huang N, Li T, Yan Y, Zhang X. "Medformer: A Multi-Granularity Patching Transformer for Medical Time-Series Classification." NeurIPS 2024. arXiv:2405.19363 — [arXiv HTML v2](https://arxiv.org/html/2405.19363v2)
- **dataset(s):** ADFTD = ds004504 (with APAVA, TDBrain, PTB, PTB-XL).
- **n per class:** AD 36, FTD 23, CN 29 (88). 69,752 samples.
- **task(s):** 3-class.
- **epoch length/overlap:** 1 s, non-overlapping (256 timestamps after resampling to 256 Hz).
- **preprocessing:** band-pass 0.5–45 Hz, downsample 500→256 Hz. Samples < 1 s discarded.
- **features:** raw multichannel time series, with multi-granularity cross-channel patching.
- **classifier(s):** Medformer vs Autoformer, Crossformer, FEDformer, Informer, iTransformer, MTST, Nonformer, PatchTST, Reformer, Transformer.
- **validation scheme:** subject-independent: "we allocate 60%, 20%, and 20% of total subjects with their corresponding samples" to train/val/test. Five seeds (41–45) on fixed splits. Also a subject-dependent 60/20/20 split of samples.
- **subject_independent:** **Y** for the subject-independent table. The subject-dependent table is **N**, and the authors note it allows subject overlap and is less realistic.
- **metric_level:** sample (1-s epoch). The paper does not describe per-subject aggregation.
- **reported metrics (Table 4, subject-independent, ADFTD; mean ± sd %):** Medformer ACC 53.27 ± 1.54, Prec 51.02 ± 1.57, Recall 50.71 ± 1.55, F1 50.65 ± 1.51, AUROC 70.93 ± 1.19, AUPRC 51.21 ± 1.32. Best baselines: iTransformer ACC 52.60 / F1 46.79; Reformer ACC 50.78 / F1 47.94 / AUROC 69.17; Transformer F1 48.09; PatchTST ACC 44.37. **Table 3 (subject-dependent):** Medformer ACC 97.62 ± 0.34, F1 97.50 ± 0.36, AUROC 99.83 ± 0.05. Nonformer F1 95.96 ± 0.47. — [arXiv HTML](https://arxiv.org/html/2405.19363v2)
- **leakage notes:** a single fixed subject split (no subject IDs published for ADFTD, unlike APAVA/TDBrain), repeated over seeds only. Different subject partitions across follow-up papers are a reproducibility risk. **Gap subject-dependent vs subject-independent ≈ 44 pp ACC.**

#### Record 7 — ADformer (Wang Y. et al., arXiv 2024; IEEE JBHI 2026)
- **citation:** Wang Y, Mammone N, Petrovsky D, Tzallas AT, Morabito FC, Zhang X. "ADformer: A Multi-Granularity Spatial-Temporal Transformer for EEG-Based Alzheimer Detection." arXiv:2409.00032 (v3); *IEEE J Biomed Health Inform* 2026, DOI 10.1109/JBHI.2026.3757614 — [arXiv HTML](https://arxiv.org/html/2409.00032)
- **dataset(s):** ADFTD resting state = ds004504 v1.0.9. The paper notes that the photic sub-dataset ds006036 must be ≥ v1.1.0 to avoid a subject-ID mismatch. Several other AD datasets are included.
- **n per class:** 3-class 88 subjects (185,656 1-s samples). AD vs HC 65 subjects (142,966 samples).
- **task(s):** 3-class; AD-CN.
- **epoch length/overlap:** 1 s, 50% overlap.
- **preprocessing:** ICA + ICLabel, 0.5–45 Hz, resample to 128 Hz, per-sample per-channel z-score.
- **features:** raw EEG (multi-granularity spatial-temporal tokens).
- **classifier(s):** ADformer vs ManualFeature, EEGNet, TST, EEGInception, EEGConformer, BIOT, MedGNN, Medformer, ModernTCN.
- **validation scheme:** "subject-independent Monte Carlo cross-validation with a 6:2:2 train/validation/test split", 5 seeds (41–45). Early stopping on the validation subjects.
- **subject_independent:** **Y**.
- **metric_level:** both sample-level and subject-level (majority voting).
- **reported metrics (Table II, 3-class; sample ACC/F1, subject ACC/F1 %):** ADformer 53.21 ± 4.25 / 46.91 ± 4.33 / 61.05 ± 7.14 / 53.78 ± 7.99; Medformer 52.58/46.49/58.95/51.60; EEGConformer 51.23/47.47/58.95/53.02; EEGNet 46.86/39.36/52.63/43.15; ManualFeature 43.37/40.65/52.63/45.13. **Table III (AD vs HC):** ADformer 72.59 ± 4.41 / 72.52 ± 4.38 / **87.14 ± 5.35 / 87.11 ± 5.36**; Medformer 69.98/69.76/82.86/82.72; EEGInception 73.66/73.51/81.43/81.27; EEGConformer 72.12/71.77/80.00/79.10; ManualFeature 61.88/61.61/72.86/71.90. Precision/recall/AUROC are "omitted from the tables for conciseness". — [arXiv HTML](https://arxiv.org/html/2409.00032)
- **leakage notes:** clean subject-level splits. Note that **subject-level majority voting adds ~8–15 pp** over sample-level for AD-CN (72.6 → 87.1). The test sets are small (~13 subjects for AD-CN per seed), hence SD ≈ 5–8 pp.

#### Record 8 — LEAD (Wang Y. et al., TMLR 2025)
- **citation:** Wang Y, Huang N, Mammone N, Cecchi M, Zhang X. "LEAD: An EEG Foundation Model for Alzheimer's Disease Detection." *Transactions on Machine Learning Research* 2025. arXiv:2502.01678 — [arXiv HTML](https://arxiv.org/html/2502.01678)
- **dataset(s):** ADFTD used as a **held-out downstream (fine-tune) dataset**, not for pretraining. The paper says no pretraining subjects or datasets are used in fine-tuning. **ADFTD here = resting state (RS, 19.40 h) + photic stimulation (PS, 7.25 h) = 26.64 h**, i.e., ds004504 + ds006036 for the same 88 subjects. 167,083 samples.
- **n per class:** 88 (HC/AD/FTD).
- **task(s):** 3-class.
- **epoch length/overlap:** 400 timestamps per sample with 50% overlap (2 s at 200 Hz).
- **preprocessing:** notch, 0.5–45 Hz, average reference, ICA/ICLabel where needed, resampling, per-sample z-score.
- **features:** raw EEG. Foundation model pretrained on other EEG/AD corpora.
- **classifier(s):** LEAD vs ManualFeature, EEGConformer, EEGInception, MedGNN, Medformer, TCN, BIOT, LaBraM, CBraMod, CSBrain, and others (17 methods).
- **validation scheme:** Monte Carlo CV with a subject-independent 8:1:1 split, seeds 41–45. A per-subject analysis uses LOSO.
- **subject_independent:** **Y**.
- **metric_level:** both sample and subject.
- **reported metrics (Table 3; sample F1 / sample AUROC / subject F1 / subject AUROC %):** LEAD 81.01 ± 5.02 / 94.03 ± 1.33 / 93.95 ± 4.95 / 99.17 ± 1.11; LaBraM 74.37/90.29/91.81/99.44; BIOT 69.79/86.85/88.10/97.10; CBraMod 68.33/86.95/82.21/97.30; Medformer 64.83/84.13/78.98/94.76; EEGConformer 58.59/80.61/68.45/95.56; ManualFeature 44.73/62.89/54.26/86.15. **Table 5 (LEAD, RS + PS):** sample ACC 81.70 ± 4.74, Sens 80.78, Spec 90.52, F1 81.01. Subject ACC 94.00 ± 4.90, Sens 93.89, Spec 96.83, F1 93.95, AUROC 99.17. **Single paradigm:** sample F1 RS 47.54 ± 11.79, PS 55.60 ± 11.70. Subject F1 RS 52.27, PS 58.58. — [arXiv HTML](https://arxiv.org/html/2502.01678)
- **leakage notes:** subject-independent, but **not comparable to ds004504-only studies**. Merging RS + PS doubles the recordings per subject, and performance jumps from subject-F1 52.27 (RS only) to 93.95 (RS + PS). The reason for the jump is not established. One possibility (my inference) is that splits by recording rather than by subject could leak if subject IDs mismatch across ds004504/ds006036 versions, which is the risk ADformer explicitly warns about. The ManualFeature baseline also jumps from 45.13 subject F1 (ADformer, RS) to 54.26 (LEAD, RS + PS).

#### Other Medformer-protocol and foundation-model papers on ADFTD (abstract-level, not extracted)
- FORMED (Huang N. et al., ICLR 2025, arXiv:2410.03794): "up to 35% absolute improvement in F1-score (on ADFTD dataset) over specialized baselines" — UNVERIFIED (abstract only), [arXiv](https://arxiv.org/abs/2410.03794).
- Others in the citation list that follow the Medformer ADFTD protocol: Channel-Imposed Fusion (arXiv:2506.00337), MedSpaformer (AAAI 2026), TS-P2CL (arXiv:2509.17802), MedViA (Inf Fusion 2025), Multi-resolution spatiotemporal graph learning/MedGNN (WWW 2025), Decentralized Attention (ICLR 2026), MambaSL (ICLR 2026), BioMamba (arXiv:2503.11741), WEFormer (BSPC 2025), IT2-GaussFormer (BSPC 2026). Also foundation-model benchmarks: EEG-FM-Bench (arXiv:2508.17742), Comparative Analysis of FMs for EEG AD detection (IJCNN 2025), "Benchmarking EEG Foundation Models for Decoding AD-Relevant Neural Dynamics" (arXiv:2611.36759), the negative-control/dataset-identity stress tests (arXiv:2607.24519), "The Identity Trap in EEG Foundation Models" (arXiv:2606.06647) — UNVERIFIED (titles/abstracts only). These generally inherit the 60/20/20 subject split and report sample-level 3-class results in the ~50–60% range (not individually verified).

### Inferences
- Under clean subject-independent 3-class evaluation on ds004504 resting state, deep models from scratch reach about 50–53% sample accuracy and about 55–61% subject accuracy (chance is about 41% for the majority class AD = 36/88).
- For AD-CN, the subject-level ADformer figure (87.1%) is in the same range as the best LOSO feature-based studies (≈ 85–88%).
- Any "ADFTD" number should be checked for (a) RS-only vs RS + PS, (b) subject-dependent vs independent split, and (c) sample-level vs subject-level metrics.

### Gaps
- The exact subject IDs in each test split are not published for ADFTD in Medformer, so follow-up papers may not use identical partitions.
- I did not verify whether LEAD's RS + PS merge uses subject-consistent IDs across ds004504/ds006036 versions.

## The ResearchGate seed paper (RG 373302163): venue, DOI, numbers?

### Takeaway
I could not identify it. ResearchGate returned HTTP 403, and exact-title searches (WebSearch ×3, CrossRef bibliographic match, Semantic Scholar title-match) found no record with this title. No venue, DOI or numbers can be reported.

### Cited Findings
- Fetching https://www.researchgate.net/publication/373302163 returned "HTTP 403 Forbidden". The Semantic Scholar `paper/search/match` endpoint returned `{"error":"Title match not found"}`. CrossRef's top bibliographic matches were different papers (Radwan et al. 2026 bioRxiv; Parihar & Swami 2024 *Fusion: Practice and Applications* DOI 10.54216/fpa.140203; Yao et al. 2023 *J Student Research* DOI 10.47611/jsrhs.v12i4.5843; Lal et al. TechRxiv 10.36227/techrxiv.23992554, v1 posted 2023-08-23). — [CrossRef API](https://api.crossref.org/works)
- The closest published candidates in content are Ajra et al. 2023 (*Front Neurol*), which compares supervised ML (LDA/SVM/kNN) with shallow CNNs across EEG bands on the 88-subject dataset ([PMC10602655](https://pmc.ncbi.nlm.nih.gov/articles/PMC10602655/)), and Parihar & Swami 2024 (wavelet-band Hjorth features plus classical classifiers). The scoping review lists the latter as "LOSO CV… feature selection is not nested inside the training folds", Validity 3, AD-CN accuracy 88.90% — UNVERIFIED (secondary), [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).

### Inferences
- The RG ID range (~373.3M) matches items posted around August 2023. The paper may be a conference paper or preprint that was never indexed under that exact title, or was published under a different title. Lal et al.'s TechRxiv v1 (2023-08-23) and the Parihar & Swami line of work are plausible but unconfirmed matches.

### Gaps
- Venue, DOI and numbers of the seed paper. These need manual access to ResearchGate (logged in) or a reverse lookup by the coordinator.

## Other ML/DL users of ds004504: features, validation and numbers per study

### Takeaway
Among third-party studies, papers with strict subject-level evaluation (LOSO, grouped CV with nested selection) cluster at AD-CN ≈ 77–91% accuracy (most 80–88%), FTD-CN ≈ 70–89%, AD-FTD ≈ 58–78%, and 3-class ≈ 55–76% (one outlier at 87.5% with a questionable pretraining design). Papers with epoch-level random splits or k-fold routinely report 95–100%. Several papers measure the gap on their own data: 98.8% vs 84.3% (random vs subject-wise split); 99.74% (segment 10-fold) vs participant-level LOSO equal to the majority-class rate (67.05%); 95.29% epoch-level vs 67.64% subject-independent; 90.83% vs 78.46%.

### Cited Findings

#### Record 9 — Zheng X-W. et al. 2023 (Front Aging Neurosci)
- **citation:** Zheng X-W, Wang B-Z, Liu H, Wu W-C, Sun J, Fang W, Jiang R, Hu Y-J, Jin C, Wei X, Chen SS-C. "Diagnosis of Alzheimer's disease via resting-state EEG: integration of spectrum, complexity, and synchronization signal features." *Front Aging Neurosci* 2023;15:1288295. DOI 10.3389/fnagi.2023.1288295 — [PMC10661409](https://pmc.ncbi.nlm.nih.gov/articles/PMC10661409/)
- **dataset(s):** ds004504. **n:** AD 36, CN 29 (14,515 AD epochs, 12,011 CN epochs). **task:** AD-CN. **epochs:** 4 s, 50% overlap.
- **preprocessing:** dataset derivatives. **features:** time-domain (mean, variance, IQR), relative band power, complexity (ApEn, PermEn, SampEn, MSE), synchronization/graph metrics. **classifiers:** DT, RF, SVM.
- **validation:** leave-one-person-out: "all epochs from a specific subject are designated as the test set, while the remaining epochs collectively form the training set." **subject_independent: Y.** **metric_level:** epoch (accuracy over test epochs).
- **metrics (Table 1):** RF ACC 95.86% (secondary lists sens 96.41%, spec 97.40%). SVM ACC 88.54%. DT about 86% (abstract fragment "86, and 88.54%"). — [PMC10661409](https://pmc.ncbi.nlm.nih.gov/articles/PMC10661409/)
- **leakage notes:** LOSO is used, but 95.86% is roughly 10–20 pp above every other LOSO result on this task, and I found no explanation in the paper. Possible non-nested feature selection or normalization is not described. The scoping review rated it Validity 2 (fails C4, preprocessing transparency). Treat as an outlier.

#### Record 10 — Zhang D. & Zhu C. 2025 (Sci Rep), Bi-MCGNN
- **citation:** Zhang D, Zhu C. "A dual path graph neural network framework for dementia diagnosis." *Sci Rep* 2025;15. DOI 10.1038/s41598-025-06519-3 — [PMC12222718](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222718/)
- **dataset(s):** ds004504 (AHEPA) + CAUEEG. **n:** AD-NC (36/29), FTD-NC (23/29). **tasks:** AD-NC, FTD-NC (the third reported task is on CAUEEG). **epochs:** 5 s non-overlapping, 1 s sub-windows (secondary). **features:** raw EEG plus PSD (δ–γ) in spatio-temporal and spatial-spectral graphs. **classifier:** Bi-MCGNN (dual-path multi-scale GNN plus attention fusion).
- **validation:** "For the AHEPA dataset, we divided the data into two subsets: AD-NC and FTD-NC. In each subset, we applied a leave-one-subject-out cross-validation strategy, ensuring that the training and testing sets were from different participants." **subject_independent: Y.** **metric_level:** unclear (probably sample-level).
- **metrics:** "achieving higher accuracy by 91.25%, 89.37%, and 80.21% in the three tasks" (AD-NC, FTD-NC, CAUEEG). ACRNN baseline 86.08% AD-NC. — [PMC12222718](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222718/). Sens/spec AD-NC 93.32/89.58, FTD-NC 91.82/87.81 — secondary ([PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)).
- **leakage notes:** hyperparameters (lr 3e-5, dropout 0.4, etc.) are fixed per dataset with no nested tuning described. The text also mentions "five-fold cross-validation for robust statistical verification" for comparisons, so the protocol is partly ambiguous. The scoping review rates it Validity 1 and calls it the "best-performing rigorous model" (AD-CN 91.25%, FTD-CN 89.37%).

#### Record 11 — Vo T. et al. 2025 (Neurology International)
- **citation:** Vo T, Ibrahim AK, Zhuang H. "A Multimodal Multi-Stage Deep Learning Model for the Diagnosis of Alzheimer's Disease Using EEG Measurements." *Neurol Int* 2025;17(6):91. DOI 10.3390/neurolint17060091 — [PMC12196208](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196208/)
- **dataset:** ds004504. **tasks:** AD-CN (also FTD, AD+FTD vs CN). **epochs:** 4 s frames, 50% overlap. **preprocessing:** derivatives (ASR + ICA). **features:** STFT spectrogram, CWT scalogram, HHT Hilbert spectrum images. **classifier:** multi-stage CNN fusion, then frame-level classification, then "modified majority voting" to a subject-level decision.
- **validation:** LOSO (and 5-fold for comparisons). **subject_independent: Y** (LOSO). **metric_level:** both frame and **subject**.
- **metrics:** abstract: "over 80% accuracy, 82.5% sensitivity, and 81.3% specificity in distinguishing AD patients from healthy individuals at the subject level". CWT alone 83.08% subject-level AD-CN, HHT 78.46%, STFT 72.31%. Frame-level all-feature sens 77.43%, spec 70.14%. FTD max average sensitivity 22.86% (Fp1). — [PMC12196208](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196208/). Secondary: ACC 84.62%, F1 86.11%, sens 86.11%, spec 82.76% ([PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)).
- **leakage notes:** the voting threshold is "set by default during training". The review rated it Validity 1. The frame-to-subject aggregation gain is ~6–13 pp.

#### Record 12 — Mlinarič T. et al. 2026 (Sci Rep), functional connectivity stacking
- **citation:** Mlinarič T, Van Den Kerchove A, Barinaga ZI, Van Hulle MM. "EEG-based classification of Alzheimer's disease and frontotemporal dementia using functional connectivity." *Sci Rep* 2026;16. DOI 10.1038/s41598-026-35316-9 — [PMC12873302](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/)
- **dataset:** ds004504. **tasks:** AD/HC, FTD/HC, AD/FTD. **epochs:** 5 s non-overlapping (Autoreject, CAR). **features:** many FC metrics (cross-spectral density, cross-covariance, cross-correlation, entropy correlation…) projected with log-Euclidean/Riemannian distances, per band. **classifier:** stacked ensemble (base classifiers plus meta-classifier with sequential selection).
- **validation:** "Performance of the ensemble model was evaluated using leave-one-subject-out cross-validation (LOSOCV), ensuring that all epochs from a given subject were assigned to the same fold"; "Nested five-fold stratified cross validation was used to generate base predicted probabilities." **subject_independent: Y** (nested). **metric_level:** subject (epoch probabilities averaged per subject).
- **metrics (Table 1):** full ensemble ROC-AUC 81.80% AD/HC, 71.36% FTD/HC, 65.10% AD/FTD. Best single base classifier ROC-AUC 88.70% AD/HC (alpha CSD) and 86.36% FTD/HC. Best pairwise ensemble 87.84% (AD/HC), 82.01% (FTD/HC), 73.55% (FTD/AD). — [PMC12873302](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/)
- **leakage notes:** one of the most rigorous designs. Caveat: picking the "best single base classifier" post hoc is optimistic, while the full nested ensemble numbers are clean.

#### Record 13 — Wang M.H. et al. 2026 (arXiv), "Leakage-Safe Empirical Benchmarking…"
- **citation:** Wang MH, Madarasingha C, Mahmud R, Krishna A, Takechi R. "Leakage-Safe Empirical Benchmarking of EEG-Based Machine Learning Pipelines for Dementia Classification." arXiv:2609.22092 (2026) — [arXiv HTML](https://arxiv.org/html/2609.22092v1)
- **dataset:** ds004504. **n:** 36/23/29. **tasks:** AD-CN, FTD-CN, AD-FTD, 3-class. **epochs:** 10 s fixed-length. **preprocessing:** ASR + ICA. Training-only amplitude scaling and Gaussian-noise augmentation. **features:** 1,596 spectral, complexity and connectivity descriptors, then mutual-information top-100. **classifier:** linear SVM (best), with classical baselines.
- **validation:** outer LOSO. Inner 5-fold GroupKFold by subject for hyperparameters. "augmentation, scaling, feature selection, calibration, and classifier fitting were estimated from the training subjects only." **subject_independent: Y** (fully nested). **metric_level:** **subject** (mean-probability aggregation).
- **metrics (Table 4, ACC/BAC/F1/AUC %):** AD-CN 87.69/87.55/88.89/91.20 (57/65 correct); FTD-CN 82.69/82.23/80.00/86.74 (43/52); AD-FTD 77.97/77.23/81.69/82.31 (46/59); 3-class 70.45/70.36/69.73/79.18 (62/88). — [arXiv HTML](https://arxiv.org/html/2609.22092v1)
- **leakage notes:** this is the cleanest per-task reference set. Preprint, not peer-reviewed. It does not quantify leaky-vs-safe numbers itself, and its baselines are re-implementations "inspired by" prior studies.

#### Record 14 — Yıldız A. et al. 2026 (Diagnostics), random vs subject-wise split on the same pipeline
- **citation:** Yıldız A, Zan H. "Deep Learning-Based Alzheimer's Disease Detection from Multi-Channel EEG Using Fused Time–Frequency Image Grids." *Diagnostics* 2026;16(5):746. DOI 10.3390/diagnostics16050746 — [PMC12984234](https://pmc.ncbi.nlm.nih.gov/articles/PMC12984234/)
- **dataset:** ds004504. **task:** multi-class AD/FTD/CN (confusion matrices include AD and FTD). Exact class setup was not verified. **epochs:** 20 s, 50% overlap. **features:** STFT / CWT / WVD / EMD-based time–frequency image grids. **classifiers:** InceptionV3, MobileNetV2, ResNet-50.
- **validation:** (a) "The segments were randomly partitioned into training, validation, and test sets using a 60%–20%–20% split" (leaky); (b) subject-wise split. **subject_independent:** (a) **N**, (b) **Y**. **metric_level:** segment.
- **metrics:** "98.8% with random splitting and 84.3% with subject-wise splitting" (STFT + InceptionV3). Subject-wise: InceptionV3 84.32%, ResNet-50 80.89%, MobileNetV2 78.56%. Random: InceptionV3 98.76%. — [PMC12984234](https://pmc.ncbi.nlm.nih.gov/articles/PMC12984234/)
- **leakage notes:** a direct same-pipeline demonstration that random segment splitting inflates accuracy by ~14.5 pp. The subject-wise result is a single split (Validity-2-like).

#### Record 15 — Lal U. et al. 2024 (Brain Sci), example of leaky epoch-level evaluation
- **citation:** Lal U, Chikkankod AV, Longo L. "A Comparative Study on Feature Extraction Techniques for the Discrimination of Frontotemporal Dementia and Alzheimer's Disease with Electroencephalography in Resting-State Adults." *Brain Sci* 2024;14(4):335. DOI 10.3390/brainsci14040335 — [PMC11048688](https://pmc.ncbi.nlm.nih.gov/articles/PMC11048688/)
- **dataset:** ds004504. **tasks:** AD-HC, FTD-HC, AD-FTD. **epochs:** 1 s windows with 50% or 90% overlap. **features:** SVD entropy and others. **classifier:** kNN (best) and others.
- **validation:** "A 15-fold cross-validation strategy was employed"; "the dataset was partitioned into two by forming training and test sets (80 and 20% of the original data)". The split is over overlapped windows. **subject_independent: N** (no subject grouping described). **metric_level:** epoch.
- **metrics:** "mean F1-score and accuracy of 93% and 91%, 92.5% and 93%, and 91.5% and 91% for discriminating AD and HC, FTD and HC, and AD and FTD". — [PMC11048688](https://pmc.ncbi.nlm.nih.gov/articles/PMC11048688/)
- **leakage notes:** 90%-overlapping 1-s windows that are randomly split leak near-duplicate samples across train and test. This is severe.

#### Record 16 — Ma Y. et al. 2024 (Diagnostics), PHI between electrode pairs
- **citation:** Ma Y, Bland JKS, Fujinami T. "Classification of Alzheimer's Disease and Frontotemporal Dementia Using Electroencephalography to Quantify Communication between Electrode Pairs." *Diagnostics* 2024;14(19):2189. DOI 10.3390/diagnostics14192189 — [PMC11475635](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475635/)
- **dataset:** ds004504. **tasks:** AD-HC, FTD-HC, AD-FTD. **unit:** one 60-s epoch per subject (secondary). **features:** integrated information (PHI) for 13 DMN electrode pairs, plus age and sex. **classifier:** SVM (sigmoid).
- **validation:** LOSO (secondary: scoping review). **subject_independent: Y** for the split, but feature selection was applied after viewing results (see below). **metric_level:** subject (one sample per subject).
- **metrics:** abstract: "76.9% for AD-HC, 90.4% for FTD-HC, and 91.5% for AD-FTD… Eliminating these unnecessary features improved the classification accuracy of AD-FTD to 96.6%" (SVM with eight significant features). — [PMC11475635](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475635/)
- **leakage notes:** the 96.6% AD-FTD figure comes from selecting "significant" features (group statistics) and removing features significant for AD-HC. This selection does not appear to be nested, so it is optimistic. The review rated it Validity 2 (fails C6).

#### Record 17 — Jiang L. et al. 2026 (Biosensors), two-stage microstate framework
- **citation:** Jiang L, Chen Y-N, He Y, Liang J, Zhao X, Guo X-Y. "A Two-Stage EEG Microstate Fusion Framework for Dementia Screening and Alzheimer's Disease/Frontotemporal Dementia Differentiation." *Biosensors* 2026;16(5):258. DOI 10.3390/bios16050258 — [PMC13204956](https://pmc.ncbi.nlm.nih.gov/articles/PMC13204956/)
- **dataset:** ds004504. **tasks:** 3-class (via screening: dementia vs CN, then AD vs FTD). **epochs:** 10 s, 50% overlap (58 per subject, 5,104 total). **features:** microstate dynamics per band. **classifier:** two-stage fusion.
- **validation:** "To eliminate the widespread data leakage caused by epoch-level splitting, this study followed the LOSO cross-validation protocol"; "template extraction was performed dynamically within each LOSO fold." Subject-level majority voting. **subject_independent: Y** (nested template extraction). **metric_level:** subject.
- **metrics:** 3-class balanced accuracy 63.9% (single-stage baseline 55.4%). Screening stage BA 74.3%, AUC 0.851 (sensitivity AD 88.9% = 32/36, FTD 82.6% = 19/23). AD/FTD stage BA 64.8%, AD specificity 86.1% (31/36), FTD sensitivity 43.5%. — [PMC13204956](https://pmc.ncbi.nlm.nih.gov/articles/PMC13204956/)
- **leakage notes:** clean, and explicitly designed against leakage.

#### Record 18 — Zheng H. et al. 2024 (Brain Sci), MTRRP recurrence features
- **citation:** Zheng H, Xiong X, Zhang X. "Multi-Threshold Recurrence Rate Plot: A Novel Methodology for EEG Analysis in Alzheimer's Disease and Frontotemporal Dementia." *Brain Sci* 2024;14(6):565. DOI 10.3390/brainsci14060565 — [PMC11202180](https://pmc.ncbi.nlm.nih.gov/articles/PMC11202180/)
- **dataset:** ds004504. **tasks:** HC/AD, AD+FTD vs HC, FTD/HC, AD/FTD. **features:** 285 per subject (19 ch × 5 bands × 3 MTRRP metrics), top 50 by Pearson correlation. **classifier:** SVM.
- **validation:** "leave-one-out cross-validation" (one feature vector per subject, so effectively LOSO), with a label-permutation test (null accuracy 66.50 ± 5.46%). **subject_independent:** Y for the split. Whether the correlation-based feature selection was inside each fold is **unclear**. **metric_level:** subject.
- **metrics (Table 2):** HC/AD ACC 87.69%, recall 97.22%, spec 75.86%. AD+FTD vs HC 86.36%. FTD/HC 82.69% and AD/FTD 72.88% (sens 94.44%, spec 39.13%) — secondary for the last two ([PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)). — [PMC11202180](https://pmc.ncbi.nlm.nih.gov/articles/PMC11202180/)
- **leakage notes:** the review rated this paper Validity 1. It rated the group's 2025 Clin Neurophysiol paper Validity 3 because "feature selection (ranking the top 5–50 features based on correlation with group labels) appears to have been performed globally". The same risk may apply here.

#### Record 19 — Ajra Z. et al. 2023 (Front Neurol), shallow CNN on functional connectivity
- **citation:** Ajra Z, Xu B, Dray G, Montmain J, Perrey S. "Using shallow neural networks with functional connectivity from EEG signals for early diagnosis of Alzheimer's and frontotemporal dementia." *Front Neurol* 2023;14:1270405. DOI 10.3389/fneur.2023.1270405 — [PMC10602655](https://pmc.ncbi.nlm.nih.gov/articles/PMC10602655/)
- **dataset:** ds004504 (88 subjects). **tasks:** 3-class (also binary). **features:** statistical features, FC (PSI, ImCoh, Corr, AEC), time-frequency maps. **classifiers:** shallow CNN; LDA, SVM, kNN.
- **validation:** "epoch-based classification". No subject-grouped split was found in the full text. **subject_independent:** unclear, probably **N**. **metric_level:** epoch.
- **metrics:** abstract: "highest accuracy of 94.54% with AEC in test dataset". 3-class table: CNN-PSI ACC 87.82 / sens 86.89 / spec 93.43 / F1 87.69; CNN-Corr 85.87; CNN-TF 83.14; CNN-AEC 81.97; CNN-ImCoh 73.29; LDA 57.89; SVM 58.68; kNN 59.77. — [PMC10602655](https://pmc.ncbi.nlm.nih.gov/articles/PMC10602655/)
- **leakage notes:** high CNN accuracy on epochs with no stated subject grouping, while classical models score ~58%. This is consistent with subject-identity leakage in the CNN. The paper is not in the scoping review's 46.

#### Record 20 — Jungrungrueang T. et al. 2025 (Sci Rep), CNN on connectome dynamics
- **citation:** Jungrungrueang T, Chairat S, Rasitanon K, Limsakul P, Charupanit K. "Translational approach for dementia subtype classification using convolutional neural network based on EEG connectome dynamics." *Sci Rep* 2025;15. DOI 10.1038/s41598-025-02018-7 — [PMC12089592](https://pmc.ncbi.nlm.nih.gov/articles/PMC12089592/)
- **dataset:** ds004504. **tasks:** 3-class, AD-HC, FD-HC, AD-FD. **unit:** 2-min overlapping samples (20 × 6-s epochs, ≤ 50% overlap). **features:** ISPC, wPLI, AEC connectivity-profile maps. **classifier:** 3-stack CNN.
- **validation:** "stratified five-fold cross-validation scheme in a subject-wise manner, ensuring that all trials extracted from a subject were confined to a single fold"; "Hyperparameters were optimized using a grid search algorithm"; SMOTE. **subject_independent: Y** for the split, but tuning and SMOTE nesting are unclear. **metric_level:** sample (trial).
- **metrics:** 3-class 93.6% (93.5% ± 3.4%). AD-HC 97.8%, FD-HC 96.7%, AD-FD 97.4%. — [PMC12089592](https://pmc.ncbi.nlm.nih.gov/articles/PMC12089592/)
- **leakage notes:** although the split is subject-wise, the numbers are 20–30 pp above other subject-wise studies. The review rated it Validity 3 ("SMOTE, normalization/hyperparameter selection aren't explicitly nested"). Treat as not credible until replicated.

#### Additional studies (compact log; FT = full text read, ABS = abstract only → "UNVERIFIED (abstract only)", SEC = numbers from the AHEPA scoping review → "UNVERIFIED (secondary)")
Columns: study | task(s) | validation | subject_independent | metric level | key numbers | source.

**(a) Subject-independent or plausibly clean designs**
- Chen Y-L et al. 2023, *Front Neurosci*, 10.3389/fnins.2023.1272834 (CNN + ViT fusion) | 3-class, AD-CN, FTD-CN | the full text says "ten-fold cross-validation was employed", while the review lists "Subject-level 10-fold CV" (Validity 1) | **unclear** (sources conflict) | unclear | 3-class 80.23% (ABS/FT abstract) vs 76.01% (SEC). AD-CN 85.78%, FTD-CN 80.36% (SEC) | [PMC10563817](https://pmc.ncbi.nlm.nih.gov/articles/PMC10563817/); [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)
- Falaschetti L et al. 2024, *Sensors*, 10.3390/s24206721 (lightweight LSTM, DKLT + PCA) | AD-CN, FTD-CN on ds004504 | ds004504 binary tasks with LOSO. The main multi-class experiments (another dataset) use a random 75/25 window split | Y (ds004504 part) | epoch | LOSO AD-CN 64%, FTD-CN 67.1% (SEC). The headline "up to 98%" is a random window split on a different dataset (FT) | [PMC11511166](https://pmc.ncbi.nlm.nih.gov/articles/PMC11511166/)
- Zhang P et al. 2026, *Front Neurol*, 10.3389/fneur.2026.1869211 (multi-scale information retention transform + RF) | AD-CN (65) | participant-level 5-fold GroupKFold with majority vote, plus a nested variant | Y | subject | MSIRT 86.15% ACC, AUC 0.9004; concatenation 84.62%; nested pooled 87.69%, AUC 0.9119; outer folds 76.92–100% (FT) | [PMC13661320](https://pmc.ncbi.nlm.nih.gov/articles/PMC13661320/)
- Shen L et al. 2026, *Front Aging Neurosci*, 10.3389/fnagi.2026.1900857 (subject-level spectral/complexity features + ridge LR) | AD (36) vs HC (27) | LOSO with fold-wise feature screening, but the authors call it "a non-nested validation design" for the headline | Y (split), mildly optimistic | subject | AUC 0.912, ACC 0.857, sens 0.778 (28/36), spec 0.963 (26/27) (FT) | [PMC13590570](https://pmc.ncbi.nlm.nih.gov/articles/PMC13590570/)
- Zolfaghari S et al. 2026, *Sci Rep*, 10.1038/s41598-026-41745-3 (attractor + connectivity features) | dementia subtypes/HC | stratified 10-fold on subject-level vectors (10×10 repeats), z-scoring inside folds | Y | subject | best balanced accuracy 81.7% ± 11.5 (GB, MCC 66.3%). The abstract also lists "FTD vs HC (81.0%)" (LR). The exact task-number mapping is partly unclear (FT) | [PMC13057247](https://pmc.ncbi.nlm.nih.gov/articles/PMC13057247/)
- Higashionna KK et al. 2026, *Sensors*, 10.3390/s26206472 (LLM-agent-synthesized pipeline) | AD-CN | per-participant classification (details partly unclear) | probably Y | subject | ACC 76.9% (50/65), sens 66.7%, spec 89.7%, F1 76.2% (FT) | [PMC13709198](https://pmc.ncbi.nlm.nih.gov/articles/PMC13709198/)
- Cai G-Y et al. 2026, *J NeuroEng Rehabil*, 10.1186/s12984-026-01897-9 | AD vs FTD | "strict cross-validation framework" (details not extracted) | unclear | unclear | graph features + GNB 81.36%, AUC 0.866; spectral 67.80% (FT) | [PMC12947498](https://pmc.ncbi.nlm.nih.gov/articles/PMC12947498/)
- Akbari H et al. 2026, *Psychiatry Res Neuroimaging*, 10.1016/j.pscychresns.2026.112366 (Spider Pattern) | AD-CN, FTD-CN, AD-FTD | LOSO, subject-level vs segment-wise 10-fold | Y vs N | subject vs segment | LOSO subject-level 78.46% / 71.15% / 52.54%; segment 10-fold 90.83% / 93.08% / 90.87% (ABS) | [DOI](https://doi.org/10.1016/j.pscychresns.2026.112366)
- Balgetir F et al. 2026, *J Clin Med*, 10.3390/jcm15218572 (symbolic "Lobish" features) | dementia vs HC, AD vs FD | segment 10-fold vs segment LOSO vs participant-level LOSO | Y/N | both | segment 10-fold up to 99.74%; segment LOSO ≤ 63.81%; nested participant-grouped 49–62.50%; "Participant-level LOSO accuracy equaled the majority-class rate for dementia versus healthy controls (67.05%) and fell below it for AD versus FD (57.63% versus 61.02%)" (ABS) | [DOI](https://doi.org/10.3390/jcm15218572)
- Ahmadieh H et al. 2026, *Comput Biol Med*, 10.1016/j.compbiomed.2026.112061 (IT2 fuzzy entropy + ScaleDual-CNN) | differential diagnosis (multi-class) | subject-independent vs epoch-level | Y vs N | subject vs epoch | subject-independent IT2-FE 67.64% ACC, 61.72% macro-F1; epoch-level 95.29% ACC, 94.85% F1 (ABS) | [DOI](https://doi.org/10.1016/j.compbiomed.2026.112061)
- Masry B et al. 2026, *Sci Rep*, 10.1038/s41598-026-65986-4 (montage-agnostic federated learning) | AD-CN (65) | "strictly subject-level, leakage-free evaluation" | Y | subject | ≈74% (19-ch), ≈89% (11-ch); federated = local (ABS) | [DOI](https://doi.org/10.1038/s41598-026-65986-4)
- Radwan M et al. 2026, bioRxiv, 10.64898/2026.10.16.759776 (frequency-resolved connectivity graphs) | AD-CN, FTD-CN | LOSO | Y | unclear | 81.13% AD-CN, 76.06% FTD-CN (ABS) | [DOI](https://doi.org/10.64898/2026.10.16.759776)
- Sharma D et al. 2026, *Comput Methods Biomech Biomed Eng*, 10.1080/10255842.2026.2681796 (MVMD + BDEO + SVM) | AD | 10-fold vs LOSO | N vs Y | unclear | 10-fold 90.78% ± 1.96 vs LOSO 75% ± 18.20 (ABS) | [DOI](https://doi.org/10.1080/10255842.2026.2681796)
- Malhotra S et al. 2026, IEEE CBMS, 10.1109/CBMS69103.2026.00145 (fractal + bidirectional temporal graph) | AD/FTD | split vs LOSO | N vs Y | unclear | test 97.45% vs LOSO 85.00% (F1 85.34%, spec 92.50%) (ABS) | [DOI](https://doi.org/10.1109/CBMS69103.2026.00145)
- Kang J et al. 2025, *Front Neuroinform*, 10.3389/fninf.2025.1706099 (DMD + CNN) | AD/CN, FTD/CN, (AD+FTD)/CN | LNSO | Y | unclear | 74.23% / 77.06% / 73.32% (FT). Uses short segments (30–150 s per subject), possibly photic data (ds006036), so the dataset is unclear | [PMC12676564](https://pmc.ncbi.nlm.nih.gov/articles/PMC12676564/)
- Zandbagleh A et al. 2024, *Am J Geriatr Psychiatry*, 10.1016/j.jagp.2024.06.009 (beta/theta entropy ratio + LR) | AD-CN, FTD-CN, AD-FTD | LOSO | Y | subject | AUC 0.85 (sens 77.8, spec 79.3) / 0.67 / 0.62 (SEC) | [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)
- Zikereya T et al. 2024, *NeuroImage*, 10.1016/j.neuroimage.2024.120945 | AD-CN, FTD-CN, AD-FTD | subject-level 60/40 split repeated 1000× | Y | subject | 83% / 70% / 60% (SEC) | same
- Sun Y et al. 2025 (MJANet; ESI + multi-branch attention CNN; DOI not identified) | AD-CN, FTD-CN, 3-class | LOSO | Y | unclear | 85.23% (F1 86.37) / 75.57% / 63.97% (SEC) | same
- Dharia SY et al. 2026, *BSPC*, 10.1016/j.bspc.2025.108390 (DTCA-Net) | AD-CN, FTD-CN | subject-stratified 10-fold × 30 with subject voting | Y | subject | 85.22% (F1 84.92, AUROC 0.83) / 67.72% (SEC) | same
- Ayanbek S et al. 2025, *IJACSA*, 10.14569/ijacsa.2025.0160590 | AD-CN, FTD-CN | grouped 5-fold + 20% held-out test. The paper shows ungrouped CV inflates CNN results | Y | unclear | BA 78.96% AD (XGBoost); CNN 70.92% FTD (ABS); AD ACC 78.87%, F1 76.48 (SEC) | [DOI](https://doi.org/10.14569/ijacsa.2025.0160590)
- Rahman R et al. 2025, *BSPC*, 10.1016/j.bspc.2025.108230 (MGFormer, "subject-independent") | AD-CN | single ~80/20 subject split | Y (single split) | unclear | 70.48%, F1 70.50, AUROC 0.7851 (SEC) | [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)

**(b) Subject-wise split reported, but implausibly high or with non-nested steps (treat with caution)**
- Saeed F et al. 2026, *Sci Rep*, 10.1038/s41598-026-57069-1 (AutoSSM-ICA-EEG) | 3-class | LOSO over 88 folds on **merged ds004504 + ds006036**. "Few-shot pretraining is conducted on the consolidated cohort prior to LOSO fine-tuning" | **unclear**: pretraining on the consolidated cohort may include test subjects | subject | 87.5% ACC, macro-F1 88.7%, macro-AUC 0.99 (HC 26/29, AD 31/36, FTD 20/23) (FT) | [PMC13315799](https://pmc.ncbi.nlm.nih.gov/articles/PMC13315799/)
- Akbar F et al. 2025, *Sci Rep*, 10.1038/s41598-025-28070-x (NeuroFusionNet) | 3-class | subject-level 70/15/15 over 5 folds. Grid search "under five-fold cross-validation on the OpenNeuro training set" | Y (split) | segment | 94.27% ACC, macro-F1 0.94; eyes-open 92.15% (FT) | [PMC12706009](https://pmc.ncbi.nlm.nih.gov/articles/PMC12706009/)
- Akbar F et al. 2026, *Sci Rep*, 10.1038/s41598-026-43431-w (deep-SVM hybrid) | 3-class | "subject-wise, stratified nested cross-validation" with only 848 4-s epochs (303/263/282) | Y (claimed) | epoch | 94.5% ACC, macro-F1 0.95, AUC 0.96 (FT) | [PMC13099961](https://pmc.ncbi.nlm.nih.gov/articles/PMC13099961/)
- Umair M et al. 2025, *Front Comput Neurosci*, 10.3389/fncom.2025.1617883 (EEGNetv4 hybrid fusion + federated learning) | 3-class | single "subject-wise stratified split" | Y (single split) | window | 97.1% (hybrid fusion); EEGNetv4 test 96% ACC / 95.7% BA; FedAvg 96.9% (FT) | [PMC12399531](https://pmc.ncbi.nlm.nih.gov/articles/PMC12399531/)
- Xu Q et al. 2025, *Front Neurosci*, 10.3389/fnins.2025.1555657 (MF-MGCN) | AD-HC (65 → 650 samples via 90% overlap) | participant-level single split | Y (single split) | segment | 96.15% ACC, AUC 98.74% (FT); Validity 3 per the review (C7) | [PMC12263931](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263931/)
- Aljanabi E & Türker 2025, *Diagnostics*, 10.3390/diagnostics15111441 (Connectogram-COH + ResNet) | 3-class, AD-CN, FTD-CN, AD-FTD | "subject-wise k-fold" | Y (claimed) | segment | 3-class 99.49% (99.33 ± 0.25); AD-CN 99.53% (FT); the review flags inconsistent segment counts (Validity 3) | [PMC12154050](https://pmc.ncbi.nlm.nih.gov/articles/PMC12154050/)
- Nayana BR et al. 2025, *Sci Rep*, 10.1038/s41598-025-00292-z | 3-class/binary | group 5-fold for CNNs; 80/20 split for RF | Y (CNN) / unclear (RF) | sample | 2D CNN 91.13% vs RF 84.78% (dataset 1) (FT); 3-class 84.32% (SEC) | [PMC12058994](https://pmc.ncbi.nlm.nih.gov/articles/PMC12058994/)
- Mahato A et al. 2026, *IEEE Sens Lett*, 10.1109/LSENS.2026.3738782 (MEFD-JTFR) | 3-class | subject-dependent vs LOSO | N vs Y (claimed) | unclear | 98.27% vs 96.63% LOSO (ABS). A drop of only ~1.6 pp under LOSO is atypical | [DOI](https://doi.org/10.1109/LSENS.2026.3738782)
- Lee D-G & Lee S-B 2025, *IEEE TNSRE*, 10.1109/TNSRE.2025.3575840 (Hjorth + LDA/SVM) | AD&FTD/CN, AD/CN, FTD/CN, 3-class | stratified 5-fold on segments with per-subject majority voting (review: Validity 2) | unclear | subject (voting) | 92.5% AD&FTD/CN; 88.6% AD/CN; FTD sens 85.9% / spec 95.5% (ABS); 3-class 90.20% (SEC) | [DOI](https://doi.org/10.1109/TNSRE.2025.3575840)
- Kachare PH et al. 2024, *Cogn Neurodyn*, 10.1007/s11571-024-10153-6 (STEADYNet) | AD-CN, FTD-CN, AD-FTD | 60/20/20 split. The review's Table 1 says "(epoch-level)" but rates it Validity 2, which is internally inconsistent | unclear | epoch | 88.00% / 92.30% / 89.40% (SEC) | [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)

**(c) Epoch-level / random splits or non-nested selection (leaky; Validity 3)**
- Khan W et al. 2025, *Front Med*, 10.3389/fmed.2025.1590201 (TCN + LSTM on modified RBP) | AD-HC, 3-class | 5-fold CV / random epoch split; global min-max normalization | **N** | epoch | AD-HC 99.71–99.74%; 3-class 80.34% (standard RBP 63.03%) (FT) | [PMC12303882](https://pmc.ncbi.nlm.nih.gov/articles/PMC12303882/)
- Hachamnia AH et al. 2025, *J Neurosci Methods*, 10.1016/j.jneumeth.2025.110377 (LightGBM on RBP) | AD-CN, FTD-CN, AD-FTD | Monte Carlo CV with random epoch-level 80/20 splits | **N** | epoch | 95.08% / 99.76% / 94.62% (SEC) | [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)
- Barua PD et al. 2024, *Knowl-Based Syst*, 10.1016/j.knosys.2024.112510 (N-BodyPat + kNN) | AD-CN, 3-class | 10-fold, no subject grouping | **N** | segment | 99.85% / 99.64% (SEC) | same
- Biglari H et al. 2025, *IEEE Access*, 10.1109/ACCESS.2025.3585196 (MST graph features) | AD-CN, 3-class | 10-fold on epochs | **N** | epoch | 100% / 99.07% (SEC) | same
- Latifoğlu F et al. 2025, *Int J Neurosci*, 10.1080/00207454.2025.2529301 (cross-entropy features + ANN) | AD&HC, FTD&HC, AD&FTD, 3-class | 5-fold | **N** | epoch | 98.46% (AUC 99.85) / 98.10% / 96.61%; 3-class 73.86% (ABS) | [DOI](https://doi.org/10.1080/00207454.2025.2529301)
- Acharya MR et al. 2025, *CMPB*, 10.1016/j.cmpb.2025.108652 (EEGConvNeXt) | AD-CN, FTD-CN, AD-FTD, 3-class | 80:20 hold-out on 5-s epochs | **N** | epoch | 96.32% / 98.67% / 98.21% / 95.70% (SEC) | [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)
- Siuly S et al. 2025, *Cogn Comput*, 10.1007/s12559-025-10447-9 (STFT + CNN; lobe analysis) | AD, FTD vs CN | 10-fold on 3-s segments | **N** | segment | whole brain 95.59% AD, 93.14% FTD; parietal 95.72% FTD / 92.25% AD (ABS) | [DOI](https://doi.org/10.1007/s12559-025-10447-9)
- Mostafa MT et al. 2025, *Inteligencia Artificial*, 10.4114/intartif.vol28iss75pp170-185 (RQA + SVM) | AD-CN | LOSO, but the grid search is not nested | **N** (review C2) | unclear | 89.6–98.20% (ABS/SEC) | [DOI](https://doi.org/10.4114/intartif.vol28iss75pp170-185)
- Others logged only via the review (Validity 3): Yang X 2024 (microstates, epoch-level 70/30) 99.22%; Vargas Cruz 2025 (non-nested channel selection) 97%; Jain & Srivastava 2025 (PDNFN, epoch k-fold) 95.9%; Khalfallah 2025 (epoch-level DL split) 99.16%; Xie 2025 (Stockwell-CNN, 10-fold); Chen Z 2024 (ANN SoC, random 85/15) 98.53%; Nguyen Q-T 2025 (cross-dataset microstates) 98.88% — UNVERIFIED (secondary), [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).

### Inferences
- Validation design, not model family, drives the reported numbers. The same pipeline loses ~14 pp (Yıldız: 98.8 → 84.3), ~12 pp (Spider: 90.8 → 78.5 AD-CN), ~28 pp (Ahmadieh: 95.3 → 67.6) or even falls to majority-class level (Balgetir) when splits become subject-wise.
- Within subject-independent designs, single subject-level splits (Validity 2) still give higher and more variable numbers than LOSO/grouped-CV with nested selection.
- A cluster of 2025–2026 papers report subject-wise 3-class accuracy of 93–99% (Jungrungrueang, Akbar ×2, Umair, Aljanabi). This is 25–40 pp above clean nested LOSO (≈ 70%) and foundation-model benchmarks (≈ 55–61% subject-level from scratch). The likely explanations are non-nested tuning or SMOTE, single favourable splits, merging of RS + PS recordings, or reporting errors. None has been independently replicated.

### Gaps
- Full texts were not read for most 2026 abstract-only entries, Sun 2025 (MJANet), DICE-Net, Lee & Lee 2025, or STEADYNet. Their nesting of tuning inside CV is unknown.
- Whether reported metrics are epoch- or subject-level is often not stated (marked "unclear").
- No study reported repeated LOSO with confidence intervals across independent re-runs, apart from the seed-averaged Monte Carlo splits in the Medformer/ADformer/LEAD family.

## Synthesis: best credible subject-independent numbers per task vs leaky numbers

### Takeaway
Credible subject-independent ds004504 numbers are about **AD-CN 83–88%**, **FTD-CN 72–83%**, **AD-FTD 65–78%**, **AD+FTD vs CN ≈ 80%** and **3-class 55–70%**. Epoch-level/leaky numbers sit at 95–100% for the binary tasks and 93–99.6% for 3-class. The gap is roughly **10–15 pp (AD-CN), 15–25 pp (FTD-CN), 20–35 pp (AD-FTD) and 25–45 pp (3-class)**. Majority-class baselines are 55.4% (AD-CN, 36/65), 55.8% (FTD-CN, 29/52), 61.0% (AD-FTD, 36/59) and 40.9% (3-class, 36/88).

### Cited Findings
- **AD-CN (subject-independent, credible):**
  - Leakage-safe nested LOSO, subject-level: 87.69% ACC / 87.55% BAC / AUC 91.20 — [arXiv 2609.22092](https://arxiv.org/html/2609.22092v1).
  - ADformer, subject-level 6:2:2 Monte Carlo: 87.14 ± 5.35% (sample-level 72.59%) — [arXiv 2409.00032](https://arxiv.org/html/2409.00032).
  - MSIRT GroupKFold, subject-level: 86.15% (nested pooled 87.69%) — [PMC13661320](https://pmc.ncbi.nlm.nih.gov/articles/PMC13661320/).
  - Vo 2025 LOSO: ≈ 84.6% subject-level — [PMC12196208](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196208/).
  - DICE-Net LOSO: 83.28% — [DOI](https://doi.org/10.1109/ACCESS.2023.3294618).
  - Dataset benchmark LOSO: RF 77.01%, LightGBM 76.43% — [MDPI](https://www.mdpi.com/2306-5729/8/6/95).
  - Highest Validity-1 claim: Bi-MCGNN 91.25% — [PMC12222718](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222718/).
  - Validity-1 mean 82.11% (n = 13) vs overall mean 90.81% (n = 40) — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
  - **Leaky:** 99.1% (Diagnostics 2021, RF 10-fold, vs 77.07% LOPO) — [PMC8391578](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/). Validity-3 values of 95–100% (e.g., Biglari 100%, Barua 99.85%, Khan 99.74%) — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
- **FTD-CN:**
  - Leakage-safe LOSO 82.69% (BAC 82.23, AUC 86.74) — [arXiv 2609.22092](https://arxiv.org/html/2609.22092v1).
  - Dataset benchmark LOSO 72.43% (LightGBM), 73.12% (MLP) — [MDPI](https://www.mdpi.com/2306-5729/8/6/95).
  - Stefanou LNSO 72.85% — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
  - Mlinarič nested LOSO AUC 71.36% — [PMC12873302](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/).
  - Highest Validity-1 claim 89.37% (Bi-MCGNN).
  - Validity-1 mean 75.18% vs overall 86.53% — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
  - **Leaky:** 98–99.76% (Hachamnia 99.76%, Khan 99.70%, Acharya 98.67%) — same source.
- **AD-FTD:**
  - Leakage-safe LOSO 77.97% (AUC 82.31) — [arXiv 2609.22092](https://arxiv.org/html/2609.22092v1).
  - Mlinarič AUC 65.10% — [PMC12873302](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/).
  - Spider LOSO 52.54% — [DOI](https://doi.org/10.1016/j.pscychresns.2026.112366).
  - Zikereya 60% — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
  - 2021 LOPO best 73% (DT, 20-subject subset) — [PMC8391578](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/).
  - Validity-1 mean 71.44% vs overall 88.97% — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
  - **Leaky:** 94–99.45% (Aljanabi 99.45%, Acharya 98.21%, Ma 96.6% after non-nested selection).
- **AD+FTD vs CN:**
  - Stefanou LNSO 80.69% (F1 74.82) — [PMC11766904](https://pmc.ncbi.nlm.nih.gov/articles/PMC11766904/).
  - Zheng H 2024 LOO 86.36% (feature-selection nesting unclear) — [PMC11202180](https://pmc.ncbi.nlm.nih.gov/articles/PMC11202180/).
  - Validity-1 mean 80.69% vs overall 87.10% — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
  - Leaky: Rostamikia 93.50% (SEC).
- **3-class (AD/FTD/CN):**
  - Leakage-safe LOSO subject-level 70.45% (BAC 70.36) — [arXiv 2609.22092](https://arxiv.org/html/2609.22092v1).
  - Chen 2023 76.01% (Validity 1 per the review, but the full text says ten-fold) — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
  - Jiang 2026 LOSO BA 63.9% — [PMC13204956](https://pmc.ncbi.nlm.nih.gov/articles/PMC13204956/).
  - Sun 2025 63.97% (SEC).
  - ADformer subject-level 61.05% / sample-level 53.21% — [arXiv 2409.00032](https://arxiv.org/html/2409.00032).
  - Medformer sample-level 53.27% — [arXiv 2405.19363v2](https://arxiv.org/html/2405.19363v2).
  - Stefanou 54.28% — [PMC11766904](https://pmc.ncbi.nlm.nih.gov/articles/PMC11766904/).
  - LEAD RS-only subject F1 52.27% — [arXiv 2502.01678](https://arxiv.org/html/2502.01678).
  - Validity-1 mean 69.99% vs overall 87.04% — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).
  - **Subject-dependent/leaky:** Medformer 97.62% — [arXiv 2405.19363v2](https://arxiv.org/html/2405.19363v2); Barua 99.64%, Biglari 99.07% (SEC).
- **Quantified inflation:** "weaker validation protocols were associated with systematic increases of 7–10% points in reported accuracy", R² = 0.52 (AD-CN) and 0.68 (FTD-CN), Kruskal–Wallis H = 23.62 (η² = 0.60) and H = 15.23 (η² = 0.66) — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/). Within-paper gaps:
  - Miltiadous 2021: 99.1 → 77.07 (RF AD/CN) — [PMC8391578](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/).
  - Yıldız 2026: 98.8 → 84.3 — [PMC12984234](https://pmc.ncbi.nlm.nih.gov/articles/PMC12984234/).
  - Medformer: 97.62 → 53.27 — [arXiv](https://arxiv.org/html/2405.19363v2).
  - Spider: 90.83 → 78.46 (AD-CN), 90.87 → 52.54 (AD-FTD) — [DOI](https://doi.org/10.1016/j.pscychresns.2026.112366).
  - Ahmadieh: 95.29 → 67.64 — [DOI](https://doi.org/10.1016/j.compbiomed.2026.112061).
  - Balgetir: 99.74 → majority-class level (67.05%) — [DOI](https://doi.org/10.3390/jcm15218572).
- **Metric level matters inside subject-independent designs:** subject-level majority voting adds ~8–15 pp over epoch/sample level (ADformer AD-CN 72.59 → 87.14; LEAD 81.70 → 94.00; Vo frame sens/spec ~77/70 → subject ~82.5/81.3) — [arXiv 2409.00032](https://arxiv.org/html/2409.00032); [arXiv 2502.01678](https://arxiv.org/html/2502.01678); [PMC12196208](https://pmc.ncbi.nlm.nih.gov/articles/PMC12196208/).

### Inferences
- For a fair comparison with our study, use these anchors under **subject-level, nested LOSO**: AD-CN ≈ 87–88% ACC (AUC ≈ 0.91), FTD-CN ≈ 83%, AD-FTD ≈ 78%, 3-class ≈ 70%. At **epoch level under LOSO**, the dataset authors' AD-CN ≈ 76–83% and FTD-CN ≈ 72–73% are the reference.
  - Numbers above ~92% (binary) or ~80% (3-class) under a claimed subject-wise protocol should be treated as suspect unless tuning, feature selection, SMOTE and normalization are explicitly nested and subject-level aggregation is described.
  - "ADFTD" numbers from LEAD-style RS + PS merges are not comparable to resting-state-only results.
- Report both epoch-level and subject-level metrics, balanced accuracy/F1 alongside accuracy (class imbalance), and the majority-class baseline.

### Gaps
- No independent re-implementation of the high-claiming subject-wise papers exists, so the outlier explanations above remain inferences.
- The RG seed paper remains unidentified.
- There is no consensus external validation set. The scoping review notes that "even rigorous internal subject-level validation (e.g., LOSO) does not guarantee transportability to independent clinical cohorts" — [PMC13184051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/).

### BibTeX (metadata from Semantic Scholar/CrossRef; S2 author-name normalisations kept, e.g., "Yi-He Wang" = Yihe Wang)

```bibtex
% --- Fully extracted studies (Records 1–20) and secondary review ---
@article{Miltiadous2021diagnostics,
  author = {Andreas Miltiadous and Katerina D. Tzimourta and Nikolaos Giannakeas and Markos G. Tsipouras and Theodora Afrantou and Panagiotis Ioannidis and Alexandros T. Tzallas},
  title = {{Alzheimer’s Disease and Frontotemporal Dementia: A Robust Classification Method of EEG Signals and a Comparison of Validation Methods}},
  journal = {Diagnostics},
  year = {2021},
  doi = {10.3390/diagnostics11081437}
}  % metadata: CrossRef

@article{Miltiadous2023data,
  author = {Andreas Miltiadous and Katerina D. Tzimourta and Theodora Afrantou and P. Ioannidis and N. Grigoriadis and D. Tsalikakis and P. Angelidis and M. Tsipouras and E. Glavas and N. Giannakeas and A. Tzallas},
  title = {{A Dataset of Scalp EEG Recordings of Alzheimer's Disease, Frontotemporal Dementia and Healthy Subjects from Routine EEG}},
  journal = {Data},
  year = {2023},
  doi = {10.3390/data8060095}
}  % metadata: Semantic Scholar

@article{Miltiadous2023dicenet,
  author = {Andreas Miltiadous and Emmanouil Gionanidis and Katerina D. Tzimourta and N. Giannakeas and A. Tzallas},
  title = {{DICE-Net: A Novel Convolution-Transformer Architecture for Alzheimer Detection in EEG Signals}},
  journal = {IEEE Access},
  year = {2023},
  doi = {10.1109/ACCESS.2023.3294618}
}  % metadata: Semantic Scholar

@article{Ntetska2025,
  author = {Aimilia Ntetska and Andreas Miltiadous and M. Tsipouras and Katerina D. Tzimourta and Theodora Afrantou and P. Ioannidis and D. Tsalikakis and K. Sakkas and Emmanouil D. Oikonomou and N. Grigoriadis and P. Angelidis and N. Giannakeas and A. Tzallas},
  title = {{A Complementary Dataset of Scalp EEG Recordings Featuring Participants with Alzheimer's Disease, Frontotemporal Dementia, and Healthy Controls, Obtained from Photostimulation EEG}},
  journal = {Data},
  year = {2025},
  doi = {10.3390/data10050064}
}  % metadata: Semantic Scholar

@article{Stefanou2025,
  author = {K. Stefanou and Katerina D. Tzimourta and C. Bellos and Georgios Stergios and Konstantinos Markoglou and Emmanouil Gionanidis and M. Tsipouras and N. Giannakeas and A. Tzallas and Andreas Miltiadous},
  title = {{A Novel CNN-Based Framework for Alzheimer’s Disease Detection Using EEG Spectrogram Representations}},
  journal = {Journal of Personalized Medicine},
  year = {2025},
  doi = {10.3390/jpm15010027}
}  % metadata: Semantic Scholar

@inproceedings{Miltiadous2023cbms,
  author = {Andreas Miltiadous and Katerina D. Tzimourta and Vasileios Aspiotis and Theodora Afrantou and M. Tsipouras and N. Giannakeas and E. Glavas and A. Tzallas},
  title = {{Enhanced Alzheimer's disease and Frontotemporal Dementia EEG Detection: Combining lightGBM Gradient Boosting with Complexity Features}},
  booktitle = {2023 IEEE 36th International Symposium on Computer-Based Medical Systems (CBMS)},
  year = {2023},
  doi = {10.1109/CBMS58004.2023.00335}
}  % metadata: Semantic Scholar

@inproceedings{Miltiadous2025cbms,
  author = {Andreas Miltiadous and K. Sakkas and Emmanouil D. Oikonomou and Aimilia Ntetska and N. Giannakeas and A. Tzallas},
  title = {{Neurodegenerative Disease Classification with EEG: A Deep Learning Approach for Dementia Diagnosis}},
  booktitle = {2025 IEEE 38th International Symposium on Computer-Based Medical Systems (CBMS)},
  year = {2025},
  doi = {10.1109/CBMS65348.2025.00160}
}  % metadata: Semantic Scholar

@article{Miltiadous2026ahepareview,
  author = {Andreas Miltiadous and Aimilia Ntetska and Vasileios Aspiotis and Efthalia Moustakli and M. Tsipouras and A. Tzallas and N. Giannakeas and E. Glavas and P. Angelidis and Katerina D. Tzimourta},
  title = {{The AHEPA EEG benchmark: setting the standard for machine learning in dementia diagnosis, a scoping review}},
  journal = {Cognitive Neurodynamics},
  year = {2026},
  doi = {10.1007/s11571-026-10464-w}
}  % metadata: Semantic Scholar

@inproceedings{Wang2024medformer,
  author = {Yi-He Wang and Nan Huang and Tai-Da Li and Yujun Yan and Xiang Zhang},
  title = {{Medformer: A Multi-Granularity Patching Transformer for Medical Time-Series Classification}},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year = {2024},
  doi = {10.48550/arXiv.2405.19363}
}  % metadata: Semantic Scholar

@article{Wang2026adformer,
  author = {Yi-He Wang and N. Mammone and Darina Petrovsky and A. Tzallas and F. Morabito and Xiang Zhang},
  title = {{ADformer: A Multi-Granularity Spatial-Temporal Transformer for EEG-Based Alzheimer Detection}},
  journal = {IEEE Journal of Biomedical and Health Informatics},
  year = {2026},
  note = {arXiv:2409.00032 (2024)},
  doi = {10.1109/JBHI.2026.3757614}
}  % metadata: Semantic Scholar

@article{Wang2025lead,
  author = {Yi-He Wang and Nan Huang and N. Mammone and M. Cecchi and Xiang Zhang},
  title = {{LEAD: An EEG Foundation Model for Alzheimer's Disease Detection}},
  journal = {Transactions on Machine Learning Research},
  note = {arXiv:2502.01678},
  year = {2025},
  doi = {10.48550/arXiv.2502.01678}
}  % metadata: Semantic Scholar

@article{ZhengXW2023,
  author = {Xiao-Wei Zheng and Bo-Zhi Wang and Hao Liu and Wen-Can Wu and Jiamin Sun and Wei Fang and Rundong Jiang and Ya-Jie Hu and Cheng Jin and Xin Wei and Steve Shyh-Ching Chen},
  title = {{Diagnosis of Alzheimer’s disease via resting-state EEG: integration of spectrum, complexity, and synchronization signal features}},
  journal = {Frontiers in Aging Neuroscience},
  year = {2023},
  doi = {10.3389/fnagi.2023.1288295}
}  % metadata: Semantic Scholar

@article{Zhang2025,
  author = {Denghui Zhang and Chenxuan Zhu},
  title = {{A dual path graph neural network framework for dementia diagnosis}},
  journal = {Scientific Reports},
  year = {2025},
  doi = {10.1038/s41598-025-06519-3}
}  % metadata: Semantic Scholar

@article{Vo2025,
  author = {Tuan Vo and Ali K. Ibrahim and Han-Qi Zhuang},
  title = {{A Multimodal Multi-Stage Deep Learning Model for the Diagnosis of Alzheimer’s Disease Using EEG Measurements}},
  journal = {Neurology International},
  year = {2025},
  doi = {10.3390/neurolint17060091}
}  % metadata: Semantic Scholar

@article{Mlinaric2026,
  author = {Tjaša Mlinarič and Arne Van Den Kerchove and Zoe I. Barinaga and M. Van Hulle},
  title = {{EEG-based classification of alzheimer’s disease and frontotemporal dementia using functional connectivity}},
  journal = {Scientific Reports},
  year = {2026},
  doi = {10.1038/s41598-026-35316-9}
}  % metadata: Semantic Scholar

@misc{Wang2026leakagesafe,
  author = {Maggie Haitian Wang and Chamara Madarasingha and Redowan Mahmud and Aneesh Krishna and Ryu Takechi},
  title = {{Leakage-Safe Empirical Benchmarking of EEG-Based Machine Learning Pipelines for Dementia Classification}},
  howpublished = {arXiv preprint arXiv:2609.22092},
  year = {2026},
  doi = {10.48550/arXiv.2609.22092}
}  % metadata: Semantic Scholar

@article{Yildiz2026,
  author = {Abdulnasır Yıldız and Hasan Zan},
  title = {{Deep Learning-Based Alzheimer’s Disease Detection from Multi-Channel EEG Using Fused Time–Frequency Image Grids}},
  journal = {Diagnostics},
  year = {2026},
  doi = {10.3390/diagnostics16050746}
}  % metadata: Semantic Scholar

@article{Lal2024,
  author = {Utkarsh Lal and Arjun Vinayak Chikkankod and Longo Luca},
  title = {{A Comparative Study on Feature Extraction Techniques for the Discrimination of Frontotemporal Dementia and Alzheimer’s Disease with Electroencephalography in Resting-State Adults}},
  journal = {Brain Sciences},
  year = {2024},
  doi = {10.3390/brainsci14040335}
}  % metadata: Semantic Scholar

@article{Ma2024,
  author = {Yuan Ma and J. K. S. Bland and Tsutomu Fujinami},
  title = {{Classification of Alzheimer’s Disease and Frontotemporal Dementia Using Electroencephalography to Quantify Communication between Electrode Pairs}},
  journal = {Diagnostics},
  year = {2024},
  doi = {10.3390/diagnostics14192189}
}  % metadata: Semantic Scholar

@article{Jiang2026,
  author = {Lei Jiang and Ying-Na Chen and Yan He and Jiarui Liang and Xuan Zhao and Xiu-Yan Guo},
  title = {{A Two-Stage EEG Microstate Fusion Framework for Dementia Screening and Alzheimer’s Disease/Frontotemporal Dementia Differentiation}},
  journal = {Biosensors},
  year = {2026},
  doi = {10.3390/bios16050258}
}  % metadata: Semantic Scholar

@article{ZhengH2024,
  author = {Huang Zheng and Xingliang Xiong and Xue-Jun Zhang},
  title = {{Multi-Threshold Recurrence Rate Plot: A Novel Methodology for EEG Analysis in Alzheimer’s Disease and Frontotemporal Dementia}},
  journal = {Brain Sciences},
  year = {2024},
  doi = {10.3390/brainsci14060565}
}  % metadata: Semantic Scholar

@article{Ajra2023,
  author = {Zaineb Ajra and Bin-Bin Xu and G. Dray and J. Montmain and S. Perrey},
  title = {{Using shallow neural networks with functional connectivity from EEG signals for early diagnosis of Alzheimer's and frontotemporal dementia}},
  journal = {Frontiers in Neurology},
  year = {2023},
  doi = {10.3389/fneur.2023.1270405}
}  % metadata: Semantic Scholar

@article{Jungrungrueang2025,
  author = {Thawirasm Jungrungrueang and Sawrawit Chairat and Kasidach Rasitanon and Praopim Limsakul and K. Charupanit},
  title = {{Translational approach for dementia subtype classification using convolutional neural network based on EEG connectome dynamics}},
  journal = {Scientific Reports},
  year = {2025},
  doi = {10.1038/s41598-025-02018-7}
}  % metadata: Semantic Scholar

% --- Compact-log studies ---
@article{Chen2023,
  author = {Yong-Lin Chen and Hua-Bin Wang and Dai-lei Zhang and Lu Zhang and Liang Tao},
  title = {{Multi-feature fusion learning for Alzheimer's disease prediction using EEG signals in resting state}},
  journal = {Frontiers in Neuroscience},
  year = {2023},
  doi = {10.3389/fnins.2023.1272834}
}  % metadata: S2

@article{Falaschetti2024,
  author = {L. Falaschetti and Giorgio Biagetti and M. Alessandrini and C. Turchetti and S. Luzzi and P. Crippa},
  title = {{Multi-Class Detection of Neurodegenerative Diseases from EEG Signals Using Lightweight LSTM Neural Networks}},
  journal = {Sensors},
  year = {2024},
  doi = {10.3390/s24206721}
}  % metadata: S2

@article{Akbar2025,
  author = {Frnaz Akbar and Y. Alkhrijah and Syed Muhammad Usman and S. Khalid and Imran Ihsan and Mohamad A. Alawad},
  title = {{NeuroFusionNet: a hybrid EEG feature fusion framework for accurate and explainable Alzheimer’s Disease detection}},
  journal = {Scientific Reports},
  year = {2025},
  doi = {10.1038/s41598-025-28070-x}
}  % metadata: S2

@article{Akbar2026,
  author = {Frnaz Akbar and Y. Alkhrijah and Syed Muhammad Usman and S. Khalid and Imran Ihsan and Mohamad A. Alawad},
  title = {{A deep-SVM hybrid framework with enhanced EEG feature engineering and SHAP-based explainability for Alzheimer’s classification}},
  journal = {Scientific Reports},
  year = {2026},
  doi = {10.1038/s41598-026-43431-w}
}  % metadata: S2

@article{Umair2025,
  author = {M. Umair and Muhammad Shahbaz Khan and M. Hanif and Wad Ghaban and I. Nafea and Sultan Noman Qasem and Faisal Saeed},
  title = {{Privacy–preserving dementia classification from EEG via hybrid–fusion EEGNetv4 and federated learning}},
  journal = {Frontiers Comput. Neurosci.},
  year = {2025},
  doi = {10.3389/fncom.2025.1617883}
}  % metadata: S2

@article{Khan2025,
  author = {Waqar Khan and Muhammad Shahbaz Khan and Sultan Noman Qasem and Wad Ghaban and Faisal Saeed and M. Hanif and Jawad Ahmad},
  title = {{An explainable and efficient deep learning framework for EEG-based diagnosis of Alzheimer's disease and frontotemporal dementia}},
  journal = {Frontiers in Medicine},
  year = {2025},
  doi = {10.3389/fmed.2025.1590201}
}  % metadata: S2

@article{Xu2025,
  author = {Qingjie Xu and Libing An and Hai-Qiang Yang and K. Hong},
  title = {{A multi-graph convolutional network method for Alzheimer’s disease diagnosis based on multi-frequency EEG data with dual-mode connectivity}},
  journal = {Frontiers in Neuroscience},
  year = {2025},
  doi = {10.3389/fnins.2025.1555657}
}  % metadata: S2

@article{Aljanabi2025,
  author = {Ehssan Aljanabi and İlker Türker},
  title = {{Connectogram-COH: A Coherence-Based Time-Graph Representation for EEG-Based Alzheimer’s Disease Detection}},
  journal = {Diagnostics},
  year = {2025},
  doi = {10.3390/diagnostics15111441}
}  % metadata: S2

@article{Nayana2025,
  author = {B. R. Nayana and M. Pavithra and S. Chaitra and T. N. Bhuvana Mohini and Thompson Stephan and Vijay Mohan and Neha Agarwal},
  title = {{EEG-based neurodegenerative disease diagnosis: comparative analysis of conventional methods and deep learning models}},
  journal = {Scientific Reports},
  year = {2025},
  doi = {10.1038/s41598-025-00292-z}
}  % metadata: S2

@article{Saeed2026,
  author = {Fahman Saeed and S. Aldera},
  title = {{Explainable EEG-based machine learning for early diagnosis of Alzheimer’s disease and frontotemporal dementia}},
  journal = {Scientific Reports},
  year = {2026},
  doi = {10.1038/s41598-026-57069-1}
}  % metadata: S2

@article{Shen2026,
  author = {Lang Shen and Wei Tong and Ye Zhao and Bi-Chen Wu and Peng Zhang and Jing Kan},
  title = {{Explainable machine learning for Alzheimer's disease characterization using small-sample EEG data}},
  journal = {Frontiers in Aging Neuroscience},
  year = {2026},
  doi = {10.3389/fnagi.2026.1900857}
}  % metadata: S2

@article{Zhang2026,
  author = {Peng Zhang and Wei Tong and Li-Jun Jiang and Jing Kan and Wen-Jie Zeng and Bi-Chen Wu and Hai-Sheng Zhang},
  title = {{Electroencephalography-based Alzheimer's disease detection using multi-scale information retention transform: a subject-level comparison of machine learning classifiers}},
  journal = {Frontiers in Neurology},
  year = {2026},
  doi = {10.3389/fneur.2026.1869211}
}  % metadata: S2

@article{Zolfaghari2026,
  author = {Sepideh Zolfaghari and Elnaz Gholizadeh and Farnaz Garehdaghi},
  title = {{Integrating attractor dynamics and connectivity features for EEG-based dementia classification}},
  journal = {Scientific Reports},
  year = {2026},
  doi = {10.1038/s41598-026-41745-3}
}  % metadata: S2

@article{Higashionna2026,
  author = {Kylie K. Higashionna and Jasmine M. Meissner and Katy Tarrit},
  title = {{Agentic EEG Pipeline Synthesis Using Large Language Models and the Model Context Protocol}},
  journal = {Sensors},
  year = {2026},
  doi = {10.3390/s26206472}
}  % metadata: S2

@article{Cai2026,
  author = {Gui-Yuan Cai and Yu Shi and Jun-Qin Ma and Xuefei Zhang and Wen Wu},
  title = {{Multi-dimensional EEG analysis reveals distinct neurophysiological patterns in Alzheimer’s and frontotemporal dementia}},
  journal = {Journal of NeuroEngineering and Rehabilitation},
  year = {2026},
  doi = {10.1186/s12984-026-01897-9}
}  % metadata: S2

@article{Kang2025,
  author = {Jacob Kang and Hunseok Kang and Jonghyun Seo},
  title = {{CNN-based framework for Alzheimer's disease detection from EEG via dynamic mode decomposition}},
  journal = {Frontiers Neuroinformatics},
  year = {2025},
  doi = {10.3389/fninf.2025.1706099}
}  % metadata: S2

@article{Balgetir2026,
  author = {F. Balgetir and P. Barua and Jun Shen and P. Narasimhan and Smitha Shivshankar and M. Kutlu Sengul and I. Tasci and Burak Taşcı and M. Bayğın and T. Tuncer and M. Kobayashi},
  title = {{Self-Organized Explainable Symbolic EEG Feature Engineering Using Directed Lobish and Previous-Next Pattern: A Proof-of-Concept Study on Dementia Classification}},
  journal = {Journal of Clinical Medicine},
  year = {2026},
  doi = {10.3390/jcm15218572}
}  % metadata: S2

@article{Akbari2026,
  author = {Hesam Akbari and M. Sadiq and Hamed Shamsi and Kuldeep Singh and Mahdieh Ghazvini and S. Siuly and Mutlu Mete},
  title = {{Spider Pattern: An adaptive EEG feature extraction method for Alzheimer's disease and frontotemporal dementia classification.}},
  journal = {Psychiatry research. Neuroimaging},
  year = {2026},
  doi = {10.1016/j.pscychresns.2026.112366}
}  % metadata: S2

@article{Ahmadieh2026,
  author = {Hajar Ahmadieh and A. Tehrani Yazdi},
  title = {{Hybrid framework utilizing interval Type-2 fuzzy entropy and ScaleDual-CNN for differential diagnosis of dementia using rest-state EEG signals.}},
  journal = {Computers in Biology and Medicine},
  year = {2026},
  doi = {10.1016/j.compbiomed.2026.112061}
}  % metadata: S2

@article{Masry2026,
  author = {Bahaa Masry and Anas Shahin and George Karraz},
  title = {{Montage-agnostic federated learning for privacy-preserving Alzheimer’s disease classification from heterogeneous multi-site EEG}},
  journal = {Scientific Reports},
  year = {2026},
  doi = {10.1038/s41598-026-65986-4}
}  % metadata: S2

@article{Radwan2026,
  author = {Mohamed Radwan and P. Lind and A. Yazidi},
  title = {{Frequency-Resolved Connectivity Graphs for EEG-Based Classification of Alzheimer and Frontotemporal Dementia}},
  journal = {bioRxiv},
  year = {2026},
  doi = {10.64898/2026.10.16.759776}
}  % metadata: S2

@article{Mahato2026,
  author = {Ashok Mahato and R. B. Pachori},
  title = {{MEFD-JTFR-Based Classification of Alzheimer’s Disease, Frontotemporal Dementia, and Healthy Controls From EEG}},
  journal = {IEEE Sensors Letters},
  year = {2026},
  doi = {10.1109/LSENS.2026.3738782}
}  % metadata: S2

@article{Malhotra2026,
  author = {Suryansh Malhotra and Jyoti Yadav},
  title = {{Multi-Scale Fractal Analysis and Bidirectional Temporal Graph Networks for Alzheimer's and Frontotemporal Dementia Detection Using Electroencephalography}},
  journal = {2026 IEEE 39th International Symposium on Computer-Based Medical Systems (CBMS)},
  year = {2026},
  doi = {10.1109/CBMS69103.2026.00145}
}  % metadata: S2

@article{Sharma2026,
  author = {Diksha Sharma and A. Sarkar},
  title = {{Alzheimer detection using multivariate decomposition of EEG signals and BDEO feature selection: with lobe-wise and overall feature analysis.}},
  journal = {Computer Methods in Biomechanics and Biomedical Engineering},
  year = {2026},
  doi = {10.1080/10255842.2026.2681796}
}  % metadata: S2

@article{Lee2025,
  author = {Dong-Geun Lee and Seung-Bo Lee},
  title = {{Diagnosis of Alzheimer’s Disease and Frontotemporal Dementia From Electroencephalography Signals}},
  journal = {IEEE transactions on neural systems and rehabilitation engineering},
  year = {2025},
  doi = {10.1109/TNSRE.2025.3575840}
}  % metadata: S2

@article{Ayanbek2025,
  author = {Shynara Ayanbek and Abzal Issayev and A. Kartbayev},
  title = {{Emotion-Aware EEG Analysis for Alzheimer’s Disease Detection Using Boosting and Deep Learning}},
  journal = {International Journal of Advanced Computer Science and Applications},
  year = {2025},
  doi = {10.14569/ijacsa.2025.0160590}
}  % metadata: S2

@article{Zandbagleh2024,
  author = {Ahmad Zandbagleh and Andreas Miltiadous and S. Sanei and H. Azami},
  title = {{Beta-to-Theta Entropy Ratio of EEG in Aging, Frontotemporal Dementia, and Alzheimer's Dementia.}},
  journal = {The American journal of geriatric psychiatry},
  year = {2024},
  doi = {10.1016/j.jagp.2024.06.009}
}  % metadata: S2

@article{Zikereya2024,
  author = {Talifu Zikereya and Yuchen Lin and Zhi-Zhen Zhang and I. Taguas and Kaixuan Shi and Chuan-Liang Han},
  title = {{Different oscillatory mechanisms of dementia-related diseases with cognitive impairment in closed-eye state}},
  journal = {NeuroImage},
  year = {2024},
  doi = {10.1016/j.neuroimage.2024.120945}
}  % metadata: S2

@article{Dharia2026,
  author = {Shyamal Y. Dharia and Qian Liu and Stephen D. Smith and Camilo E. Valderrama},
  title = {{Dual-Transformer Cross-Attention Framework for Alzheimer's disease detection via dPTE-Guided EEG channel selection and multi-modal integration}},
  journal = {Biomedical Signal Processing and Control},
  year = {2026},
  doi = {10.1016/j.bspc.2025.108390}
}  % metadata: S2

@article{Rahman2025,
  author = {Raiyan Rahman and A. K. al Azad and S. Momen},
  title = {{MGFormer: A lightweight multi-granular transformer for subject-independent Alzheimer's classification}},
  journal = {Biomedical Signal Processing and Control},
  year = {2025},
  doi = {10.1016/j.bspc.2025.108230}
}  % metadata: S2

@article{Kachare2024,
  author = {P. Kachare and Sandeep B. Sangle and D. Puri and M. Khubrani and Ibrahim AlShourbaji},
  title = {{STEADYNet: Spatiotemporal EEG analysis for dementia detection using convolutional neural network}},
  journal = {Cognitive Neurodynamics},
  year = {2024},
  doi = {10.1007/s11571-024-10153-6}
}  % metadata: S2

@article{Hachamnia2025,
  author = {Amir Hossein Hachamnia and A. Mehri and Maryam Jamaati},
  title = {{Integrating neuroscience and artificial intelligence: EEG analysis using ensemble learning for diagnosis Alzheimer's disease and frontotemporal dementia.}},
  journal = {Journal of Neuroscience Methods},
  year = {2025},
  doi = {10.1016/j.jneumeth.2025.110377}
}  % metadata: S2

@article{Barua2024,
  author = {P. Barua and T. Tuncer and M. Bayğın and M. Kutlu Sengul and U. R. Acharya},
  title = {{N-BodyPat: Investigation on the dementia and Alzheimer's disorder detection using EEG signals}},
  journal = {Knowledge-Based Systems},
  year = {2024},
  doi = {10.1016/j.knosys.2024.112510}
}  % metadata: S2

@article{Latifoglu2025,
  author = {F. Latifoğlu and Fırat Orhanbulucu and Murugappan Murugappan and Sümeyye Nur Gürbüz and Burçin Çayır and Fatma Zehra Avcı},
  title = {{EEG signal analysis for the classification of Alzheimer’s and frontotemporal dementia: a novel approach using artificial neural networks and cross-entropy techniques}},
  journal = {International Journal of Neuroscience},
  year = {2025},
  doi = {10.1080/00207454.2025.2529301}
}  % metadata: S2

@article{Acharya2025,
  author = {Madhav R. Acharya and R. Deo and P. Barua and Aruna Devi and Xiao-Hui Tao},
  title = {{EEGConvNeXt: A novel convolutional neural network model for automated detection of Alzheimer's Disease and Frontotemporal Dementia using EEG signals}},
  journal = {Comput. Methods Programs Biomed.},
  year = {2025},
  doi = {10.1016/j.cmpb.2025.108652}
}  % metadata: S2

@article{Siuly2025,
  author = {S. Siuly and Md. Nurul Ahad Tawhid and Yan Li and Rajendra Acharya and M. Sadiq and Hua Wang},
  title = {{Investigating Brain Lobe Biomarkers to Enhance Dementia Detection Using EEG Data}},
  journal = {Cognitive Computation},
  year = {2025},
  doi = {10.1007/s12559-025-10447-9}
}  % metadata: S2

@article{Talaat2025,
  author = {Mennato-allah Talaat and M. Awadalla and Lamiaa Abdel-Hamid},
  title = {{Recurrence Quantification Analysis (RQA) Features vs. Traditional EEG Features for Alzheimer's Disease Diagnosis}},
  journal = {Inteligencia Artif.},
  year = {2025},
  doi = {10.4114/intartif.vol28iss75pp170-185}
}  % metadata: S2

@article{Biglari2025,
  author = {Hadis Biglari and R. Boostani and M. Yazdi and S. Sanei},
  title = {{A New Minimum Spanning Tree-Based Analysis of EEG and MEG With Application to Classification of Alzheimer’s Disease}},
  journal = {IEEE Access},
  year = {2025},
  doi = {10.1109/ACCESS.2025.3585196}
}  % metadata: S2

@article{Huang2024,
  author = {Nan Huang and Hai-Shuai Wang and Zihuai He and M. Zitnik and Xiang Zhang},
  title = {{Repurposing Foundation Model for Generalizable Medical Time Series Classification}},
  journal = {International Conference on Learning Representations},
  year = {2024},
  doi = {10.48550/arXiv.2410.03794}
}  % metadata: S2

```
