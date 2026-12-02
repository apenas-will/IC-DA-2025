# EEG-based classical ML and deep learning for AD / MCI / FTD (datasets other than ds004504) and evaluation pitfalls

Scope note: OpenNeuro ds004504 (Miltiadous et al., AHEPA Thessaloniki) is covered by another researcher. Two of the five user-provided seeds turned out to use ds004504. They are still fully extracted below and marked **[ds004504]**. Miltiadous et al. 2021 used an earlier 28-subject cohort from the same hospital (AHEPA). It is marked **[AHEPA precursor cohort]** because its subjects may overlap with ds004504.

Conventions: "UNVERIFIED (abstract only)" means the number comes from an abstract or a search-engine abstract snippet. "UNVERIFIED (secondary)" means the number was reported by another paper, a README or a search summary, not read in the primary full text. All other numbers were read in the full text (PMC/NCBI XML, publisher HTML or arXiv page), and their table or section is given.

## PRISMA-inspired search log

| # | Date (2026-12-01) | Engine / API | Search string / identifier | Records returned | Screened | Included | Excluded (reason) |
|---|---|---|---|---|---|---|---|
| 1 | | Crossref REST `works?filter=alternative-id:S1746809420304523` | PII of seed 3 | 1 | 1 | 1 (Safi & Safi 2021) | 0 |
| 2 | | Semantic Scholar Graph API, DOI lookup | 10.3233/ADR-230159; 10.1038/s41598-023-32664-8; 10.1016/j.bspc.2020.102338; 10.3389/fnins.2024.1373515; 10.1016/j.patter.2023.100804; 10.1016/j.neuroimage.2017.06.061; 10.1088/1741-2552/ab260c; 10.3389/fnagi.2018.00382; 10.1088/1741-2552/ac38fc | 8 resolved, 1 empty | 9 | 7 | 2 (10.3389/fnagi.2018.00382 resolved to a mouse study, a wrong DOI guess; 10.1088/1741-2552/ac38fc had no record) |
| 3 | | Publisher HTML (WebFetch) | nature.com s41598-023-32664-8; mdpi.com 1648-9144/59/12/2155; frontiersin.org fnagi.2023.1288295 | 3 | 3 | 2 directly (MDPI, Frontiers) | nature.com redirected to a login page, so PMC10199940 was used instead |
| 4 | | PMC HTML / Europe PMC REST / NCBI E-utilities efetch (db=pmc) | PMC10199940, PMC11380315, PMC11099244, PMC13484356, PMC6200063, PMC9912534, PMC8391578 | 7 | 7 | 7 | PMC HTML for PMC11380315 returned a reCAPTCHA page and Europe PMC returned HTTP 500, so NCBI efetch XML was used. PMC11056685 (a wrong ID guess, a chemistry paper) was excluded. |
| 5 | | WebSearch | `Safi Safi 2021 Hjorth parameters Alzheimer EEG accuracy KNN SVM dataset subjects` | 10 | 10 | 1 (abstract-level data for Safi 2021) | 9 (duplicates, aggregators, unrelated) |
| 6 | | WebSearch | `Modir 2023 systematic review machine learning EEG Alzheimer's disease diagnosis` | 10 | 10 | 2 (Aviles 2024; Modir 2023, metadata only) | 8 (IJCDS review not retrieved; duplicate seed 5; unrelated 2025 papers) |
| 7 | | WebSearch | `CAUEEG Kim 2023 deep learning dementia EEG benchmark accuracy` | 10 | 10 | 3 (Kim 2023; CAUEEG GitHub README; Zare 2026 arXiv) | 7 (ds004504-only preprint arXiv 2609.22092 kept only as a flagged note; others off-topic) |
| 8 | | WebSearch (extended) | `multicenter EEG dementia classification leave-one-site-out generalization 2025` | 9 | 9 | 2 (multicenter LOCO study PMC13484356; Masry 2026 Sci Rep, snippet only) | 7 (medRxiv 2025.09.10.25334048 returned HTTP 403; MDPI survey not retrieved; arXiv 2410.03057 not on dementia; duplicates) |
| 9 | | WebSearch | `Riemannian covariance tangent space EEG Alzheimer's disease MCI classification` | 10 | 10 | 1 (Fruehwirt 2017, pre-2018, labelled foundational) | 9 (BCI-only Riemannian papers) |
| 10 | | Semantic Scholar search API (10 title queries) | review titles, CAUEEG, montage-agnostic FL, Lemm 2011, Fruehwirt | 2 answered, 8 HTTP 429 | 2 | 2 | 8 queries failed on the rate limit and were redone through PubMed (row 11) |
| 11 | | PubMed E-utilities esearch+efetch | `Perez-Valero[Author] AND EEG AND Alzheimer review` (1 hit); `Cassani R[Author] AND Systematic Review Resting-State EEG Alzheimer` (1); `Tzimourta KD[Author] AND systematic review resting-state EEG Alzheimer machine learning` (1); `Modir A[Author] AND EEG biomarkers Alzheimer` (0); `Rossini PM[Author] AND Early diagnosis ... advanced EEG signal analysis` (1); `Ieracitano C[Author] AND machine learning EEG MCI Alzheimer` (2); `Gaubert S[Author] AND EEG evidence of compensatory mechanisms preclinical Alzheimer` (1); `Kim MJ[Author] AND CAUEEG` (1); `Lemm S[Author] AND Introduction to machine learning for brain imaging` (1); `Montage-agnostic federated learning EEG Alzheimer` (0) | 10 | 10 | 8 | 2 (Mammone 2018, longitudinal connectivity with no classifier performance, off-scope; Gaubert 2019, preclinical amyloid cohort with no diagnostic classifier figures in the abstract, cited only as context) |
| 12 | | arXiv abstract pages | 2609.22092; 2607.24519; 1706.07581; 1901.05498 | 4 | 4 | 3 | 1 (2609.22092 uses only ds004504; mentioned once as a flagged note) |
| 13 | | WebSearch | `Jiao 2023 Alzheimer's Research Therapy EEG neural biomarker diagnosis MCI AD machine learning 890 participants validation` | 10 | 10 | 1 (Jiao 2023, full text via PMC9912534) | 9 (other topics/duplicates) |
| 14 | | WebSearch (extended) | `"Hjorth parameters" Safi 2021 Alzheimer EEG "97.64" subjects mild AD healthy dataset recorded` | 10 | 10 | 2 (Miltiadous 2021 PMC8391578; Safi numbers from secondary sources) | 8 |
| 15 | | WebSearch | `Riemannian geometry EEG dementia Alzheimer classification pyriemann covariance 2022 2023 2024` | 10 | 10 | 0 new | 10 (no 2018–2026 dementia-specific Riemannian classifier found; Rutkowski 2018 arXiv is preliminary and task-load based, noted only) |
| 16 | | WebSearch | `CAUEEG dataset 1155 subjects normal MCI dementia split train validation test subject-wise crop 10 s` | 10 | 10 | 0 new (CAUEEG counts and split taken as secondary) | 10 |
| 17 | | GitHub (WebFetch) | github.com/ipis-mjkim/caueeg-ceednet | 1 | 1 | 1 | 0 |
| 18 | | MDPI (WebFetch) | mdpi.com/2673-4117/5/3/78 (Aviles 2024) | 1 | 1 | 1 | 0 |
| 19 | | Frontiers (WebFetch) | frontiersin.org fnagi.2021.718626 (guessed Perez-Valero URL) | 404 | 0 | 0 | wrong URL; the paper is actually J Alzheimers Dis (row 11) |
| 20 | | Crossref REST DOI lookup | 10.1038/s41598-026-65986-4; 10.1016/j.measurement.2023.113274 | 2 | 2 | 2 (metadata only; Crossref holds no abstract) | 0 |

Rows 21–25 are in the "Log addendum" at the end of the file, below the synthesis, along with the final totals.

Section map: KQ1 = seed papers; KQ2 = leakage evidence; KQ3 = systematic reviews; KQ4 = multi-site/external validation; KQ5 = classical pipelines incl. Riemannian; then BibTeX and the Synthesis (credible range, inflation magnitude, reporting practices).

---

## KQ1. Seed papers (five user-provided): full extraction

### Takeaway
Of the five seeds, two use ds004504 (Chang & Chang 2023; Zheng et al. 2023) and one is a qualitative systematic review (Ehteshamzad 2024) with no pooled metrics. Two are primary studies on other data: Vicchietti 2023 (Florida/Duke public set, 80 AD vs 12 HC) and Safi & Safi 2021 (35 HC, 31 mild AD, 20 moderate AD). Every seed with a classifier reports 88–100% accuracy. Each also shows at least one recognised optimism source: per-subject feature or channel selection on the full data, unclear subject-wise splitting, epoch-level metrics, or k-fold on epochs. The one seed whose LOSO figure surfaced (Safi 2021) falls from 97.64% (k-fold) to 81.08% (LOSO), but that LOSO figure is UNVERIFIED (secondary).

### Cited Findings (structured records)

#### Record S1: Vicchietti et al. 2023 (Sci Rep), not ds004504
- **citation:** Vicchietti ML, Ramos FM, Betting LE, Campanharo ASLO (2023). Computational methods of EEG signals analysis for Alzheimer's disease classification. *Scientific Reports* 13:8184. doi:10.1038/s41598-023-32664-8. PMCID PMC10199940 — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/)
- **dataset(s):** EEG database supplied by Florida State University researchers (Dr. Dennis Duke). Public (OSF osf.io/2v5md). 19 channels, 10–20 system, 128 Hz, 8-s segments — [PMC full text, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/)
- **n per class:** AD 80 and HC 12 per eye condition (eyes open: groups A=HC, C=AD; eyes closed: B=HC, D=AD). The abstract's "160 AD / 24 HC" appears to count both conditions, and the paper does not say whether the same people appear in both — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/)
- **task(s):** binary AD vs HC, separately for eyes-open (A vs C) and eyes-closed (B vs D)
- **epoch length/overlap:** 8 s (T = 1,024 samples); overlap not reported
- **preprocessing:** data were pre-filtered 0.5–30 Hz and movement artefacts were removed by an EEG technician (by the data provider). Daubechies-4 wavelet decomposition into delta, theta, alpha, beta plus the unfiltered signal
- **features:** wavelet coherence (C); Katz fractal dimension (F); quadratic (sample-entropy-based) entropy (Q); relative wavelet energy (E); quantile-graph mean jump length (Δ); visibility-graph complexity index (I). Parameters were tuned to minimise the ANOVA p-value
- **classifier(s):** SVM (kernel and hyperparameters not reported)
- **validation scheme:** 10-fold CV (stratification not stated)
- **subject_independent:** **unclear.** Splitting by subject is not stated. The Table 2 counts are consistent with one feature value per subject (80+12 = 92 samples), which would make folds subject-disjoint, but this is inferred, not stated. The electrode, band and eye condition were selected on the full dataset before CV (Table 1 → Table 2), so the test folds informed the model choice.
- **metric_level:** probably subject (inferred from the counts: specificity steps of 1/12 = 8.3%)
- **reported metrics:** Table 1, univariate AUC (best case per measure): up to 1.000 (Q, T6, delta, A vs C; Δ, O2/F3, delta). Table 2, SVM 10-fold, best rows: Δ (F3, delta, B vs D) ACC 100.0 / SEN 100.0 / SPE 100.0; Δ (O2, delta, A vs C) 98.9 / 100.0 / 91.7; C (T3–O2, A vs C) 97.8 / 98.7 / 91.7; weakest specificity: E (F7, delta, B vs D) ACC 91.3 / SEN 98.7 / SPE 41.7; I (T6, delta, A vs C) 90.2 / 97.5 / 41.7. No F1/BA/AUC for the classifier — [PMC, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/)
- **leakage-risk notes:** (i) Non-nested selection of electrode, band and condition across roughly 19 electrodes × 5 bands × 2 conditions × 6 measures, with no multiple-comparison correction. (ii) Severe imbalance (80:12): an all-AD classifier would score 87.0% ACC, so accuracies of 88–91% with specificity of 41.7% are barely above that baseline. (iii) Small HC group (n=12). (iv) Row E/T6 is internally inconsistent (SPE 83.0 cannot arise from 12 HC). (v) Late-stage patients, as the authors acknowledge. (vi) No external test.

