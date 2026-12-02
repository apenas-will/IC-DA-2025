# Quantum machine learning (QML) in healthcare, EEG, and neurodegenerative disease (2018–2026): what has been done and how fair the classical-vs-quantum comparisons were

> Scope: QML (quantum kernels/QSVM, VQC, QNN, hybrid quantum-classical networks, quantum annealing) applied to biomedical signals/EEG and to Alzheimer's disease (AD), dementia, MCI, FTD, and Parkinson's disease (PD). Produced 2026-12-01.
> Evidence labels: **[FT]** = number checked in the full text; **UNVERIFIED (abstract only)** = number taken from the abstract only (OpenAlex/Semantic Scholar/publisher abstract); **UNVERIFIED (secondary)** = number taken from another paper (review, search snippet, TLDR) and not checked in the primary source.
> "NR" = not reported in the material I could read. Paywalled IEEE/Elsevier/Springer full texts could not be retrieved, so many records are abstract-level only. A bulk download attempt of paywalled IEEE PDFs was refused by the permission system and was not retried.

## How was the literature identified and screened? (PRISMA-inspired log)

### Takeaway
About 520 title records (heavily overlapping) came from 14 OpenAlex queries, 1 Crossref query, 1 Semantic Scholar batch lookup and 3 web searches. Of these, about 90 unique candidates were screened by abstract, and about 50 primary studies plus 12 reviews were kept. Only 8 primary studies combine quantum ML, EEG and dementia/AD/MCI. All 8 are from 2023–2026 and most are conference papers or low-visibility journal papers.

### Cited Findings

**Search log (engine | exact string | filters | hits reported by engine | records screened | notes)**

| # | Engine | Search string | Filters | Engine total | Screened (title) | Relevant kept |
|---|---|---|---|---|---|---|
| 1 | Crossref API | `query.bibliographic=quantum EEG alzheimer` | prefix 10.1109 (IEEE), from 2024-06-01, rows=20 | n/a | 20 | 11 (identified seed IEEE 10847864 = DOI 10.1109/ACCESS.2025.3531979; ICSCAN-2026 EEG-AD; QAI-2025; Q-DIVER; TIM-2025 in-ear EEG; ICCES-2025; ICCE-2024; Access-2025 P300-ASD; ICASSP-2026 neonatal seizure (quantum-inspired)) |
| 2 | OpenAlex | `"quantum" EEG Alzheimer` | 2018–2026 | 2,966 | 40 | 6 (ICICT-2026 GSP+VQC; Palani 2025; Q-NeuroFormer; Jafari 2026 review; Sercek 2025 quantum-inspired; Vajiram 2026) |
| 3 | OpenAlex | `"quantum" EEG dementia` | 2018–2026 | 1,593 | 40 | 2 new (QuantumNeuroXAI 2026; Research Square autism QDWNN) |
| 4 | OpenAlex | `"quantum machine learning" EEG` | 2018–2026 | 892 | 60 | ~35 (incl. Ho et al. TCE-2025 EEG-dementia; Ho & Hung ISCAIE-2023; Umair BSPC-2026; QEEGNet; quEEGNet; Aksoy 2024; Lins 2024; Cattan 2023; Angrisani 2024; reviews) |
| 5 | OpenAlex | `"quantum" Alzheimer classification` | 2018–2026 | 11,940 | 50 | 14 (Belay 2024; Cappiello & Caruso 2025; Akpinar HPEC-2024; Amin 2025; CompressedMediQ; QBPM 2026; reviews) |
| 6 | OpenAlex | `"quantum machine learning" healthcare review` | 2018–2026 | 4,121 | 40 | 9 reviews |
| 7 | OpenAlex | `"quantum" Parkinson classification` | 2018–2026 | 9,426 | 40 | 6 (Cattan QMI-2025; Vatsavai 2025; Jenish FrAI-2026; Samitha 2026; PD conference papers) |
| 8 | OpenAlex | `"quantum support vector" EEG` | 2018–2026 | 165 | 40 | merged with #4 |
| 9 | OpenAlex | `"variational quantum" EEG` | 2018–2026 | 287 | 40 | merged with #4 |
| 10 | OpenAlex | `"quantum" frontotemporal dementia classification` | 2018–2026 | 523 | 30 | 2 (CompressedMediQ [ADNI+NIFD MRI]; Sercek [quantum-inspired]); **no EEG-FTD QML study found** |
| 11 | OpenAlex | `"quantum" "mild cognitive impairment" EEG` | 2018–2026 | 631 | 30 | 3 (ICICT-2026; Q-NeuroFormer; Dhiman 2026 appraisal) |
| 12 | OpenAlex | `"quantum annealing" EEG classification` | 2018–2026 | 122 | 30 | 2 (Mayo Clin Proc 2026 counterdiabatic features; DuoQ-EpiNet); no annealing-based AD/EEG classifier besides seed 3 |
| 13 | OpenAlex | `"quantum kernel" EEG` | 2018–2026 | 154 | 30 | 6 (Cui 2026 Sensors subject-independent; Poudel 2026 arXiv feature-matched; QBioBench 2026; Jha EPJ-QT 2025; sleep-deprivation bioRxiv 2026; fNIRS Sci Rep 2025) |
| 14 | OpenAlex | `"hybrid quantum" EEG Alzheimer` | 2018–2026 | 92 | 30 | 4 (Ramesh BMD-2025 EEG-AD; Kumar Sci Rep 2026; Choi arXiv 2405.01554; Dhiman 2026) |
| 15 | OpenAlex | `"quantum" EEG Parkinson classification` | 2018–2026 | run; output truncated | 0 | not screened (truncated output); PD covered by #7 |
| 16 | arXiv API | `quantum AND EEG AND Alzheimer`; `quantum AND EEG AND dementia`; `"quantum machine learning" AND EEG`; `quantum AND EEG AND frontotemporal` | — | failed (no response from export.arxiv.org) | 0 | arXiv preprints were still reached through OpenAlex/Semantic Scholar indexing |
| 17 | Europe PMC / NCBI ID converter | DOI→PMCID for 12 DOIs | — | failed (timeout / empty) | 0 | full texts were taken from publisher HTML instead |
| 18 | Semantic Scholar Graph API (batch) | 19 DOIs/arXiv IDs | fields: title, venue, externalIds, openAccessPdf, tldr, abstract | — | 19 | gave abstracts/TLDRs for paywalled papers |
| 19 | Web search | `Ho Hung "CS-EMD" EEG dementia quantum ...`; `Umair Song Wen Li federated ... OpenNeuro ...`; `Lins Canabarro "quantum machine learning for drowsiness detection ..."` | — | — | 30 | gave dataset hints (TUH for Ho; DROZY/5 subjects for Lins) |

**Full texts actually read [FT]:** Flöther 2023 (Cambridge HTML, first 100k characters); Avilés 2024 (MDPI HTML); Seth Aishwarya 2020 (TechScience PDF); Saranya & Menaka 2025 (IEEE Access OA PDF); Cappiello & Caruso (arXiv HTML v2); Bowles et al. 2024 (arXiv HTML, Sections I–V); CompressedMediQ (arXiv HTML v3); QEEGNet (arXiv HTML v3); Gupta et al. 2025 (npj Digit Med HTML); Belay et al. 2024 (Sci Rep HTML); Idzikowski et al. 2026 (MDPI HTML); Dhiman 2026 (IJIRT PDF).
**Full-text retrieval failures:** IEEE Xplore HTML (empty response); ScienceDirect (Umair BSPC-2026: HTTP 403); Mayo Clin Proc (HTTP 403); Springer (auth redirect: Aksoy 2024, Cattan 2025); arXiv 2401.06697v3 (HTTP 404).

**Eligibility.** Included: primary empirical studies, 2018–2026, that apply a gate-based or annealing quantum model (run on a simulator or hardware) to biomedical signals/EEG or to AD/dementia/MCI/FTD/PD, plus reviews of QML in health. Excluded, with reasons:
- *Quantum-inspired but fully classical:* Sercek et al. 2025 (Goldner–Harary "quantum-inspired" feature extractor + kNN); Gayathri et al. 2026 QuantumNeuroXAI ("does not rely on quantum hardware and is fully implemented using classical computational resources"); Padmaja et al. 2026 HQCNF ("quantum-inspired neural layers"; kept only as a flagged record); Bhatia & Lin ICASSP-2026 (quantum-inspired bosonic reservoir); Vatsavai et al. 2025 PD (a "simulatable" qSVM; kept as a borderline record); Heliyon 2024 "Pareto-optimal quantum dynamic optimization" (quantum-inspired optimizer); quantum-inspired evolutionary PD 2020; "Quantum ReLU" ESWA 2021 (a classical activation function).
- *Quantum physics/biology, not ML:* Shor et al. 2021 PLoS ONE ("p-adic quantum potential" EEG feature); Swan et al. 2022 "Quantum Neurobiology"; Miranda 2021 brain–quantum interface; quantum sensing of AD pathology (CLEO 2025); OPM-MEG papers.
- *Out of modality/task scope:* Singh et al. 2022 (facial-expression images); Alz-QNet 2025 (gene-interaction regression).
- *Not empirical, or low-credibility venues with no extractable methods:* Pasupuleti 2026; Nayak & Rashmi 2025; IJSREM 2025; "Utilitas Mathematica"/"J Neonatal Surgery"/"International Insurance Law Review" AD-QML papers (venue and topic do not match).
- *Classical-only EEG-AD work* (e.g., LEAD, ADformer, GNN papers): out of scope here, except seed 4.

### Inferences
- The EEG + dementia + QML intersection is very small: 8 primary records, mostly 2025–2026 conference or low-visibility journal papers. Only one (Ho et al. 2025, IEEE TCE) is in a mainstream IEEE Transactions journal, and it is not a biomedical journal.
- No study was found that applies QML to EEG-based FTD classification. Two studies use the OpenNeuro ds004504 AD/FTD/CN dataset (Indumathi & Sathyavani 2026, explicitly; Umair et al. 2026, "OpenNeuro", accession not confirmed), and neither abstract reports an FTD-specific evaluation.

### Gaps
- No arXiv API results, and no direct Google Scholar, Scopus or Web of Science access, so recall for preprints and non-indexed conference papers is limited.
- Paywalled full texts (IEEE TCE 2025, ISCAIE 2023, ICICT 2026, ICSCAN 2026, BSPC 2026, BMD 2025) could not be read. Their validation schemes (especially subject-level vs epoch-level splitting) are unverified.

## What are the four user-provided seed papers, and what do they report?

### Takeaway
Only two of the four seeds are primary QML studies (an EEG autism QSVM/QNN study and a 2020 EEG neuromarketing VQC/annealing/HQCNN study). The other two are reviews: one optimistic IBM-affiliated review of quantum computing in medicine, and one classical (non-quantum) systematic review of ML/DL for EEG-based AD detection.

### Cited Findings