#### Record S2: Chang & Chang 2023 (Medicina) [ds004504]
- **citation:** Chang J, Chang C (2023). Quantitative Electroencephalography Markers for an Accurate Diagnosis of Frontotemporal Dementia: A Spectral Power Ratio Approach. *Medicina* 59(12):2155. doi:10.3390/medicina59122155 — [MDPI](https://www.mdpi.com/1648-9144/59/12/2155)
- **dataset(s):** **OpenNeuro ds004504 v1.0.2** (public; AHEPA Thessaloniki). Eyes-closed resting state, 19 channels, 500 Hz — [MDPI, Data Availability/Methods](https://www.mdpi.com/1648-9144/59/12/2155)
- **n per class:** FTD 23, HC 29 (the AD group was not analysed)
- **task(s):** FTD vs HC (binary), single-feature discrimination
- **epoch length/overlap:** not epoched for classification. FFT spectra with 2-s windows (also 2 s/5 and 1 s/10 settings); 500-sample overlap for the 2 s/10 setting
- **preprocessing:** 0.5–45 Hz, A1–A2 re-reference, ASR (EEGLAB), ICA for eye and muscle artefacts, average reference; REST (infinity) reference as a robustness check
- **features:** absolute band power (delta 0.5–4, theta 4–8, alpha 8–13, beta 13–30, gamma 30–45 Hz) at frontal and temporal electrodes, plus inter- and intra-lobar power ratios (F-theta/T-alpha, F-alpha/T-theta, F-theta/F-alpha, T-beta/T-gamma)
- **classifier(s):** none (ROC/PR analysis with Youden cut-offs; stepwise logistic regression)
- **validation scheme:** none. Feature selection (FDR p<0.01), cut-off choice and performance estimation all use the same 52 subjects
- **subject_independent:** **N / not applicable**: there is no train/test separation
- **metric_level:** subject (one averaged value per participant, inferred)
- **reported metrics:** ROC-AUC F-theta/F-alpha 0.826 ± 0.111 (2 s/5 s; best) down to 0.814 ± 0.113 (REST); F-alpha/T-theta 0.793 ± 0.133; PR-AUC F-theta/F-alpha 0.831 ± 0.157; all four indices AUC > 0.7 (Results, Figs 3–6). Sensitivity, specificity, PPV and NPV are in Tables 2–3, but those values were not captured in this extraction. Logistic-regression OR 51.782 (95% CI 4.287–625.529), and the text on which variable was significant is internally inconsistent (Table 4 text) — [MDPI](https://www.mdpi.com/1648-9144/59/12/2155)
- **leakage-risk notes:** in-sample estimates throughout, so the AUCs are optimistic. Feature and cut-off selection were done on the evaluation data. Small n (23 vs 29). PPV/NPV assume 50% prevalence.

#### Record S3: Safi & Safi 2021 (Biomed Signal Process Control), not ds004504
- **citation:** Safi MS, Safi SMM (2021). Early detection of Alzheimer's disease from EEG signals using Hjorth parameters. *Biomedical Signal Processing and Control* 65:102338. doi:10.1016/j.bspc.2020.102338 — [Crossref/ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1746809420304523). Publisher full text blocked; metadata from the Crossref API (log row 1).
- **dataset(s):** source not confirmed (publisher page blocked); public/private status unclear
- **n per class:** 35 HC, 31 mild AD, 20 moderate AD (86 total). UNVERIFIED (secondary: search summary, log row 14). This is consistent with Miltiadous et al. 2021, Table 5, which lists Safi 2021 as "51-0-35" (AD–FTD–CN) — [PMC8391578, Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **task(s):** reported as HC vs mild AD vs moderate AD (3-class), UNVERIFIED (secondary). Miltiadous 2021 lists the task as AD/CN with ACC 97.6 — [PMC8391578, Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **epoch length/overlap:** not retrieved
- **preprocessing:** signal decomposition by band-pass filtering into EEG bands, DWT, or EMD (abstract) — UNVERIFIED (abstract only) — [search summary of abstract](https://sdgresources.relx.com/articles/early-detection-alzheimers-disease-eeg-signals-using-hjorth-parameters)
- **features:** Hjorth activity, mobility and complexity, plus "common" statistical/spectral features (abstract)
- **classifier(s):** SVM, KNN, regularised LDA (abstract)
- **validation scheme:** k-fold CV (headline) and LOSO (secondary report). UNVERIFIED (secondary)
- **subject_independent:** **N for the headline k-fold figure** (epochs from one subject can fall in both train and test under k-fold on epochs; the inference rests on the large gap to LOSO). **Y for the LOSO figure.**
- **metric_level:** unclear (probably epoch for k-fold)
- **reported metrics:** best ACC 97.64% with DWT + KNN on Hjorth plus common features — UNVERIFIED (abstract only) — [Bohrium abstract mirror](https://www.bohrium.com/paper-details/early-detection-of-alzheimer-s-disease-from-eeg-signals-using-hjorth-parameters/812523169272299521-4008). LOSO ACC 81.08% — UNVERIFIED (secondary; search summary of a citing paper, log row 14). Ehteshamzad 2024 states Safi & Safi reported "sensitivity and specificity rates of over 85%" — UNVERIFIED (secondary) — [Ehteshamzad 2024, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11380315/)
- **leakage-risk notes:** if the 97.64% vs 81.08% pair is confirmed, epoch-level k-fold inflates accuracy by about 16.6 points relative to LOSO. Many decomposition × classifier combinations were tested and the best was reported (selection optimism). Full text needed to confirm the dataset and the protocol.

#### Record S4: Zheng et al. 2023 (Front Aging Neurosci) [ds004504]
- **citation:** Zheng X, Wang B, Liu H, Wu W, Sun J, Fang W, Jiang R, Hu Y, Jin C, Wei X, Chen SS-C (2023). Diagnosis of Alzheimer's disease via resting-state EEG: integration of spectrum, complexity, and synchronization signal features. *Frontiers in Aging Neuroscience* 15:1288295. doi:10.3389/fnagi.2023.1288295 — [Frontiers](https://www.frontiersin.org/journals/aging-neuroscience/articles/10.3389/fnagi.2023.1288295/full)
- **dataset(s):** Miltiadous et al. 2023 (*Data* 8(6):95) public dataset, which is **ds004504** (the article cites the data paper, not the OpenNeuro accession). 19 channels, 500 Hz, eyes closed
- **n per class:** AD 36, HC 29 (the dataset's FTD group was not used)
- **task(s):** AD vs HC
- **epoch length/overlap:** 4 s, 50% overlap. 14,515 AD and 12,011 HC epochs (26,526 total)
- **preprocessing:** A1–A2 re-reference; Butterworth 0.5–45 Hz; ICA; ASR (0.5-s window, SD threshold 17)
- **features:** stated as 18 per epoch, though only 16 are listed: mean, variance, IQR; relative power in 5 bands; ApEn, PermEn (order 3), MSE, SampEn; graph metrics (clustering coefficient, characteristic path length, global efficiency, small-worldness). Averaged across electrodes
- **classifier(s):** decision tree, random forest, SVM (no hyperparameters reported)
- **validation scheme:** leave-one-person-out CV
- **subject_independent:** **Y** for train/test splitting (all of a subject's epochs are held out together). The paper does not say whether normalisation or hyperparameters were fitted inside the folds.
- **metric_level:** unclear, probably epoch (TP/FP/TN/FN with epoch counts; not stated)
- **reported metrics (Table 1, Abstract):** DT ACC 95.65% / SEN 95.91% / SPE 95.35%; RF ACC 95.86% / SEN 96.41% / SPE 97.40%; SVM ACC 88.54% / SEN 94.72% / SPE 81.23%. No F1, AUC or CIs — [Frontiers, Table 1](https://www.frontiersin.org/journals/aging-neuroscience/articles/10.3389/fnagi.2023.1288295/full)
- **leakage-risk notes:** the RF result is arithmetically suspect. ACC 95.86% lies outside the range spanned by SEN 96.41% and SPE 97.40%, which is impossible for one confusion matrix. This points to a reporting error. The result is also far above the dataset authors' own LOSO 77.01% and above leakage-controlled ds004504 benchmarks (e.g., 87.69% ACC, below), so it should be treated cautiously. No code is available.

#### Record S5: Ehteshamzad 2024 (J Alzheimers Dis Rep), systematic review
- **citation:** Ehteshamzad S (2024). Assessing the Potential of EEG in Early Detection of Alzheimer's Disease: A Systematic Comprehensive Review (2000–2023). *Journal of Alzheimer's Disease Reports* 8(1):1153–1169 (confirmed via Crossref). doi:10.3233/ADR-230159. PMCID PMC11380315 — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11380315/)
- **dataset(s) / n / task / epoch / preprocessing / features / classifier / validation:** not applicable (review). Databases: PubMed, Scopus, IEEE Xplore, Google Scholar, WoS, Embase, Cochrane. Search date 2 Feb 2024. Flow: 290 records → 117 duplicates removed → 173 screened → 110 excluded → 63 full texts → 38 excluded → **25 included** (Methods/Results) — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11380315/)
- **subject_independent / metric_level:** not assessed by the review
- **reported metrics:** Table 1 gives no numeric performance. In the text: Safi & Safi 2021 "over 85%" sensitivity/specificity (secondary). The review also claims "High heterogeneity (I² > 75%)" plus funnel-plot and Egger tests, but no meta-analysis data, forest plot or pooled estimate are presented (Discussion) — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11380315/)
- **quality notes:** the 25 "studies" include narrative reviews (Hegerl & Möller 1997, outside the stated 2000–2023 window; Dauwels 2010; Rossini 2020; Perez-Valero 2021) and off-topic papers (emotion recognition, a BCI mental-fatigue review, developmental-disorder data fusion, PPG-based hypertension). This contradicts its own exclusion criterion ("Non-original research: Reviews ... were not included"). Recognised limitations are listed: small homogeneous samples, the need for standardisation, generalisation to clinical populations, and longitudinal validation (Table 3, Discussion). The review **does not discuss data leakage or subject-wise validation.** It is low in methodological value and should not be used as a source of performance figures.

### Inferences
- The seeds illustrate the field's typical failure modes rather than a credible performance benchmark. The highest numbers (Vicchietti 100%, Zheng 95.9%, Safi 97.6%) come with non-nested selection, extreme imbalance, epoch-level metrics or arithmetically inconsistent tables.
- When the same group reports both k-fold and LOSO (Safi, secondary; Miltiadous 2021, below), the LOSO number is 16–36 points lower.

### Gaps
- Safi & Safi 2021 full text (dataset source, epoch length, exact LOSO numbers) was not accessible. ScienceDirect blocks automated access, and Semantic Scholar holds no abstract.
- Chang & Chang 2023, Tables 2–3 (sensitivity/specificity values) were not captured.

---

## KQ2. Data-leakage evidence (segment/subject leakage, selection outside CV, small samples, imbalance, epoch- vs subject-level metrics)

### Takeaway
Two direct, same-data comparisons quantify the inflation from splitting by epoch instead of by subject in dementia EEG. The first is a CNN at 99.8% vs 53.0% (+46.8 points; Brookshire 2024). The second is classical classifiers at 96–99.1% vs 60–78.5% (+17.5 to +36.0 points; Miltiadous 2021). Only 27% of 63 clinical DL-EEG papers clearly avoided this leakage. Small samples add CV error bars of roughly ±10% at n=100 (Varoquaux 2018). Non-nested selection and imbalance are pervasive but not separately quantified in dementia EEG.

### Cited Findings (structured records)

#### Record L1: Brookshire et al. 2024 (Front Neurosci): segment vs subject holdout
- **citation:** Brookshire G, Kasper J, Blauch NM, Wu YC, Glatt R, Merrill DA, Gerrol S, Yoder KJ, Quirk C, Lucero C (2024). Data leakage in deep learning studies of translational EEG. *Frontiers in Neuroscience* 18:1373515. doi:10.3389/fnins.2024.1373515. PMCID PMC11099244. Preprint medRxiv 10.1101/2024.01.16.24301366 — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/)
- **dataset(s):** (1) Pacific Neuroscience Institute memory-clinic EEG (Ganapathi et al. 2022). **Private**; access by agreement. (2) Siena Scalp EEG Database (PhysioNet, public) for seizures — [Section 2.2.1, 2.3.1; Data availability](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/)
- **n per class:** AD dementia 49 (18 M / 31 F, 73.9 ± 6.8 y) vs subjective cognitive impairment (SCI) 49 (63.9 ± 11.4 y; note the age imbalance). Seizure: 14 patients — [Section 2.2.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/)
- **task(s):** AD vs SCI (between-subject). Seizure vs non-seizure segments (within-subject)
- **epoch length/overlap:** 2 s non-overlapping (500 samples at 250 Hz), from 5 min of eyes-open rest. Seizure: 1.5-s spectrogram segments (0.5-s Hann windows, 0.25-s overlap)
- **preprocessing:** low-pass < 125 Hz; 19-channel 10–20 eVox cap; input matrix 500 × 19
- **features:** raw time series (AD); RGB spectrogram images (seizure)
- **classifier(s):** the 1D-CNN of Oh et al. 2020 reused unchanged (4 conv blocks + dense 20/10). Adam, lr 1e-4, batch 32, 70 epochs, no tuning. Seizure: the 2D-CNN of Rashed-Al-Mahfuz et al. 2021
- **validation scheme:** 10-fold CV, either segment-based (random over segments) or subject-based (folds over unique subject IDs) — [Section 2.4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/)
- **subject_independent:** **N** (segment-based arm) vs **Y** (subject-based arm), by design
- **metric_level:** segment/epoch accuracy (test-set accuracy averaged across batches; inferred from Section 2.2.3)
- **reported metrics:** **AD, segment-based: 99.8% (99.1–100.0%). AD, subject-based: 53.0% (43.1–64.8%)**, whose CI includes chance (50%); Wilcoxon T = 0.0, p = 0.002 (Section 3.1.1, Fig. 2A, Fig. 3A–B). Seizure, segment-based 79.1% (78.8–79.4%) vs subject-based 65.1% (61.3–69.1%), p = 0.0001 (Section 3.1.2, Fig. 2B). **Literature survey: of 63 DNN-EEG clinical papers (2018+), only 17 (27.0%) unambiguously used subject-based holdout** (Section 3.2, Fig. 4, Table 1). Of the 8 AD papers in Table 1: 4 segment-based (Bi & Wang 2019; Huggins 2021; You 2020; Zhao & He 2015), 2 "both" (Gkenios 2022; Ieracitano 2019), 2 subject-based (Kim & Kim 2018; Morabito 2016) — [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/)
- **leakage-risk notes:** this is the reference demonstration. AD inflation is **+46.8 percentage points** (99.8 → 53.0). The authors explain that in between-subject tasks the network can learn subject identity and assign the label per person. They also note that leakage occurs with RF and SVM, not only DNNs, and that bias grows with fewer participants (Discussion 4.3–4.4). Conflict of interest: 8 of 10 authors were SPARK Neuro employees (a company developing EEG dementia diagnostics). Caveat: the AD and SCI groups differ in mean age by 10 years, so even the subject-based 53% is not a pure disease estimate.

#### Record L2: Miltiadous et al. 2021 (Diagnostics): 10-fold vs leave-one-patient-out [AHEPA precursor cohort]
- **citation:** Miltiadous A, Tzimourta KD, Giannakeas N, Tsipouras MG, Afrantou T, Ioannidis P, Tzallas AT (2021). Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification Method of EEG Signals and a Comparison of Validation Methods. *Diagnostics* 11(8):1437. doi:10.3390/diagnostics11081437. PMCID PMC8391578 — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **dataset(s):** 2nd Dept. of Neurology, AHEPA Univ. Hospital, Thessaloniki. Private at the time; the same centre later released ds004504, so the subjects may overlap — [Section 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **n per class:** AD 10, FTD 10, HC 8 (28 total)
- **task(s):** AD/CN, FTD/CN, AD/FTD (binary)
- **epoch length/overlap:** 5 s with 2.5-s overlap (chosen among 2/5/10 s by accuracy, which is itself a selection on the test results)
- **preprocessing:** OpenViBE pipeline; band-pass into 5 rhythms
- **features:** band energies (delta to gamma), mean, variance, IQR per epoch
- **classifier(s):** C4.5 decision tree (J48), random forest, ANN, SVM, Naive Bayes, kNN (Weka)
- **validation scheme:** 10-fold CV over epochs vs leave-one-patient-out (one subject per class held out per iteration)
- **subject_independent:** **N** (10-fold on epochs) vs **Y** (leave-one-patient-out)
- **metric_level:** epoch (both schemes)
- **reported metrics:** **10-fold (Table 2), AD/CN ACC: DT 96%, RF 99.1%, ANN 95%, SVM 96.2%, NB 80%, kNN 96%.** FTD/CN: RF 98%, ANN 98%. **Leave-one-patient-out (Table 3), AD/CN: DT 78.50% ± 5.8, RF 77.07% ± 7.1, ANN 73% ± 9.4, SVM 68.00% ± 11.1, NB 63% ± 14, kNN 60% ± 11.3.** FTD/CN: RF 86.30% ± 7.1, DT 79.60% ± 11.2, kNN 67.30% ± 9.8. AD/FTD: DT 73% ± 11, kNN 51% ± 18.2. LOPO SEN/SPE (Table 4): AD/CN DT 82.4% / 74%; FTD/CN RF 87% / 83% — [PMC Tables 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **leakage-risk notes:** inflation from epoch-level 10-fold for AD/CN is **+17.5 (DT), +22.0 (RF), +22.0 (ANN), +28.2 (SVM), +17.0 (NB) and +36.0 (kNN) points**. The authors attribute this to "epochs of the same subject [being] both in the test set and the training set" (Discussion). kNN shows the largest inflation, consistent with memorising near-duplicate overlapping epochs. The tiny n gives LOPO SDs of 6–25 points.

#### Supporting leakage and validation evidence (methodological / other)
- **Kapoor & Narayanan 2023 (Patterns):** a survey found leakage in **17 fields, affecting 294 papers**, "in some cases, leading to wildly overoptimistic conclusions". It proposes a taxonomy of **eight leakage types** and "model info sheets". In their civil-war case study, once errors were corrected, complex ML did not substantively beat logistic regression (abstract) — [Patterns, doi:10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804). The individual types (no train/test split; preprocessing on train+test; feature selection on train+test; duplicates; illegitimate features; temporal leakage; non-independence between train and test; sampling bias) are UNVERIFIED (recalled from the full text, not re-read this session). EEG epoch leakage is an instance of "non-independence between train and test".
- **Varoquaux 2018 (NeuroImage):** typical neuroimaging sample sizes give cross-validation error bars of about **±10% for 100 samples**, and the standard error across folds "strongly underestimates them" (abstract) — [arXiv:1706.07581](https://arxiv.org/abs/1706.07581); [NeuroImage 180:68–77](https://doi.org/10.1016/j.neuroimage.2017.06.061). For EEG dementia studies with 20–90 subjects, uncertainty is wider still (inference).
- **Roy et al. 2019 (J Neural Eng), DL-EEG review:** covers 154 papers from 2010 to July 2018 (journal abstract; the arXiv abstract says 156). 40% used CNNs and 14% RNNs (arXiv abstract). **Median accuracy gain of DL over traditional baselines: 5.4%.** A "clear shift from intra-subject to inter-subject approaches". "A majority of papers would be hard or impossible to reproduce" — [J Neural Eng abstract via Semantic Scholar](https://doi.org/10.1088/1741-2552/ab260c); [arXiv:1901.05498](https://arxiv.org/abs/1901.05498)
- **Lemm et al. 2011 (NeuroImage), foundational, pre-2018:** ML in brain imaging "holds the danger of potential unintentional abuse ... Overfitting and other pitfalls may occur and lead to spurious and nonsensical interpretation" (abstract) — [doi:10.1016/j.neuroimage.2010.11.004](https://doi.org/10.1016/j.neuroimage.2010.11.004)
- **Bomatter & Gouk 2025 (arXiv):** segmenting recordings "increas[es] the number of samples substantially compared to the number of individual recordings or participants". Model-performance scaling "can be severely constrained by participant distribution shifts" (abstract only) — [arXiv:2503.13497](https://arxiv.org/abs/2503.13497)
- **Saini et al. 2025 (medRxiv) [ds004504; 88 participants]:** a Hopfield-enhanced DNN under LOSO reached "up to 83% accuracy" on average. Yet some subjects were predicted perfectly "even at the first training epoch, suggesting spurious memorization", while others stayed below chance throughout (abstract only) — [medRxiv 10.1101/2025.09.10.25334048](https://www.medrxiv.org/content/10.1101/2025.09.10.25334048v1). Lesson: report per-subject performance distributions, not only the group mean.
- **Wang et al. 2026 (arXiv) [ds004504], leakage-safe benchmark (flagged, out of scope):** LOSO with fold-internal mutual-information top-100 selection (from 1,596 descriptors), training-only augmentation, linear SVM and subject-level mean-probability aggregation gave AD vs CN **ACC 87.69%, F1 88.89%, AUC 91.20%** (abstract page) — [arXiv:2609.22092](https://arxiv.org/abs/2609.22092). The dataset authors' own LOSO figure was **77.01%** (Miltiadous et al. 2023, as cited in Zheng 2023, Discussion; UNVERIFIED (secondary)) — [Frontiers](https://www.frontiersin.org/journals/aging-neuroscience/articles/10.3389/fnagi.2023.1288295/full)

#### Quantitative summary of documented inflation

| Source | Data / task | Leaky estimate | Subject-independent estimate | Inflation |
|---|---|---|---|---|
| Brookshire 2024, Sec. 3.1.1 | private, AD vs SCI, 49/49, 1D-CNN | 99.8% (segment 10-fold) | 53.0% (subject 10-fold) | **+46.8 pts** |
| Miltiadous 2021, Tables 2–3 | AHEPA, AD/CN 10/8, kNN | 96% (epoch 10-fold) | 60% (LOPO) | **+36.0 pts** |
| Miltiadous 2021 | AD/CN, RF / DT / SVM | 99.1 / 96 / 96.2% | 77.07 / 78.5 / 68.0% | +22.0 / +17.5 / +28.2 pts |
| Miltiadous 2021 | AD/FTD, RF / DT | 97.7 / 93.8% | 64 / 73% | +33.7 / +20.8 pts |
| Miltiadous 2021 | FTD/CN, RF | 98% | 86.3% | +11.7 pts |
| Safi & Safi 2021 (UNVERIFIED (secondary)) | 35 HC / 51 AD, Hjorth + DWT + KNN | 97.64% (k-fold) | 81.08% (LOSO) | +16.6 pts |
| Brookshire 2024, Sec. 3.1.2 | Siena seizure (within-subject task) | 79.1% | 65.1% | +14.0 pts |
| Belloli 2026, Table 2 | CN vs MCI, IUEFMtr | AUC 0.68 (within-center) | AUC 0.57 (leave-one-center-out) | −0.11 AUC under site shift |

### Inferences (KQ2)
- In dementia EEG, epoch- or segment-level splitting inflates accuracy by roughly **15–47 percentage points**. The worst case (Brookshire) turns a chance-level model into a "99.8%" model. Inflation is largest for instance-based or high-capacity learners (kNN, CNN) and for between-subject diagnostic tasks.
- Any dementia EEG paper reporting ≥95% binary accuracy without an explicit subject-wise split should be presumed leaky until shown otherwise.
- Feature or channel selection outside CV (Vicchietti; Chang; Jiao) is a second, separately documented source of optimism. No dementia-EEG paper found here quantified its size directly (gap).

### Gaps (KQ2)
- No dementia-specific study was found that quantifies inflation from non-nested feature selection or normalisation alone (as opposed to epoch splitting).
- The Brookshire AD result is a single architecture on one private dataset with an age-imbalanced comparison group (SCI); inflation magnitude will vary with n and model capacity (authors' caveat, Sec. 4.4).

---

## KQ3. Systematic reviews / meta-analyses (2018–2026): dominant features, classifiers, accuracies, validation critiques

### Takeaway
Reviews consistently find **SVM** as the most-used classifier (Cassani 2018: 16 of 59 classification papers; Aviles 2024: about 30.6%; Tzimourta 2021: "majority"). They find **spectral/PSD features** dominant (Aviles: frequency-domain 36.5%), with entropy/complexity and connectivity next. Mean reported accuracies are about **87–93%** (Aviles, by feature domain). However, none of the reviews pools accuracy by validation scheme. Only Cassani tabulates CV schemes (LOSO most common in 2010–2018), and Cassani notes results "cannot be directly compared". No formal diagnostic-accuracy meta-analysis of EEG ML for AD with subject-independent stratification was found.

### Cited Findings
- **Cassani et al. 2018 (Dis Markers), resting-state EEG for AD:** PubMed, WoS, IEEE Xplore and Scopus, Jan 2010 to Feb 2018. 921 records → 714 unique → 267 eligible → **112 included** (Sec. 3) — [PMC6200063](https://pmc.ncbi.nlm.nih.gov/articles/PMC6200063/)
  - Participants per study ranged **12–654**. 84 unique datasets, of which 11 were reused across studies (Sec. 3.2.1, Fig. 4, Table 5).
  - Of 97 studies with ≥2 groups, 56 were balanced by n. 65 matched age, 27 gender, 25 education, and **only 8 matched all four** (Sec. 3.2.1, Table 6).
  - 40 studies included MCI, but only 13 reported follow-up (Sec. 3.2.3).
  - Of the **59 articles performing classification, LOSO was the most-used CV (24 per the text; 23 references listed in Table 28)**. Next were train/test split (11) and 10-fold (7); one used "leave one epoch out" (Table 28).
  - Classifiers (Table 29): **SVM 16 articles, LDA 11, ANN 8, LR 6**, plus kNN, QDA, DT and others.
  - "Given the discrepancies in experiment setup, EEG processing pipeline, and cross-validation paradigms, there is no way to directly compare the results" (Sec. 3.4).
  - Recommendations (Table 32, Sec. 3.6): use **PSD features as a baseline**; describe epoch length, overlap and number of epochs; pursue cross-site and cross-database validation; release open datasets. Most studies analysed only one dataset — [PMC6200063](https://pmc.ncbi.nlm.nih.gov/articles/PMC6200063/)
- **Tzimourta et al. 2021 (Int J Neural Syst):** 49 experimental studies (2009–2020) applying ML to resting-state EEG in AD. "The majority of the studies focus on AD detection incorporating Support Vector Machines, while deep learning techniques have not yet been applied on large EEG datasets" (abstract only) — [doi:10.1142/S0129065721300023](https://doi.org/10.1142/S0129065721300023)
- **Perez-Valero et al. 2021 (J Alzheimers Dis):** a narrative review of SP+ML studies of the last decade (MRI, PET, EEG). It compiles "feature extraction, classification model, validation approach, and performance metrics" (abstract only; full text not accessed, so no numbers extracted) — [doi:10.3233/JAD-201455](https://doi.org/10.3233/JAD-201455)
- **Aviles et al. 2024 (Eng), PRISMA:** PubMed, Scopus, WoS. 425 records → 241 after deduplication → **109 included**. The text says 2013–2023, but the search string's PUBYEAR covers 2017–2023, which is internally inconsistent (Sec. 2) — [MDPI](https://www.mdpi.com/2673-4117/5/3/78)
  - Feature domains (Sec. 3.5): frequency 36.49% (PSD most used), temporal 22.97%, time+frequency 16.22%, connectivity 10.81%, connectivity+other 6.76%, other 6.76%.
  - Classifiers (Sec. 3.6, Fig. 2, Table 6): **SVM about 30.57%, KNN about 12.1%, CNN about 8.91%**, DT about 7%, RNN 6.36%, linear regression 6.36%, RF 5.73%, boosting 3.82%, Bayesian 3.82%, GNN 2.8%, ensemble 2.54%, autoencoder 1.27%.
  - **Mean reported accuracy by feature domain (Sec. 3.8):** frequency 86.82%, temporal 86.81%, connectivity 88.58%, time+frequency 89.72%, time+frequency+connectivity 89.07%, "diverse" 92.575%. RNN (GRU/LSTM) studies report ≥92%.
  - 20% of articles report no metric and 55% report ≥3 metrics (Sec. 3.7). 11.3% do not describe how the diagnosis was made (Sec. 3.1).
  - **The review does not discuss leakage, subject-independence or external validation** (per the full-text extraction) — [MDPI](https://www.mdpi.com/2673-4117/5/3/78)
- **Modir et al. 2023 (Measurement 220:113274):** "A systematic review and methodological analysis of EEG-based biomarkers of Alzheimer's disease". Only metadata could be retrieved (Crossref has no abstract; Elsevier page blocked) — [doi:10.1016/j.measurement.2023.113274](https://doi.org/10.1016/j.measurement.2023.113274)
- **Rossini et al. 2020 (Clin Neurophysiol), IFCN expert panel:** reviews biomarkers and asks "whether advanced analysis of EEG rhythms ... has sufficient specificity/sensitivity/accuracy for the early diagnosis of AD" (abstract only) — [doi:10.1016/j.clinph.2020.03.003](https://doi.org/10.1016/j.clinph.2020.03.003)
- **Ehteshamzad 2024:** see Record S5. It is a qualitative review with methodological problems: it includes off-topic and review papers, and claims I²/Egger analyses without any data shown — [PMC11380315](https://pmc.ncbi.nlm.nih.gov/articles/PMC11380315/)
- **Brookshire 2024 literature audit:** 63 DNN-EEG clinical papers, of which only 27.0% are unambiguously subject-based (Record L1) — [PMC11099244](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/)
- **Huang et al. 2026 (arXiv), scoping review of domain adaptation/generalisation for AD detection:** names "insufficient external validation" as a key remaining limitation across modalities, including EEG (abstract only) — [arXiv:2611.08188](https://arxiv.org/abs/2611.08188)

### Inferences
- The "typical" literature accuracy of about 87–93% (Aviles) mixes leaky and non-leaky protocols and should not be read as an achievable subject-independent figure.
- The canonical classical pipeline (PSD/relative band power, optionally entropy and connectivity, then SVM/LDA/kNN/RF) has been stable since 2010. DL adds a median of about 5 points in generic EEG (Roy 2019), and that advantage is not established for dementia under subject-independent testing (see KQ4, CAUEEG/Zare).

### Gaps
- Full texts of Perez-Valero 2021, Tzimourta 2021 and Modir 2023 were not accessible, so their per-study tables (validation scheme vs accuracy) were not extracted.
- No meta-analysis was found that stratifies EEG-dementia accuracy by subject-wise vs epoch-wise validation.

---

## KQ4. Multi-site, external-validation and benchmark studies (non-ds004504)

### Takeaway
Under the strictest available test (leave-one-center-out, subject-level, 5–6 Latin-American, Turkish and Brazilian cohorts), CN vs AD reaches **AUC 0.72–0.82**. CN vs MCI falls to **0.52–0.57**, and AD vs FTD is at chance (**0.42–0.56**). On the large single-site CAUEEG benchmark, 3-class normal/MCI/dementia accuracy is **64–70%** for single DL models (74.66% for an ensemble) and **37–52%** for the paper's own classical baselines. A 2026 negative-control study shows that classical features (macro-AUROC 0.734) beat pretrained EEG foundation models (0.568–0.677) on CAUEEG, and that dataset identity is decodable at 100%. Cross-site leave-one-site-out accuracy in a 2026 federated study is about 62–65% (UNVERIFIED (secondary)).

### Cited Findings (structured records)

#### Record M1: Belloli, Bruno et al. 2026 (medRxiv preprint): multicenter LOCO
- **citation:** Belloli L, Bruno N, Hernandez H, Cuadros J, Dellavale D, Prado P, Anghinah R, Güntekin B, Hanoğlu L, Parra MA, Ibañez A, Sitt J (2026). Generalizability of EEG-Based Dementia Classifiers: A Multicenter study of Alzheimer's, MCI, and FTD. *medRxiv* (posted 29 Jul 2026; not peer-reviewed). doi:10.64898/2026.07.28.26359133. PMCID PMC13484356; PMID 42619869 — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/)
- **dataset(s):** consortium cohorts: BRAINLATar (Argentina; 128-ch Biosemi, 2048 Hz), BRAINLATcl1 and cl2 (Chile; 128-ch), IUEFMtr (Turkey; 32-ch BrainAmp, 500 Hz), USCO–UCCco (Colombia; 64-ch), USPbr (Brazil; 21-ch, 200 Hz). Public availability was not stated in the extracted text. All eyes-closed rest (Sec. 2.1)
- **n per class:** the text says 739 (294 CN, 156 MCI, 249 AD, 40 FTD). **Table 1 totals differ: 312 CN, 154 MCI, 258 AD, 40 FTD** (internal inconsistency). Per center (Table 1): ar AD 26 / FTD 24; cl1 CN 27 / AD 19; cl2 CN 30 / AD 38 / FTD 16; IUEFMtr CN 98 / MCI 100 / AD 97; USCO CN 66 / MCI 54; USPbr CN 91 / AD 78. The abstract says "six centers" and Methods "five independent centers" (six cohorts)
- **task(s):** CN vs AD; CN vs MCI; MCI vs AD; CN vs FTD; FTD vs AD (binary)
- **epoch length/overlap:** fixed-length epochs (length given only in the supplement, not retrieved)
- **preprocessing:** MNE-Python + NICE, fully automated: 0.5–45 Hz, resample to 250 Hz, epoching, amplitude/variance-based bad channel and epoch rejection, average reference, spherical-spline interpolation. Bad channels 1.36–5.69% and bad epochs 0.98–15.07% across sites (Sec. 2.2)
- **features:** 23 markers (spectral power, permutation entropy, Kolmogorov complexity, wSMI connectivity), each summarised by spatial mean/SD × temporal 80%-trimmed mean/SD, giving **92 subject-level features** (Sec. 2.3)
- **classifier(s):** StandardScaler + RandomForest with default hyperparameters (no tuning, to avoid selection bias) (Sec. 2.4)
- **validation scheme:** (Wc) within-center stratified 5-fold; (Mc) pooled multi-center stratified 5-fold at patient level; (Cc) **leave-one-center-out**. 500 repetitions; 500 label permutations for the null; FDR. Platt calibration nested; SHAP computed out-of-fold; downsampling sanity check to n=16 per cell (Sec. 2.4–2.5). Mapping the table's Wc/Mc/Cc to within/multi/cross-center is inferred from the text.
- **subject_independent:** **Y**. One feature vector per subject, so folds are patient-level by construction; LOCO additionally holds out whole sites.
- **metric_level:** subject
- **reported metrics (Table 2, AUC μ ± σ):**
  - **CN vs AD:** cl1 Cc 0.72 ± 0.03 / Mc 0.73 ± 0.03 / Wc 0.74 ± 0.05; IUEFMtr Cc 0.78 ± 0.01 / Mc 0.83 ± 0.01 / Wc 0.83 ± 0.01; cl2 Cc 0.82 ± 0.02 / Mc 0.79 / Wc 0.76; USPbr Cc 0.79 ± 0.01 / Mc 0.79 / Wc 0.77. All p ≤ 0.02.
  - **CN vs MCI:** IUEFMtr Cc **0.57 ± 0.03** (p = 0.11) / Mc 0.69 / Wc 0.68; USCO–UCCco Cc 0.52 / Mc 0.53 / Wc 0.52 (all n.s.).
  - **CN vs FTD** (cl2, Wc): 0.63 ± 0.05 (p = 0.12). The text calls this "statistically robust above chance", which is inconsistent with p = 0.12.
  - **FTD vs AD:** ar 0.42–0.48; cl2 0.44–0.56 (all n.s.).
  - **MCI vs AD** (IUEFMtr, Wc): 0.60 ± 0.02 (p = 0.04).
  - Sensitivity at the default threshold can be very low despite a decent AUC (CN vs AD cl1 Cc: Sens 0.21 ± 0.04, Prec 0.88 ± 0.11) — [PMC, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/)
- **leakage-risk notes:** strong design (subject-level, no tuning, LOCO, permutation nulls, nested calibration). Residual risks:
  - (i) **Demographic confounding**: large age gaps (e.g., USPbr CN 60.6 vs AD 80.9 y; cl2 CN 63.3 vs AD 69.9 y) and education gaps. Age-related EEG slowing could inflate CN vs AD AUC. Cognitive-correlation analyses were residualised for age, sex and education, but classification was not stated to be.
  - (ii) Preprint, not peer-reviewed.
  - (iii) Single-center evidence only for FTD and MCI vs AD.

#### Record M2: Kim, Youn & Paik 2023 (NeuroImage): CAUEEG benchmark
- **citation:** Kim M-j, Youn YC, Paik J (2023). Deep learning-based EEG analysis to classify normal, mild cognitive impairment, and dementia: Algorithms and dataset. *NeuroImage* 272:120054. doi:10.1016/j.neuroimage.2023.120054 — [PubMed 36997138](https://pubmed.ncbi.nlm.nih.gov/36997138/); [GitHub](https://github.com/ipis-mjkim/caueeg-ceednet)
- **dataset(s):** CAUEEG, Chung-Ang University Hospital (Korea). Clinical routine EEG with event history, age and diagnosis labels. Public on request (official splits shipped) (abstract; README)
- **n per class:** about 1,155 patients. One citing paper reports 459 NC / 416 MCI / 311 dementia recordings for the Dementia task. UNVERIFIED (secondary) — [arXiv 2501.17871 via search](https://arxiv.org/html/2501.17871v1). A 2026 paper uses 1,187 recordings (Record M3).
- **task(s):** CAUEEG-Dementia (normal / MCI / dementia, 3-class); CAUEEG-Abnormal (normal / abnormal)
- **epoch length/overlap:** random crops during training with test-time augmentation (crop length not verified)
- **preprocessing:** minimal; end-to-end learning (abstract)
- **features:** raw EEG (CEEDNet). Classical baselines used engineered features (details not retrieved)
- **classifier(s):** CEEDNet with 1D/2D VGG, ResNet, ResNeXt and ViT backbones, plus an ensemble; baselines kNN, RF (2000 trees), linear SVM, Ieracitano-CNN
- **validation scheme:** official fixed train/validation/test split, **participant-level** (all samples of a participant in one split). UNVERIFIED (secondary: Bomatter & Gouk 2026 OOD paper, via search summary) — [arXiv:2608.17620](https://arxiv.org/abs/2608.17620)
- **subject_independent:** **Y** (secondary evidence)
- **metric_level:** recording/subject (test accuracy per EEG with TTA; inferred)
- **reported metrics (GitHub README test accuracy):** Dementia (3-class): kNN 36.80%, RF 46.62%, linear SVM 52.33%, Ieracitano-CNN 54.27%, CEEDNet 1D-VGG-19 64.00% (67.11% with TTA), 1D-ResNet-18 68.75%, **2D-VGG-19 70.18% (best single model)**, ViT-B-16 66.18%, **ensemble 74.66%**. Abnormal: RF 72.63%, linear SVM 68.00%, best single 1D-ResNeXt-50 77.32%, ensemble 79.16% — [GitHub README](https://github.com/ipis-mjkim/caueeg-ceednet). ROC-AUC **0.9** (Dementia) and **0.86** (Abnormal) (abstract; averaging type not verified) — [PubMed](https://pubmed.ncbi.nlm.nih.gov/36997138/)
- **leakage-risk notes:** single hospital, so there is no external site. Labels are clinical diagnoses. The classical baselines look under-engineered relative to Record M3 (macro-AUROC 0.734 with classical features). The majority-class baseline for 3-class is about 39% (459/1,186, secondary counts).

#### Record M3: Zare 2026 (arXiv): negative-control protocol and external-cohort stress test
- **citation:** Zare M (2026). A Negative-Control Protocol for Clinical EEG Foundation-Model Benchmarks: Dataset Identity and External-Cohort Stress Testing. arXiv:2607.24519 (v3, 13 Aug 2026; preprint) — [arXiv](https://arxiv.org/abs/2607.24519)
- **dataset(s):** four benchmark datasets (not all named on the abstract page) plus **CAUEEG (1,187 recordings)** as the external cohort; CHB-MIT for seizures
- **n per class:** not on the abstract page
- **task(s):** CAUEEG normal / MCI / dementia (3-class); dataset-identity decoding; seizure detection
- **epoch length/overlap; preprocessing:** not on the abstract page
- **features:** classical feature set (and an "enhanced" version) vs frozen encoders (BIOT-bipolar16, CBraMod, REVE, a random-initialised encoder)
- **classifier(s):** linear/nonlinear probes (not detailed)
- **validation scheme:** "subject-disjoint validation where identifiers exist"; a no-overlap annotated held-out subset; label permutation controls
- **subject_independent:** **Y** (stated, where identifiers exist)
- **metric_level:** recording/subject (macro-AUROC)
- **reported metrics (abstract page):** CAUEEG macro-AUROC: **classical 0.734 (enhanced 0.736)**; BIOT 0.677; CBraMod 0.669; random-init 0.667; **REVE 0.568**. No-overlap subset: classical 0.717 vs REVE 0.565. **Dataset identity decoded at 1.000** by all encoders, before and after in-fold PCA-50; label permutation gives chance — [arXiv](https://arxiv.org/abs/2607.24519)
- **leakage-risk notes:** single-author preprint. It demonstrates that pooled multi-dataset benchmarks can be solved through dataset-identity shortcuts, so negative controls are needed.

#### Record M4: Masry, Shahin & Karraz 2026 (Sci Rep): montage-agnostic federated learning
- **citation:** Masry B, Shahin A, Karraz G (2026). Montage-agnostic federated learning for privacy-preserving Alzheimer's disease classification from heterogeneous multi-site EEG. *Scientific Reports* 16:33856. doi:10.1038/s41598-026-65986-4 (metadata via Crossref) — [Nature](https://www.nature.com/articles/s41598-026-65986-4)
- **dataset(s):** multi-site EEG with different montages (one 19-channel site and one 11-channel site). Site names and public status not retrieved; ds004504 could be the 19-channel site, but this is unverified
- **n per class; task; epoch; preprocessing; features; classifier:** not retrieved (publisher page redirected to login)
- **validation scheme:** leave-one-site-out (hold out a site with a different montage)
- **subject_independent:** **Y** (site-level holdout implies subject-disjoint)
- **metric_level:** unclear
- **reported metrics:** LOSO-site ACC **62.1 ± 0.9% (AUC 0.681)** with the 19-channel site held out, and **64.7 ± 1.1% (AUC 0.725)** with the 11-channel site held out. UNVERIFIED (secondary; search-engine summary of the article, log row 8)
- **leakage-risk notes:** cannot be assessed without the full text.

#### Record M5: Jiao et al. 2023 (Alzheimers Res Ther): large single-center cohort
- **citation:** Jiao B, Li R, Zhou H, Qing K, Liu H, Pan H, Lei Y, Fu W, Wang X, Xiao X, et al., Shen L (2023). Neural biomarker diagnosis and prediction to mild cognitive impairment and Alzheimer's disease using EEG technology. *Alzheimer's Research & Therapy* 15:32. doi:10.1186/s13195-023-01181-1. PMCID PMC9912534 — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9912534/)
- **dataset(s):** Xiangya Hospital (Central South University), China, 2017–2022. Private
- **n per class:** aMCI 189, AD 330, FTD 47, VCI 57, DLB 21, HC 246 (Table 1)
- **task(s):** HC vs MCI; HC vs AD; HC vs MCI vs AD (the other dementias were used only in ANCOVA comparisons)
- **epoch length/overlap:** 5 s (overlap not stated)
- **preprocessing:** 16 channels (10–20), 200 Hz, 10-min eyes closed; band-pass 1–55 Hz (rest in the supplement)
- **features:** absolute and relative PSD (5 bands × channels), Hjorth activity/mobility/complexity, STFT, sample entropy, microstate lifetime/occurrence/transition. 178 features selected
- **classifier(s):** LDA, SVM
- **validation scheme:** features ranked by Pearson correlation with the labels (1/2/3), then forward-added, with the "optimal set" defined as the one with highest accuracy. Random **80/20 split of "samples"** with 5-fold CV inside training (Methods)
- **subject_independent:** **unclear**. "Samples" is not defined as subjects or epochs. Feature ranking appears to use all data, and the optimal set is chosen by accuracy, which risks selection leakage.
- **metric_level:** unclear
- **reported metrics (Table 2):** HC vs MCI: SVM ACC 76.7% / Rec 79.6 / Prec 75.8 / F1 77.7; **LDA ACC 79.8% / F1 80.9%**. HC vs AD: SVM ACC 84.4% / F1 85.0; **LDA ACC 85.8% / Rec 84.7 / Prec 87.0 / F1 85.8**. HC vs MCI vs AD: SVM ACC 70.2% / F1 69.8; LDA ACC 70.0% / F1 69.4 — [PMC Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9912534/)
- **leakage-risk notes:** possible non-nested selection and unclear unit of splitting. Even so, the numbers are modest and consistent with the multicenter subject-level range, which suggests limited inflation, or a hard and heterogeneous clinical cohort.

#### Record M6: Ieracitano et al. 2020 (Neural Netw): balanced 3-class private cohort (abstract only)
- **citation:** Ieracitano C, Mammone N, Hussain A, Morabito FC (2020). A novel multi-modal machine learning based approach for automatic classification of EEG recordings in dementia. *Neural Networks* 123:176–190. doi:10.1016/j.neunet.2019.12.006 — [PubMed 31884180](https://pubmed.ncbi.nlm.nih.gov/31884180/)
- **dataset(s):** private (IRCCS Centro Neurolesi Bonino-Pulejo, Messina; inferred from the authors' affiliation, unverified). 19 channels
- **n per class:** 63 AD, 63 MCI, 63 HC (abstract)
- **task(s):** AD vs HC, AD vs MCI, MCI vs HC, and 3-way
- **epoch length/overlap; preprocessing:** not retrieved
- **features:** CWT features and bispectrum (higher-order statistics) features in δ, θ, α1, α2, β
- **classifier(s):** MLP (best), autoencoder, LR, SVM
- **validation scheme / subject_independent / metric_level:** not retrieved (abstract only). Brookshire lists the related Ieracitano 2019 CNN paper as using **both** segment- and subject-based splits — [PMC11099244, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/)
- **reported metrics:** not retrieved (the abstract gives no numbers)
- **leakage-risk notes:** unknown. Its CNN architecture serves as a baseline on CAUEEG, where it reaches 54.27% (3-class), well below what segment-split papers report.

### Inferences (KQ4)
- External-validation evidence is scarce: one preprint multicenter LOCO study (Belloli 2026), one federated leave-one-site-out study (Masry 2026, unverified numbers), and one external-cohort stress test (Zare 2026, CAUEEG). AD vs HC transfers across sites with only a small AUC loss (about 0 to 0.05). MCI and FTD do not.
- On large clinical cohorts with subject-disjoint splits (CAUEEG n ≈ 1,100; Xiangya n = 765 for the three classes), 3-class accuracy clusters at **64–75%**. That is far below the 90%+ figures typical of small-sample, epoch-split papers.

### Gaps (KQ4)
- The Masry 2026 full text was not accessible (only search-snippet numbers).
- No peer-reviewed leave-one-center-out study of AD vs FTD with adequate n was found.
- CAUEEG's original paper (per-class n, crop length, per-class sensitivity) was read only via the README, abstract and citing papers.

---

## KQ5. Common classical pipelines (band power + SVM/RF/LDA/kNN/boosting; entropy; connectivity/graph; Riemannian)

### Takeaway
The de facto standard is per-epoch band power (absolute/relative PSD in δ, θ, α, β, γ), often with Hjorth parameters, entropy (permutation, sample, approximate, multiscale) or Kolmogorov complexity, and coherence, wSMI or graph metrics. These are aggregated per subject or classified per epoch with SVM, LDA, kNN or RF. Boosting is rare (about 3.8% of studies in Aviles 2024). **Riemannian/covariance tangent-space methods are essentially absent from dementia EEG classification** in 2018–2026. Only a 2017 regression study (Fruehwirt, atrophy markers) and a preliminary 2018 arXiv report were found. Under subject-independent testing, well-engineered classical features match or outperform DL and foundation models (Zare 2026; Belloli 2026).

### Cited Findings
- Feature and classifier frequencies: see KQ3 (Cassani 2018, Tables 28–29; Aviles 2024, Sec. 3.5–3.6) — [PMC6200063](https://pmc.ncbi.nlm.nih.gov/articles/PMC6200063/); [MDPI](https://www.mdpi.com/2673-4117/5/3/78)
- **Multi-domain NICE markers + default RF** (spectral + PE + Kolmogorov + wSMI; 92 features): CN vs AD LOCO AUC 0.72–0.82 — [Belloli 2026, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/). The same marker framework was used earlier in a single centre (INSIGHT-preAD, 314 high-density EEGs; spectral, algorithmic complexity, wSMI) — [Gaubert et al. 2019, Brain](https://doi.org/10.1093/brain/awz150)
- **PSD + Hjorth + SampEn + microstates + LDA/SVM** (Xiangya, 765 HC/MCI/AD): 85.8% HC vs AD, 79.8% HC vs MCI, 70.0% 3-class — [Jiao 2023, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9912534/)
- **Classical features vs foundation models** (CAUEEG, subject-disjoint): classical macro-AUROC 0.734 vs REVE 0.568, CBraMod 0.669, BIOT 0.677 — [Zare 2026](https://arxiv.org/abs/2607.24519). This conflicts with Kim 2023's own classical baselines (RF 46.62%, linear SVM 52.33% vs CEEDNet 64–75%) — [GitHub README](https://github.com/ipis-mjkim/caueeg-ceednet). The likely explanation is the feature set (unverified): Zare's classical features vs Kim's simpler baselines.
- **Time-domain + band energy + DT/RF** (AHEPA 10/10/8): LOPO AD/CN 78.5% (DT), FTD/CN 86.3% (RF) — [Miltiadous 2021, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)
- **Nonlinear wavelet/graph features + SVM** (Florida/Duke, 80/12): 88–100% with non-nested selection — [Vicchietti 2023, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/)
- **Hjorth + DWT + KNN:** 97.64% (k-fold, abstract) vs 81.08% (LOSO, UNVERIFIED (secondary)) — [Safi & Safi 2021](https://doi.org/10.1016/j.bspc.2020.102338)
- **Riemannian:** Fruehwirt et al. 2017 combined "Riemannian tangent space mapping and elastic net regression" to predict MRI brain-atrophy markers from QEEG in "one of the largest prospective EEG AD trials ever conducted". This is regression, not diagnosis, and it is **pre-2018 (methodological precedent only)** (abstract) — [arXiv:1711.08359](https://arxiv.org/abs/1711.08359). The search found no 2018–2026 dementia classification paper using pyriemann or tangent-space features (log rows 9 and 15). Rutkowski et al. 2018 (arXiv:1811.12642) applied information-geometry classifiers to task-load EEG as a preliminary dementia digital biomarker — [arXiv](https://arxiv.org/abs/1811.12642) (search-snippet level).

### Inferences
- For a new study (including one benchmarking quantum ML against classical ML), the defensible classical baseline is relative band power (plus entropy/connectivity) with a linear SVM, LDA or RF. It should be evaluated with subject-grouped nested CV and subject-level aggregation. Riemannian tangent-space + logistic regression/SVM is an under-explored but natural compact baseline: it has strong BCI pedigree and few dementia applications.

### Gaps
- No subject-independent dementia study using LightGBM or XGBoost was extracted here.
- No head-to-head comparison of Riemannian vs PSD features for AD/MCI/FTD was found.

---

## BibTeX

```bibtex
@article{Vicchietti2023,
  author = {Vicchietti, M{\'a}rio L. and Ramos, Fernando M. and Betting, Luiz E. and Campanharo, Andriana S. L. O.},
  title = {Computational methods of {EEG} signals analysis for {Alzheimer's} disease classification},
  journal = {Scientific Reports}, year = {2023}, volume = {13}, number = {1}, pages = {8184},
  doi = {10.1038/s41598-023-32664-8}}

@article{Chang2023,
  author = {Chang, Jinwon and Chang, Chul},
  title = {Quantitative Electroencephalography Markers for an Accurate Diagnosis of Frontotemporal Dementia: A Spectral Power Ratio Approach},
  journal = {Medicina}, year = {2023}, volume = {59}, number = {12}, pages = {2155},
  doi = {10.3390/medicina59122155}}

@article{Safi2021,
  author = {Safi, Mehrnoosh Sadat and Safi, Seyed Mohammad Mehdi},
  title = {Early detection of {Alzheimer's} disease from {EEG} signals using {Hjorth} parameters},
  journal = {Biomedical Signal Processing and Control}, year = {2021}, volume = {65}, pages = {102338},
  doi = {10.1016/j.bspc.2020.102338}}

@article{Zheng2023,
  author = {Zheng, Xiaowei and Wang, Bozhi and Liu, Hao and Wu, Wencan and Sun, Jiamin and Fang, Wei and Jiang, Rundong and Hu, Yajie and Jin, Cheng and Wei, Xin and Chen, Steve Shyh-Ching},
  title = {Diagnosis of {Alzheimer's} disease via resting-state {EEG}: integration of spectrum, complexity, and synchronization signal features},
  journal = {Frontiers in Aging Neuroscience}, year = {2023}, volume = {15}, pages = {1288295},
  doi = {10.3389/fnagi.2023.1288295}}

@article{Ehteshamzad2024,
  author = {Ehteshamzad, Sharareh},
  title = {Assessing the Potential of {EEG} in Early Detection of {Alzheimer's} Disease: A Systematic Comprehensive Review (2000--2023)},
  journal = {Journal of Alzheimer's Disease Reports}, year = {2024}, volume = {8}, number = {1}, pages = {1153--1169},
  doi = {10.3233/ADR-230159}}

@article{Brookshire2024,
  author = {Brookshire, Geoffrey and Kasper, Jake and Blauch, Nicholas M. and Wu, Yunan Charles and Glatt, Ryan and Merrill, David A. and Gerrol, Spencer and Yoder, Keith J. and Quirk, Colin and Lucero, Ch{\'e}},
  title = {Data leakage in deep learning studies of translational {EEG}},
  journal = {Frontiers in Neuroscience}, year = {2024}, volume = {18}, pages = {1373515},
  doi = {10.3389/fnins.2024.1373515}}

@article{Miltiadous2021,
  author = {Miltiadous, Andreas and Tzimourta, Katerina D. and Giannakeas, Nikolaos and Tsipouras, Markos G. and Afrantou, Theodora and Ioannidis, Panagiotis and Tzallas, Alexandros T.},
  title = {Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification Method of {EEG} Signals and a Comparison of Validation Methods},
  journal = {Diagnostics}, year = {2021}, volume = {11}, number = {8}, pages = {1437},
  doi = {10.3390/diagnostics11081437}}

@article{Miltiadous2023data,
  author = {Miltiadous, Andreas and Tzimourta, Katerina D. and Afrantou, Theodora and Ioannidis, Panagiotis and Grigoriadis, Nikolaos and Tsalikakis, Dimitrios G. and Angelidis, Pantelis and Tsipouras, Markos G. and Glavas, Euripidis and Giannakeas, Nikolaos and Tzallas, Alexandros T.},
  title = {A Dataset of Scalp {EEG} Recordings of {Alzheimer's} Disease, Frontotemporal Dementia and Healthy Subjects from Routine {EEG}},
  journal = {Data}, year = {2023}, volume = {8}, number = {6}, pages = {95},
  doi = {10.3390/data8060095}}

@article{Kapoor2023,
  author = {Kapoor, Sayash and Narayanan, Arvind},
  title = {Leakage and the reproducibility crisis in machine-learning-based science},
  journal = {Patterns}, year = {2023}, volume = {4}, number = {9}, pages = {100804},
  doi = {10.1016/j.patter.2023.100804}}

@article{Varoquaux2018,
  author = {Varoquaux, Ga{\"e}l},
  title = {Cross-validation failure: Small sample sizes lead to large error bars},
  journal = {NeuroImage}, year = {2018}, volume = {180}, pages = {68--77},
  doi = {10.1016/j.neuroimage.2017.06.061}}

@article{Roy2019,
  author = {Roy, Yannick and Banville, Hubert and Albuquerque, Isabela and Gramfort, Alexandre and Falk, Tiago H. and Faubert, Jocelyn},
  title = {Deep learning-based electroencephalography analysis: a systematic review},
  journal = {Journal of Neural Engineering}, year = {2019}, volume = {16}, number = {5}, pages = {051001},
  doi = {10.1088/1741-2552/ab260c}}

@article{Lemm2011,
  author = {Lemm, Steven and Blankertz, Benjamin and Dickhaus, Thorsten and M{\"u}ller, Klaus-Robert},
  title = {Introduction to machine learning for brain imaging},
  journal = {NeuroImage}, year = {2011}, volume = {56}, number = {2}, pages = {387--399},
  doi = {10.1016/j.neuroimage.2010.11.004}}

@article{Cassani2018,
  author = {Cassani, Raymundo and Estarellas, Mar and San-Martin, Rodrigo and Fraga, Francisco J. and Falk, Tiago H.},
  title = {Systematic Review on Resting-State {EEG} for {Alzheimer's} Disease Diagnosis and Progression Assessment},
  journal = {Disease Markers}, year = {2018}, volume = {2018}, pages = {5174815},
  doi = {10.1155/2018/5174815}}

@article{PerezValero2021,
  author = {Perez-Valero, Eduardo and Lopez-Gordo, Miguel A. and Morillas, Christian and Pelayo, Francisco and Vaquero-Blasco, Miguel A.},
  title = {A Review of Automated Techniques for Assisting the Early Detection of {Alzheimer's} Disease with a Focus on {EEG}},
  journal = {Journal of Alzheimer's Disease}, year = {2021}, volume = {80}, number = {4}, pages = {1363--1376},
  doi = {10.3233/JAD-201455}}

@article{Tzimourta2021,
  author = {Tzimourta, Katerina D. and Christou, Vasileios and Tzallas, Alexandros T. and Giannakeas, Nikolaos and Astrakas, Loukas G. and Angelidis, Pantelis and Tsalikakis, Dimitrios and Tsipouras, Markos G.},
  title = {Machine Learning Algorithms and Statistical Approaches for {Alzheimer's} Disease Analysis Based on Resting-State {EEG} Recordings: A Systematic Review},
  journal = {International Journal of Neural Systems}, year = {2021}, volume = {31}, number = {5}, pages = {2130002},
  doi = {10.1142/S0129065721300023}}

@article{Modir2023,
  author = {Modir, Aslan and Shamekhi, Sina and Ghaderyan, Peyvand},
  title = {A systematic review and methodological analysis of {EEG}-based biomarkers of {Alzheimer's} disease},
  journal = {Measurement}, year = {2023}, volume = {220}, pages = {113274},
  doi = {10.1016/j.measurement.2023.113274}}

@article{Aviles2024,
  author = {Aviles, Marcos and S{\'a}nchez-Reyes, Luz Mar{\'i}a and {\'A}lvarez-Alvarado, Jos{\'e} Manuel and Rodr{\'i}guez-Res{\'e}ndiz, Juvenal},
  title = {Machine and Deep Learning Trends in {EEG}-Based Detection and Diagnosis of {Alzheimer's} Disease: A Systematic Review},
  journal = {Eng}, year = {2024}, volume = {5}, number = {3}, pages = {1464--1484},
  doi = {10.3390/eng5030078}}

@article{Rossini2020,
  author = {Rossini, P. M. and Di Iorio, R. and Vecchio, F. and Anfossi, M. and Babiloni, C. and Bozzali, M. and Bruni, A. C. and Cappa, S. F. and Escudero, J. and Fraga, F. J. and Giannakopoulos, P. and Guntekin, B. and Logroscino, G. and Marra, C. and Miraglia, F. and Panza, F. and Tecchio, F. and Pascual-Leone, A. and Dubois, B.},
  title = {Early diagnosis of {Alzheimer's} disease: the role of biomarkers including advanced {EEG} signal analysis. Report from the {IFCN}-sponsored panel of experts},
  journal = {Clinical Neurophysiology}, year = {2020}, volume = {131}, number = {6}, pages = {1287--1310},
  doi = {10.1016/j.clinph.2020.03.003}}

@article{Kim2023CAUEEG,
  author = {Kim, Min-jae and Youn, Young Chul and Paik, Joonki},
  title = {Deep learning-based {EEG} analysis to classify normal, mild cognitive impairment, and dementia: Algorithms and dataset},
  journal = {NeuroImage}, year = {2023}, volume = {272}, pages = {120054},
  doi = {10.1016/j.neuroimage.2023.120054}}

@article{Jiao2023,
  author = {Jiao, Bin and Li, Rihui and Zhou, Hui and Qing, Kunqiang and Liu, Hui and Pan, Hefu and Lei, Yanqin and Fu, Wenjin and Wang, Xiaoan and Xiao, Xuewen and Liu, Xixi and Yang, Qijie and Liao, Xinxin and Zhou, Yafang and Fang, Liangjuan and Dong, Yanbin and Yang, Yuanhao and Jiang, Haiyan and Huang, Sha and Shen, Lu},
  title = {Neural biomarker diagnosis and prediction to mild cognitive impairment and {Alzheimer's} disease using {EEG} technology},
  journal = {Alzheimer's Research \& Therapy}, year = {2023}, volume = {15}, number = {1}, pages = {32},
  doi = {10.1186/s13195-023-01181-1}}

@article{Masry2026,
  author = {Masry, Bahaa and Shahin, Anas and Karraz, George},
  title = {Montage-agnostic federated learning for privacy-preserving {Alzheimer's} disease classification from heterogeneous multi-site {EEG}},
  journal = {Scientific Reports}, year = {2026}, volume = {16}, pages = {33856},
  doi = {10.1038/s41598-026-65986-4}}

@article{Ieracitano2020,
  author = {Ieracitano, Cosimo and Mammone, Nadia and Hussain, Amir and Morabito, Francesco C.},
  title = {A novel multi-modal machine learning based approach for automatic classification of {EEG} recordings in dementia},
  journal = {Neural Networks}, year = {2020}, volume = {123}, pages = {176--190},
  doi = {10.1016/j.neunet.2019.12.006}}

@article{Gaubert2019,
  author = {Gaubert, Sinead and Raimondo, Federico and Houot, Marion and Corsi, Marie-Constance and Naccache, Lionel and Sitt, Jacobo Diego and Hermann, Bertrand and Oudiette, Delphine and Gagliardi, Geoffroy and Habert, Marie-Odile and Dubois, Bruno and De Vico Fallani, Fabrizio and Bakardjian, Hovagim and Epelbaum, St{\'e}phane},
  title = {{EEG} evidence of compensatory mechanisms in preclinical {Alzheimer's} disease},
  journal = {Brain}, year = {2019}, volume = {142}, number = {7}, pages = {2096--2112},
  doi = {10.1093/brain/awz150}}

@misc{Belloli2026,
  author = {Belloli, Laouen and Bruno, Nicol{\'a}s and Hernandez, Hernan and Cuadros, Jhosmary and Dellavale, Dami{\'a}n and Prado, Pavel and Anghinah, Renato and G{\"u}ntekin, Bahar and Hano{\u{g}}lu, L{\"u}tf{\"u} and Parra, Mario A. and Iba{\~n}ez, Agust{\'i}n and Sitt, Jacobo},
  title = {Generalizability of {EEG}-Based Dementia Classifiers: A Multicenter study of {Alzheimer's}, {MCI}, and {FTD}},
  howpublished = {medRxiv preprint}, year = {2026},
  doi = {10.64898/2026.07.28.26359133}}

@misc{Zare2026,
  author = {Zare, Marzieh},
  title = {A Negative-Control Protocol for Clinical {EEG} Foundation-Model Benchmarks: Dataset Identity and External-Cohort Stress Testing},
  howpublished = {arXiv:2607.24519}, year = {2026},
  doi = {10.48550/arXiv.2607.24519}}

@misc{Wang2026leakagesafe,
  author = {Wang, Haitian and Madarasingha, Chamara and Mahmud, Redowan and Krishna, Aneesh and Takechi, Ryu},
  title = {Leakage-Safe Empirical Benchmarking of {EEG}-Based Machine Learning Pipelines for Dementia Classification},
  howpublished = {arXiv:2609.22092}, year = {2026},
  doi = {10.48550/arXiv.2609.22092}}

@misc{Saini2025,
  author = {Saini, R. and Simistira Liwicki, F. and Rakesh, S. and Mokayed, H. and Acharya, S. and Singh, D. and Gupta, V. and Arpak, E. S. and Chakladar, D. D.},
  title = {Evaluating the Generalizability of {EEG}-Based {AI} Models in {Alzheimer's} and Dementia Diagnosis},
  howpublished = {medRxiv preprint}, year = {2025},
  doi = {10.1101/2025.09.10.25334048}}

@misc{Bomatter2025diversity,
  author = {Bomatter, Philipp and Gouk, Henry},
  title = {Is Limited Participant Diversity Impeding {EEG}-based Machine Learning?},
  howpublished = {arXiv:2503.13497}, year = {2025},
  doi = {10.48550/arXiv.2503.13497}}

@misc{Bomatter2026ood,
  author = {Bomatter, Philipp and Gouk, Henry},
  title = {{OOD} Detection for {EEG}-based Machine Learning in High-Risk Environments},
  howpublished = {arXiv:2608.17620}, year = {2026},
  doi = {10.48550/arXiv.2608.17620}}

@misc{Huang2026review,
  author = {Huang, Yingchao and Su, Yuhan and Wang, Xin and Yao, Shanshan},
  title = {Improving the Clinical Generalizability of Machine Learning-Based {Alzheimer's} Disease Detection Across Domains and Modalities: A Comprehensive Review},
  howpublished = {arXiv:2611.08188}, year = {2026},
  doi = {10.48550/arXiv.2611.08188}}

@misc{Fruehwirt2017,
  author = {Fruehwirt, Wolfgang and Gerstgrasser, Matthias and Zhang, Pengfei and Weydemann, Leonard and Waser, Markus and others},
  title = {Riemannian tangent space mapping and elastic net regularization for cost-effective {EEG} markers of brain atrophy in {Alzheimer's} disease},
  howpublished = {arXiv:1711.08359 (NIPS 2017 workshop)}, year = {2017},
  doi = {10.48550/arXiv.1711.08359}}

@misc{Rutkowski2018,
  author = {Rutkowski, Tomasz M. and others},
  title = {{AI} Neurotechnology for Aging Societies -- Task-load and Dementia {EEG} Digital Biomarker Development Using Information Geometry Machine Learning Methods},
  howpublished = {arXiv:1811.12642}, year = {2018},
  doi = {10.48550/arXiv.1811.12642}}
```
Notes on BibTeX: metadata for every DOI starting with 10.1 or 10.6 was checked against the Crossref API (log row 21). The arXiv DOIs use the standard 10.48550 scheme. The Fruehwirt and Rutkowski author lists are truncated ("others"), and their first names were taken from the search snippets.

---

## Synthesis

### (i) Credible performance range under subject-independent evaluation (non-ds004504 unless flagged)
| Task | Credible range | Evidence |
|---|---|---|
| AD vs HC | **AUC ≈ 0.72–0.83** (subject-level; within-center and leave-one-center-out); **ACC ≈ 77–86%** in single-center LOSO or held-out designs | Belloli 2026 Table 2; Miltiadous 2021 LOPO 78.5% (AHEPA, n=18); Jiao 2023 85.8% (subject independence unclear); Safi 2021 LOSO 81.08% (UNVERIFIED (secondary)). For reference on ds004504: 77.01% (dataset authors, secondary) to 87.69% ACC / AUC 0.912 (Wang 2026, leakage-safe). An unmodified raw-EEG CNN can fall to chance (53.0%; Brookshire 2024, AD vs SCI) |
| MCI vs HC | **AUC ≈ 0.52–0.69**; ACC ≈ 77–80% in one large single-center study with unclear subject independence | Belloli 2026 (LOCO 0.52–0.57; within 0.52–0.68); Jiao 2023 |
| HC / MCI / dementia (3-class) | **ACC ≈ 64–75%** (single DL models 64–70%, ensemble 74.66%); classical **macro-AUROC ≈ 0.72–0.74** | Kim 2023 (CAUEEG README); Jiao 2023 (70%); Zare 2026 |
| FTD vs HC | **AUC ≈ 0.63** (n.s., n=46); LOPO ACC 86.3% ± 7.1 in n=18 | Belloli 2026; Miltiadous 2021 (AHEPA) |
| AD vs FTD | **≈ chance (AUC 0.42–0.56)**; LOPO 73% ± 11 in n=20 | Belloli 2026; Miltiadous 2021 |
| Cross-site (new montage/site) | ACC ≈ 62–65%, AUC ≈ 0.68–0.73 | Masry 2026 (UNVERIFIED (secondary)) |

Red flags: binary AD vs HC ≥ 95%, or 3-class ≥ 90%, on fewer than about 100 subjects without an explicit subject-grouped split (Vicchietti 2023; Zheng 2023 [ds004504]; Safi k-fold). Per Varoquaux, CIs at n ≤ 100 are at least ±10 points, so differences of a few points between pipelines on small datasets are not interpretable.

### (ii) Documented magnitude of leakage inflation
- **Epoch/segment-level splits:** **+46.8 points** for a CNN on AD vs SCI (99.8% → 53.0%; Brookshire 2024). **+17.5 to +36.0 points** for classical classifiers on AD/CN (Miltiadous 2021; kNN worst). Up to +33.7 points on AD/FTD. +16.6 points for Hjorth+KNN (Safi 2021, UNVERIFIED (secondary)). +14.0 points even for a within-subject seizure task.
- **Prevalence:** 46 of 63 (73%) DNN-EEG clinical papers did not unambiguously use subject-based splits. In AD specifically, 4 of 8 were segment-based and 2 of 8 used both (Brookshire 2024, Table 1). Kapoor & Narayanan 2023 document leakage in 294 papers across 17 fields.
- **Site shift:** small for AD (LOCO AUC changes by −0.05 to +0.06 vs within-center). Substantial for MCI (0.68 → 0.57; Belloli 2026). Pooled multi-dataset benchmarks risk dataset-identity shortcuts, since identity is decodable at 1.000 (Zare 2026).
- **Non-nested selection, imbalance and in-sample evaluation:** documented as present (Vicchietti: 87.0% majority-class baseline, specificity as low as 41.7%; Chang: no held-out data; Jiao: accuracy-driven feature selection), but **not quantified** in dementia EEG (gap).

### (iii) Recommended reporting practices (consensus distilled from Cassani 2018, Brookshire 2024, Kapoor & Narayanan 2023, Varoquaux 2018, Belloli 2026, Zare 2026, Saini 2025, Aviles 2024)
1. **Split by subject** for every partition (train / validation / test), including hyperparameter search and early stopping: GroupKFold or LOSO, with nested CV for model selection. State this explicitly and give the number of test subjects per fold.
2. **Fit every data-dependent step inside the training fold**: scaling, feature selection, channel/band/epoch-length choice, PCA/ICA learned across subjects, augmentation (training only), and class re-weighting.
3. **Report subject-level metrics** by aggregating epoch predictions (e.g., mean probability). Report epoch-level metrics only as secondary, and show the distribution of per-subject accuracy.
4. Report **balanced accuracy, sensitivity, specificity, F1, ROC-AUC, the confusion matrix and the majority-class baseline**, with **CIs** (bootstrap over subjects or repeated CV) and **label-permutation tests**. Report calibration (e.g., Platt within nested folds) for clinical use.
5. **External validation**: leave-one-center-out or an independent cohort. When pooling datasets, run **negative controls** (dataset-identity decoding, label permutation) and check montage and patient overlap.
6. **Report cohorts and confounds**: diagnostic criteria, age, sex, education, medication, disease stage, MCI follow-up. Match or adjust for these, and report per-group demographics, since age gaps can drive EEG-slowing classifiers.
7. **Benchmark against a PSD baseline** with a linear model, and against strong classical feature sets, before claiming DL, foundation-model or quantum advantage.
8. **Describe epoching fully** (length, overlap, epochs per subject, rejection criteria), and release code, splits and, where possible, data (model info sheets, Kapoor & Narayanan).

---

### Log addendum (searches after the initial log)
| # | Engine / API | String / identifier | Returned | Included | Excluded (reason) |
|---|---|---|---|---|---|
| 21 | Crossref REST DOI lookup (batch) + PubMed esummary | 24 DOIs listed in the BibTeX; PMID 42619869 | 24 + 1 | all (metadata) | 0 |
| 22 | WebFetch | sdgresources.relx.com Safi 2021 page | HTTP 403 | 0 | blocked |
| 23 | WebFetch | link.springer.com 10.1038/s41598-026-65986-4 | redirect to login | 0 | blocked |
| 24 | medRxiv API + arXiv export API | 10.1101/2025.09.10.25334048; arXiv 2503.13497, 2608.17620, 2611.08188 | 4 | 4 (Saini 2025 flagged as ds004504) | 0 |
| 25 | WebFetch | frontiersin.org fnhum.2023.1190203 (to verify Safi LOSO) | interrupted | 0 | not processed |

**Final totals:** about 125 records seen; about 40 full texts, abstracts or records assessed. **Included: 14 primary or benchmark studies** (S1–S4, L1, L2, M1–M6, Wang 2026 and Saini 2025 as flagged ds004504 notes), **9 reviews** (Ehteshamzad, Cassani, Tzimourta, Perez-Valero, Aviles, Modir (metadata only), Rossini, Roy, Huang), and **6 methodological papers** (Brookshire's audit is counted under L1; Kapoor, Varoquaux, Lemm, Bomatter ×2, Fruehwirt/Rutkowski as Riemannian precedents).