#### Seed 1 — Flöther 2023 (review; not a primary study)
- **Citation:** Frederik F. Flöther (2023). "The state of quantum computing applications in health and medicine." *Research Directions: Quantum Technologies* 1, e10. DOI 10.1017/qut.2023.4. Published online 24 July 2023, open access. — [Cambridge](https://www.cambridge.org/core/journals/research-directions-quantum-technologies/article/state-of-quantum-computing-applications-in-health-and-medicine/8E23FBF2ECC711EA55D255E17BB3DC5F)
- **Affiliations and possible conflict of interest:** IBM Quantum (IBM Research Rüschlikon), Quantum Basel/uptownBasel, Basel Infinity Corp. The author declares no competing interests. — [Cambridge](https://www.cambridge.org/core/journals/research-directions-quantum-technologies/article/state-of-quantum-computing-applications-in-health-and-medicine/8E23FBF2ECC711EA55D255E17BB3DC5F)
- **Method:** narrative review of "over 40" clinical and medical proof-of-concept studies. Searched mainly Google Scholar and PubMed with Boolean terms such as "quantum machine learning" and "clinical". Gate-based (circuit-model) studies only; quantum annealing excluded. Areas: genomics/clinical research, diagnostics, treatments. [FT] — [Cambridge](https://www.cambridge.org/core/journals/research-directions-quantum-technologies/article/state-of-quantum-computing-applications-in-health-and-medicine/8E23FBF2ECC711EA55D255E17BB3DC5F)
- **Key claims:** QML has "rapidly evolved and shown to be competitive with classical benchmarks"; "most of the proof-of-concept studies in this review are based on quantum AI/ML methods." [FT] — [Cambridge](https://www.cambridge.org/core/journals/research-directions-quantum-technologies/article/state-of-quantum-computing-applications-in-health-and-medicine/8E23FBF2ECC711EA55D255E17BB3DC5F)
- **Neuro content:** EEG appears only through Aishwarya et al. 2020 (seed 3; VQC/QNN on neuromarketing EEG). AD appears through Kathuria et al. 2020 (quantum distance classifier on neuronal single-cell copy-number variation data) and Shahwar et al. 2022 (hybrid QNN on MRI). [FT] — [Cambridge](https://www.cambridge.org/core/journals/research-directions-quantum-technologies/article/state-of-quantum-computing-applications-in-health-and-medicine/8E23FBF2ECC711EA55D255E17BB3DC5F)
- **Self-stated caveats:** "many studies have considered downsized versions of the problems." The review nonetheless says the approaches are "already competitive" and that benefits should "generally" carry over to realistic problems. "Replicability is further complicated by the probabilistic nature of quantum computing." Simulator vs hardware is not systematically assessed. [FT] — [Cambridge](https://www.cambridge.org/core/journals/research-directions-quantum-technologies/article/state-of-quantum-computing-applications-in-health-and-medicine/8E23FBF2ECC711EA55D255E17BB3DC5F)

#### Seed 2 — Saranya & Menaka 2025 (primary; EEG autism) — structured record
- **citation:** S. Saranya, R. Menaka (2025). "A Quantum-Based Machine Learning Approach for Autism Detection Using Common Spatial Patterns of EEG Signals." *IEEE Access* 13:15739–15750. DOI 10.1109/ACCESS.2025.3531979 (IEEE Xplore document 10847864; published 20 Jan 2025). Identified via Crossref because the IEEE page returned empty. — [Crossref/IEEE](https://doi.org/10.1109/ACCESS.2025.3531979)
- **domain/modality:** neurodevelopmental (ASD); 3-electrode EEG (C3, C4, Cz), 500 Hz, Nihon Kohden. [FT]
- **dataset(s) and n:** private (Sri Ramachandra Institute; IEC/18/OCT/144/41). 10 ASD + 10 typically developing children = **20 subjects**; number of segments NR in the text I read. [FT]
- **task:** binary ASD vs TD.
- **classical preprocessing/feature reduction to n_qubits:** 0.53–70 Hz band-pass + 50 Hz notch → db4 wavelet (level 4) denoising → Butterworth filter bank (6 sub-bands, 8–32 Hz) → wavelet-based filter-bank regularized CSP (supervised) → log peak-to-peak amplitude. Enhanced set: Stockwell transform + Welch peak frequency + peak-to-peak = 24 features/segment → correlation-based feature selection to the **top 4 features** → 4 qubits. [FT]
- **quantum model:** (a) QSVM: fidelity quantum kernel with **amplitude embedding** (4 qubits). (b) QNN: dense layer (20% dropout) → two parallel **2-qubit** PennyLane layers (amplitude embedding + BasicEntanglerLayers, Pauli-Z readout) → 2-neuron output. Adam and SGD tried; best QNN with SGD. Hadamard gates applied before embedding. [FT]
- **simulator/hardware and shots:** PennyLane simulator on Google Colab (Python 3.7.12); shots NR (implicitly analytic). No hardware. [FT]
- **classical baselines:** SVM (RBF) and a 1-hidden-layer NN on the same C4–Cz features (Table 1). The electrode pair was chosen with the RBF-SVM on all data. Tuning of the baselines is NR. No classical baseline is reported on the enhanced 24→4 feature set that produced the 98.9% headline. [FT]
- **validation scheme:** single 80/20 train/test split, "ensuring subject independence ... data from each subject was kept exclusive to either the training or testing set" (Section IV-A). With 20 subjects this means ≈4 test subjects. No CV and no repetitions. CSP filters, the electrode pair and correlation-based feature selection appear to have been chosen on the full dataset (pipeline order in Fig. 1 / Section III), so leakage is possible. [FT]
- **subject_independent:** **Y (claimed)**. A single split; supervised spatial filtering and feature selection were not confirmed to be fold-internal.
- **reported metrics:** RBF-SVM by electrode pair: C3–C4 85.1%, C3–Cz 91.2%, C4–Cz 93.9% (Section IV-B). QSVM (amplitude embedding) 94.7%, QNN (SGD) 93.9% on C4–Cz (Table 2 / Discussion). QSVM on enhanced features **98.9%** (Abstract, Section IV-D, Fig. 8). [FT]
- **statistical testing:** **N** (no CIs, SDs or tests).
- **fairness assessment:** **unfair.** Reasons: the headline 98.9% has no classical counterpart on the same features. The quantum gain on matched features is +0.8 pp (94.7 vs 93.9) on a test set of ~4 children with no uncertainty. The model and feature selection were tuned on the same data. n=20.

#### Seed 3 — Seth Aishwarya et al. 2020 (primary; EEG cognitive state) — structured record
- **citation:** Aishwarya Seth, Vaishnav Abeer, B. Sathish Babu, K. N. Subramanya (2020). "Quantum Computational Techniques for Prediction of Cognitive State of Human Mind from EEG Signals." *Journal of Quantum Computing* 2(4):157–170. DOI 10.32604/jqc.2020.015018. — [TechScience](http://www.techscience.com/jqc/v2n4/41123)
- **domain/modality:** neuromarketing / cognitive state; 14-channel EEG. [FT]
- **dataset(s) and n:** Neuromarketing dataset of Yadava et al. 2017 (DOI 10.1007/s11042-017-4580-6): **25 subjects**, 14 channels, like/dislike labels for product images. [FT, Section 3.1]
- **task:** binary like vs dislike.
- **classical preprocessing/feature reduction to n_qubits:** DWT band separation, keeping **theta only** "to keep the complexity ... within the limits of available quantum computing technology". **Each channel is modeled separately** to reduce qubits. [FT, Section 3.1]
- **quantum model:** (a) HQCNN in TensorFlow Quantum: custom amplitude/phase rotation encoding, cluster-state QConv/QPool, 3 PQC blocks concatenated, then Dense layers. (b) VQC in PennyLane: **6 qubits** encoding up to 64 values per channel, **10 PQC layers**, Adam optimizer. (c) Quantum-annealing classifier: **QBoost** on the **D-Wave DW_2000Q_5 QPU** (2030 qubits). [FT, Sections 3.2–3.4]
- **simulator/hardware and shots:** HQCNN and VQC on simulators (TFQ, PennyLane); QBoost on real D-Wave hardware; shots/reads NR. [FT]
- **classical baselines:** **none.** [FT]
- **validation scheme:** train/test/validation split per channel; proportions and subject partitioning NR. [FT]
- **subject_independent:** **unclear.**
- **reported metrics:** validation accuracy per channel. HQCNN best 55.82% (ch. 7; Table 1). VQC best 55.43% (ch. 5; Table 2). QBoost training accuracy 82.78–87.15% vs validation 42.30–61.53% (Table 3); headline "up to **61.53%**" is the channel-5 QBoost validation accuracy, i.e., the best of 14 channels × 3 models, which is a selection effect. [FT]
- **statistical testing:** **N.**
- **fairness assessment:** **unfair / not a comparison.** No classical baseline. Results are near chance (most channels 43–56%), and the 61.53% is cherry-picked from 42 configurations. The large QBoost train–validation gap indicates overfitting.

#### Seed 4 — Avilés et al. 2024 (systematic review; **not quantum**)
- **Citation:** Marcos Avilés, Luz María Sánchez-Reyes, José Manuel Álvarez-Alvarado, Juvenal Rodríguez-Reséndiz (2024). "Machine and Deep Learning Trends in EEG-Based Detection and Diagnosis of Alzheimer's Disease: A Systematic Review." *Eng* 5(3):1464–1484. DOI 10.3390/eng5030078. Published 16 July 2024. — [MDPI](https://www.mdpi.com/2673-4117/5/3/78)
- **What it is:** a PRISMA systematic review of **classical** ML/DL for EEG-AD. No quantum methods. Scopus, WoS and PubMed; 425 records (PubMed 107, WoS 141, Scopus 177) → 241 after deduplication → **109 included**. The text says 2013–2023, but the search string's PUBYEAR limit is 2017–2023 (an internal inconsistency). [FT] — [MDPI](https://www.mdpi.com/2673-4117/5/3/78)
- **Findings:** SVM ≈30.57% of works, KNN ≈12.1%, CNN ≈8.91%, DT ≈7%, RNN ≈6.36% (Fig. 2/Table 6). Mean accuracy by feature domain: frequency 86.82%, temporal 86.81%, connectivity 88.58%, time–frequency 89.72%, combined 89.07%, "diverse methods" 92.575% (Section 3.8). ≈20% of articles reported no evaluation metrics. 19 papers omitted demographics. Most common montage: 19 electrodes; most common sampling rate: 256 Hz (22.22%). [FT] — [MDPI](https://www.mdpi.com/2673-4117/5/3/78)
- **What it does not assess:** validation scheme or subject independence, common-protocol baselines, statistical tests, or risk of bias. [FT] — [MDPI](https://www.mdpi.com/2673-4117/5/3/78)

### Inferences
- Seed 4 is useful as the classical reference point: pooled classical EEG-AD accuracies of ~87–93% are themselves inflated by unreported validation schemes. Any QML claim of >95% on EEG-AD should be read against that background.
- Seed 2 is typical of the field: a tiny cohort, a quantum model that wins on a feature set the classical model never saw, and no uncertainty estimates.

### Gaps
- For seed 2, the tables are images in the PDF. Precision/sensitivity/specificity values per model could not be extracted, and the number of segments per child is NR in the text I read.
- For seed 1, I read only the first 100k of 192k characters. The tail (outlook and tables) was not read.

## Which QML studies target EEG (or other modalities) in dementia/AD/MCI/FTD, and how fair are they?

### Takeaway
Eight EEG-based quantum studies of dementia/AD/MCI exist (2023–2026). The only one where quantum did *not* beat classical is the earliest (Ho & Hung 2023: quantum 81.67%/79.17% < classical). Later papers report 93.6–99.96%, but none shows subject-level validation with uncertainty and a tuned, feature-matched classical baseline in its available text. In other AD modalities (MRI, handwriting, fMRI), the most careful studies (Cappiello & Caruso, DARWIN; Choi et al., fMRI) show a negligible or near-chance quantum effect. A 2026 critical appraisal (15 AD studies) concludes that there is no credible evidence of quantum advantage.

### Cited Findings

#### D1 — Ho & Hung 2023 (EEG, healthy vs dementia)
- **citation:** Raymond Ho, Kevin Hung (2023). "Exploring Quantum Machine Learning for Electroencephalogram Classification." *2023 IEEE 13th Symposium on Computer Applications & Industrial Electronics (ISCAIE)*, pp. 392–397. DOI 10.1109/ISCAIE57739.2023.10165407. — [OpenAlex/IEEE](https://doi.org/10.1109/ISCAIE57739.2023.10165407)
- **domain/modality:** dementia; scalp EEG.
- **dataset(s) and n:** NR in abstract. The framework follows the authors' earlier CS-EMD pipeline (Ho & Hung 2022, MBEC), whose data source is reported in a search snippet as the TUH EEG Corpus — UNVERIFIED (secondary) — [web search](https://unpaywall.org/10.1007%2FS11517-022-02615-Y)
- **task:** binary healthy vs dementia.
- **preprocessing → n_qubits:** CS-EMD synchrony features (from the earlier framework); qubit count NR — UNVERIFIED (abstract only).
- **quantum model:** "a quantum classifier replaced the classical classifier"; type NR — UNVERIFIED (abstract only).
- **simulator/hardware:** "near-term quantum devices or quantum simulators" (unclear which) — UNVERIFIED (abstract only).
- **classical baselines:** the classical classifier of the same framework (same features), so inputs are plausibly matched; tuning NR.
- **validation scheme:** train-test split and an "n × k-fold cross-validation test."
- **subject_independent:** unclear.
- **reported metrics:** quantum **81.67%** (train-test split) and **79.17%** (n×k-fold CV); "the quantum approach did not produce higher classification accuracies than the classical classifier" — UNVERIFIED (abstract only) — [Semantic Scholar/OpenAlex abstract](https://doi.org/10.1109/ISCAIE57739.2023.10165407)
- **statistical testing:** NR.
- **fairness assessment:** **partially fair** (abstract level). Same features and pipeline with repeated CV, but tuning, subject partitioning and uncertainty are NR. Notably, it reports a *negative* result.

#### D2 — Ho, Hung, Chui, Fu, Wu 2025 (EEG, healthy vs dementia; IEEE TCE)
- **citation:** Raymond Ho, Kevin Hung, Kwok Tai Chui, Yaru Fu, Ho-Chun Wu (2025). "EEG-Based Dementia Classification Using CS-EMD Synchrony Features and Quantum Machine Learning." *IEEE Transactions on Consumer Electronics* 71(2):2849–2863. DOI 10.1109/TCE.2025.3548303. — [OpenAlex/IEEE](https://doi.org/10.1109/TCE.2025.3548303)
- **domain/modality:** dementia; scalp EEG.
- **dataset(s) and n:** "real EEG data" (abstract). The Dhiman 2026 appraisal lists it as "Temple University Hosp / 120 subjects" — UNVERIFIED (secondary) — [Dhiman 2026, Table II](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf)
- **task:** binary healthy vs dementia.
- **preprocessing → n_qubits:** cardinal-spline EMD (CS-EMD) decomposition → synchrony features; qubit count NR.
- **quantum model:** VQC, QSVM and QNN compared; QNN best. Encoding/ansatz NR — UNVERIFIED (abstract only).
- **simulator/hardware:** "Simulator" per Dhiman 2026 — UNVERIFIED (secondary).
- **classical baselines:** SVM and NN, presumably on the same synchrony features (abstract says "compared"); tuning NR.
- **validation scheme:** NR in abstract.
- **subject_independent:** unclear.
- **reported metrics:** QNN accuracy **96.58%**, specificity 97.11%, precision 96.83%, sensitivity 96.34%, F1 96.28%, AUC 97.69%, MCC 0.9320, Kappa 0.9268. Versus the runner-up classical NN: **+8.92 pp accuracy**, +12.03 specificity, +13.49 precision, +5.57 sensitivity, +10.29 F1, +3.75 AUC, +17.83 MCC, +18.90 Kappa — UNVERIFIED (abstract only) — [abstract](https://doi.org/10.1109/TCE.2025.3548303)
- **statistical testing:** NR in abstract.
- **fairness assessment:** **unclear → likely partially fair at best.** Same features for all models is plausible. However, the same group's 2023 paper found quantum < classical with the same CS-EMD features, and their 2022 classical SVM reached 90% (UNVERIFIED (secondary), [web search summary](https://scholars.hkmu.edu.hk/en/publications/eeg-analysis-and-classification-based-on-cardinal-spline-empirica/)). An 8.9 pp swing in favor of quantum needs scrutiny of tuning and of epoch- vs subject-level splitting, which the abstract does not report.

#### D3 — Babu et al. 2026 (EEG, AD/MCI/HC; GSP + VQC)
- **citation:** Pentapati Kalyan Babu, Chandrabhotla Sridhara Syam, Jata Nikhilesh, Ballipadu Rishyan, Gubbala Adi Shankar, M. Srikanth (2026). "Graph Signal Processing-based EEG Analysis with Quantum Machine Learning for Early Detection of Alzheimer's Disease." *2026 International Conference on Inventive Computation Technologies (ICICT)*, pp. 665–672. DOI 10.1109/ICICT68280.2026.11510945. — [OpenAlex/IEEE](https://doi.org/10.1109/ICICT68280.2026.11510945)
- **domain/modality:** AD/MCI; multichannel EEG.
- **dataset(s) and n:** **162** subjects (AD, MCI, healthy controls); dataset name NR — UNVERIFIED (abstract only).
- **task:** AD/MCI/HC (3-class or binary; unclear).
- **preprocessing → n_qubits:** phase-locking value (PLV) functional connectivity graphs → graph Fourier transform spectral features → VQC; qubits NR.
- **quantum model:** VQC; encoding/ansatz NR.
- **simulator/hardware:** NR.
- **classical baselines:** "conventional models" (unspecified); an ablation of GSP vs QML is mentioned.
- **validation scheme:** NR.
- **subject_independent:** unclear.
- **reported metrics:** accuracy **94.6**, sensitivity 93.2, specificity 95.8, AUC 0.968 — UNVERIFIED (abstract only).
- **statistical testing:** NR.
- **fairness assessment:** **unclear (insufficient reporting at abstract level).**

#### D4 — Indumathi R & Sathyavani N 2026 (EEG, AD; OpenNeuro ds004504)
- **citation:** Indumathi R, Sathyavani N (2026). "Quantum-Enhanced EEG Feature Extraction for Alzheimer's Disease Detection Using a Hybrid Deep Neural Network." *2026 International Conference on System, Computation, Automation and Networking (ICSCAN)*, pp. 1–5. DOI 10.1109/ICSCAN66520.2026.11588460. — [OpenAlex/IEEE](https://doi.org/10.1109/ICSCAN66520.2026.11588460)
- **domain/modality:** AD; resting-state EEG.
- **dataset(s) and n:** **OpenNeuro ds004504** (the Miltiadous et al. 2023 AD/FTD/CN dataset, [Data 8(6):95](https://doi.org/10.3390/data8060095); n not stated in abstract). The use of FTD subjects is NR.
- **task:** AD detection (classes NR).
- **preprocessing → n_qubits:** 5-s segments → **285 engineered descriptors** (band powers, amplitude statistics, Hjorth) → **PCA to 40 components** → **ten independent 4-qubit circuits**. — UNVERIFIED (abstract only)
- **quantum model:** PennyLane AngleEmbedding + CNOT entanglement, used as a quantum *feature extractor*. 40 quantum features are concatenated with the 285 classical ones (325-dim) and fed to a classical "StrongHybridQCNN" classifier. — UNVERIFIED (abstract only)
- **simulator/hardware:** PennyLane (simulator implied).
- **classical baselines:** NR in abstract.
- **validation scheme:** NR. The unit is the 5-s *segment*, so there is a risk of epoch-level leakage if splits are not subject-grouped.
- **subject_independent:** unclear.
- **reported metrics:** **none in the abstract.**
- **statistical testing:** NR.
- **fairness assessment:** **unclear.** Note the design: the quantum features are an *addition* to the full classical vector, so the right control is the same classifier on the 285 classical features alone (an ablation), which the abstract does not mention.

#### D5 — Umair, Song, Wen, Li 2026 (EEG, neurological disorders; federated QML)
- **citation:** Muhammad Umair, Bo Song, Peng Paul Wen, Yan Li (2026). "Federated learning-driven quantum models for EEG-based neurological disorder classifications." *Biomedical Signal Processing and Control* 131:111685. DOI 10.1016/j.bspc.2026.111685. — [OpenAlex/Elsevier](https://doi.org/10.1016/j.bspc.2026.111685)
- **domain/modality:** neurological disorders; EEG.
- **dataset(s) and n:** "OpenNeuro" (accession NR in abstract) and the TUH EEG Corpus; multiclass. — UNVERIFIED (abstract only)
- **task:** multiclass disorder classification.
- **preprocessing → n_qubits:** NR.
- **quantum model:** QSVM, VQC, QCNN; details NR.
- **simulator/hardware:** NR (simulator presumed).
- **classical baselines:** EEGNetv1, EEGNetv4, EEG-ITNet, EEGInception. These are end-to-end DL on raw EEG, so inputs probably differ from the quantum models.
- **validation scheme:** 5 federated clients, each with "80/20 splits." Whether splits are by subject is NR.
- **subject_independent:** unclear.
- **reported metrics:** OpenNeuro: QSVM **93.57%** vs EEGNetv1 **96.92%**. TUH: QCNN **94.52%** vs EEGInception **92.38%**. Conclusion: quantum "comparable" to tailored EEG DL. — UNVERIFIED (abstract only) — [abstract](https://doi.org/10.1016/j.bspc.2026.111685)
- **statistical testing:** NR.
- **fairness assessment:** **partially fair / unclear.** The DL baselines are strong, but inputs differ, so it is not a feature-matched comparison. The split unit is unknown. The quantum model loses on OpenNeuro and wins on TUH.

#### D6 — Palani et al. 2025 (EEG, AD; "multi-channel quantum cascaded visual attention NN")
- **citation:** Dharmendran Palani, Vadivelan Ramu, Prabu Selvam, Krishna Prakash Arunachalam (2025). "Early Detection of Alzheimer's Disease in EEG Signals Using a Multi-Channel Quantum Cascaded Visual Attention Neural Network." *Biomedical Materials & Devices* 4(3):3545–3567. DOI 10.1007/s44174-025-00462-7. — [OpenAlex](https://doi.org/10.1007/s44174-025-00462-7)
- **All methodological fields:** NR. No abstract was available in OpenAlex or Semantic Scholar. The Semantic Scholar TLDR claims "very high accuracy" — UNVERIFIED (secondary) — [Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s44174-025-00462-7)
- **fairness assessment:** **cannot be assessed.** It is unclear whether "quantum" means a real quantum circuit or "quantum-inspired."

#### D7 — Ramesh et al. 2025 (EEG, AD; quantum-classical graph attention)
- **citation:** B. Ramesh, Elangovan Muniyandy, Krishna Prakash Arunachalam, S. Mythili (2025). "Enhanced Alzheimer's Disease Identification from Central Lobe EEG Using Multi-Aspect Quantum-Classical Graph Attention Networks Optimized by Improved Orca Predation." *Biomedical Materials & Devices*. DOI 10.1007/s44174-025-00602-z. — [OpenAlex](https://doi.org/10.1007/s44174-025-00602-z)
- **dataset(s) and n:** CAUEEG, "very small — AD 12". **Accuracy 99.96%** on a simulator — UNVERIFIED (secondary) — [Dhiman 2026, Table II](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf)
- **Other fields:** NR.
- **fairness assessment:** **likely unfair.** 99.96% from ~12 AD subjects is implausible without epoch-level leakage, and a metaheuristic ("orca predation") tuned the model.

#### D8 — Reddy & Vempati 2026 (multimodal incl. EEG; AD/PD/MCI)
- **citation:** C. Chandrasekhar Reddy, Raveendrababu Vempati (2026). "Q-NeuroFormer: A Hybrid Deep Quantum Transformer Architecture for Early Neurodegenerative Disease Diagnosis using Multimodal Data." *ICoICI 2026*, pp. 1663–1670. DOI 10.1109/ICOICI69824.2026.11724310. — [OpenAlex](https://doi.org/10.1109/ICOICI69824.2026.11724310)
- **modality:** MRI, PET, EEG and clinical data; a PQC is used for "quantum feature embedding and optimisation." Datasets: "publicly accessible neurodegenerative datasets." **No numbers in abstract** — UNVERIFIED (abstract only).
- **fairness assessment:** **cannot be assessed.** It is unclear whether subjects have all modalities, which suggests possibly unpaired data fusion.

#### Excluded but informative contrast — Sercek et al. 2025 (quantum-inspired, classical)
- Sercek et al. (2025), *Cognitive Neurodynamics* 19:71, DOI 10.1007/s11571-025-10249-7: EEG of **134 AD + 113 non-AD** patients, a "quantum-inspired" Goldner–Harary pattern feature extractor plus kNN, **LOSO CV accuracy 88.17%**. Not QML (fully classical), but it is a rare *subject-independent* EEG-AD benchmark for comparison — UNVERIFIED (abstract only) — [Springer/OpenAlex](https://doi.org/10.1007/s11571-025-10249-7)

#### A1 — Cappiello & Caruso 2025 (handwriting, AD; DARWIN) — the most careful AD-QML study found
- **citation:** Giacomo Cappiello, Filippo Caruso (2025). "Quantum AI for Alzheimer's disease early screening." *Neurocomputing* 647:130565. DOI 10.1016/j.neucom.2025.130565. arXiv:2405.00755 (v2, 21 Dec 2024). — [arXiv](https://arxiv.org/html/2405.00755)
- **domain/modality:** AD; handwriting dynamics (tabular).
- **dataset(s) and n:** DARWIN: **174 participants** (89 AD, 85 healthy), 25 tasks × 18 features. [FT]
- **task:** binary AD vs healthy.
- **preprocessing → n_qubits:** standardize → **PCA to 24 components** → re-standardize; 24 rotation parameters loaded on **6, 8 or 12 qubits**. Task-level variant: 18 features → 9 qubits. [FT]
- **quantum model:** fidelity quantum-kernel SVC (scikit-learn SVC with a precomputed kernel). Feature map: alternating Rx/Ry layers with CZ/CX entanglers; bandwidth b=0.4 chosen for accuracy. SVC C=1.0 (defaults). No VQC was trained in the main analysis. [FT]
- **simulator/hardware and shots:** Qiskit Aer, **256 shots**. Noisy run on "Fake Melbourne" (a 14-qubit fake IBM backend). **No real hardware** (free-plan time limits). [FT]
- **classical baselines:** SVC (grid over kernel, C, gamma, tol), kNN (grid), Decision Tree (grid), on the same features and splits. Classical models were tuned on a **larger** grid than the quantum model (only the bandwidth was tuned). [FT]
- **validation scheme:** ShuffleSplit with 20 splits of 60/20/20 train/validation/test. Hyperparameters were chosen on validation, then the model was retrained on train+validation. One row per subject, so splits are subject-level by construction. Standardization and PCA appear to be fit before splitting (possible leakage). [FT]
- **subject_independent:** **Y** (one sample per subject).
- **reported metrics (Table 1, mean ± SD over 20 splits):** classical SVC **85.28 ± 7.46**, kNN 69.57 ± 8.20, DT 73.57 ± 5.26; QSVC 6q 83.57 ± 4.59, 8q 83.14 ± 4.51, **12q 88.29 ± 4.69**. Table 2 (feature subsets): mixed results (e.g., memory/dictation classical 79.28 vs quantum 78.57). Table 3 (task-level voting): 85.71 ± 3.59 vs 86.00 ± 4.30. Table 4 (noise, single split): Aer 6q/8q/12q = 72.86/62.86/77.14; Fake Melbourne = 77.14/64.29/77.14. [FT]
- **statistical testing:** **N** (SDs only; no tests).
- **fairness assessment:** **partially fair.** Same features, same splits, subject-level, repeated splits with SDs, and tuned classical baselines are all good. However: no significance test; the +3.0 pp advantage is well inside the SDs; the qubit count and bandwidth were selected by test-relevant accuracy; PCA/scaling may have been fit on all data; there is no hardware run. The authors' conclusion that quantum "generally perform[s] better" is not supported statistically. Dhiman 2026 calls this the most careful AD-QML study, with "advantage smaller than its own error bars" — [Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf)

#### A2 — Akpinar 2024 (handwriting, AD; VQC)
- **citation:** Emine Akpinar (2024). "Quantum Machine Learning in the Cognitive Domain: Alzheimer's Disease Study." *2024 IEEE High Performance Extreme Computing Conference (HPEC)*, pp. 1–6. DOI 10.1109/HPEC62836.2024.10938482; arXiv:2401.06697. — [arXiv abs](https://arxiv.org/abs/2401.06697)
- **modality/dataset:** handwriting (DARWIN implied by topic; n NR on the abstract page).
- **quantum model:** VQC "with fewer circuit elements"; qubits/hardware NR.
- **baselines/metrics:** "comparable classification performance to classical methods"; numbers NR — UNVERIFIED (abstract only). The full text (v3 HTML) returned 404.
- **subject_independent:** unclear. **Statistical testing:** NR.
- **fairness assessment:** **cannot be assessed** (no numbers retrieved).

#### A3 — Belay, Walle, Haile 2024 (MRI, AD stages; ensemble CNN + QSVM)
- **citation:** Abebech Jenber Belay, Yelkal Mulualem Walle, Melaku Bitew Haile (2024). "Deep Ensemble learning and quantum machine learning approach for Alzheimer's disease detection." *Scientific Reports* 14:14196. DOI 10.1038/s41598-024-61452-1. — [Nature](https://www.nature.com/articles/s41598-024-61452-1)
- **domain/modality:** AD stages; 2D structural MRI slices.
- **dataset(s) and n:** "ADNI 1 and ADNI 2 from the Kaggle databases (ADNI_Extracted_Axial)", merged. Four classes (non-demented, very mild, mild, moderate). Counts are in Table 1, which I could not extract. [FT]
- **preprocessing → n_qubits:** crop, resize 176×208 → 128×128 "due to hardware limitations", adaptive median filter, augmentation (shift 0–10%, zoom 0–8%) on the training set. Customized VGG16 + ResNet50 ensemble features → dense layer → "**5 qubits**". [FT]
- **quantum model:** Qiskit QSVM with a 5-qubit feature map (type NR in the text I read); "optimized ... by adding the hyper parameters". [FT]
- **simulator/hardware and shots:** "We used 5 qubit quantum hardware or simulator" (ambiguous); shots NR. [FT]
- **classical baselines:** classical SVM on the same ensemble features; tuning of the classical SVM NR. [FT]
- **validation scheme:** image/slice-level split (proportions not found in the text I read). No subject-level grouping reported. [FT]
- **subject_independent:** **N / unclear** (slice-level Kaggle data; Dhiman 2026 flags 10 of 11 MRI AD-QML studies for slice-level splits).
- **reported metrics:** Ensemble + classical SVM **86.78%** accuracy, AUC 90.53% (Table 4). VGG+QSVM 95.65% (AUC 98.85%); ResNet+QSVM 91.56% (AUC 97.87%); **ensemble + QSVM 99.89%**, AUC 99.99%, F1 98.37 (Table 5 / Abstract). [FT]
- **statistical testing:** **N.**
- **fairness assessment:** **unfair.** A 13-pp jump from changing only the SVM kernel on 5 features is implausible without leakage or unequal tuning. Slice-level splitting, unclear hardware, and no uncertainty.

#### A4 — Shahwar et al. 2022 (MRI, AD; quantum transfer learning)
- **citation:** Tayyaba Shahwar, Junaid Zafar, Ahmad Almogren, Haroon Zafar, Ateeq Ur Rehman, Muhammad Shafiq, Habib Hamam (2022). "Automated Detection of Alzheimer's via Hybrid Classical Quantum Neural Networks." *Electronics* 11(5):721. DOI 10.3390/electronics11050721. — [MDPI](https://www.mdpi.com/2079-9292/11/5/721)
- **dataset/n:** **6400 labeled MRI scans**, 2 classes (demented vs non-demented; Kaggle per Dhiman 2026).
- **preprocessing → qubits:** ResNet34 512-d features → quantum variational circuit → 4-feature output; depth **6 layers**; Adam lr 1e-4; 20 epochs.
- **simulator:** PennyLane, qiskit.aer, qiskit.basicaer (simulators only).
- **baseline:** classical transfer learning (ResNet34) **92%** vs hybrid **97.2%** test (training 99.1%).
- **validation:** image-level; subject_independent **N/unclear**; statistical testing **N**.
- All of the above are UNVERIFIED (abstract only) — [Semantic Scholar abstract](https://doi.org/10.3390/electronics11050721)
- **fairness assessment:** **unfair / unclear.** Image-level Kaggle data, a single run, no tests; classical head tuning NR.

#### A5 — Amin et al. 2025 (MRI, dementia; QCNN + knowledge distillation)
- **citation:** Javeria Amin, Muhammad Umair Ali, Muhammad Zubair Islam, Seungwon Lee (2025). "Quantum AI for psychiatric diagnosis: enhancing dementia classification with quantum machine learning." *Frontiers in Psychiatry* 16:1648060. DOI 10.3389/fpsyt.2025.1648060. — [Frontiers](https://doi.org/10.3389/fpsyt.2025.1648060)
- **dataset/n:** ADNI-1, ADNI-2, OASIS-2 MRI.
- **preprocessing → qubits:** central ROI; **2×2 patches → 4 qubits** with RY encoding + entangling PQC (quanvolution) → classical CNN; teacher-student KD.
- **simulator/hardware:** simulator (per Dhiman 2026, secondary).
- **baselines:** "state-of-the-art approaches" (literature comparison).
- **validation:** NR; Dhiman lists "6400 MRI slice", suggesting slice-level.
- **metrics:** without KD 0.9523 (ADNI-1), 0.9611 (ADNI-2), 0.9412 (OASIS-2); with KD up to **0.9978**.
- **statistical testing:** NR.
- All of the above are UNVERIFIED (abstract only) — [abstract](https://doi.org/10.3389/fpsyt.2025.1648060)
- **fairness assessment:** **unfair / unclear.** Literature comparisons and probable slice-level data; the 4-qubit quanvolution's contribution is not isolated by ablation in the abstract.

#### A6 — Chen et al. 2025 "CompressedMediQ" (MRI; ADNI + NIFD/FTD; QSVM)
- **citation:** Kuan-Cheng Chen, Yi-Tien Li, Tai-Yu Li, Chen-Yu Liu, Po-Heng (Henry) Lee, Cheng-Yu Chen (2025). "CompressedMediQ: Hybrid Quantum Machine Learning Pipeline for High-Dimensional Neuroimaging Data." *2025 IEEE ICASSP Workshops (ICASSPW)*, pp. 1–5. DOI 10.1109/ICASSPW65056.2025.11011218; arXiv:2409.08584. — [arXiv](https://arxiv.org/html/2409.08584)
- **domain/modality:** dementia staging; structural MRI (VBM). Uses **NIFD (frontotemporal dementia)** together with ADNI. [FT]
- **dataset(s) and n:** six CDR-SB-based classes (normal, questionable, very mild, mild, moderate, severe); subject and scan counts **NR**. [FT]
- **preprocessing → n_qubits:** SPM12 segmentation + DARTEL + Jacobian modulation → CNN (4 conv modules + 4×32 FC) → **PCA to 8 features** (≈8 qubits implied). [FT]
- **quantum model:** QSVM with a Z-product (Pauli/ZZ-type) feature map (Eq. 1); reps NR. [FT]
- **simulator/hardware and shots:** NR (HPC classical nodes for preprocessing). [FT]
- **classical baselines:** "classical SVM"; kernel, tuning and same-feature use NR. [FT]
- **validation scheme:** NR. **subject_independent:** unclear.
- **reported metrics:** QSVM **96.1%** vs classical SVM **78.8%** overall accuracy (Fig. 5 caption). Quantum per-class precision: NC 98%, questionable 99%, very mild 91%. Classical mild/moderate confusion up to 36%. [FT]
- **statistical testing:** **N.**
- **fairness assessment:** **unfair / unverifiable.** No dataset sizes, splits or baseline details. A 17-pp quantum gain on 8 PCA features from a kernel change is implausible without unequal tuning or leakage. This is the only QML work found that touches FTD data, and it uses MRI, not EEG.

#### A7 — Akpinar & Oduncuoğlu 2026 (MRI, AD stages; parallel quantum circuits)
- **citation:** Emine Akpinar, Murat Oduncuoğlu (2026). "Quantum Model Parallelism for MRI-Based Classification of Alzheimer's Disease Stages." arXiv:2602.00128. — [arXiv](https://arxiv.org/abs/2602.00128)
- **What the abstract says:** two parallel circuits with rotation + entanglement blocks on a simulator; two MRI datasets; Gaussian-noise robustness test; compared against five classical transfer-learning models with "higher classification accuracy ... fewer circuit parameters." No numbers in the abstract — UNVERIFIED (abstract only).
- **subject_independent:** unclear. **Statistical testing:** NR.
- **fairness assessment:** **cannot be assessed.**

#### A8 — Choi et al. 2025 (rs-fMRI, early cognitive impairment; 1D-CNN + QCNN)
- **citation:** Junggu Choi, Tak Hur, Daniel K. Park, Na-Young Shin, Seung-Koo Lee, Hakbae Lee, Sanghoon Han (2025). "Early-stage detection of cognitive impairment by hybrid quantum-classical algorithm using resting-state functional MRI time-series." *Knowledge-Based Systems* 310:112922. DOI 10.1016/j.knosys.2024.112922; arXiv:2405.01554. — [arXiv](https://arxiv.org/abs/2405.01554)
- **What is known:** classical 1D conv + QCNN on ROI time series (116 AAL regions); simulator; "higher balanced accuracies than classical CNNs under similar training conditions" — UNVERIFIED (abstract only). Dhiman 2026 reports **ADNI, 365 individuals, balanced accuracy 0.581 (≈ chance)** under careful subject-level evaluation — UNVERIFIED (secondary) — [Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf)
- **fairness assessment:** **partially fair** (matched architecture and subject-level). This is an honest near-chance result: the quantum "gain" sits on a near-chance baseline.

#### A9 — Kumar et al. 2026 (MRI, AD; CNN features + VQC; with statistical tests)
- **citation:** Tajinder Kumar, Neha Chachra, Purushottam Sharma, Vikram Verma, Chaman Verma, Zoltán Illés (2026). "An efficient hybrid quantum machine learning framework for Alzheimer classification." *Scientific Reports* 16:37796. DOI 10.1038/s41598-026-64291-4. — [Nature](https://doi.org/10.1038/s41598-026-64291-4)
- **What is known:** pretrained CNN features → VQC. Mean accuracy **≈93%**, "similar to deep CNN models, including ResNet and DenseNet (94%)", and ~6 pp above MobileNet/shallow CNNs. Reports cross-validation, confidence intervals, paired significance tests and effect sizes. Hybrid reportedly better with limited training data — UNVERIFIED (abstract only).
- **subject_independent:** unclear (MRI benchmark datasets).
- **fairness assessment:** **partially fair** (abstract level). Statistical testing is present, and the quantum model does *not* beat strong CNNs.

#### A10 — Kathuria et al. 2020 (single-cell CNV genomics, AD; IBM hardware)
- **citation:** Kunal Kathuria, Aakrosh Ratan, Michael McConnell, Stefan Bekiranov (2020). "Implementation of a Hamming distance–like genomic quantum classifier using inner products on ibmqx2 and ibmq_16_melbourne." *Quantum Machine Intelligence* 2:7. DOI 10.1007/s42484-020-00017-7. — [Crossref](https://doi.org/10.1007/s42484-020-00017-7)
- **What is known:** a quantum distance classifier on copy-number-variation features from neuronal single-cell samples, run on IBM hardware (ibmqx2, ibmq_16_melbourne) — UNVERIFIED (secondary: Flöther 2023 + Crossref title). Metrics NR.
- **fairness assessment:** **cannot be assessed.**

#### Parkinson's disease (PD) records
- **P1 — Vatsavai, Iyer, Nair 2025.** "A quantum inspired machine learning approach for multimodal Parkinson's disease screening." *Sci Rep* 15:11660. DOI 10.1038/s41598-025-95315-0. mPower dataset ("150,000 samples"; voice, gait, tapping, demographics) → 64 features → Random-Forest feature selection (>80th percentile) → "simulatable qSVM" run on standard hardware. Accuracy **90%**, F1 0.90, AUC 0.98, "surpassing benchmark models." Subject-level splitting NR; statistical testing NR. All UNVERIFIED (abstract only) — [Nature](https://doi.org/10.1038/s41598-025-95315-0). **Fairness: unclear.** mPower has many recordings per participant, so the leakage risk is high if splits are by sample.
- **P2 — Cattan, Olmos, Chauhan, Martínez 2025.** "Parkinson disease classification: a comparison of quantum and RBF kernels using support vector machine." *Quantum Machine Intelligence* 7:64. DOI 10.1007/s42484-025-00286-0. Gait videos → covariance matrices (Riemannian/CSP features) → SVM with a quantum kernel vs an RBF kernel on the *same* features. CSP improved results over the prior state of the art. UNVERIFIED (secondary: Semantic Scholar TLDR) — [Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s42484-025-00286-0). **Fairness: likely partially fair by design** (kernel-swap on identical features), but numbers, splits and tests were not retrieved.
- **P3 — Jenish, Pethkar, Karthik, Suganthi 2026.** "A quantum–classical dual-track deep learning network for explainable Parkinson's disease classification." *Frontiers in AI* 9:1807209. DOI 10.3389/frai.2026.1807209. HandPD spirals/meanders + clinical data; ghost-CNN + VQC (amplitude embedding) + RY/strongly-entangling layers. HandPD test accuracy **97.28%**; 5-fold CV mean **96.58%**; NewHandPD **95.45%**. "Quantum-classical fusion outperforms ... fully classical variants" (an ablation is present). Subject-level splitting NR (HandPD has multiple drawings per subject). UNVERIFIED (abstract only) — [Frontiers](https://doi.org/10.3389/frai.2026.1807209). **Fairness: partially fair / unclear.**
- **P4 — Samitha et al. 2026.** "Quantum-enhanced deep learning for Parkinson's disease classification." *Sci Rep* 16:33909. DOI 10.1038/s41598-026-69594-0. MRI + DCGAN augmentation + InceptionV3 + Pyramid Attention + VQC (amplitude encoding); accuracy **82.04%**, "outperforming earlier models" (a literature comparison). UNVERIFIED (abstract only) — [Nature](https://doi.org/10.1038/s41598-026-69594-0). **Fairness: unfair / unclear.** GAN augmentation before splitting is a leakage risk if applied to the whole set, and there is no matched baseline in the abstract.

### Inferences
- Across EEG-dementia QML studies, the reported quantum gain seems to grow as reporting quality falls. The two studies with matched features and repeated CV that report details (Ho & Hung 2023; Cappiello & Caruso 2025, handwriting) show *no* or *statistically negligible* gains. The very high numbers (99.89%, 99.96%, 96.1%) come from slice/epoch-level or unspecified splits without uncertainty.
- Two EEG-AD QML studies (D4, and probably D5) already use ds004504, so a new ds004504 study cannot claim to be the "first QML on this dataset." It can, however, plausibly claim to be the first *feature-matched, subject-independent, statistically tested, FTD-inclusive* QML benchmark on it, provided the full texts of D4 and D5 confirm they lack those properties.

### Gaps
- Full texts of D1–D8 were not available. The single most decision-relevant unknown is whether Ho et al. 2025 (IEEE TCE) used subject-level splits and tuned baselines; this should be checked manually through institutional access.
- No QML study on EEG for FTD (or AD vs FTD differential diagnosis) was found in any engine.

## What QML has been applied to EEG and other biosignals in general (BCI, seizure, emotion, motor imagery, sleep, psychiatric), and how was it evaluated?

### Takeaway
EEG-QML studies are dominated by within-subject or epoch-level evaluations with small quantum circuits (2–9 qubits) on noiseless simulators. Where evaluation is strict (cross-session/subject-level, matched features, repeated runs), quantum models land at roughly classical parity: QEEGNet's test mean is 38.1 vs 37.7 for EEGNet; Cui et al. 2026 found QK-SVM, linear SVM and RBF SVM "comparable"; QBioBench 2026 on IBM hardware found no quantum model reaching its matched SVM. Large quantum wins (≥98–100%) appear almost only with tiny cohorts and segment-level splits.

### Cited Findings

#### E1 — Koike-Akino & Wang 2022 (quEEGNet; EEG/EMG/ECoG)
- **citation:** Toshiaki Koike-Akino, Ye Wang (2022). "quEEGNet: Quantum AI for Biosignal Processing." *IEEE-EMBS BHI 2022*, pp. 1–4. DOI 10.1109/BHI56158.2022.9926814; arXiv:2210.00864. — [OpenAlex](https://doi.org/10.1109/BHI56158.2022.9926814)
- **What is known:** a VQC is integrated into a DNN (EEGNet-like) for EEG, EMG and ECoG; "achieves state-of-the-art performance while the number of trainable parameters is kept small for VQC." Datasets, qubits, splits and numbers are NR in the abstract — UNVERIFIED (abstract only).
- **subject_independent:** unclear. **Statistical testing:** NR.
- **fairness assessment:** **cannot be assessed** at abstract level. The framing is parameter efficiency, not accuracy advantage.

#### E2 — Chen, Chen, Tsai, Wei 2024 (QEEGNet; motor imagery)
- **citation:** Chi-Sheng Chen, Samuel Yen-Chi Chen, Aidan Hung-Wen Tsai, Chun-Shu Wei (2024). "QEEGNet: Quantum Machine Learning for Enhanced Electroencephalography Encoding." *2024 IEEE Workshop on Signal Processing Systems (SiPS)*, pp. 153–158. DOI 10.1109/SiPS62058.2024.00035; arXiv:2407.19214. — [arXiv](https://arxiv.org/html/2407.19214v3)
- **domain/modality:** BCI motor imagery; 22-channel EEG. [FT]
- **dataset(s) and n:** BCI Competition IV-2a: **9 subjects**, 4 classes, 2 sessions × 288 trials. [FT]
- **task:** 4-class MI.
- **preprocessing → n_qubits:** 128 Hz, 4–38 Hz band-pass, 0.5–4 s epochs; EEGNet convolutional blocks → **9 qubits**. [FT]
- **quantum model:** RY angle encoding; 4 layers of ring-CNOT + trainable RY; Pauli-Z readout → FC layer. [FT]
- **simulator/hardware and shots:** PennyLane simulator; shots NR; ~20 h per subject on CPU. [FT]
- **classical baselines:** EEGNet with the same training setup (batch 32, 100 epochs, AdamW, lr 1e-3); same preprocessing implied. No separate tuning of either model. [FT]
- **validation scheme:** within-subject, cross-session (session 1 train with 1/5 validation; session 2 test). [FT]
- **subject_independent:** **N** (subject-specific models, but cross-session).
- **reported metrics:** test mean **EEGNet 37.7% vs QEEGNet 38.1%**; QEEGNet higher on 6/9 subjects (Table III). Validation mean 39.8 vs 42.1 (Table II). [FT]
- **statistical testing:** **N** (single run; no SD; no tests).
- **fairness assessment:** **partially fair.** Same pipeline and splits. However, the +0.4 pp is within noise for a single run, and the claim that QEEGNet "consistently outperforms" is not supported. Both models are far below typical EEGNet performance on IV-2a, which suggests neither was well tuned.

#### E3 — Chen, Chen, Tseng 2025 (QEEGNet cross-task/cross-dataset)
- **citation:** Chi-Sheng Chen, Samuel Yen-Chi Chen, Huan-Hsin Tseng (2025). "Exploring the Potential of QEEGNet for Cross-task and Cross-dataset Electroencephalography Encoding with Quantum Machine Learning." *Journal of Signal Processing Systems* 98:5. DOI 10.1007/s11265-025-01979-2. — [Springer/OpenAlex](https://doi.org/10.1007/s11265-025-01979-2)
- **What is known:** multiple cognitive and motor EEG datasets; "its improvements over traditional deep learning methods remain inconsistent"; hybrid architectures "require further optimization" — UNVERIFIED (abstract only).
- **fairness assessment:** **likely partially fair** (same authors, same matched-architecture design). This is a self-correcting negative result.

#### E4 — Cattan & Quemy 2023 (ERP/P300 BCI; VQC, QSVC) and Cattan, Quemy, Andreev 2023 (arXiv)
- **citation:** Grégoire Cattan, Alexandre Quemy (2023). "Case-Based and Quantum Classification for ERP-Based Brain–Computer Interfaces." *Brain Sciences* 13(2):303. DOI 10.3390/brainsci13020303. Also Cattan, Quemy, Andreev (2023), arXiv:2302.02648. — [MDPI](https://doi.org/10.3390/brainsci13020303); [arXiv](https://arxiv.org/abs/2302.02648)
- **task:** binary P300 target/non-target.
- **reported metrics:** balanced *training (prediction)* accuracy: VQC **56.95 (51.83)%**, QSVC **83.17 (50.25)%**, hypergraph case-based reasoning **71.10 (52.04)%**. "None of the classifiers were able to generalize from the data" — UNVERIFIED (abstract only).
- **quantum details:** suggested fix "increasing the number of shots." Shots, qubits and validation details NR in abstract.
- **subject_independent:** unclear.
- **fairness assessment:** **partially fair, negative result.** Same data for all classifiers; quantum models overfit and reached chance on prediction.

#### E5 — Aksoy, Cattan, Chakraborty, Karabatak 2024 (schizophrenia; QSVM)
- **citation:** Gamzepelin Aksoy, Grégoire Cattan, Subrata Chakraborty, Murat Karabatak (2024). "Quantum Machine-Based Decision Support System for the Detection of Schizophrenia from EEG Records." *Journal of Medical Systems* 48:29. DOI 10.1007/s10916-024-02048-0. — [Springer/OpenAlex](https://doi.org/10.1007/s10916-024-02048-0)
- **What is known:** PCA → qubits; QSVM with various feature maps and qubit counts, compared with classical ML algorithms. Run in the IBM Quantum Platform **simulator**. QSVM reached **100%** with Pauli-X and Pauli-Z feature maps — UNVERIFIED (abstract only). Dataset, split unit and baselines' numbers NR (full text blocked by an auth redirect).
- **subject_independent:** unclear. **Statistical testing:** NR.
- **fairness assessment:** **likely unfair.** A 100% result on EEG schizophrenia classification is a classic leakage/small-sample signal, and the best feature map was chosen post hoc.

#### E6 — Lins et al. 2024 / Araújo et al. 2023 (drowsiness; VQC vs MLP)
- **citation:** Isis Didier Lins, Lavínia Maria Mendes Araújo, Caio Bezerra Souto Maior, Plínio Márcio da Silva Ramos, Márcio José das Chagas Moura, André J. Ferreira-Martins, Rafael Chaves, Askery Canabarro (2024). "Quantum machine learning for drowsiness detection with EEG signals." *Process Safety and Environmental Protection* 186:1197–1213. DOI 10.1016/j.psep.2024.04.032. Conference version: Araújo et al. (2023), ESREL 2023, paper P229. — [OpenAlex](https://doi.org/10.1016/j.psep.2024.04.032); [ESREL abstract](https://rpsonline.com.sg/proceedings/esrel2023/html/P229.html)
- **What is known:** features are Higuchi fractal dimension, complexity, mobility and statistics; VQCs with various layers and rotation/entanglement gates (iSWAP, CZ); compared with a classical MLP. Search snippets indicate the **DROZY** database with **five subjects** and per-subject best configurations (e.g., iSWAP for subjects 1 and 8, CZ for 5 and 6), i.e., subject-specific models — UNVERIFIED (secondary) — [web search summary](https://www.bohrium.com/paper-details/quantum-machine-learning-for-drowsiness-detection-with-eeg-signals/997237757543710988-2996)
- **subject_independent:** **N** (apparently subject-specific).
- **fairness assessment:** **unclear.** Same features for MLP and VQC, but the circuit was selected per subject.

#### E7 — Angrisani et al. 2024 (SVM vs QSVM; EEG)
- **citation:** Leopoldo Angrisani, Egidio De Benedetto, Alessandro Di Bernardo, Roberto Prevete, Annarita Tedesco (2024). "A Comparative Analysis Between Quantum Machine Learning and Machine Learning on EEG Dataset." *IEEE MetroXRAINE 2024*, pp. 930–934. DOI 10.1109/MetroXRAINE62247.2024.10796999. — [OpenAlex](https://doi.org/10.1109/MetroXRAINE62247.2024.10796999)
- **What is known:** SVM vs QSVM "conducted on similar development environments to ensure comparable results from a measurement standpoint." Finding: "critical points involving the generalization ability of QML algorithms, possibly related to an appropriate and specific hyperparameter search." Numbers NR — UNVERIFIED (abstract only).
- **fairness assessment:** **partially fair (by intent).** This is a negative/cautionary result about QSVM generalization and hyperparameter sensitivity.

#### E8 — Behera, Al-Kuwari, Farouk 2025 (QSVM-QNN; BCI)
- **citation:** Bikash K. Behera, Saif M. Al-Kuwari, Ahmed Farouk (2025/2026). "QSVM-QNN: Quantum Support Vector Machine Based Quantum Neural Network Learning Algorithm for Brain–Computer Interfacing Systems." *IEEE Transactions on Artificial Intelligence* 7(1):308–320. DOI 10.1109/TAI.2025.3572852; arXiv:2505.14192. — [OpenAlex](https://doi.org/10.1109/TAI.2025.3572852)
- **What is known:** two benchmark EEG datasets; accuracies **0.990** and **0.950**, "outperforming both classical and standalone quantum models." Robustness tested in simulation under six noise channels (bit flip, phase damping, etc.) — UNVERIFIED (abstract only).
- **subject_independent:** unclear. **Statistical testing:** NR.
- **fairness assessment:** **unclear.**

#### E9 — Carter et al. 2026 (motor imagery; digitized counterdiabatic quantum features; Mayo Clinic Proceedings)
- **citation:** Rickey E. Carter, Mikolaj A. Wieczorek, Laura M. Pacheco-Spann, FeiFei Li, Jingjing Michele Dougherty, Patrick W. Johnson, Benedict Wenzel, Mahul Pandey, Archismita Dalal, Enrique Solano, Karahan Yilmazer, Surjo Raphael Soekadar, Kent R. Thielen, Charles J. Bruce (2026). "Hybrid Quantum-Classical Model That Combines Spatial-Temporal Electroencephalography and Digitized Counterdiabatic Quantum Features for Motor Imagery Classification." *Mayo Clinic Proceedings*. DOI 10.1016/j.mayocp.2026.04.017. — [OpenAlex](https://doi.org/10.1016/j.mayocp.2026.04.017)
- **dataset/n:** published de-identified dataset; **51 participants** (50 for training, **1 held out** for external evaluation); 600 MI cues per participant over 3 sessions; 58-lead EEG, 4-s epochs.
- **preprocessing → qubits:** spatial-temporal DL reduces raw EEG to **24 dimensions** → digitized counterdiabatic quantum feature extraction (qubits, hardware and shots NR in abstract).
- **classical baselines:** the DL model alone (the fusion weights quantum features when DL is uncertain); comparison numbers NR in abstract.
- **validation:** one held-out participant plus whole-cohort results.
- **reported metrics:** held-out participant **88.8%** (533/600; 95% CI 86.0–91.2), AUC 0.962 (0.948–0.976). All 51 participants: **89.8%** (95% CI 87.5–92.2), AUC 0.970 (0.956–0.980). Performance improved with age (Spearman ρ=0.35, P=.012).
- All of the above are UNVERIFIED (abstract only; full text blocked) — [abstract](https://doi.org/10.1016/j.mayocp.2026.04.017)
- **subject_independent:** **Y for the 1 held-out participant.** The 51-participant figure likely includes training subjects (unclear).
- **statistical testing:** CIs reported; the quantum vs classical difference test is NR in abstract.
- **fairness assessment:** **partially fair.** CIs and a held-out subject are good practice. However, n=1 external subject, and the abstract does not quantify the incremental value of the quantum features over the DL model alone.

#### E10 — Jha, Kasabov, Bhattacharyya, Coyle, Prasad 2025 (SNN + quantum kernel; EEG wrist movement; IBM QPU)
- **citation:** Ravi Kumar Jha, Nikola Kirilov Kasabov, Saugat Bhattacharyya, Damien Coyle, Girijesh Prasad (2025). "A hybrid spiking neural network - quantum framework for spatio-temporal data classification: a case study on EEG data." *EPJ Quantum Technology* 12:130. DOI 10.1140/epjqt/s40507-025-00443-1. Related: Jha et al. (2025), ICONIP/LNCS, DOI 10.1007/978-981-96-6579-2_25. — [OpenAlex](https://doi.org/10.1140/epjqt/s40507-025-00443-1)
- **What is known:** NeuCube-style SNN spike-frequency vectors → quantum kernel SVM with a new high-order feature map; 3 wrist-movement tasks in 6 binary setups; "statistical metrics and cross-validation"; validated on a **superconducting IBM QPU** and a noisy simulator replicating it. The proposed feature map is "improved ... over state-of-the-art feature maps and several machine learning methods across most of the tasks" — UNVERIFIED (abstract only).
- **subject_independent:** unclear (appears to be a single-subject benchmark dataset).
- **fairness assessment:** **partially fair** (hardware run, CV and multiple baselines), pending full-text check.

#### E11 — Cui, Tokuda, Touyama 2026 (subject-independent EEG emotion; quantum kernel) — closest methodological exemplar on EEG
- **citation:** Gaochao Cui, Yutaka Tokuda, Hideaki Touyama (2026). "Quantum-Kernel Learning for Subject-Independent EEG Emotion Recognition with Spectral-Connectivity Features." *Sensors* 26(21):6840. DOI 10.3390/s26216840. — [MDPI](https://doi.org/10.3390/s26216840)
- **domain/modality:** affective computing; EEG (DEAP, 32 participants).
- **preprocessing → n_qubits:** differential entropy (DE) and PLV features; **subject-wise normalization and F-score feature selection inside the evaluation framework**; **6 features (valence) / 8 features (arousal)** → qubits.
- **quantum model:** Qiskit **ZFeatureMap**, fidelity quantum kernel, SVM.
- **simulator/hardware:** **statevector simulation** (exact; no shots).
- **classical baselines:** linear SVM and RBF SVM on **identical features**.
- **validation scheme:** **nested participant-grouped cross-validation.**
- **subject_independent:** **Y.**
- **reported metrics:** valence: QK-SVM with DE features, best mean balanced accuracy **59.18%**. Arousal: linear SVM with DE features, best **54.16%**. "The three classifiers showed comparable performance."
- **statistical testing:** NR in abstract.
- All of the above are UNVERIFIED (abstract only) — [abstract](https://doi.org/10.3390/s26216840)
- **fairness assessment:** **fair (design level).** Identical features, grouped nested CV with fold-internal selection, and matched classical kernels. Result: parity. Note that a ZFeatureMap (no entanglement) fidelity kernel is classically computable in closed form, so even a "win" would not imply quantumness.

#### E12 — Sarma-Sarkar, Saini, Roy 2026 (sleep deprivation; QSVM, HQNN) — epoch-level vs subject-level evidence
- **citation:** Priyanshu Sarma-Sarkar, Rajkumar Saini, Partha Pratim Roy (2026). "Quantum machine learning for detection of sleep deprivation from EEG signals." *bioRxiv* 2026.06.14.732153 (preprint). DOI 10.64898/2026.06.14.732153. — [bioRxiv/OpenAlex](https://doi.org/10.64898/2026.06.14.732153)
- **features:** band power, band ratios, Hjorth, functional connectivity → quantum kernel / HQNN.
- **reported metrics:** HQNN **96.88% epoch-level vs 81.25% subject-level**; QSVM **93.75% epoch-level vs 75.00% subject-level** — UNVERIFIED (abstract only).
- **subject_independent:** both schemes reported.
- **fairness assessment:** **partially fair.** Its main value is showing a **~16–19 pp inflation** from epoch-level splitting *for quantum models*, the same phenomenon known for classical EEG ML.

#### E13 — Mai, Nando, Lee, Chung 2025 (in-ear EEG stress; QC-CNN)
- **citation:** Ngoc-Dau Mai, Yudi April Nando, Yunli Lee, Wan-Young Chung (2025). "Quantum Stress Monitoring: Wearable In-Ear EEG Powered by Hybrid Quantum-Classical Convolutional Neural Networks." *IEEE Transactions on Instrumentation and Measurement* 74:1–14. DOI 10.1109/TIM.2025.3614819. — [OpenAlex](https://doi.org/10.1109/TIM.2025.3614819)
- **What is known:** fractional adaptive superlet scalograms → QC-CNN; Stroop/arithmetic/memory stress tasks; accuracy **0.906 with LOOCV** vs **0.942 with 10-fold CV**; compared against "traditional neural networks" — UNVERIFIED (abstract only). Whether "leave-one-out" means leave-one-subject-out is NR.
- **fairness assessment:** **unclear.** Again, a 3.6-pp drop under the stricter scheme.

#### E14–E21 — other EEG QML records (abstract-level; brief)
- **E14 — Meesala, Soni, Pandey, Khare 2024.** "Epileptic Seizure Detection Using Quantum Support Vector Classifier." ICCIGST 2024, pp. 1–4. DOI 10.1109/ICCIGST60741.2024.10717615. QSVC "satisfactory ... compared to traditional techniques"; no numbers — UNVERIFIED (abstract only) — [OpenAlex](https://doi.org/10.1109/ICCIGST60741.2024.10717615). Fairness: cannot assess.
- **E15 — Rai, Walavalkar, Arora 2025.** "A Hybrid Quantum-Classical Neural Network for EEG-based Classification of Harmful Brain Activity." ICCES 2025, pp. 583–588. DOI 10.1109/ICCES67310.2025.11336255. HMS Harmful Brain Activity dataset (seizure, LPD, GPD, LRDA); HQCNN **96.5%**, "outperformed a classical Random Forest"; claims 1.8× faster training and 57× faster prediction — UNVERIFIED (abstract only) — [Semantic Scholar](https://doi.org/10.1109/ICCES67310.2025.11336255). Fairness: **unfair/unclear.** The speed claims are implausible for simulated circuits and there is a single weak baseline.
- **E16 — Padmaja et al. 2026.** "Hybrid quantum classical framework for electroencephalogram driven neurological processing in epileptic seizure taxonomy." *Sci Rep* 16:5305. DOI 10.1038/s41598-026-36121-0. CWT scalograms + "quantum-inspired neural layers"; **99%** accuracy — UNVERIFIED (abstract only) — [Nature](https://doi.org/10.1038/s41598-026-36121-0). Flag: quantum-*inspired* (likely fully classical). Fairness: unclear.
- **E17 — Dutta et al. 2026.** "DuoQ-EpiNet: a dual-track quantum–classical convolutional neural network for EEG-based epilepsy seizure detection." *EPJ Quantum Technology* 13:37. DOI 10.1140/epjqt/s40507-026-00500-3. Bonn dataset; fixed quanvolution filter (n_shots=1000, n_layers=1); **98.50%**; data-scale study (5–100%); CHB-MIT generalization; density-matrix noise study — UNVERIFIED (abstract only) — [OpenAlex](https://doi.org/10.1140/epjqt/s40507-026-00500-3). Fairness: **partially fair.** It compares against transfer-learning baselines, but Bonn segments come from a few subjects and segment-level splitting is typical.
- **E18 — Turjya & Fawakherji 2025.** "Bridging Deep Learning and Quantum Computing for EEG-Driven P300 Targeted ASD Response Detection." *IEEE Access* 13:214533–214561. DOI 10.1109/ACCESS.2025.3646589. BCIAUT-P300; Transformer + PQC heads; accuracy **0.921**, F1 **0.915**; "statistical comparisons confirm ... significant improvements" — UNVERIFIED (abstract only) — [OpenAlex](https://doi.org/10.1109/ACCESS.2025.3646589). Fairness: unclear (statistical tests present).
- **E19 — Park, Park, Cha 2026.** "Q-DIVER: Integrated Quantum Transfer Learning and Differentiable Quantum Architecture Search with EEG Data." QCNC 2026, pp. 893–899. DOI 10.1109/QCNC69040.2026.00147; arXiv:2603.28122. PhysioNet MI; pretrained DIVER-1 encoder + DQAS head; test F1 **63.49%**, "comparable to classical MLPs" with ~50× fewer head parameters (2.10M vs 105.02M) — UNVERIFIED (abstract only) — [OpenAlex](https://doi.org/10.1109/QCNC69040.2026.00147). Fairness: **partially fair** (matched encoder; parity result).
- **E20 — Brand & Jha 2025.** "Quantum Neuromorphic Classification of EEG Brain Signals." IEEE QAI 2025, pp. 92–97. DOI 10.1109/QAI63978.2025.00022. Quantum LIF neurons in an SNN; single-subject wrist-movement EEG; outperforms classical LIF in binary tasks; no numbers — UNVERIFIED (abstract only) — [OpenAlex](https://doi.org/10.1109/QAI63978.2025.00022). Fairness: cannot assess (single subject).
- **E21 — Vajiram & Sivakumar 2026.** "Edge optimized hybrid quantum-classical ensemble framework for EEG and MRI based epileptic seizure detection in IoMT." *Sci Rep* 16:32620. DOI 10.1038/s41598-026-60687-4. QFT/QWT feature fusion running on a Raspberry Pi 5 (so classical execution of "quantum" transforms); CHB-MIT ~**92%**, MRI **98%** — UNVERIFIED (abstract only) — [Nature](https://doi.org/10.1038/s41598-026-60687-4). Fairness: unclear; quantum status questionable.
- **Other identified, not extracted (no abstract or no numbers):** Olvera, Montiel, Rubio 2024 (*ESWA* 247:123354, DOI 10.1016/j.eswa.2024.123354; MI with quantum algorithms); Lalawat et al. 2025 (*Applied Acoustics* 240:110976, DOI 10.1016/j.apacoust.2025.110976; MI + QSVM); Kaur et al. 2026 (*Soft Computing* 30:2321–2340, DOI 10.1007/s00500-025-11045-5; MI connectivity + QML); Garg, Verma, Singh 2023 (*SN Computer Science* 4:480, DOI 10.1007/s42979-023-01943-6; DEAP QSVM, binary) — [OpenAlex](https://doi.org/10.1007/s42979-023-01943-6); Tian & Ouyang 2025 (SPIE/ICPQC, DOI 10.1117/12.3074685; CNN-LSTM + VQC single-channel sleep staging, "satisfactory," no numbers); Mai, Barki, Chung 2024 (ICCE, DOI 10.1109/ICCE62051.2024.10634608; BTE-EEG emotion QML); Mercaldo et al. 2026 (LNNS, DOI 10.1007/978-3-032-21147-7_10; seizure QML).

#### Non-EEG brain/peripheral signals with strong evaluation designs (fairness exemplars)
- **B1 — Sokol, Hejda, Volf, Kutílek 2026, QBioBench.** *Quantum Science and Technology* 11(4):0450a6. DOI 10.1088/2058-9565/aeb71e.
  - Design: ECG PTB-XL (12-lead diagnosis), Apnea-ECG and wearable stress, each reduced to **6–8 shared dimensions**. Quantum and classical models are "held to the same features." Projected/fidelity kernels and VCs were screened in noisy simulation, then run on **IBM Nighthawk r2** hardware on the full test pools (510 apnea minutes, 512 PTB-XL records). Classical baselines were trained on the same units and tested on the same executed inputs; intervals resample recordings or patients.
  - Results: "No quantum model reaches its matched support vector machine in ROC-AUC on either primary task." Fidelity/projected kernels reach apnea AUC 0.697/0.693 (paired differences −0.127/−0.119), and "both are classical by construction" because the entangling layer cancels. The best VC reached 0.797 (difference −0.012, 95% CI [−0.052, +0.027]) and "falls to chance without its two-qubit gates." Random 80-minute test subsets gave a fidelity-kernel AUC range of 0.589–0.797. Readout mitigation changed AUC by ≤0.015.
  - All of the above are UNVERIFIED (abstract only) — [IOP](https://doi.org/10.1088/2058-9565/aeb71e). **Fairness: fair.**
- **B2 — Poudel, Nepal, Viswanath, Vairavasundaram 2026.** "Quantum Versus Classical Machine Learning for Neuropsychiatric Disorders: A Feature-Matched Multi-Cohort Evaluation." arXiv:2610.21344.
  - Design: rs-fMRI connectivity; **4,308 subjects** in 4 cohorts (ABIDE I, ADHD-200, REST-meta-MDD with **leave-site-out**; UCLA-CNP with stratified 10-fold); six quantum families vs classical models on **identical features**; 284 matched comparisons.
  - Results: the quantum kernel was "statistically indistinguishable from a matched classical kernel across all four cohorts" (difference within 1.4 pp at 95% confidence). ABIDE hybrid QCNN vs classical: 0.645 vs 0.641; the trainable QK exceeded its classical counterpart by 0.064 AUC; "none consistently outperformed them."
  - All of the above are UNVERIFIED (abstract only) — [arXiv](https://arxiv.org/abs/2610.21344). **Fairness: fair.**
- **B3 — Gómez-Sirvent, Fernández-Caballero, Novais 2025.** "Functional near-infrared spectroscopy for the detection of fear using parameterized quantum circuits." *Sci Rep* 15:44911. DOI 10.1038/s41598-025-28942-2. fNIRS; PQCs and quantum kernels; subject-dependent and subject-independent CV. The subject-dependent approach was better despite a 20× smaller training set — UNVERIFIED (abstract only) — [Nature](https://doi.org/10.1038/s41598-025-28942-2). Fairness: partially fair (classical baselines NR in abstract).
- **B4 — Onim, Humble, Thapliyal 2025.** "Emotion Recognition in Older Adults with Quantum Machine Learning and Wearable Sensors." IEEE ISVLSI 2025. DOI 10.1109/ISVLSI65124.2025.11130356; arXiv:2507.08175. Wearable physiological signals; quantum-kernel SVM surpasses classical "across all emotion categories"; F1 >80%; up to 36% recall gain; motivated by ADRD populations — UNVERIFIED (abstract only) — [OpenAlex](https://doi.org/10.1109/ISVLSI65124.2025.11130356). Fairness: unclear.
- **B5 — Bowles, Ahmed, Schuld 2024.** "Better than classical? The subtle art of benchmarking quantum machine learning models." arXiv:2403.07059 (methodological benchmark, not health).
  - Design: 12 popular QML models on 6 binary tasks (160 datasets); **full grid search with 5-fold CV for all models**; largest simulated circuit 18 qubits.
  - Results: "the out-of-the-box classical models systematically outperform the quantum models"; "removing entanglement from a quantum model often results in as good or better performance."
  - Warnings: positive-publication bias (reporting the best of 20 quantum candidates flips the conclusion); "Preprocessing the data changes the hardness and nature of the learning problem"; "a highly optimised architecture of one model type can easily outperform another model that has been given less resources." [FT] — [arXiv](https://arxiv.org/html/2403.07059)

### Inferences
- The EEG-QML literature already contains internal evidence that *evaluation design*, not quantumness, drives the reported gains. Examples: epoch-level vs subject-level gaps of 16–19 pp (E12); 10-fold vs LOOCV gaps of 3.6 pp (E13); parity under grouped nested CV (E11); parity with matched encoders (E19, E2); and the hardware benchmark B1 showing that classically simulable kernels are "classical by construction."
- Shallow, non-entangling or Z-only feature maps (ZFeatureMap, angle encoding without entanglers) give fidelity kernels that are classically computable (a product of cosines). Such kernels should be benchmarked against their closed-form classical equivalent and an RBF kernel, as B1 and B5 imply.

### Gaps
- Most EEG-QML numbers above are abstract-level. Subject partitioning could be confirmed in full text only for QEEGNet (within-subject, cross-session) and seed 2 (claimed subject-level, single split).
- No EEG-QML study on real gate-based hardware with subject-level CV was found. Jha et al. 2025 used an IBM QPU, but the subject partitioning is unclear.

## What do reviews/surveys of QML in healthcare (2021–2026) conclude, and what limitations do they state?

### Takeaway
Early reviews (2022–2024) and IBM-affiliated overviews are descriptive or optimistic. The rigorous or critical reviews (Gupta et al. 2025 npj; Idzikowski et al. 2026; Jafari et al. 2026; Dhiman 2026) agree on simulator dominance, small and downsampled datasets, weak or unmatched baselines, missing uncertainty, and no consistent empirical quantum utility. Jafari et al. 2026 explicitly calls for "subject-level and external validation, fair classical benchmarking."

### Cited Findings
- **Gupta, Wood, Engstrom, Pole, Shrapnel 2025 — systematic review of QML for digital health.**
  - Citation: *npj Digital Medicine* 8:237. DOI 10.1038/s41746-025-01597-z.
  - Search: PubMed, Embase, IEEE, Scopus and arXiv, 01/01/2015–10/06/2024. "Of an initial 4915 studies, 169 were eligible, with 123 then excluded for insufficient rigor. Only 16 studies consider realistic operating conditions involving quantum hardware or noisy simulations." "Performance differentials between quantum and classical algorithms show no consistent trend to support empirical quantum utility in digital health." [FT] — [Nature](https://www.nature.com/articles/s41746-025-01597-z)
  - **138 of 169 (81.7%)** eligible studies used simulations only, and "only 7 out of 138" of those used some form of noise. Of high-quality studies, "nearly all QML algorithms are found to be linear quantum models." [FT] — [Nature](https://www.nature.com/articles/s41746-025-01597-z)
  - On uncertainty: "All studies provided limited or no discussion of how statistical fluctuations in test scores should be interpreted. Only Kazdaghli (2024) estimates and reports sample error bars ... In the absence of error bars, any differences in classical vs. quantum performance appeared to be statistically equivalent fluctuations." [FT] — [Nature](https://www.nature.com/articles/s41746-025-01597-z)
  - Quality criteria behind borderline exclusions: "insufficient performance analysis of classical pre-processing before data input to quantum algorithm, insufficient performance analysis of scalability using qubit numbers > O(1), and/or insufficient performance analysis of choice of data encoding strategy." Inter-rater consensus 96.4%. [FT] — [Nature](https://www.nature.com/articles/s41746-025-01597-z)
  - Scope limitation: built around EHR/EMR or proxy data, so neuroimaging AD work is largely outside scope (as Dhiman 2026 also notes). No EEG/AD results were found in the text I searched. [FT]
- **Idzikowski, Kucharski, Pempera, Jaroszczuk 2026 — survey of QML in medicine and healthcare.**
  - Citation: *Applied Sciences* 16(3):1630. DOI 10.3390/app16031630. Google Scholar, arXiv and Scopus to 12 Dec 2025; >300 identified, 72 considered, 64 mentioned.
  - Data and models: image data 72.8%, feature-based 24.3%. QCNNs make up 56.8% of image studies. 4 qubits is the most common circuit size. Accuracies are typically 95–99%, while the one real-hardware study cited (Mathur et al.) reported 58.25–83.65%. Only 4 papers released code on GitHub.
  - Critiques: "these performance statements should be qualified to recognize experimental limitations and avoid excessive optimism"; "a recurring issue in many of the reviewed works is the omission of hardware characteristics"; "The lack of standardized benchmarks across the field further complicates direct comparisons."
  - No EEG, PD or dementia studies are discussed in the visible text. [FT] — [MDPI](https://www.mdpi.com/2076-3417/16/3/1630)
- **Jafari, Tang, Acharya, Li 2026 — QAI in brain disorder diagnosis (PRISMA).**
  - Citation: *Computer Methods and Programs in Biomedicine* 286:109565. DOI 10.1016/j.cmpb.2026.109565. Scopus, WoS and IEEE Xplore, 2016 to 13 Jan 2026; **36 studies**.
  - Findings: neurodegenerative disorders are the most studied (PD and schizophrenia lead, then depression, anxiety, AD). MRI is the most common modality, then multimodal, then EEG. "Most studies relied on simulators, classical quantum-inspired implementations, or unclear implementation settings, with limited real-hardware evaluation."
  - Conclusion: evidence "remains preliminary and requires larger datasets, subject-level and external validation, fair classical benchmarking, noise-resilient circuits, real quantum hardware evaluation, explainability, and clinical validation."
  - All of the above are UNVERIFIED (abstract only) — [Elsevier/OpenAlex](https://doi.org/10.1016/j.cmpb.2026.109565). Note that Yan Li is also a co-author of D5 (Umair et al. 2026).
- **Dhiman 2026 — critical appraisal of quantum-advantage claims for AD.**
  - Citation: *International Journal of Innovative Research in Technology* 13(1):799–806. DOI 10.64643/IJIRTV13I1-204007-459. PRISMA 2020; six databases (ACM 303, IEEE 41, PubMed 21, ScienceDirect 315, Scopus 109, Springer 76) = 865 records → 827 after deduplication → 103 screened in → 64 full texts → **15 included** (11 MRI [10 structural + 1 rs-fMRI], 2 EEG, 1 handwriting, 1 gene expression).
  - Findings: "All 15 studies were executed on classical simulators"; only one modelled noise; 10 of 11 MRI studies used slice-level splits; only 5/15 reported any variability; 7 reported ≥98%; 4 had no proper classical comparison. Registers ranged from 2 to 16 qubits.
  - Proposed standard: state the execution environment; "partition at the subject level; report statistical uncertainty for every headline metric; compare against a fair classical baseline of comparable capability evaluated under an identical pipeline; isolate the quantum contribution with an ablation; and provide a full circuit specification with ... public code and data." [FT] — [IJIRT PDF](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf)
  - **Reliability caveats:** low-tier journal and a single author. Its reference list contains errors: npj review authors given as "H. Gupta et al." with article number 115 (actual: R. S. Gupta et al., 8:237); "T. K. K. Ho" for Ho et al.; the leakage scoping review cited as "P. Bhattarai et al.", whereas Crossref lists Young, Gates, Garcia, Salardini, *Diagnostics* 15:2348 (DOI 10.3390/diagnostics15182348). Treat its per-study table as secondary. — [Crossref](https://doi.org/10.3390/diagnostics15182348)
- **Orka, Awal, Lió, Pogrebna, Ross, Moni 2025 — quantum deep learning in neuroinformatics.**
  - Citation: *Artificial Intelligence Review* 58:134. DOI 10.1007/s10462-025-11136-7.
  - Pooled tumor-classification accuracy (n=16): QDL **0.9701 (95% CI 0.9533–0.9868)** vs classical **0.9650 (0.9475–0.9825)**, with "similar trends" for AD, stroke, cognitive state and brain age — UNVERIFIED (abstract only) — [Springer/OpenAlex](https://doi.org/10.1007/s10462-025-11136-7). The CIs overlap almost completely, so this does not support an advantage; the comparison is also across studies, not paired.
- **Maheshwari, García-Zapirain, Sierra-Sosa 2022 — QML in the biomedical domain.** *IEEE Access* 10:80463–80484. DOI 10.1109/ACCESS.2022.3195044. 2013–2021; 3149 found → 121 full texts → **30 included**; descriptive, with limitations and prospects — UNVERIFIED (abstract only) — [IEEE/OpenAlex](https://doi.org/10.1109/ACCESS.2022.3195044)
- **Ullah & García-Zapirain 2024 — QML in healthcare.** *IEEE Access* 12:11423–11450. DOI 10.1109/ACCESS.2024.3353461. 2018–2023; 2,038 records → 468 duplicates and 1,053 non-health removed → 258/68/39 excluded at title/abstract/full text → **49 included** — UNVERIFIED (abstract only) — [IEEE/OpenAlex](https://doi.org/10.1109/ACCESS.2024.3353461)
- **Fairburn et al. 2025 — QC in clinical care.** *Frontiers in Medicine* 12:1573016. DOI 10.3389/fmed.2025.1573016. 35 studies 2015–2024; optimistic about earlier AD detection; limitations listed are hardware scalability, error mitigation and ethics — UNVERIFIED (abstract only) — [Frontiers](https://doi.org/10.3389/fmed.2025.1573016)
- **Jenish, Keerthana, Karthik 2025 — simulated QC in neurological disease detection.** *Archives of Computational Methods in Engineering* 33. DOI 10.1007/s11831-025-10421-6. Content not retrieved (metadata only) — [Crossref](https://doi.org/10.1007/s11831-025-10421-6)
- **Richard 2026 — OSF protocol, "QML Architectures for Neurodegenerative Disease Classification: A Systematic Review."** DOI 10.17605/OSF.IO/G8BNZ. Registered scope: AD, PD, ALS, HD, MS, dementia; QML approaches, modalities, comparison with classical methods, simulator vs hardware. Results not yet available — [OSF](https://doi.org/10.17605/osf.io/g8bnz)
- **Conceptual and critique anchors:** Schuld & Killoran 2022, "Is Quantum Advantage the Right Goal for Quantum Machine Learning?", *PRX Quantum* 3:030101, DOI 10.1103/PRXQuantum.3.030101 — [Crossref](https://doi.org/10.1103/PRXQuantum.3.030101). Kapoor & Narayanan 2023, "Leakage and the reproducibility crisis in machine-learning-based science," *Patterns* 4(9):100804, DOI 10.1016/j.patter.2023.100804 — [Crossref](https://doi.org/10.1016/j.patter.2023.100804)

### Inferences
- The reviews converge: simulator-only, small and downsampled data, weak baselines, no uncertainty, and no consistent advantage. The npj review (EHR scope) and Dhiman (AD-specific) reach the same verdict from different corpora.
- None of the reviews identifies a study that is fair, subject-independent, feature-matched and statistically tested on EEG for AD or FTD. Jafari et al. 2026 lists exactly those properties as unmet needs.

### Gaps
- The full texts of Jafari et al. 2026 and Orka et al. 2025 were not read, so their per-study EEG tables (e.g., whether they include Ho et al. 2025) are unverified.

## What is the research gap, what methodological weaknesses recur, and what must a rigorous classical-vs-quantum EEG study for AD/FTD do differently? (synthesis)

### Takeaway
No study found (2018–2026) runs a **feature-matched, subject-independent, statistically tested** classical-vs-quantum comparison on **EEG for AD and FTD**. The closest existing pieces are: EEG-dementia QML papers (D1–D8) with abstract-level or unverified validation; two ds004504 QML papers (D4, D5) with no FTD-specific or subject-grouped reporting in their abstracts; and fair-benchmark exemplars in *other* signals (EEG emotion: Cui 2026; ECG/apnea on IBM hardware: QBioBench 2026; fMRI multi-cohort: Poudel 2026). Every fair exemplar finds **parity** or a classical win.

### Cited Findings

**Supplementary search log (final rows)**

| # | Engine | Search string | Result |
|---|---|---|---|
| 20 | Web search (extended) | `quantum machine learning EEG Alzheimer frontotemporal dementia OpenNeuro ds004504 quantum kernel OR variational quantum classifier subject-independent` | 9 results screened. **No quantum ds004504 study with subject-independent evaluation found.** New: Sierra-Sosa et al. 2020 (arXiv 2007.08653, VQC dementia, tabular); Wang et al. 2026 leakage-safe classical EEG dementia benchmark (CCIS; arXiv 2609.22092); a PMC AD/FTD connectivity study warning about epoch-level leakage. — [search results](https://arxiv.org/pdf/2609.22092) |
| 21 | OpenAlex DOI lookup | the two arXiv IDs above | Abstract for 2007.08653 retrieved; 2609.22092 has no abstract in OpenAlex (published as CCIS chapter, DOI 10.1007/978-981-92-8146-6_9) |

**Additional records from the final search**
- **A11 — Sierra-Sosa, Arcila-Moreno, García-Zapirain, Castillo-Olea, Elmaghraby 2020.**
  - citation: "Dementia Prediction Applying Variational Quantum Classifier." arXiv:2007.08653. — [arXiv/OpenAlex](https://doi.org/10.48550/arXiv.2007.08653)
  - modality/task: real-world elderly clinical/tabular data; dementia prediction.
  - quantum model: Qiskit VQC (circuit details NR); simulator vs hardware NR.
  - classical baseline: **linear-kernel SVM only**, across varying numbers of features. VQC gave "more consistent results."
  - All fields: UNVERIFIED (abstract only). Validation, subject independence and tests NR.
  - **fairness: unfair/weak.** A single linear baseline with no tuned nonlinear models.
  - This is the earliest dementia-QML study found (2020) and predates all EEG-dementia QML work.
- **Context (classical) — Wang, Madarasingha, Mahmud, Krishna, Takechi 2026.** "Leakage-Safe Empirical Benchmarking of EEG-Based Machine Learning Pipelines for Dementia Classification." *Communications in Computer and Information Science*, pp. 116–132. DOI 10.1007/978-981-92-8146-6_9; arXiv:2609.22092. No abstract retrieved; the title indicates a classical leakage-safe EEG-dementia benchmark that a quantum study could reuse as its classical reference protocol — [OpenAlex/arXiv](https://arxiv.org/pdf/2609.22092)
- **Context (classical) — PMC12873302.** An AD/FTD EEG functional-connectivity study notes that putting epochs of the same subject in both training and test sets lets a classifier exploit subject-specific patterns. UNVERIFIED (secondary: search summary) — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12873302/)
- **Discrepancy flag:** a search-engine summary described Kumar et al. 2026 (Sci Rep, A9) as using eye-tracking data, but the OpenAlex abstract says "structural MRI scans." I keep MRI, per the abstract — [Nature](https://www.nature.com/articles/s41598-026-64291-4)

**Cross-study fairness audit (primary studies with enough information; Y/N/?/NR)**

| Study | Modality / task | n (subjects) | Split unit; subject-independent | Same inputs for quantum & classical | Classical tuned | Uncertainty / tests | Execution | Verdict |
|---|---|---|---|---|---|---|---|---|
| Seed 2 Saranya & Menaka 2025 | EEG, ASD vs TD | 20 | single 80/20 by subject; Y (claimed) | Partly (not for the 98.9% headline) | NR | N / N | PennyLane sim | unfair |
| Seed 3 Seth Aishwarya 2020 | EEG, like/dislike | 25 | ?; unclear | no classical baseline | — | N / N | TFQ & PennyLane sim; D-Wave 2000Q | unfair |
| D1 Ho & Hung 2023 | EEG, healthy vs dementia | NR | split + n×k-fold; ? | Y | NR | NR | sim or near-term device (?) | partially fair (quantum < classical) |
| D2 Ho et al. 2025 | EEG, healthy vs dementia | 120 (secondary) | NR; ? | likely Y | NR | NR | sim (secondary) | unclear |
| D3 Babu et al. 2026 | EEG, AD/MCI/HC | 162 | NR; ? | NR | NR | NR | NR | unclear |
| D4 Indumathi & Sathyavani 2026 | EEG ds004504, AD | NR | 5-s segments; ? | quantum features added to classical | NR | NR | PennyLane | unclear |
| D5 Umair et al. 2026 | EEG OpenNeuro + TUH, multiclass | NR | 80/20 per client; ? | N (raw-EEG DL vs feature QML) | strong DL baselines | NR | NR | partially fair |
| D7 Ramesh et al. 2025 | EEG CAUEEG, AD | ~12 AD (secondary) | ?; ? | NR | NR | NR | sim (secondary) | likely unfair |
| A1 Cappiello & Caruso 2025 | handwriting, AD | 174 | 20× ShuffleSplit; Y | Y | Y (larger grid than quantum) | SD Y / tests N | Aer + fake backend | partially fair |
| A3 Belay et al. 2024 | MRI slices, AD stages | NR (Kaggle ADNI slices) | slice-level; N | Y | NR | N / N | "hardware or simulator" | unfair |
| A6 CompressedMediQ 2025 | MRI, ADNI+NIFD staging | NR | NR; ? | NR | NR | N / N | NR | unfair/unverifiable |
| A8 Choi et al. 2025 | rs-fMRI, early CI | 365 (secondary) | subject-level (secondary) | Y (matched CNN) | "similar training conditions" | NR | sim | partially fair (near chance) |
| A9 Kumar et al. 2026 | MRI, AD | NR | CV; ? | Y (CNN features) | strong CNNs | CI + paired tests Y | NR | partially fair (no quantum win) |
| E2 QEEGNet 2024 | EEG MI | 9 | within-subject, cross-session; N | Y | shared setup | N / N | PennyLane sim | partially fair (parity) |
| E11 Cui et al. 2026 | EEG emotion | 32 (DEAP) | nested participant-grouped CV; Y | Y | Y (linear and RBF SVM) | NR in abstract | statevector | fair (parity) |
| E12 Sarma-Sarkar 2026 | EEG sleep deprivation | NR | epoch and subject; both | NR | NR | NR | NR | partially fair (shows 16–19 pp inflation) |
| B1 QBioBench 2026 | ECG/apnea/stress | 510 min / 512 records | patient/recording resampling | Y | Y (matched SVM) | 95% CI Y | IBM Nighthawk r2 | fair (classical ≥ quantum) |
| B2 Poudel et al. 2026 | rs-fMRI, ASD/ADHD/MDD | 4,308 | leave-site-out; Y | Y | matched | 95% CI Y | sim | fair (parity) |

Sources for each row: the per-study records above.

**Recurring methodological weaknesses (with evidence)**
1. *Epoch/slice-level splitting (leakage).* 10 of 11 MRI AD-QML studies split by slice — [Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf). EEG-QML shows 96.88% epoch-level vs 81.25% subject-level — [Sarma-Sarkar 2026](https://doi.org/10.64898/2026.06.14.732153). Most EEG-dementia QML abstracts do not state the split unit (D1–D8).
2. *Unmatched or untuned classical baselines.* Bowles et al. show that out-of-the-box tuned classical models "systematically outperform" quantum ones and that "a highly optimised architecture of one model type can easily outperform another model that has been given less resources" — [arXiv](https://arxiv.org/html/2403.07059). Seed 2 reports its 98.9% with no classical counterpart on the same features [FT]. In Belay 2024, a kernel swap alone moves accuracy from 86.78% to 99.89% [FT].
3. *No uncertainty or statistical testing.* Only 5/15 AD-QML studies report variability — [Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf). In the npj corpus, "only Kazdaghli (2024)" reported error bars — [Gupta 2025](https://www.nature.com/articles/s41746-025-01597-z). QEEGNet's +0.4 pp comes from a single run [FT].
4. *Selection on test-relevant accuracy.* Examples: seed 3's best-of-42 61.53% [FT]; Cappiello & Caruso's bandwidth and qubit count chosen for accuracy [FT]; seed 2's electrode pair and features chosen on all data [FT]; Bowles' best-of-20 thought experiment — [arXiv](https://arxiv.org/html/2403.07059).
5. *Heavy classical compression to 2–16 qubits,* so the quantum part is a small head on a classical pipeline. Seed 2 uses 24→4 features [FT]; Belay compresses to 5 qubits [FT]; CompressedMediQ uses 8 PCA components [FT]; Dhiman reports registers of 2–16 qubits — [Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf).
6. *Classically simulable or entanglement-free circuits presented as "quantum."* QBioBench: angle-encoded fidelity/projected kernels are "classical by construction" — [IOP](https://doi.org/10.1088/2058-9565/aeb71e). Bowles: removing entanglement often does not hurt — [arXiv](https://arxiv.org/html/2403.07059). Several EEG papers are only "quantum-inspired" (E16, E21, QuantumNeuroXAI, Sercek).
7. *Simulator-only and noiseless.* 81.7% of eligible digital-health QML studies are simulation-only — [Gupta 2025](https://www.nature.com/articles/s41746-025-01597-z). 15/15 AD-QML studies are simulator-only — [Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf). Hardware details are often omitted — [Idzikowski 2026](https://www.mdpi.com/2076-3417/16/3/1630).
8. *Tiny cohorts and unrealistic accuracies.* 20 children (seed 2); ~12 AD (D7); seven AD-QML studies report ≥98% — [Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf). Pooled classical EEG-AD accuracy is ~87–93% — [Avilés 2024](https://www.mdpi.com/2673-4117/5/3/78).

### Inferences
- **The gap, stated precisely:** no published work evaluates QML on EEG for **AD vs FTD vs CN** (e.g., ds004504, Miltiadous et al. 2023) with (i) identical engineered features for quantum and classical models, (ii) subject-grouped (ideally nested) cross-validation with all scaling, selection and PCA fit inside folds, (iii) tuned classical baselines of comparable capacity (RBF-SVM, logistic regression, gradient boosting, small MLP), (iv) repeated runs with CIs and paired statistical tests, and (v) explicit simulator, noise and shot settings. D4 (Indumathi 2026) and D5 (Umair 2026) touch ds004504/OpenNeuro, but their abstracts report none of (ii)–(iv) and no FTD-specific results. This should be confirmed against their full texts before claiming priority.
- **What a rigorous study must do differently** (inferred from the weaknesses above and from B1, B2, B5, Dhiman 2026, Gupta 2025 and Jafari 2026):
  1. Use the **subject** as the unit. Use GroupKFold or LOSO with an outer loop for evaluation and an inner loop for hyperparameters. Fit all preprocessing (standardization, PCA/feature selection, any supervised spatial filter such as CSP) inside each fold. Aggregate epoch predictions to subject-level decisions and report both.
  2. Feed the **same reduced feature vector** (same k, e.g., 4–12 features) to every model, so the comparison isolates the classifier and kernel. Also report classical models on the full feature set as an upper reference, which shows the cost of compressing to n_qubits.
  3. Give classical and quantum models **equal tuning budgets** (same search procedure and number of configurations). For quantum kernels, tune the bandwidth and SVM C; for VQCs, tune layers, learning rate and epochs. Report the budgets.
  4. Include **ablation and dequantization controls:** the same circuit without entanglers; the closed-form classical kernel equivalent for Z/angle feature maps; and RBF/polynomial kernels at matched bandwidth. Following QBioBench and Bowles, test whether "quantumness" matters.
  5. Report **uncertainty:** mean ± SD over repeated grouped CV, 95% CIs (bootstrap over subjects), and paired tests across folds (e.g., corrected resampled t-test, Wilcoxon signed-rank, or a permutation test). Add an equivalence/TOST framing, since parity is the expected outcome. Use balanced accuracy, macro-F1 and AUC for the class-imbalanced 3-class AD/FTD/CN task.
  6. Specify the **execution environment:** simulator name and version, statevector vs shots (and shot count), noise model or fake backend, and any hardware runs with transpiled depth. Report wall-clock cost. A noisy-simulation or small hardware sub-study is optional but strengthens claims.
  7. Pre-specify the qubit counts and feature maps (or select them only inside inner folds), and release code. Only 4 of the 64 papers in one survey linked a GitHub repository — [Idzikowski 2026](https://www.mdpi.com/2076-3417/16/3/1630).
  8. Frame the result as a **hypothesis test of parity vs advantage**, not as a leaderboard. Schuld & Killoran argue that quantum advantage may be the wrong primary goal for QML — [PRX Quantum](https://doi.org/10.1103/PRXQuantum.3.030101).
- **Expected outcome given the fair-benchmark literature:** parity, or a small classical edge, with large fold-to-fold variance on cohorts of ~88 subjects (ds004504 has 36 AD, 23 FTD and 29 CN per Miltiadous et al. 2023; counts UNVERIFIED here, check the dataset paper). A rigorously reported null result would itself be a contribution, since the EEG-dementia QML literature reports only wins after 2023.

### Gaps
- The ds004504 subject counts (36/23/29) come from background knowledge of the dataset and were not checked during this session. Verify them in [Miltiadous et al. 2023](https://doi.org/10.3390/data8060095).
- The full texts of D2 (Ho et al. 2025 TCE), D4, D5 and Jafari et al. 2026 are needed to firmly claim that no prior subject-independent, feature-matched EEG-AD/FTD QML study exists.

## Which works are cited? (BibTeX, with DOIs)

### Takeaway
BibTeX entries for every work cited above. Metadata comes from OpenAlex, Crossref or Semantic Scholar records retrieved during this session. Where an author list was truncated in the source record, it ends with "and others".

### Cited Findings
```bibtex
% ---------- Seeds ----------
@article{flother2023state,
  author  = {Fl{\"o}ther, Frederik F.},
  title   = {The state of quantum computing applications in health and medicine},
  journal = {Research Directions: Quantum Technologies},
  volume  = {1}, pages = {e10}, year = {2023},
  doi     = {10.1017/qut.2023.4}}
@article{saranya2025autism,
  author  = {Saranya, S. and Menaka, R.},
  title   = {A Quantum-Based Machine Learning Approach for Autism Detection Using Common Spatial Patterns of {EEG} Signals},
  journal = {IEEE Access}, volume = {13}, pages = {15739--15750}, year = {2025},
  doi     = {10.1109/ACCESS.2025.3531979}}
@article{seth2020quantum,
  author  = {Seth, Aishwarya and Abeer, Vaishnav and Sathish Babu, B. and Subramanya, K. N.},
  title   = {Quantum Computational Techniques for Prediction of Cognitive State of Human Mind from {EEG} Signals},
  journal = {Journal of Quantum Computing}, volume = {2}, number = {4}, pages = {157--170}, year = {2020},
  doi     = {10.32604/jqc.2020.015018},
  note    = {Name order varies across indexes; Fl{\"o}ther 2023 cites it as Aishwarya et al.}}
@article{aviles2024eeg,
  author  = {Avil{\'e}s, Marcos and S{\'a}nchez-Reyes, Luz-Mar{\'\i}a and {\'A}lvarez-Alvarado, Jos{\'e} Manuel and Rodr{\'\i}guez-Res{\'e}ndiz, Juvenal},
  title   = {Machine and Deep Learning Trends in {EEG}-Based Detection and Diagnosis of {Alzheimer}'s Disease: A Systematic Review},
  journal = {Eng}, volume = {5}, number = {3}, pages = {1464--1484}, year = {2024},
  doi     = {10.3390/eng5030078}}

% ---------- EEG + dementia/AD + quantum ----------
@inproceedings{ho2023exploring,
  author    = {Ho, Raymond and Hung, Kevin},
  title     = {Exploring Quantum Machine Learning for Electroencephalogram Classification},
  booktitle = {2023 IEEE 13th Symposium on Computer Applications \& Industrial Electronics (ISCAIE)},
  pages = {392--397}, year = {2023}, doi = {10.1109/ISCAIE57739.2023.10165407}}
@article{ho2025csemd,
  author  = {Ho, Raymond and Hung, Kevin and Chui, Kwok Tai and Fu, Yaru and Wu, Ho-Chun},
  title   = {{EEG}-Based Dementia Classification Using {CS-EMD} Synchrony Features and Quantum Machine Learning},
  journal = {IEEE Transactions on Consumer Electronics}, volume = {71}, number = {2}, pages = {2849--2863}, year = {2025},
  doi     = {10.1109/TCE.2025.3548303}}
@article{ho2022csemd,
  author  = {Ho, Raymond and Hung, Kevin},
  title   = {{EEG} analysis and classification based on cardinal spline empirical mode decomposition and synchrony features},
  journal = {Medical \& Biological Engineering \& Computing}, volume = {60}, number = {8}, pages = {2359--2372}, year = {2022},
  doi     = {10.1007/s11517-022-02615-y}}
@inproceedings{babu2026gsp,
  author    = {Babu, Pentapati Kalyan and Syam, Chandrabhotla Sridhara and Nikhilesh, Jata and Rishyan, Ballipadu and Shankar, Gubbala Adi and Srikanth, M.},
  title     = {Graph Signal Processing-based {EEG} Analysis with Quantum Machine Learning for Early Detection of {Alzheimer}'s Disease},
  booktitle = {2026 International Conference on Inventive Computation Technologies (ICICT)},
  pages = {665--672}, year = {2026}, doi = {10.1109/ICICT68280.2026.11510945}}
@inproceedings{indumathi2026quantum,
  author    = {R, Indumathi and N, Sathyavani},
  title     = {Quantum-Enhanced {EEG} Feature Extraction for {Alzheimer}'s Disease Detection Using a Hybrid Deep Neural Network},
  booktitle = {2026 International Conference on System, Computation, Automation and Networking (ICSCAN)},
  pages = {1--5}, year = {2026}, doi = {10.1109/ICSCAN66520.2026.11588460}}
@article{umair2026federated,
  author  = {Umair, Muhammad and Song, Bo and Wen, Peng Paul and Li, Yan},
  title   = {Federated learning-driven quantum models for {EEG}-based neurological disorder classifications},
  journal = {Biomedical Signal Processing and Control}, volume = {131}, pages = {111685}, year = {2026},
  doi     = {10.1016/j.bspc.2026.111685}}
@article{palani2025mcq,
  author  = {Palani, Dharmendran and Ramu, Vadivelan and Selvam, Prabu and Arunachalam, Krishna Prakash},
  title   = {Early Detection of {Alzheimer}'s Disease in {EEG} Signals Using a Multi-Channel Quantum Cascaded Visual Attention Neural Network},
  journal = {Biomedical Materials \& Devices}, volume = {4}, number = {3}, pages = {3545--3567}, year = {2025},
  doi     = {10.1007/s44174-025-00462-7}}
@article{ramesh2025graph,
  author  = {Ramesh, B. and Muniyandy, Elangovan and Arunachalam, Krishna Prakash and Mythili, S.},
  title   = {Enhanced {Alzheimer}'s Disease Identification from Central Lobe {EEG} Using Multi-Aspect Quantum-Classical Graph Attention Networks Optimized by Improved Orca Predation},
  journal = {Biomedical Materials \& Devices}, year = {2025},
  doi     = {10.1007/s44174-025-00602-z}}
@inproceedings{reddy2026qneuroformer,
  author    = {Reddy, C. Chandrasekhar and Vempati, Raveendrababu},
  title     = {{Q-NeuroFormer}: A Hybrid Deep Quantum Transformer Architecture for Early Neurodegenerative Disease Diagnosis using Multimodal Data},
  booktitle = {International Conference on Intelligent Cyber Physical Systems and Internet of Things (ICoICI)},
  pages = {1663--1670}, year = {2026}, doi = {10.1109/ICOICI69824.2026.11724310}}
@article{sercek2025goldner,
  author  = {Sercek, Ilknur and Sampathila, Niranjana and Ta{\c{s}}{\c{c}}{\i}, {\.I}rem and Ekmekyapar, Tuba and Ta{\c{s}}{\c{c}}{\i}, Burak and Barua, Prabal Datta and Bayg{\i}n, Mehmet and Do{\u{g}}an, {\c{S}}eng{\"u}l and Tuncer, T{\"u}rker and Tan, Ru-San and Acharya, U. Rajendra},
  title   = {A new quantum-inspired pattern based on {Goldner-Harary} graph for automated {Alzheimer}'s disease detection},
  journal = {Cognitive Neurodynamics}, volume = {19}, number = {1}, pages = {71}, year = {2025},
  doi     = {10.1007/s11571-025-10249-7}}

% ---------- AD/dementia other modalities ----------
@article{cappiello2025quantum,
  author  = {Cappiello, Giacomo and Caruso, Filippo},
  title   = {Quantum {AI} for {Alzheimer}'s disease early screening},
  journal = {Neurocomputing}, volume = {647}, pages = {130565}, year = {2025},
  doi     = {10.1016/j.neucom.2025.130565}, eprint = {2405.00755}, archivePrefix = {arXiv}}
@inproceedings{akpinar2024cognitive,
  author    = {Akpinar, Emine},
  title     = {Quantum Machine Learning in the Cognitive Domain: {Alzheimer}'s Disease Study},
  booktitle = {2024 IEEE High Performance Extreme Computing Conference (HPEC)},
  pages = {1--6}, year = {2024}, doi = {10.1109/HPEC62836.2024.10938482}, eprint = {2401.06697}, archivePrefix = {arXiv}}
@article{belay2024ensemble,
  author  = {Belay, Abebech Jenber and Walle, Yelkal Mulualem and Haile, Melaku Bitew},
  title   = {Deep Ensemble learning and quantum machine learning approach for {Alzheimer}'s disease detection},
  journal = {Scientific Reports}, volume = {14}, pages = {14196}, year = {2024},
  doi     = {10.1038/s41598-024-61452-1}}
@article{shahwar2022automated,
  author  = {Shahwar, Tayyaba and Zafar, Junaid and Almogren, Ahmad and Zafar, Haroon and Rehman, Ateeq Ur and Shafiq, Muhammad and Hamam, Habib},
  title   = {Automated Detection of {Alzheimer}'s via Hybrid Classical Quantum Neural Networks},
  journal = {Electronics}, volume = {11}, number = {5}, pages = {721}, year = {2022},
  doi     = {10.3390/electronics11050721}}
@article{amin2025quantumai,
  author  = {Amin, Javeria and Ali, Muhammad Umair and Islam, Muhammad Zubair and Lee, Seungwon},
  title   = {Quantum {AI} for psychiatric diagnosis: enhancing dementia classification with quantum machine learning},
  journal = {Frontiers in Psychiatry}, volume = {16}, pages = {1648060}, year = {2025},
  doi     = {10.3389/fpsyt.2025.1648060}}
@inproceedings{chen2025compressedmediq,
  author    = {Chen, Kuan-Cheng and Li, Yi-Tien and Li, Tai-Yu and Liu, Chen-Yu and Lee, Po-Heng Henry and Chen, Cheng-Yu},
  title     = {{CompressedMediQ}: Hybrid Quantum Machine Learning Pipeline for High-Dimensional Neuroimaging Data},
  booktitle = {2025 IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)},
  pages = {1--5}, year = {2025}, doi = {10.1109/ICASSPW65056.2025.11011218}, eprint = {2409.08584}, archivePrefix = {arXiv}}
@misc{akpinar2026qbpm,
  author = {Akpinar, Emine and Oduncuo{\u{g}}lu, Murat},
  title  = {Quantum Model Parallelism for {MRI}-Based Classification of {Alzheimer}'s Disease Stages},
  year   = {2026}, eprint = {2602.00128}, archivePrefix = {arXiv}, doi = {10.48550/arXiv.2602.00128}}
@article{choi2025early,
  author  = {Choi, Junggu and Hur, Tak and Park, Daniel K. and Shin, Na-Young and Lee, Seung-Koo and Lee, Hakbae and Han, Sanghoon},
  title   = {Early-stage detection of cognitive impairment by hybrid quantum-classical algorithm using resting-state functional {MRI} time-series},
  journal = {Knowledge-Based Systems}, volume = {310}, pages = {112922}, year = {2025},
  doi     = {10.1016/j.knosys.2024.112922}, eprint = {2405.01554}, archivePrefix = {arXiv}}
@article{kumar2026efficient,
  author  = {Kumar, Tajinder and Chachra, Neha and Sharma, Purushottam and Verma, Vikram and Verma, Chaman and Ill{\'e}s, Zolt{\'a}n},
  title   = {An efficient hybrid quantum machine learning framework for {Alzheimer} classification},
  journal = {Scientific Reports}, volume = {16}, pages = {37796}, year = {2026},
  doi     = {10.1038/s41598-026-64291-4}}
@article{kathuria2020hamming,
  author  = {Kathuria, Kunal and Ratan, Aakrosh and McConnell, Michael and Bekiranov, Stefan},
  title   = {Implementation of a {Hamming} distance-like genomic quantum classifier using inner products on ibmqx2 and ibmq\_16\_melbourne},
  journal = {Quantum Machine Intelligence}, volume = {2}, number = {1}, pages = {7}, year = {2020},
  doi     = {10.1007/s42484-020-00017-7}}
@misc{sierrasosa2020dementia,
  author = {Sierra-Sosa, Daniel and Arcila-Moreno, Juan D. and Garc{\'\i}a-Zapirain, Begonya and Castillo-Olea, Cristi{\'a}n and Elmaghraby, Adel Said},
  title  = {Dementia Prediction Applying Variational Quantum Classifier},
  year   = {2020}, eprint = {2007.08653}, archivePrefix = {arXiv}, doi = {10.48550/arXiv.2007.08653}}

% ---------- Parkinson's ----------
@article{vatsavai2025parkinson,
  author  = {Vatsavai, Diya and Iyer, Anya and Nair, Ashwin A.},
  title   = {A quantum inspired machine learning approach for multimodal {Parkinson}'s disease screening},
  journal = {Scientific Reports}, volume = {15}, pages = {11660}, year = {2025},
  doi     = {10.1038/s41598-025-95315-0}}
@article{cattan2025parkinson,
  author  = {Cattan, Gr{\'e}goire and Olmos, Juan and Chauhan, Yash and Mart{\'\i}nez, Fabio},
  title   = {Parkinson disease classification: a comparison of quantum and {RBF} kernels using support vector machine},
  journal = {Quantum Machine Intelligence}, volume = {7}, number = {1}, pages = {64}, year = {2025},
  doi     = {10.1007/s42484-025-00286-0}}
@article{jenish2026dualtrack,
  author  = {Jenish, S. Alden and Pethkar, Arushi and Karthik, R. and Suganthi, K.},
  title   = {A quantum--classical dual-track deep learning network for explainable {Parkinson}'s disease classification},
  journal = {Frontiers in Artificial Intelligence}, volume = {9}, pages = {1807209}, year = {2026},
  doi     = {10.3389/frai.2026.1807209}}
@article{samitha2026parkinson,
  author  = {Samitha, Kagitha and Prabha K, Venkata Ratna and Reddy, G. Pradeep and Radha, Kodali and Penumaka, Ramesh and Makala, Bindu Priya},
  title   = {Quantum-enhanced deep learning for {Parkinson}'s disease classification},
  journal = {Scientific Reports}, volume = {16}, pages = {33909}, year = {2026},
  doi     = {10.1038/s41598-026-69594-0}}

% ---------- EEG (general) ----------
@inproceedings{koikeakino2022queegnet,
  author    = {Koike-Akino, Toshiaki and Wang, Ye},
  title     = {{quEEGNet}: Quantum {AI} for Biosignal Processing},
  booktitle = {2022 IEEE-EMBS International Conference on Biomedical and Health Informatics (BHI)},
  pages = {1--4}, year = {2022}, doi = {10.1109/BHI56158.2022.9926814}, eprint = {2210.00864}, archivePrefix = {arXiv}}
@inproceedings{chen2024qeegnet,
  author    = {Chen, Chi-Sheng and Chen, Samuel Yen-Chi and Tsai, Aidan Hung-Wen and Wei, Chun-Shu},
  title     = {{QEEGNet}: Quantum Machine Learning for Enhanced Electroencephalography Encoding},
  booktitle = {2024 IEEE Workshop on Signal Processing Systems (SiPS)},
  pages = {153--158}, year = {2024}, doi = {10.1109/SiPS62058.2024.00035}, eprint = {2407.19214}, archivePrefix = {arXiv}}
@article{chen2025qeegnetcross,
  author  = {Chen, Chi-Sheng and Chen, Samuel Yen-Chi and Tseng, Huan-Hsin},
  title   = {Exploring the Potential of {QEEGNet} for Cross-task and Cross-dataset Electroencephalography Encoding with Quantum Machine Learning},
  journal = {Journal of Signal Processing Systems}, volume = {98}, pages = {5}, year = {2025},
  doi     = {10.1007/s11265-025-01979-2}}
@article{cattan2023casebased,
  author  = {Cattan, Gr{\'e}goire and Quemy, Alexandre},
  title   = {Case-Based and Quantum Classification for {ERP}-Based Brain--Computer Interfaces},
  journal = {Brain Sciences}, volume = {13}, number = {2}, pages = {303}, year = {2023},
  doi     = {10.3390/brainsci13020303}}
@misc{cattan2023firststeps,
  author = {Cattan, Gr{\'e}goire and Quemy, Alexandre and Andreev, Anton},
  title  = {First steps towards quantum machine learning applied to the classification of event-related potentials},
  year   = {2023}, eprint = {2302.02648}, archivePrefix = {arXiv}, doi = {10.48550/arXiv.2302.02648}}
@article{aksoy2024schizophrenia,
  author  = {Aksoy, Gamzepelin and Cattan, Gr{\'e}goire and Chakraborty, Subrata and Karabatak, Murat},
  title   = {Quantum Machine-Based Decision Support System for the Detection of Schizophrenia from {EEG} Records},
  journal = {Journal of Medical Systems}, volume = {48}, pages = {29}, year = {2024},
  doi     = {10.1007/s10916-024-02048-0}}
@article{lins2024drowsiness,
  author  = {Lins, Isis Didier and Ara{\'u}jo, Lav{\'\i}nia Maria Mendes and Maior, Caio Bezerra Souto and Ramos, Pl{\'\i}nio M{\'a}rcio da Silva and Moura, M{\'a}rcio Jos{\'e} das Chagas and Ferreira-Martins, Andr{\'e} J. and Chaves, Rafael and Canabarro, Askery},
  title   = {Quantum machine learning for drowsiness detection with {EEG} signals},
  journal = {Process Safety and Environmental Protection}, volume = {186}, pages = {1197--1213}, year = {2024},
  doi     = {10.1016/j.psep.2024.04.032}}
@inproceedings{araujo2023esrel,
  author    = {Ara{\'u}jo, Lav{\'\i}nia Maria Mendes and Ramos, Pl{\'\i}nio M{\'a}rcio da Silva and Lins, Isis Didier and Maior, Caio Bezerra Souto and others},
  title     = {Quantum Machine Learning for Drowsiness Detection with {EEG} Signals},
  booktitle = {Proceedings of the 33rd European Safety and Reliability Conference (ESREL 2023)},
  year = {2023}, doi = {10.3850/978-981-18-8071-1_P229-cd}}
@inproceedings{angrisani2024comparative,
  author    = {Angrisani, Leopoldo and De Benedetto, Egidio and Di Bernardo, Alessandro and Prevete, Roberto and Tedesco, Annarita},
  title     = {A Comparative Analysis Between Quantum Machine Learning and Machine Learning on {EEG} Dataset},
  booktitle = {2024 IEEE International Conference on Metrology for eXtended Reality, Artificial Intelligence and Neural Engineering (MetroXRAINE)},
  pages = {930--934}, year = {2024}, doi = {10.1109/MetroXRAINE62247.2024.10796999}}
@article{behera2025qsvmqnn,
  author  = {Behera, Bikash K. and Al-Kuwari, Saif M. and Farouk, Ahmed},
  title   = {{QSVM-QNN}: Quantum Support Vector Machine Based Quantum Neural Network Learning Algorithm for Brain--Computer Interfacing Systems},
  journal = {IEEE Transactions on Artificial Intelligence}, volume = {7}, number = {1}, pages = {308--320}, year = {2026},
  doi     = {10.1109/TAI.2025.3572852}, eprint = {2505.14192}, archivePrefix = {arXiv}}
@article{carter2026motorimagery,
  author  = {Carter, Rickey E. and Wieczorek, Mikolaj A. and Pacheco-Spann, Laura M. and Li, FeiFei and Dougherty, Jingjing Michele and Johnson, Patrick W. and Wenzel, Benedict and Pandey, Mahul and Dalal, Archismita and Solano, Enrique and Yilmazer, Karahan and Soekadar, Surjo Raphael and Thielen, Kent R. and Bruce, Charles J.},
  title   = {Hybrid Quantum-Classical Model That Combines Spatial-Temporal Electroencephalography and Digitized Counterdiabatic Quantum Features for Motor Imagery Classification},
  journal = {Mayo Clinic Proceedings}, year = {2026},
  doi     = {10.1016/j.mayocp.2026.04.017}}
@article{jha2025snnqc,
  author  = {Jha, Ravi Kumar and Kasabov, Nikola Kirilov and Bhattacharyya, Saugat and Coyle, Damien and Prasad, Girijesh},
  title   = {A hybrid spiking neural network -- quantum framework for spatio-temporal data classification: a case study on {EEG} data},
  journal = {EPJ Quantum Technology}, volume = {12}, pages = {130}, year = {2025},
  doi     = {10.1140/epjqt/s40507-025-00443-1}}
@inproceedings{jha2025kernel,
  author    = {Jha, Ravi Kumar and Kasabov, Nikola Kirilov and Coyle, Damien and Bhattacharyya, Saugat and Prasad, Girijesh},
  title     = {Performance Analysis of Quantum-Enhanced Kernel Classifiers Based on Feature Maps: A Case Study on {EEG-BCI} Data},
  booktitle = {Neural Information Processing (ICONIP 2024), Lecture Notes in Computer Science},
  pages = {371--383}, year = {2025}, doi = {10.1007/978-981-96-6579-2_25}}
@article{cui2026quantumkernel,
  author  = {Cui, Gaochao and Tokuda, Yutaka and Touyama, Hideaki},
  title   = {Quantum-Kernel Learning for Subject-Independent {EEG} Emotion Recognition with Spectral-Connectivity Features},
  journal = {Sensors}, volume = {26}, number = {21}, pages = {6840}, year = {2026},
  doi     = {10.3390/s26216840}}
@misc{sarmasarkar2026sleep,
  author = {Sarma-Sarkar, Priyanshu and Saini, Rajkumar and Roy, Partha Pratim},
  title  = {Quantum machine learning for detection of sleep deprivation from {EEG} signals},
  year   = {2026}, howpublished = {bioRxiv preprint 2026.06.14.732153},
  doi    = {10.64898/2026.06.14.732153}}
@article{mai2025stress,
  author  = {Mai, Ngoc-Dau and Nando, Yudi April and Lee, Yunli and Chung, Wan-Young},
  title   = {Quantum Stress Monitoring: Wearable In-Ear {EEG} Powered by Hybrid Quantum-Classical Convolutional Neural Networks},
  journal = {IEEE Transactions on Instrumentation and Measurement}, volume = {74}, pages = {1--14}, year = {2025},
  doi     = {10.1109/TIM.2025.3614819}}
@inproceedings{mai2024bte,
  author    = {Mai, Ngoc-Dau and Barki, Hika and Chung, Wan-Young},
  title     = {A Wearable {BTE-EEG} Embedded Device for Emotion Monitoring with Quantum Machine Learning},
  booktitle = {2024 Tenth International Conference on Communications and Electronics (ICCE)},
  pages = {562--566}, year = {2024}, doi = {10.1109/ICCE62051.2024.10634608}}
@inproceedings{meesala2024seizure,
  author    = {Meesala, Gopichand and Soni, Barkha and Pandey, Manish and Khare, Nilay},
  title     = {Epileptic Seizure Detection Using Quantum Support Vector Classifier},
  booktitle = {International Conference on Computational Intelligence for Green and Sustainable Technologies (ICCIGST)},
  pages = {1--4}, year = {2024}, doi = {10.1109/ICCIGST60741.2024.10717615}}
@inproceedings{rai2025harmful,
  author    = {Rai, Aashita and Walavalkar, Rujuta and Arora, Sandhya},
  title     = {A Hybrid Quantum-Classical Neural Network for {EEG}-based Classification of Harmful Brain Activity},
  booktitle = {2025 10th International Conference on Communication and Electronics Systems (ICCES)},
  pages = {583--588}, year = {2025}, doi = {10.1109/ICCES67310.2025.11336255}}
@article{padmaja2026hqcnf,
  author  = {Padmaja, Buddi and Maram, Balajee and Abdul Raheem, Ali K. and Khan, Shafat and Basheti, Iman A. and Abass, Kasim Sakran and Khan, Wahaj Ahmad},
  title   = {Hybrid quantum classical framework for electroencephalogram driven neurological processing in epileptic seizure taxonomy},
  journal = {Scientific Reports}, volume = {16}, pages = {5305}, year = {2026},
  doi     = {10.1038/s41598-026-36121-0}}
@article{dutta2026duoq,
  author  = {Dutta, Shivanya Shomir and Sawant, Ishaan Milind and Sridevi, S. and Randhawa, Gurjit S. and Mistry, Rajiv and Ortega, Jonathan and Anandan, P. and B., Indira},
  title   = {{DuoQ-EpiNet}: a dual-track quantum--classical convolutional neural network for {EEG}-based epilepsy seizure detection},
  journal = {EPJ Quantum Technology}, volume = {13}, pages = {37}, year = {2026},
  doi     = {10.1140/epjqt/s40507-026-00500-3}}
@article{turjya2025p300,
  author  = {Turjya, Sapthak Mohajon and Fawakherji, Mulham},
  title   = {Bridging Deep Learning and Quantum Computing for {EEG}-Driven {P300} Targeted {ASD} Response Detection},
  journal = {IEEE Access}, volume = {13}, pages = {214533--214561}, year = {2025},
  doi     = {10.1109/ACCESS.2025.3646589}}
@inproceedings{park2026qdiver,
  author    = {Park, Junghoon and Park, YeongHyeon and Cha, Jiook},
  title     = {{Q-DIVER}: Integrated Quantum Transfer Learning and Differentiable Quantum Architecture Search with {EEG} Data},
  booktitle = {2026 International Conference on Quantum Communications, Networking, and Computing (QCNC)},
  pages = {893--899}, year = {2026}, doi = {10.1109/QCNC69040.2026.00147}, eprint = {2603.28122}, archivePrefix = {arXiv}}
@inproceedings{brand2025qlif,
  author    = {Brand, Dean and Jha, Ravi Kumar},
  title     = {Quantum Neuromorphic Classification of {EEG} Brain Signals},
  booktitle = {2025 IEEE International Conference on Quantum Artificial Intelligence (QAI)},
  pages = {92--97}, year = {2025}, doi = {10.1109/QAI63978.2025.00022}}
@article{vajiram2026hqce,
  author  = {Vajiram, Jayanthi and Sivakumar, S.},
  title   = {Edge optimized hybrid quantum-classical ensemble framework for {EEG} and {MRI} based epileptic seizure detection in {IoMT}},
  journal = {Scientific Reports}, volume = {16}, pages = {32620}, year = {2026},
  doi     = {10.1038/s41598-026-60687-4}}
@article{gayathri2026quantumneuroxai,
  author  = {Gayathri, T. and Manjula, G. and Kenchannavar, Harish H. and Sudha, Danthuluri and Jankatti, Santosh Kumar and Kaur, Ramandeep and Venkateswarlu, Bondu},
  title   = {{QuantumNeuroXAI}: a quantum-inspired deep learning framework with explainability for brain signal analysis and neurological disorder detection},
  journal = {Scientific Reports}, volume = {16}, pages = {16863}, year = {2026},
  doi     = {10.1038/s41598-026-47627-y}}
@article{olvera2024motor,
  author  = {Olvera, Cynthia and Montiel, Oscar and Rubio, Yoshio},
  title   = {{EEG}-based motor imagery classification with quantum algorithms},
  journal = {Expert Systems with Applications}, volume = {247}, pages = {123354}, year = {2024},
  doi     = {10.1016/j.eswa.2024.123354}}
@article{lalawat2025motor,
  author  = {Lalawat, Rajveer Singh and Bajaj, Varun and Padhy, Prabin Kumar and Lin, Chun-Yu},
  title   = {Advancing motor imagery {EEG} classification by quantum feature integration and quantum support vector machines},
  journal = {Applied Acoustics}, volume = {240}, pages = {110976}, year = {2025},
  doi     = {10.1016/j.apacoust.2025.110976}}
@article{kaur2026mi,
  author  = {Kaur, Manvir and Kumar, Vinay and Upadhyay, Rahul},
  title   = {Explainable {AI} framework and quantum machine learning classifier based brain connectivity-feature classification for {MI-EEG} {BCI} applications},
  journal = {Soft Computing}, volume = {30}, number = {4}, pages = {2321--2340}, year = {2026},
  doi     = {10.1007/s00500-025-11045-5}}
@article{garg2023emotion,
  author  = {Garg, Divya and Verma, Gyanendra K. and Singh, Awadhesh Kumar},
  title   = {{EEG}-Based Emotion Recognition Using Quantum Machine Learning},
  journal = {SN Computer Science}, volume = {4}, number = {5}, pages = {480}, year = {2023},
  doi     = {10.1007/s42979-023-01943-6}}
@inproceedings{tian2025sleep,
  author    = {Tian, Ye and Ouyang, Jie},
  title     = {Quantum machine learning for sleep staging of {EEG} signals},
  booktitle = {International Conference on Physics and Quantum Computing (ICPQC), Proc. SPIE},
  year = {2025}, doi = {10.1117/12.3074685}}
@incollection{mercaldo2026seizure,
  author    = {Mercaldo, Francesco and Sch{\"o}lnast, Hubert and Eigner, Oliver and Santone, Antonella and Cesarelli, Mario and Martinelli, Fabio and Tavolato, Paul},
  title     = {Towards the Introduction of Quantum Machine Learning in Possible Epileptic Seizure Detection},
  booktitle = {Lecture Notes in Networks and Systems}, pages = {109--122}, year = {2026},
  doi       = {10.1007/978-3-032-21147-7_10}}

% ---------- Other biosignals / fairness exemplars / methodology ----------
@article{sokol2026qbiobench,
  author  = {Sokol, Marek and Hejda, Jan and Volf, Petr and Kut{\'\i}lek, Patrik},
  title   = {{QBioBench}: benchmark of quantum machine learning for peripheral biosignals on real hardware},
  journal = {Quantum Science and Technology}, volume = {11}, number = {4}, pages = {0450a6}, year = {2026},
  doi     = {10.1088/2058-9565/aeb71e}}
@misc{poudel2026featurematched,
  author = {Poudel, Utsav and Nepal, Anuj and Viswanath, Vyas and Vairavasundaram, Subramaniyaswamy},
  title  = {Quantum Versus Classical Machine Learning for Neuropsychiatric Disorders: A Feature-Matched Multi-Cohort Evaluation},
  year   = {2026}, eprint = {2610.21344}, archivePrefix = {arXiv}, doi = {10.48550/arXiv.2610.21344}}
@article{gomezsirvent2025fnirs,
  author  = {G{\'o}mez-Sirvent, Jos{\'e} Luis and Fern{\'a}ndez-Caballero, Antonio and Novais, Paulo},
  title   = {Functional near-infrared spectroscopy for the detection of fear using parameterized quantum circuits},
  journal = {Scientific Reports}, volume = {15}, pages = {44911}, year = {2025},
  doi     = {10.1038/s41598-025-28942-2}}
@inproceedings{onim2025emotion,
  author    = {Onim, Md. Saif Hassan and Humble, Travis S. and Thapliyal, Himanshu},
  title     = {Emotion Recognition in Older Adults with Quantum Machine Learning and Wearable Sensors},
  booktitle = {2025 IEEE Computer Society Annual Symposium on VLSI (ISVLSI)},
  pages = {1--6}, year = {2025}, doi = {10.1109/ISVLSI65124.2025.11130356}, eprint = {2507.08175}, archivePrefix = {arXiv}}
@misc{bowles2024better,
  author = {Bowles, Joseph and Ahmed, Shahnawaz and Schuld, Maria},
  title  = {Better than classical? {T}he subtle art of benchmarking quantum machine learning models},
  year   = {2024}, eprint = {2403.07059}, archivePrefix = {arXiv}, doi = {10.48550/arXiv.2403.07059}}
@article{schuld2022advantage,
  author  = {Schuld, Maria and Killoran, Nathan},
  title   = {Is Quantum Advantage the Right Goal for Quantum Machine Learning?},
  journal = {PRX Quantum}, volume = {3}, number = {3}, pages = {030101}, year = {2022},
  doi     = {10.1103/PRXQuantum.3.030101}}
@article{kapoor2023leakage,
  author  = {Kapoor, Sayash and Narayanan, Arvind},
  title   = {Leakage and the reproducibility crisis in machine-learning-based science},
  journal = {Patterns}, volume = {4}, number = {9}, pages = {100804}, year = {2023},
  doi     = {10.1016/j.patter.2023.100804}}
@article{young2025leakage,
  author  = {Young and Gates and Garcia and Salardini},
  title   = {Data Leakage in Deep Learning for {Alzheimer}'s Disease Diagnosis: A Scoping Review of Methodological Rigor and Performance Inflation},
  journal = {Diagnostics}, volume = {15}, number = {18}, pages = {2348}, year = {2025},
  doi     = {10.3390/diagnostics15182348},
  note    = {Given names not retrieved (Crossref family names only); cited by Dhiman 2026 as ``Bhattarai et al.''}}
@incollection{wang2026leakagesafe,
  author    = {Wang, Haitian and Madarasingha, Chamara and Mahmud, Redowan and Krishna, Aneesh and Takechi, Ryu},
  title     = {Leakage-Safe Empirical Benchmarking of {EEG}-Based Machine Learning Pipelines for Dementia Classification},
  booktitle = {Communications in Computer and Information Science}, pages = {116--132}, year = {2026},
  doi       = {10.1007/978-981-92-8146-6_9}, eprint = {2609.22092}, archivePrefix = {arXiv}}

% ---------- Datasets ----------
@article{miltiadous2023dataset,
  author  = {Miltiadous, Andreas and Tzimourta, Katerina D. and Afrantou, Theodora and Ioannidis, Panagiotis and Grigoriadis, Nikolaos and Tsalikakis, Dimitrios G. and Angelidis, Pantelis and Tsipouras, Markos G.},
  title   = {A Dataset of Scalp {EEG} Recordings of {Alzheimer}'s Disease, Frontotemporal Dementia and Healthy Subjects from Routine {EEG}},
  journal = {Data}, volume = {8}, number = {6}, pages = {95}, year = {2023},
  doi     = {10.3390/data8060095}}
@article{yadava2017neuromarketing,
  author  = {Yadava, Mahendra and Kumar, Pradeep and Saini, Rajkumar and Roy, Partha Pratim and Dogra, Debi Prosad},
  title   = {Analysis of {EEG} signals and its application to neuromarketing},
  journal = {Multimedia Tools and Applications}, volume = {76}, number = {18}, pages = {19087--19111}, year = {2017},
  doi     = {10.1007/s11042-017-4580-6}}

% ---------- Reviews ----------
@article{gupta2025npj,
  author  = {Gupta, Riddhi Swaroop and Wood, Carolyn E. and Engstrom, Teyl and Pole, Jason D. and Shrapnel, Sally},
  title   = {A systematic review of quantum machine learning for digital health},
  journal = {npj Digital Medicine}, volume = {8}, pages = {237}, year = {2025},
  doi     = {10.1038/s41746-025-01597-z}}
@article{idzikowski2026survey,
  author  = {Idzikowski, Rados{\l}aw and Kucharski, Mateusz A. and Pempera, Konrad and Jaroszczuk, Micha{\l}},
  title   = {A Survey on Quantum Machine Learning Applications in Medicine and Healthcare},
  journal = {Applied Sciences}, volume = {16}, number = {3}, pages = {1630}, year = {2026},
  doi     = {10.3390/app16031630}}
@article{jafari2026brain,
  author  = {Jafari, Mahboobeh and Tang, Zhaohui and Acharya, U. Rajendra and Li, Yan},
  title   = {Applications of quantum {AI} in brain disorder diagnosis: A systematic review},
  journal = {Computer Methods and Programs in Biomedicine}, volume = {286}, pages = {109565}, year = {2026},
  doi     = {10.1016/j.cmpb.2026.109565}}
@article{dhiman2026appraisal,
  author  = {Dhiman, Manoj},
  title   = {Quantum Machine Learning for {Alzheimer}'s Disease Diagnosis: A Critical Appraisal of Quantum-Advantage Claims},
  journal = {International Journal of Innovative Research in Technology}, volume = {13}, number = {1}, pages = {799--806}, year = {2026},
  doi     = {10.64643/IJIRTV13I1-204007-459}}
@article{orka2025qdl,
  author  = {Orka, Nabil Anan and Awal, Md. Abdul and Li{\`o}, Pietro and Pogrebna, Ganna and Ross, Allen Guy and Moni, Mohammad Ali},
  title   = {Quantum deep learning in neuroinformatics: a systematic review},
  journal = {Artificial Intelligence Review}, volume = {58}, number = {5}, pages = {134}, year = {2025},
  doi     = {10.1007/s10462-025-11136-7}}
@article{maheshwari2022biomedical,
  author  = {Maheshwari, Danyal and Garc{\'\i}a-Zapirain, Begonya and Sierra-Sosa, Daniel},
  title   = {Quantum Machine Learning Applications in the Biomedical Domain: A Systematic Review},
  journal = {IEEE Access}, volume = {10}, pages = {80463--80484}, year = {2022},
  doi     = {10.1109/ACCESS.2022.3195044}}
@article{ullah2024revolution,
  author  = {Ullah, Ubaid and Garc{\'\i}a-Zapirain, Begonya},
  title   = {Quantum Machine Learning Revolution in Healthcare: A Systematic Review of Emerging Perspectives and Applications},
  journal = {IEEE Access}, volume = {12}, pages = {11423--11450}, year = {2024},
  doi     = {10.1109/ACCESS.2024.3353461}}
@article{fairburn2025clinical,
  author  = {Fairburn, Stevan C. and Jehi, Lara E. and Bicknell, Brenton T. and Wilkes, Beckley G. and Panuganti, Bharat Akhanda},
  title   = {Applications of quantum computing in clinical care},
  journal = {Frontiers in Medicine}, volume = {12}, pages = {1573016}, year = {2025},
  doi     = {10.3389/fmed.2025.1573016}}
@article{jenish2025simulated,
  author  = {Jenish and Keerthana and Karthik},
  title   = {A Review of Simulated Quantum Computing Applications in Neurological Disease Detection and Classification: Methods and Perspectives},
  journal = {Archives of Computational Methods in Engineering}, volume = {33}, year = {2025},
  doi     = {10.1007/s11831-025-10421-6},
  note    = {Crossref family names only; given names not retrieved}}
@misc{richard2026osf,
  author = {Richard, Testimony},
  title  = {Quantum Machine Learning Architectures For Neurodegenerative Disease Classification: A Systematic Review (protocol)},
  year   = {2026}, howpublished = {Open Science Framework},
  doi    = {10.17605/OSF.IO/G8BNZ}}
```

### Inferences
- Several entries carry only abstract-level verification. The record notes above flag which numbers were not checked in the full text.

### Gaps
- Given names are missing for Young et al. 2025 and Jenish et al. 2025 (only Crossref family names were retrieved). The ESREL 2023 author list is truncated.
