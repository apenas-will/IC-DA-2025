<!--
Stage 1 literature review (searched 2026-12-01). Source of truth for this file:
reports/Revisão EEG demência clássico vs quântico.md, synthesized from the six
research notes in research_notes/Revisão EEG demência clássico vs quântico/.
Companion artifacts: literature_matrix.csv (one row per extracted study),
references.bib (merged BibTeX), datasets.md (dataset comparison).
Numeric claims carry inline sources; UNVERIFIED-abs / UNVERIFIED-sec mark claims
checked only against an abstract or a secondary source.
-->

# Leakage-safe validation defines the quantum EEG-dementia gap

No published study runs a classical-versus-quantum comparison for EEG-based AD and FTD detection that feeds both model families the same engineered features, keeps every subject's data on one side of the train/test split with nested tuning, and tests the difference statistically. That gap is publishable. The bar for filling it is clear: every fair quantum benchmark in neighbouring signals (EEG emotion, ECG on IBM hardware, multi-cohort fMRI) found parity or a classical win ([Cui 2026](https://doi.org/10.3390/s26216840); [QBioBench 2026](https://doi.org/10.1088/2058-9565/aeb71e); [Poudel 2026](https://arxiv.org/abs/2610.21344)). On OpenNeuro ds004504, honest subject-level performance under nested leave-one-subject-out (LOSO) is about **88% accuracy for AD vs CN, 83% for FTD vs CN and 78% for AD vs FTD** ([Wang 2026](https://arxiv.org/html/2609.22092v1)). The dataset authors' own epoch-level LOSO baselines are 76–77% and 72–73% ([Miltiadous 2023](https://www.mdpi.com/2306-5729/8/6/95)). The 95–100% figures common in this literature come from epoch-level splits or feature selection done outside the cross-validation loop. These inflate accuracy by 10–47 points ([Brookshire 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/); [AHEPA scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)). Physiology supports a compact, interpretable feature set: relative band power and slowing ratios, individual alpha frequency, the aperiodic (1/f) exponent and offset, entropy and fractal measures, and alpha/beta amplitude-envelope and theta phase connectivity. For AD vs FTD, the signal sits in posterior-versus-frontal topography, and a severity confound comes with it (mean MMSE 17.75 in AD vs 22.17 in FTD). With 52–65 subjects per task, cross-validation error bars are roughly ±10–14 points and the smallest detectable difference is 12–18 points. The study should therefore be framed as an equivalence test, not a race. ds004504 should stay primary, BrainLat should be added as a frozen external test, and ds006036 must never be called external validation, because it re-records the same 88 people. The expected result is parity. Reported rigorously, parity is a contribution in a quantum-dementia literature that has reported only wins since 2023.

## Six search streams screened about 1,700 records

The evidence comes from six parallel literature streams. All were run on 2026-12-01 with a PRISMA-inspired log: engine, exact string, records returned and screened, inclusion and exclusion reasons. Together they screened on the order of **1,700 title-level records**, with heavy overlap between streams, and examined around 100 full texts. The notes cite about 300 sources, some of them in several streams. They tag every number by provenance. Numbers checked in the full text are unmarked here. Numbers seen only in an abstract carry **UNVERIFIED-abs**. Numbers taken from a review, README or search summary carry **UNVERIFIED-sec**. Pre-2018 sources are cited only for foundational or methodological claims and are marked "foundational". Facts about ds004504 marked "coordinator check" were verified directly against the downloaded v1.0.9 files.

| Stream | Sources searched | Records identified / screened | Assessed in depth | Included | Main exclusion reasons |
|---|---|---|---|---|---|
| Clinical context and EEG biomarkers | PubMed E-utilities (18 queries), 61 targeted DOI look-ups, NCBI BioC PMC-OA, Europe PMC, WebFetch (WHO, StatPearls, MDPI), 2 web searches | ≈520 titles | ≈150 abstracts; 9 BioC full texts plus publisher pages | 118 sources cited (114 PubMed-indexed) | non-dementia populations, DLB-only, TMS/ERP, animal models, case reports, architecture-only deep learning |
| Classification studies on ds004504 | Semantic Scholar citation graph of the 2023 descriptor (360 citing records) and the 2021 paper (162); CrossRef; PMC ID converter (79 DOIs → 49 PMCIDs → 39 BioC texts); arXiv; web search | 465 unique records | 33 full texts; the rest at abstract level | ≈250 probable ds004504 classifiers; ≈20 structured and ≈25 compact records; the 2026 AHEPA scoping review (112 → 75 → 46 studies) as cross-check | ≈21 reviews, ≈60 non-EEG records, 1 retracted article, EEG on other datasets, no classification, duplicates |
| Classical ML beyond ds004504 and evaluation pitfalls | Crossref, Semantic Scholar (8 of 10 queries hit HTTP 429), PubMed (10 author-targeted queries), 8 web searches, publisher/PMC/arXiv/medRxiv pages, GitHub | ≈125 | ≈40 | 14 primary or benchmark studies, 9 reviews, 6 methods papers | wrong DOI guesses, off-scope topics, paywall or login blocks |
| Public datasets | OpenNeuro GraphQL (10 keywords → 70 EEG/MEG/iEEG datasets), Synapse, figshare, OSF, Dryad, Zenodo, Mendeley, MISP site, GitHub READMEs, OpenAlex, 6 web searches | 60+ repository hits and literature candidates | 17 datasets assessed in full | 1 primary kept, 1 external recommended, 1 optional external | no patients, non-dementia pre-training sets, unrelated keyword hits, no public record, private cohorts |
| QML in health and EEG | OpenAlex (15 queries), Crossref (1), Semantic Scholar batch (19 IDs), 4 web searches; arXiv API and Europe PMC failed | ≈520 titles | ≈90 abstracts; 12 full texts | ≈50 primary studies and 12 reviews; 8 primary studies at the EEG + dementia + QML intersection | quantum-inspired but fully classical, quantum physics rather than ML, off-scope modality, low-credibility venues |
| QML benchmarking and classifier statistics | arXiv, JMLR, NeurIPS/ICML proceedings, institutional repositories, baycomp docs and source, web search for venues | 41 | 30 primary texts read; 4 abstract only | 30 + 4, plus 8 bibliographic-only (claims UNVERIFIED) | secondary summaries, unofficial copies, mirrors |

### Exact search strings

The clinical stream used PubMed with publication-date filters. "Hits" is the PubMed total.

| ID | PubMed string | Dates | Hits | Screened | Included |
|---|---|---|---|---|---|
| S1 | `(Alzheimer*[tiab] OR "mild cognitive impairment"[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (resting[tiab]) AND (power[tiab] OR spectral[tiab] OR slowing[tiab]) AND (review[pt] OR meta-analysis[pt] OR systematic[sb])` | 2018–2026 | 14 | 14 | 5 |
| S2 | `(Alzheimer*[tiab] OR dementia[tiab] OR "cognitive impairment"[tiab] OR frontotemporal[tiab]) AND (aperiodic[tiab] OR "1/f"[tiab] OR FOOOF[tiab] OR specparam[tiab] OR "spectral slope"[tiab] OR "spectral exponent"[tiab]) AND (EEG[tiab] OR MEG[tiab] OR electroencephalogra*[tiab])` | 2015–2026 | 46 | 30 | 14 |
| S3 | `(frontotemporal[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (Alzheimer*[tiab])` | none | 234 | 40 | 10 |
| S4 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (entropy[tiab] OR complexity[tiab] OR "fractal dimension"[tiab] OR "Lempel-Ziv"[tiab]) AND (review[pt] OR meta-analysis[pt] OR systematic[sb])` | 2018–2026 | 21 | 20 | 3 |
| S5 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (connectivity[tiab] OR coherence[tiab] OR "phase lag"[tiab] OR graph[tiab] OR network[tiab]) AND (review[pt] OR meta-analysis[pt] OR systematic[sb])` | 2018–2026 | 95 | 25 | 3 |
| S6 | `(Alzheimer*[tiab] OR "mild cognitive impairment"[tiab]) AND ("peak frequency"[tiab] OR "individual alpha frequency"[tiab] OR "alpha peak"[tiab] OR "peak alpha"[tiab]) AND (EEG[tiab] OR MEG[tiab] OR electroencephalogra*[tiab])` | 2018–2026 | 42 | 20 | 2 |
| S7 | `(cholinesterase inhibitor*[tiab] OR donepezil[tiab] OR rivastigmine[tiab] OR galantamine[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (Alzheimer*[tiab]) AND (power[tiab] OR spectral[tiab] OR quantitative[tiab])` | none | 36 | 20 | 5 |
| S8 | `(frontotemporal dementia[tiab] OR frontotemporal lobar degeneration[tiab]) AND (prevalence[tiab] OR incidence[tiab]) AND (systematic review[pt] OR meta-analysis[pt] OR epidemiology[tiab])` | 2013–2026 | 82 | 20 | 3 |
| S9 | `(IFCN[tiab] OR "International Federation of Clinical Neurophysiology"[tiab]) AND (EEG[tiab]) AND (resting[tiab] OR rhythms[tiab]) AND (recommendations[tiab] OR guidelines[tiab] OR panel[tiab])` | 2018–2026 | 2 | 2 | 2 |
| S10 | `(frontotemporal dementia[tiab] OR frontotemporal lobar[tiab] OR bvFTD[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (power[tiab] OR spectral[tiab] OR connectivity[tiab] OR entropy[tiab] OR complexity[tiab] OR classification[tiab] OR machine learning[tiab])` | 2018–2026 | 129 | 30 | 5 |
| S11 | `(Alzheimer*[tiab] OR dementia[tiab] OR "mild cognitive impairment"[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab] OR MEG[tiab]) AND (meta-analysis[pt] OR meta-analy*[ti])` | 2018–2026 | 25 | 25 | 0 new |
| S12 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND ("theta/alpha"[tiab] OR "alpha/theta"[tiab] OR "theta/beta"[tiab] OR ratio[tiab]) AND (power[tiab] OR spectral[tiab])` | 2018–2026 | 95 | 20 | 3 |
| S13 | `(EEG[tiab] OR electroencephalogra*[tiab]) AND resting[tiab] AND (aging[tiab] OR ageing[tiab] OR age-related[tiab]) AND (aperiodic[tiab] OR "alpha frequency"[tiab] OR spectral[tiab]) AND (healthy[tiab])` | 2018–2026 | 57 | 15 | 3 |
| S14 | `(Alzheimer*[tiab]) AND (frontotemporal[tiab]) AND (EEG[tiab]) AND (dataset[tiab] OR deep learning[tiab] OR classification[tiab])` | 2020–2026 | 96 | 25 | 2 |
| S15 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND ("median frequency"[tiab] OR "spectral edge"[tiab] OR "spectral entropy"[tiab] OR "mean frequency"[tiab])` | none | 46 | 15 | 1 |
| S16 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (Hjorth[tiab] OR "Lempel-Ziv"[tiab] OR Higuchi[tiab] OR Katz[tiab] OR "fractal dimension"[tiab])` | none | 53 | 20 | 3 |
| S17 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND ("sex differences"[tiab] OR gender[tiab] OR sex-specific[tiab]) AND (resting[tiab] OR spectral[tiab] OR power[tiab])` | 2015–2026 | 35 | 12 | 1 |
| S18 | `(acetylcholinesterase inhibitor*[tiab] OR AChEI[tiab]) AND (EEG[tiab]) AND (resting[tiab] OR rhythms[tiab] OR sources[tiab]) AND Alzheimer*[tiab]` | none | 4 | 4 | 2 |

The clinical stream added targeted retrieval of 61 key DOIs (58 resolved, about 50 cited). It also used WebFetch on the WHO fact sheet, StatPearls (blocked by reCAPTCHA) and the MDPI dataset paper, plus two web searches. One was on PET/CSF costs, which yielded only secondary figures. The other was on IFCN band edges, which yielded no full text.

The QML stream ran these queries (engine total / titles screened / kept):

| Engine | String (2018–2026) | Total | Screened | Kept |
|---|---|---|---|---|
| OpenAlex | `"quantum" EEG Alzheimer` | 2,966 | 40 | 6 |
| OpenAlex | `"quantum" EEG dementia` | 1,593 | 40 | 2 new |
| OpenAlex | `"quantum machine learning" EEG` | 892 | 60 | ≈35 |
| OpenAlex | `"quantum" Alzheimer classification` | 11,940 | 50 | 14 |
| OpenAlex | `"quantum machine learning" healthcare review` | 4,121 | 40 | 9 reviews |
| OpenAlex | `"quantum" Parkinson classification` | 9,426 | 40 | 6 |
| OpenAlex | `"quantum support vector" EEG`; `"variational quantum" EEG` | 165; 287 | 40; 40 | merged |
| OpenAlex | `"quantum" frontotemporal dementia classification` | 523 | 30 | 2 (no EEG-FTD QML study) |
| OpenAlex | `"quantum" "mild cognitive impairment" EEG` | 631 | 30 | 3 |
| OpenAlex | `"quantum annealing" EEG classification` | 122 | 30 | 2 |
| OpenAlex | `"quantum kernel" EEG` | 154 | 30 | 6 |
| OpenAlex | `"hybrid quantum" EEG Alzheimer` | 92 | 30 | 4 |
| Crossref | `query.bibliographic=quantum EEG alzheimer` (IEEE prefix, from 2024-06-01, rows=20) | n/a | 20 | 11 |
| Web | `quantum machine learning EEG Alzheimer frontotemporal dementia OpenNeuro ds004504 quantum kernel OR variational quantum classifier subject-independent` | n/a | 9 | none subject-independent on ds004504 |

The remaining streams used these strings. **ds004504:** the Semantic Scholar endpoints `paper/DOI:10.3390/data8060095/citations` and `paper/DOI:10.3390/diagnostics11081437/citations`. The keyword searches "ADFTD EEG", "ds004504", "Miltiadous EEG" and "OpenNeuro Alzheimer frontotemporal EEG deep learning" failed with HTTP 429. Two web searches looked for the ResearchGate seed paper (RG 373302163): its exact title, and the variant `("Control Normal" "Frontotemporal Dementia" EEG "Supervised Machine Learning" "Frequency Bands")`. Neither found a match. **Pitfalls:** web searches for `Safi Safi 2021 Hjorth parameters Alzheimer EEG accuracy KNN SVM dataset subjects`; `Modir 2023 systematic review machine learning EEG Alzheimer's disease diagnosis`; `CAUEEG Kim 2023 deep learning dementia EEG benchmark accuracy`; `multicenter EEG dementia classification leave-one-site-out generalization 2025`; `Riemannian covariance tangent space EEG Alzheimer's disease MCI classification`; `Riemannian geometry EEG dementia Alzheimer classification pyriemann covariance 2022 2023 2024`; `CAUEEG dataset 1155 subjects normal MCI dementia split train validation test subject-wise crop 10 s`. Ten PubMed author-targeted queries were also run, such as `Cassani R[Author] AND Systematic Review Resting-State EEG Alzheimer`. **Datasets:** OpenNeuro `advancedSearch` with the keywords "Alzheimer", "Alzheimer's", "dementia", "mild cognitive impairment", "MCI", "frontotemporal", "cognitive decline", "aging", "neurodegeneration" and "Parkinson", plus web searches such as "public EEG dataset mild cognitive impairment Alzheimer open access 2025" and "Isfahan MISP MCI EEG dataset Kashefpoor 19 channels". **Statistics:** targeted searches such as "Bouckaert Frank 2004 Evaluating the replicability of significance tests corrected repeated k-fold cv test" and "Combrisson Jerbi 2015 Exceeding chance level by chance binomial threshold", plus direct retrieval by arXiv ID or DOI.

Recall has known holes. Google Scholar, Scopus and Web of Science were not queried directly. The Semantic Scholar keyword searches were rate-limited, so papers that use "ADFTD" without citing either descriptor may be missing. The arXiv API failed for the QML stream. Paywalled IEEE, Elsevier and Springer texts left most QML-EEG records at abstract level. The IFCN 2020 full text was inaccessible, so its recommended band edges remain UNVERIFIED. The user-supplied ResearchGate seed paper could not be identified at all (HTTP 403 and no title match in CrossRef or Semantic Scholar) ([ds004504 notes, CrossRef](https://api.crossref.org/works)).

## AD and FTD need a cheap functional triage, not another diagnostic test

Dementia affected **57 million people in 2021, over 60% in low- and middle-income countries**. There are nearly 10 million new cases a year, Alzheimer's disease "may contribute to 60–70% of cases", dementia is the fifth leading cause of death, and it cost US$1.3 trillion in 2019 ([WHO fact sheet, version 26 Oct 2026](https://www.who.int/news-room/fact-sheets/detail/dementia)). Diagnosis has turned biological. Under the 2024 Alzheimer's Association criteria, "an abnormal Core 1 biomarker result is sufficient to establish a diagnosis of AD". Core 1 means amyloid PET, approved CSF assays, or plasma p-tau217 with at least 90% accuracy. EEG appears only as a possible synaptic measure, "because it provides insight into synaptic connectivity and is widely available" ([Jack 2024](https://doi.org/10.1002/alz.13859)). The ISTAART panel notes that current guidelines do not endorse EEG biomarkers in AD trials, "despite a surge in recent validated evidence" (UNVERIFIED-abs; [Babiloni 2020](https://doi.org/10.1016/j.neurobiolaging.2019.09.008)). The defensible framing is therefore EEG as a scalable first-line functional screen that prioritizes who receives PET, CSF or plasma confirmation. The access argument is strong. The ISTAART panel calls resting-state EEG "non-invasive, reproducible... cost-effective, and based on recording techniques largely available worldwide including lower- and middle-income countries" ([Babiloni 2021](https://doi.org/10.1002/alz.12311)). The IFCN panel calls MRI, PET and CSF "expensive, poorly available in community health facilities, and relatively invasive" (UNVERIFIED-abs; [Rossini 2020](https://doi.org/10.1016/j.clinph.2020.03.003)). Yet EEG "is not routinely used in clinical practice" (UNVERIFIED-abs; [De Keulenaer 2025](https://doi.org/10.1007/s10072-025-08207-6)). No peer-reviewed head-to-head costing of EEG against PET or CSF was found. The only monetary figures, about £1,130 per amyloid-PET scan in a UK model and US out-of-pocket costs of $3,000 or more, are UNVERIFIED-sec ([UCL economic model PDF](https://discovery-pp.ucl.ac.uk/10080525/11/Dickson_Economic%20impacts%20of%20introducing%20diagnostics%20for%20mild%20cognitive%20impairment%20Alzheimer%27s%20disease%20patients_VoR.pdf)). They should not appear in the paper unless checked in the original source.

FTD is rare overall but concentrated in the presenile range. A 2025 meta-analysis of 32 population studies pooled **incidence at 2.28/100,000 person-years and prevalence at 9.17/100,000**, with I² of 91.6–99.2% ([Urso 2025](https://doi.org/10.1001/jamaneurol.2025.3307)). A 2026 meta-analysis gives 30/100,000, which shows how heterogeneous case ascertainment is (UNVERIFIED-abs; [Wang C 2026](https://doi.org/10.1007/s10072-026-09371-z)). FTD makes up about 10.2% of dementia in studies restricted to people under 65, against 2.7% in studies including people 65 and over (UNVERIFIED-abs; [Hogan 2016](https://doi.org/10.1017/cjn.2016.25)). Telling AD from FTD is hard in practice, which makes the AD-vs-FTD task clinically meaningful rather than academic. Consensus criteria reached only 36.5% sensitivity at first assessment (UNVERIFIED-abs, foundational; [Mendez 2007](https://doi.org/10.1001/archneur.64.6.830)). In 55 biomarker- or pathology-confirmed behavioural-variant AD patients, 52% met criteria for possible bvFTD (UNVERIFIED-abs, foundational; [Ossenkoppele 2015](https://doi.org/10.1093/brain/awv191)). Amyloid positivity is 86% in logopenic PPA (UNVERIFIED-abs; [Bergeron 2018](https://doi.org/10.1002/ana.25333)). One caveat applies directly to the target data: ds004504 diagnoses rest on NINCDS-ADRDA and DSM/ICD clinical criteria, not biomarkers, so its labels carry the label noise that the 2024 framework exposes ([Miltiadous 2023](https://doi.org/10.3390/data8060095)).

## Slowing, aperiodic shifts, complexity loss and alpha decoupling define the feature space

### AD versus controls rests on spectral slowing

The most replicated resting-state EEG (rsEEG) signature of AD is a shift of power to lower frequencies. Delta and theta rise, often theta first and globally. Posterior alpha and beta fall, the dominant alpha frequency slows, and fast-frequency generators move anteriorly. Cassani's review of **112 rsEEG-AD studies** grouped AD effects into slowing, complexity reduction, synchronization decrement and neuromodulatory deficit. Eyes-closed rest was the recording condition in 109 of them ([Cassani 2018](https://doi.org/10.1155/2018/5174815)). The ISTAART panel calls abnormalities "in peak frequency, power, and 'interrelatedness' at posterior alpha (8-12 Hz) and widespread delta (< 4 Hz) and theta (4-8 Hz) rhythms" the most consistent findings, across multicentre cohorts such as NORDEEG and the Italian consortium ([Babiloni 2021](https://doi.org/10.1002/alz.12311)). Pooled effect sizes are rare. Global alpha power is lower in AD than MCI (ES = −0.30; 95% CI −0.51 to −0.10; k = 6). The MCI-versus-older-adult contrast (ES = −1.49) carries I² = 96% ([Lejko 2020](https://doi.org/10.3233/JAD-200962)). Ratio indices give the strongest single contrasts. The theta/alpha ratio "provided the largest and most significant differences" (UNVERIFIED-abs; [Meghdadi 2021](https://doi.org/10.1371/journal.pone.0244180)). (α+β)/(δ+θ) was lower in AD in two cohorts, driven by periodic rather than aperiodic power (UNVERIFIED-abs; [Kopčanová 2024](https://doi.org/10.1016/j.nbd.2023.106380)). Individual alpha frequency is lower in AD and predicts conversion in amyloid-positive MCI (UNVERIFIED-abs; [Cecchetti 2024](https://doi.org/10.1111/ene.16424)). Individual-level discrimination is moderate. Combined synchronization and connectivity measures classify AD dementia or AD-MCI against controls "with an accuracy ranging from 90% to 70%", while "mono-modal diagnostic purposes provided modest accuracy around 60%" ([Babiloni 2021](https://doi.org/10.1002/alz.12311)). This physiological ceiling alone makes any 99% claim implausible.

### Aperiodic, complexity and connectivity features add partly independent information

Spectral parameterization (FOOOF/specparam) separates oscillatory peaks from the 1/f background, so band powers no longer conflate the two (UNVERIFIED-abs; [Donoghue 2020](https://doi.org/10.1038/s41593-020-00744-x)). In AD, however, the direction of the aperiodic change is inconsistent:

- Two well-powered EEG studies found no aperiodic difference (UNVERIFIED-abs; [Kopčanová 2024](https://doi.org/10.1016/j.nbd.2023.106380); [Azami 2023](https://doi.org/10.1186/s13195-023-01280-z)).
- Source-space MEG found a lower exponent in AD dementia (UNVERIFIED-abs; [van Nifterick 2023](https://doi.org/10.1038/s41598-023-33973-8)).
- Two 2026 EEG studies found higher exponents (UNVERIFIED-abs; [Zhang 2026](https://doi.org/10.1016/j.clinph.2025.2111437); [Carpi 2026](https://doi.org/10.1007/s11357-026-02325-5)).
- A tau-PET study found region-dependent signs: a lower exponent posteriorly and a higher one frontotemporally ([Mlinarič 2026, ART](https://doi.org/10.1186/s13195-026-01953-5)).

The aperiodic exponent therefore belongs in the feature set as a de-confounder and a candidate AD-vs-FTD discriminator, not as a marker with a known sign. It also tracks age and vigilance. Ageing lowers the exponent and offset, and conventional alpha-power analyses overestimate age effects for that reason (UNVERIFIED-abs; [Tröndle 2023](https://doi.org/10.1016/j.cortex.2023.02.002)). A vigilance-corrected exponent revealed a group difference that disappeared without correction (UNVERIFIED-abs; [Østergaard 2024](https://doi.org/10.1371/journal.pone.0301406)).

**Complexity loss** is the second classic signature. A review of 126 studies reports "less complexity and more predictable oscillations" in AD, mainly parieto-occipital and temporal (UNVERIFIED-abs; [Sun 2020](https://doi.org/10.3390/e22020239)). An 18-article meta-analysis confirms reduced entropy, but its pooled SMD is not in the abstract (UNVERIFIED-abs; [Ahmadieh 2022](https://doi.org/10.32598/bcn.2021.1144.3)). A modern 41-feature study found that entropy and complexity differences did not survive multiple-electrode correction (UNVERIFIED-abs; [Chetty 2024](https://doi.org/10.1186/s13195-024-01582-w)). Slowing itself lowers entropy, so complexity features must prove added value over band power.

For **connectivity**, alpha coherence was decreased in 24 of 34 studies (UNVERIFIED-abs; [Fischer 2023](https://doi.org/10.3233/JAD-220508)). Across two cohorts of about 200 per group, reproducible effects were orthogonalized amplitude-envelope correlation (AEC-c) in alpha (d = −0.53) and beta (d = −0.37), plus theta PLI (d = 0.59) and wPLI (d = 0.60). "Only effects of the AEC-c remained significant after statistical correction for the relative power" (UNVERIFIED-abs; [Briels 2020](https://doi.org/10.1186/s13195-020-00632-3)). Graph metrics are the weakest family. Reviews report "considerable variability" driven by graph-construction choices (UNVERIFIED-abs, foundational; [Tijms 2013](https://doi.org/10.1016/j.neurobiolaging.2013.02.020)).

### AD versus FTD hinges on topography, and on a severity confound

Classic cohorts agree that mild-to-moderate FTD shows a relatively preserved EEG. AD shows diffuse delta/theta increase, posterior alpha2/beta1 loss and a lower dominant frequency ([Nardone 2018](https://doi.org/10.1155/2018/6581490)). FTD patients lacked the slow-wave increase seen in AD (UNVERIFIED-abs, foundational; [Lindau 2003](https://doi.org/10.1159/000067973)). Synchronization likelihood was lower in AD than FTLD in lower and upper alpha, and "an abnormal EEG in a mildly demented subject favours a diagnosis of AD" (UNVERIFIED-abs, foundational; [Pijnenburg 2008](https://doi.org/10.1016/j.clinph.2008.02.024)). The mean dominant-peak frequency was significantly lower in AD than FTLD, with 78.9% diagnostic accuracy (UNVERIFIED-abs, foundational; [Goossens 2017](https://doi.org/10.3233/JAD-160188)). These differences hold at group level, but single-patient separation is weak. Caso's AD-FTD differentiation gave 49% sensitivity and 85% specificity, as reported in [Nardone 2018](https://doi.org/10.1155/2018/6581490).

Recent work adds topography. In an independent cohort, "FTD exhibited preserved alpha but frontal beta reductions" (UNVERIFIED-abs; [Benussi 2026](https://doi.org/10.1002/dad2.70275)). On ds004504, AD shows posterior alpha decrease and frontal theta increase, while FTD shows a "more focused reduction of alpha power at frontal and central sites" (UNVERIFIED-abs; [Pan 2026](https://doi.org/10.1080/00207454.2025.2591129)). Other ds004504 analyses report:

- **Aperiodic parameters higher in AD than FTD** over frontal, temporal, central and parietal regions, improving SVM discrimination (UNVERIFIED-abs; [Wang Z 2024](https://doi.org/10.1007/s11357-023-01041-8)). The same abstract reports "increased alpha power" in patients, which contradicts other analyses of the same data ([Iqbal 2026](https://doi.org/10.1038/s41598-026-42452-9)), so the direction needs a full-text check.
- **Fractal dimension** with rostral dominance in AD and caudal dominance in FTD. Relative band power did not separate the two after correction ([Ghassemkhani 2025](https://doi.org/10.1038/s41514-025-00243-y)).
- **Prefrontal spectral edge frequency** of 23.68 Hz in FTD vs 16.60 Hz in AD (AUC 0.676) (UNVERIFIED-abs; [Schwerin 2025](https://doi.org/10.1007/s10877-025-01294-y)).

Each of these newer discriminators rests on a single study of the same small dataset. A caveat follows from the cohort. MMSE is **17.75 ± 4.50 (range 4–23) in AD versus 22.17 ± 2.64 (range 18–27) in FTD** (coordinator check of [participants.tsv](https://openneuro.org/crn/datasets/ds004504/snapshots/1.0.9/files/participants.tsv)), so some AD-FTD EEG differences may encode disease severity rather than aetiology.

### Confounds and band definitions constrain the pipeline

Age-matched controls are "a necessary prerequisite... otherwise, the EEG-slowing effect will be overestimated" ([Nardone 2018](https://doi.org/10.1155/2018/6581490)). Cholinesterase inhibitors decrease delta/theta and increase alpha after a few weeks of treatment, partially "normalizing" the very features used for detection (UNVERIFIED-abs, foundational; [Babiloni 2013](https://doi.org/10.1016/j.clinph.2012.09.017)). ds004504 reports no medication data ([Miltiadous 2023](https://doi.org/10.3390/data8060095)). Sex composition differs by group: AD 24F/12M, CN 11F/18M, FTD 9F/14M (coordinator check). One practical finding from the ISTAART panel matters for epoching: absolute and relative power "were quite consistent when computed from artifact-free rsEEG data lasting 20 s, 40 s, 60 s to 4 minutes", and reproducibility was higher eyes-closed than eyes-open ([Babiloni 2021](https://doi.org/10.1002/alz.12311)). A fixed, equal number of clean epochs per subject therefore loses little spectral information.

Band edges vary widely across AD studies:

- ISTAART uses delta 1–4, theta 4–8 (or 4–7), alpha 8–12 (low 8–10, high 10–13), low beta about 12–20, high beta 20–30 and gamma 30–70 Hz ([Babiloni 2021](https://doi.org/10.1002/alz.12311)).
- The Babiloni group's fixed bands are δ 2–4, θ 4–8, α1 8–10.5, α2 10.5–13, β1 13–20 and β2 20–30 Hz (UNVERIFIED-abs, foundational; [Babiloni 2006](https://doi.org/10.1016/j.neuroimage.2006.02.015)).
- The ds004504 baseline used δ 0.5–4, θ 4–8, α 8–13, β 13–25 and γ 25–45 Hz ([Miltiadous 2023](https://www.mdpi.com/2306-5729/8/6/95)).
- The IFCN 2020 recommendations cover recording, artefact handling and synchronization, connectivity and topographic features, but **their exact band edges are UNVERIFIED** because the full text was inaccessible ([Babiloni 2020 IFCN](https://doi.org/10.1016/j.clinph.2019.06.234)). The paper should not attribute band edges to IFCN.

The table below condenses the evidence into feature families. The strength flags follow the clinical notes: strong means replicated in reviews or meta-analyses and in multicentre cohorts; weak means a single study, mixed direction or no disease-specific evidence.

| Feature family | Strength | Expected AD vs CN | Expected AD vs FTD | Key sources |
|---|---|---|---|---|
| Relative band power (δ, θ, α1, α2, β1, β2) per region | Strong | δ, θ up (global, temporo-parietal); α2, β1 down (posterior) | more slowing in AD; frontal/central alpha-beta loss in FTD | [Babiloni 2021](https://doi.org/10.1002/alz.12311); [Lejko 2020](https://doi.org/10.3233/JAD-200962); [Pan 2026](https://doi.org/10.1080/00207454.2025.2591129) |
| Slowing ratios (θ/α, (δ+θ)/(α+β), θ/β), frontal and posterior | Strong | up | higher in AD | [Meghdadi 2021](https://doi.org/10.1371/journal.pone.0244180); [Kopčanová 2024](https://doi.org/10.1016/j.nbd.2023.106380) |
| Individual alpha / dominant-peak / transition frequency | Strong (AD-CN); moderate (AD-FTD) | down | lower in AD | [Cecchetti 2024](https://doi.org/10.1111/ene.16424); [Goossens 2017](https://doi.org/10.3233/JAD-160188) |
| Aperiodic exponent and offset; periodic (1/f-removed) power | Moderate; sign uncertain | inconsistent | higher in AD (one ds004504 study) | [Donoghue 2020](https://doi.org/10.1038/s41593-020-00744-x); [Wang Z 2024](https://doi.org/10.1007/s11357-023-01041-8) |
| Entropy/complexity (SampEn, PermEn, MSE, LZC, Higuchi/Katz FD) | Moderate (AD-CN); weak (AD-FTD) | down (parieto-occipital, temporal) | rostro-caudal FD pattern; β/θ entropy ratio | [Sun 2020](https://doi.org/10.3390/e22020239); [Ghassemkhani 2025](https://doi.org/10.1038/s41514-025-00243-y) |
| Connectivity: AEC-c α/β; wPLI θ/α | Strong (AEC-c); moderate (wPLI θ) | AEC-c down; θ wPLI up (partly power-driven) | alpha coupling lower in AD; delta connectivity best on ds004504 (weak) | [Briels 2020](https://doi.org/10.1186/s13195-020-00632-3); [Mlinarič 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/) |
| Spectral shape (SEF, mean/median frequency, spectral entropy, Hjorth) | Weak / exploratory | mean frequency down; spectral entropy null | SEF higher in FTD (one study) | [Schwerin 2025](https://doi.org/10.1007/s10877-025-01294-y) |
| Graph metrics (MST, efficiency, clustering) | Weak–moderate | small-world and posterior-hub loss | frontal network change in bvFTD | [Tijms 2013](https://doi.org/10.1016/j.neurobiolaging.2013.02.020) |

## On ds004504, honest subject-level accuracy is 78–88%, not 99%

### The dataset authors and a leakage-safe benchmark set the anchors

ds004504 is the field's benchmark. Its descriptor had 360 citing records on Semantic Scholar and 445 citations on OpenAlex on 2026-12-01 ([Semantic Scholar API](https://api.semanticscholar.org/graph/v1/paper/DOI:10.3390/data8060095); [OpenAlex](https://api.openalex.org/works/https://doi.org/10.3390/data8060095)). About 250 of the citing records look like classification studies. The dataset authors' 2026 scoping review classed 46 studies by validation rigour. Validity 1 means subject-level validation such as LOSO; Validity 3 means epoch-level k-fold or feature selection outside nested validation. Mean AD-CN accuracy was **97.07% in Validity 3 studies versus 82.11% in Validity 1 studies**. Weaker protocols added "systematic increases of 7–10% points" (R² = 0.52 for AD-CN, 0.68 for FTD-CN), and "methodological rigor is inversely correlated with reported accuracy" ([AHEPA scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)). Validity 1 means were 75.18% for FTD-CN, 71.44% for AD-FTD and 69.99% for the three-class task. The review's Table 3 labels the 75.18% row "AD vs FTD" while its text says FTD vs CN, an internal inconsistency.

The authors' own benchmark used 4-s epochs with 50% overlap, five relative band powers and LOSO. It reported **AD-CN 77.01% (RF) and 76.43% (LightGBM)**, and **FTD-CN 72.43% (LightGBM) and 73.12% (MLP)** ([Miltiadous 2023](https://www.mdpi.com/2306-5729/8/6/95)). Three caveats apply to these numbers. They are probably epoch-level. Hyperopt tuning is not described as nested. And the RF AD-CN accuracy of 77.01% lies outside its own sensitivity–specificity interval [78.32, 80.94], which is arithmetically impossible for one binary confusion matrix. DICE-Net later reported 83.28% AD-CN under LOSO in its abstract ([Miltiadous 2023, IEEE Access](https://doi.org/10.1109/ACCESS.2023.3294618)).

The cleanest per-task reference is a 2026 leakage-safe benchmark. It is an arXiv preprint, which the QML notes also list as a CCIS chapter. It used outer LOSO, inner GroupKFold tuning, and fold-internal augmentation, scaling, mutual-information selection (top 100 of 1,596 descriptors) and calibration, with a linear SVM and subject-level mean-probability aggregation. It reached:

- **AD-CN:** 87.69% accuracy, 87.55% balanced accuracy, AUC 91.20 (57/65 subjects correct).
- **FTD-CN:** 82.69% / 82.23% / 86.74 (43/52).
- **AD-FTD:** 77.97% / 77.23% / 82.31 (46/59).
- **Three-class:** 70.45% (62/88).

Source: [Wang 2026](https://arxiv.org/html/2609.22092v1).

A nested-LOSO functional-connectivity ensemble reached ROC-AUC **81.80% (AD/HC), 71.36% (FTD/HC) and 65.10% (AD/FTD)**, with delta the best band for AD/FTD ([Mlinarič 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/)). The pitfalls notes found no Riemannian classifier in 2018–2026 dementia EEG. Mlinarič's stacked ensemble does project connectivity matrices with log-Euclidean/Riemannian distances and an FgMDM classifier, so that claim needs softening. A two-stage microstate framework with fold-internal templates reached three-class balanced accuracy of 63.9%. Its AD/FTD stage reached 64.8% balanced accuracy, with FTD sensitivity of only 43.5% ([Jiang 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13204956/)).

Foundation models confirm the ceiling:

- **ADformer** gets AD-CN 87.14 ± 5.35% at subject level but 72.59% at sample level. Majority voting adds 8–15 points ([ADformer](https://arxiv.org/html/2409.00032)).
- **Medformer's** subject-independent three-class accuracy is 53.27%, against **97.62% with a subject-dependent split** of the same data ([Medformer](https://arxiv.org/html/2405.19363v2)).
- **LEAD's** headline subject-level F1 of 93.95% uses an "ADFTD" that merges resting state with the photic recordings (ds006036) of the same 88 people. On resting state alone its subject F1 is 52.27% ([LEAD](https://arxiv.org/html/2502.01678)). That merged result is not comparable to resting-state studies.

### Epoch-level splitting inflates accuracy by 10–47 points

The core failure mode is that the classifier learns subject identity. When epochs from one person fall in both training and test sets, a between-subject task collapses into recognizing people. The reference demonstration took an unchanged 1D-CNN on AD vs subjective cognitive impairment from **99.8% with segment-wise 10-fold CV to 53.0% with subject-wise folds**, a CI that includes chance. Only 17 of 63 (27%) clinical deep-learning EEG papers unambiguously used subject-based holdout ([Brookshire 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/)). The same pattern appears within single papers on AHEPA data and ds004504, and in a quantum study:

| Study (data, task) | Leaky estimate | Subject-independent | Inflation |
|---|---|---|---|
| [Brookshire 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11099244/) (private, AD vs SCI, CNN) | 99.8% segment 10-fold | 53.0% subject 10-fold | +46.8 pts |
| [Medformer](https://arxiv.org/html/2405.19363v2) (ds004504, 3-class) | 97.62% subject-dependent | 53.27% subject-independent | +44.4 pts |
| [Akbari 2026](https://doi.org/10.1016/j.pscychresns.2026.112366) (ds004504, AD-FTD; UNVERIFIED-abs) | 90.87% segment 10-fold | 52.54% LOSO subject-level | +38.3 pts |
| [Miltiadous 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/) (AHEPA precursor, AD/CN kNN; RF) | 96%; 99.1% | 60%; 77.07% | +36.0; +22.0 pts |
| [Miltiadous 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/) (AD/FTD, RF) | 97.7% | 64% | +33.7 pts |
| [Ahmadieh 2026](https://doi.org/10.1016/j.compbiomed.2026.112061) (ds004504, multi-class; UNVERIFIED-abs) | 95.29% epoch-level | 67.64% | +27.7 pts |
| [Sarma-Sarkar 2026](https://doi.org/10.64898/2026.06.14.732153) (sleep deprivation, hybrid QNN; UNVERIFIED-abs) | 96.88% epoch-level | 81.25% subject-level | +15.6 pts |
| [Yıldız 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12984234/) (ds004504, InceptionV3) | 98.8% random split | 84.3% subject-wise split | +14.5 pts |

One more case is starker still. In one paper, segment-level 10-fold reached up to 99.74%, while participant-level LOSO "equaled the majority-class rate for dementia versus healthy controls (67.05%)" (UNVERIFIED-abs; [Balgetir 2026](https://doi.org/10.3390/jcm15218572)). kNN shows the largest inflation in Miltiadous 2021, consistent with memorizing near-duplicate overlapping epochs. The Sarma-Sarkar row matters for this study: **leakage inflates quantum models just as it inflates classical ones**.

A cluster of 2025–2026 papers claims subject-wise three-class accuracy of 93–99% on ds004504:

- 93.6% with SMOTE, grid search and normalization not shown to be nested ([Jungrungrueang 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12089592/)).
- 94.27% and 94.5% ([Akbar 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12706009/); [Akbar 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13099961/)).
- 97.1% on a single split ([Umair 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12399531/)).
- 99.49%, with inconsistent segment counts ([Aljanabi 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12154050/)).

These sit 25–40 points above clean nested LOSO. None has been replicated. A further 87.5% three-class LOSO result pretrained on the merged ds004504 + ds006036 cohort before fine-tuning, so test subjects may have been seen ([Saeed 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13315799/)). Arithmetic errors are a second red flag. One widely cited LOSO paper reports RF accuracy of 95.86%, which lies outside its own sensitivity (96.41%) and specificity (97.40%) ([Zheng 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10661409/)).

### Independent cohorts confirm the ceiling and expose the AD-versus-FTD problem

Under the strictest available design, a multicentre preprint with five to six Latin-American, Turkish and Brazilian cohorts used 92 subject-level features, a default random forest and leave-one-centre-out (LOCO) testing. **CN vs AD reached AUC 0.72–0.82**, CN vs MCI fell to 0.52–0.57, and **FTD vs AD was at chance (0.42–0.56)** ([Belloli 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/)). Age gaps as large as 60.6 vs 80.9 years at one site could inflate CN-vs-AD results. On the 1,155-patient CAUEEG benchmark with a participant-level split, three-class normal/MCI/dementia accuracy is 70.18% for the best single model and 74.66% for an ensemble. The paper's own classical baselines reach only 46.62% (RF) and 52.33% (linear SVM) ([CAUEEG README](https://github.com/ipis-mjkim/caueeg-ceednet)). A negative-control study finds that well-engineered classical features (macro-AUROC 0.734) beat pretrained EEG foundation models (0.568–0.677) on CAUEEG. It also finds that **dataset identity is decodable at 1.000**, so pooled multi-dataset cross-validation measures site recognition as much as disease (UNVERIFIED-abs; [Zare 2026](https://arxiv.org/abs/2607.24519)).

Reviews show why the published average misleads. SVM dominates the field (16 of 59 classification papers in Cassani; about 30.6% in Avilés), and mean reported accuracy by feature domain is 86.8–92.6%. Yet neither review stratifies by validation scheme, and Avilés does not discuss leakage at all ([Cassani 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6200063/); [Avilés 2024](https://www.mdpi.com/2673-4117/5/3/78)). Across generic EEG tasks, deep learning gained a median of 5.4% over traditional baselines (UNVERIFIED-abs; [Roy 2019](https://doi.org/10.1088/1741-2552/ab260c)). That advantage is not established for dementia under subject-independent testing.

### Nine pitfalls a reviewer will check

The notes converge on a short list. The **subject** must be the unit of every split, including hyperparameter search and early stopping. Every data-dependent step must be fitted inside the training fold: scaling, feature, channel and band selection, PCA, SMOTE and calibration. Epoch length must be fixed a priori. Miltiadous 2021 picked 5 s among 2/5/10 s by accuracy, which is selection on test results ([Miltiadous 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)). Subject-level aggregation must be stated, because voting alone moves accuracy by 8–15 points ([ADformer](https://arxiv.org/html/2409.00032)). Balanced accuracy and the majority-class baseline must accompany accuracy. Here that baseline is 55.4% for AD-CN, 55.8% for FTD-CN, 61.0% for AD-FTD and 40.9% for three-class. Demographic confounds, especially age, must be matched or modelled. **MMSE must never enter the feature set**: all 29 controls score exactly 30, so it is a perfect label proxy (coordinator check). Recordings of the same people (ds004504 + ds006036) must never be split by recording. Per-subject performance distributions should be shown, because one ds004504 study under LOSO predicted some subjects perfectly "even at the first training epoch, suggesting spurious memorization" (UNVERIFIED-abs; [Saini 2025](https://www.medrxiv.org/content/10.1101/2025.09.10.25334048v1)). Finally, leakage is not a niche problem. Leakage affected 294 papers across 17 fields (UNVERIFIED-abs; [Kapoor & Narayanan 2023](https://doi.org/10.1016/j.patter.2023.100804)).

## Eight quantum EEG-dementia papers, none fair by current standards

### The EEG-dementia QML record

The QML stream kept about 50 primary studies and 12 reviews. Only **8 primary studies combine quantum ML, EEG and dementia/AD/MCI**. All date from 2023–2026, and most are conference or low-visibility papers. **No study applies QML to EEG-based FTD classification.**

The earliest is the only one that reports a negative result. A quantum classifier substituted into a CS-EMD synchrony pipeline reached 81.67% (train-test split) and 79.17% (n×k-fold), and "did not produce higher classification accuracies than the classical classifier" (UNVERIFIED-abs; [Ho & Hung 2023](https://doi.org/10.1109/ISCAIE57739.2023.10165407)). Two years later the same group reported a QNN at **96.58%, +8.92 points over the runner-up classical NN**. Its abstract states no split unit or tuning, and the data are listed secondarily as 120 Temple University subjects (UNVERIFIED-abs and UNVERIFIED-sec; [Ho 2025](https://doi.org/10.1109/TCE.2025.3548303); [Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf)). The remaining studies:

- **Babu 2026:** a graph-signal-processing pipeline with a VQC reports 94.6% accuracy on 162 subjects, against unspecified baselines (UNVERIFIED-abs; [Babu 2026](https://doi.org/10.1109/ICICT68280.2026.11510945)).
- **Indumathi & Sathyavani 2026:** uses ds004504. It reduces 285 descriptors from 5-s segments by PCA to 40 components, feeds them to ten 4-qubit circuits, and appends the quantum features to the classical vector. The abstract reports no metrics and no classical-only ablation (UNVERIFIED-abs; [Indumathi & Sathyavani 2026](https://doi.org/10.1109/ICSCAN66520.2026.11588460)).
- **Umair 2026:** federated QSVM at 93.57% vs EEGNetv1 at 96.92% on "OpenNeuro" data (accession unconfirmed). The comparison is not feature-matched (UNVERIFIED-abs; [Umair 2026](https://doi.org/10.1016/j.bspc.2026.111685)).
- **Ramesh 2025:** 99.96% from about 12 AD subjects (UNVERIFIED-sec; [Ramesh 2025](https://doi.org/10.1007/s44174-025-00602-z)).
- **Palani 2025 and Q-NeuroFormer:** report nothing assessable.

A new ds004504 study therefore cannot claim to be the first QML work on this dataset. It can plausibly claim to be the first feature-matched, subject-independent, statistically tested and FTD-inclusive one, once the full texts of Ho 2025, Indumathi 2026 and Umair 2026 confirm they lack those properties.

### Where comparisons were careful, quantum matched classical

Outside EEG, the most careful AD-QML study used handwriting data (DARWIN, 174 subjects, one sample per subject, 20 repeated splits). It found classical SVC at **85.28 ± 7.46%** against a 12-qubit quantum-kernel SVC at **88.29 ± 4.69%**. The gap sits well inside the SDs, with no significance test, and qubit count and bandwidth were chosen for accuracy ([Cappiello & Caruso 2025](https://arxiv.org/html/2405.00755)). The spectacular claims share leaky designs. In an MRI-slice study, swapping only the SVM kernel on 5 features moved accuracy from 86.78% to 99.89% ([Belay 2024](https://www.nature.com/articles/s41598-024-61452-1)). The only QML work touching FTD data uses MRI from NIFD and ADNI. It reports QSVM at 96.1% against classical SVM at 78.8% without dataset sizes or split descriptions ([CompressedMediQ](https://arxiv.org/html/2409.08584)). One of the user's seed papers shows the typical pattern. Its 98.9% QSVM headline has no classical counterpart on the same features. On matched features the quantum gain is +0.8 points (94.7 vs 93.9) on about four test children ([Saranya & Menaka 2025](https://doi.org/10.1109/ACCESS.2025.3531979)).

In general EEG, strict designs land at parity:

- QEEGNet's test mean was 38.1% against 37.7% for EEGNet, from a single run ([QEEGNet](https://arxiv.org/html/2407.19214v3)).
- Under nested participant-grouped CV on DEAP, a quantum-kernel SVM, a linear SVM and an RBF SVM "showed comparable performance" (UNVERIFIED-abs; [Cui 2026](https://doi.org/10.3390/s26216840)).
- On IBM Nighthawk hardware with features matched at 6–8 dimensions, "no quantum model reaches its matched support vector machine in ROC-AUC". The angle-encoded fidelity and projected kernels were "classical by construction" (UNVERIFIED-abs; [QBioBench 2026](https://doi.org/10.1088/2058-9565/aeb71e)).
- Across 4,308 fMRI subjects with leave-site-out testing, quantum kernels were "statistically indistinguishable from a matched classical kernel" within 1.4 points (UNVERIFIED-abs; [Poudel 2026](https://arxiv.org/abs/2610.21344)).

| Study | Data / task | Subjects | Split; subject-independent | Same inputs | Classical tuned | Uncertainty / tests | Verdict |
|---|---|---|---|---|---|---|---|
| [Ho & Hung 2023](https://doi.org/10.1109/ISCAIE57739.2023.10165407) | EEG, healthy vs dementia | NR | split + n×k-fold; ? | yes | NR | NR | partially fair (quantum < classical) |
| [Ho 2025](https://doi.org/10.1109/TCE.2025.3548303) | EEG, healthy vs dementia | 120 (UNVERIFIED-sec) | NR | likely | NR | NR | unclear |
| [Indumathi 2026](https://doi.org/10.1109/ICSCAN66520.2026.11588460) | EEG ds004504, AD | NR | 5-s segments; ? | quantum added to classical | NR | NR | unclear |
| [Umair 2026](https://doi.org/10.1016/j.bspc.2026.111685) | EEG OpenNeuro + TUH | NR | 80/20 per client; ? | no | strong DL | NR | partially fair |
| [Ramesh 2025](https://doi.org/10.1007/s44174-025-00602-z) | EEG CAUEEG, AD | ≈12 AD (UNVERIFIED-sec) | ? | NR | NR | NR | likely unfair |
| [Cappiello & Caruso 2025](https://arxiv.org/html/2405.00755) | handwriting, AD | 174 | 20 repeated splits; yes | yes | yes (larger grid) | SD only | partially fair |
| [Belay 2024](https://www.nature.com/articles/s41598-024-61452-1) | MRI slices, AD stages | NR | slice-level; no | yes | NR | none | unfair |
| [Cui 2026](https://doi.org/10.3390/s26216840) | EEG emotion | 32 | nested grouped CV; yes | yes | yes | NR (abstract) | fair (parity) |
| [QBioBench 2026](https://doi.org/10.1088/2058-9565/aeb71e) | ECG/apnea/stress | 512 records | patient resampling | yes | yes | 95% CI | fair (classical ≥ quantum) |

### Reviews converge on simulator-bound, untested claims

The npj systematic review screened 4,915 studies. Of 169 eligible, it excluded 123 for insufficient rigour. **81.7% of the eligible studies were simulation-only**, and "performance differentials... show no consistent trend to support empirical quantum utility". Only one study reported error bars, so "any differences in classical vs. quantum performance appeared to be statistically equivalent fluctuations" ([Gupta 2025](https://www.nature.com/articles/s41746-025-01597-z)). A 2026 survey finds typical accuracies of 95–99%, against 58.25–83.65% in the one real-hardware study it cites, and only 4 papers with released code ([Idzikowski 2026](https://www.mdpi.com/2076-3417/16/3/1630)). A PRISMA review of 36 brain-disorder studies calls for "subject-level and external validation, fair classical benchmarking" (UNVERIFIED-abs; [Jafari 2026](https://doi.org/10.1016/j.cmpb.2026.109565)).

An AD-specific appraisal of 15 studies found:

- all 15 ran on simulators;
- 10 of 11 MRI studies split by slice;
- only 5 reported any variability;
- 7 claimed 98% or more.

It comes from a low-tier, single-author venue with citation errors, so its per-study table is best treated as secondary ([Dhiman 2026](https://ijirt.org/publishedpaper/IJIRT204007_PAPER.pdf)). A pooled meta-comparison in neuroinformatics gives QDL 0.9701 against classical 0.9650, with almost fully overlapping CIs (UNVERIFIED-abs; [Orka 2025](https://doi.org/10.1007/s10462-025-11136-7)).

### The gap, stated precisely

No published work evaluates QML on EEG for AD, FTD and CN with all five of these properties:

1. identical engineered features for the quantum and classical models;
2. subject-grouped, nested cross-validation with scaling, selection and PCA fitted inside the folds;
3. tuned classical baselines of comparable capacity;
4. repeated runs with confidence intervals and paired tests;
5. explicit simulator, noise and shot settings.

Every fair exemplar found parity or a classical edge. A rigorously reported null would therefore be a real contribution, because the EEG-dementia QML literature has reported only wins since 2023.

## Fair benchmarking needs matched inputs, tuned bandwidths and corrected tests

### Quantum models need bandwidth, concentration and de-quantization controls

The methodological baseline is a 160-dataset study that tuned 12 popular quantum models and classical baselines with the same full grid search and 5-fold CV. "The out-of-the-box classical models systematically outperform the quantum models", and "removing entanglement from a quantum model often results in as good or better performance". It also warns that reporting the best of many quantum candidates can flip rankings. Its remedy is to "remove 'quantumness' from a model in a non-invasive manner and test if the results hold" ([Bowles 2024](https://arxiv.org/html/2403.07059)).

Four technical results turn this into design rules.

**Bandwidth.** Scaling the inputs acts as a quantum-kernel bandwidth, and the default scale of 1 "is a bad choice". Tuned bandwidth raised IQP-kernel test accuracy from 0.542 to 0.926 on FMNIST and from 0.5 to 0.789 on PLAsTiCC ([Shaydulin & Wild 2022](https://arxiv.org/abs/2111.05451); [Canatar 2023](https://arxiv.org/abs/2206.06686)). The counterpoint is that such tuning tends to make the kernel "well-approximated by a classical kernel" ([Slattery 2023](https://arxiv.org/abs/2211.16551)).

**Concentration.** Fidelity and projected kernels concentrate exponentially in qubit number through four routes: expressivity, global measurement, entanglement and noise. With polynomial shots the estimated Gram matrix degenerates to the identity or to a data-independent random matrix. "Generalization cannot be improved by training on more input data points but rather by increasing the number of measurement shots (or using a more appropriate embedding)" ([Thanasilp 2024](https://arxiv.org/abs/2208.11060)). The original ZZ map uses pair angles of (π − xᵢ)(π − xⱼ). Applied to standardized EEG features, these reach about π² ≈ 10 rad, exactly the expressive regime where concentration bites ([Havlíček 2019](https://arxiv.org/abs/1804.11326)).

**Geometric difference.** g(K^C‖K^Q) gives a label-free pre-screen. If g is small relative to √N, a classical kernel is guaranteed similar or better complexity, and an advantage is impossible on that dataset ([Huang 2021](https://arxiv.org/abs/2011.01938)).

**Re-uploading VQCs are truncated Fourier series.** With r repetitions of Pauli encoding, the spectrum is {−r…r}, and trainable input scaling is the frequency-matching mechanism ([Schuld, Sweke & Meyer 2021](https://arxiv.org/abs/2008.08605); [Pérez-Salinas 2020](https://arxiv.org/abs/1907.02085)). Random Fourier features and classical surrogates are therefore the fairest matched baselines, and they "question the hope for quantum advantage from VQCs in many cases" ([Landman 2023](https://arxiv.org/abs/2210.13200); [Schreiber 2023](https://arxiv.org/abs/2206.11740)). Barren plateaus are avoided by local observables and shallow depth ([Cerezo 2021](https://arxiv.org/abs/2001.00550)). Barren-plateau-free models are often classically simulable ([Larocca 2025](https://arxiv.org/abs/2405.00781)), which is another reason to include separable controls.

On estimation, compute-uncompute kernels are binomial with variance k(1−k)/R, while the SWAP test gives (1−k²)/R. At k = 0.05 and R = 1,000 shots, that is an SD of about 0.0069 against 0.0316 (notes' derivation from the cited outcome models in [Thanasilp 2024](https://arxiv.org/abs/2208.11060)). A full Gram matrix to operator-norm error ε needs O(ε⁻²|T|⁴) total shots ([Havlíček 2019](https://arxiv.org/abs/1804.11326)).

### Sixty subjects mean ±12-point error bars and 12–18-point detectable effects

With 100 samples, cross-validation carries error bars of about ±10%, and "the standard error across folds strongly underestimates them" ([Varoquaux 2018](https://arxiv.org/abs/1706.07581)). The notes extrapolate about ±12–14 points for 50–65 subjects. Naive CV confidence intervals can undercover badly, and nested CV estimates the variance better ([Bates 2024](https://arxiv.org/abs/2104.00673)). For chance-level claims, the minimum two-class accuracy for p < 0.05 is 60.0% at n = 60 and 62.5% at n = 40 ([Combrisson & Jerbi 2015](https://etiennecmb.github.io/pdf/combrisson2015exceeding.pdf)). The exact binomial thresholds are 37/60 and 40/65 correct. Because CV predictions are not independent, subject-level label-permutation tests should back these thresholds. Each permutation reruns the full nested pipeline, and p = (b+1)/(m+1) is never zero ([Ojala & Garriga 2010](https://jmlr.org/papers/v11/ojala10a.html); [Phipson & Smyth 2010](https://arxiv.org/abs/1603.05766)).

For quantum vs classical on the same folds, the primary frequentist test is the corrected repeated k-fold t-test: t = m̄ / √((1/(k·r) + n₂/n₁) σ̂²), with df = k·r − 1. For 5 folds × 10 repetitions on about 60 subjects, the correction factor is 1/50 + 1/4 = 0.27 against the naive 0.02, so **the naive standard error is about 3.7× too small**. Ten repetitions of 10-fold CV with this correction gave the best replicability ([Bouckaert & Frank 2004](https://researchcommons.waikato.ac.nz/handle/10289/1451); [Nadeau & Bengio 1999](https://papers.nips.cc/paper/1661-inference-for-the-generalization-error)). No universal unbiased estimator of k-fold CV variance exists ([Bengio & Grandvalet 2004](https://jmlr.org/papers/v5/grandvalet04a.html)).

The Bayesian correlated t-test has the same corrected scale. It adds a region of practical equivalence (ROPE), so equivalence can be positively established when P(rope) exceeds 0.95 ([Benavoli 2017](https://jmlr.org/papers/v18/16-305.html); [baycomp](https://baycomp.readthedocs.io/en/latest/functions.html)). With about 12 test subjects per fold, the default ±0.01 ROPE is unattainable, so a ±0.02 to ±0.05 balanced-accuracy ROPE should be pre-registered.

Friedman/Nemenyi tests and critical-difference diagrams assume independent datasets. They must not be run over the folds of one task, and with fewer than 10 tasks sharing controls they are only descriptive ([Demšar 2006](https://jmlr.org/papers/v7/demsar06a.html)). McNemar's and DeLong's tests on pooled out-of-fold predictions ignore training-set variability, so they serve only as secondary analyses ([Dietterich 1998](https://web.engr.oregonstate.edu/~tgd/publications/dietterich-approximate-statistical-tests-nc1998.pdf); [DeLong 1988, UNVERIFIED](https://scholars.duke.edu/publication/712661)). Holm correction suits a small pre-registered confirmatory family, and Benjamini–Hochberg suits exploratory sweeps (both primary texts UNVERIFIED; [Benjamini & Hochberg 1995](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)).

Power is the binding constraint. The notes derive a minimum detectable effect of **MDE ≈ 1.49 σ_d** at 80% power, where σ_d is the SD of per-fold differences. That gives 7.4, 11.9, 14.9 and 17.8 points for σ_d of 0.05, 0.08, 0.10 and 0.12. With 12-subject folds moving in 8.3-point steps, the upper values are realistic. A non-significant result must therefore be reported next to its MDE, and equivalence should be claimed only through the ROPE.

## Keep ds004504, add BrainLat, and file for CAUEEG now

### ds004504 is stable and open, with one mislabelled field

The latest snapshot is **v1.0.9 (2026-05-20), CC0, 88 subjects**. The diff from 1.0.0 to 1.0.9 touches only CHANGES, README and dataset_description.json, so results on v1.0.6 (Medformer), v1.0.8 (LEAD) and v1.0.9 use identical signals ([OpenNeuro record](https://openneuro.org/datasets/ds004504/versions/1.0.9); [GitHub compare 1.0.0...1.0.9](https://github.com/OpenNeuroDatasets/ds004504/compare/1.0.0...1.0.9)). Recordings were made on a Nihon Kohden 2100, eyes closed, with 19 10-20 electrodes plus A1/A2, at 500 Hz, with the raw data referenced to Cz. The derivatives apply a 0.5–45 Hz Butterworth filter, A1–A2 re-reference, ASR (0.5-s window, SD 17) and ICA with ICLabel rejection of eye and jaw components. The README warns that some eye-movement artefacts remain ([README](https://openneuro.org/datasets/ds004504/versions/1.0.9)).

The coordinator's direct check of the downloaded files confirms several properties:

- All 88 derivative recordings have 19 channels at 500 Hz.
- Mean durations are 13.5 / 13.9 / 12.0 min for AD / CN / FTD, with a minimum of 5.1 min (sub-003, AD).
- The median number of ASR "boundary" events per subject is 2.5–4, with a maximum of 56.
- MMSE is AD 17.75 ± 4.50 (4–23), CN 30.00 ± 0.00 and FTD 22.17 ± 2.64 (18–27).
- Sexes are AD 24F/12M, CN 11F/18M and FTD 9F/14M.

The README's FTD MMSE SD of 8.22 is in fact the FTD age SD (63.65 ± 8.22) copied into the wrong field ([participants.tsv](https://openneuro.org/crn/datasets/ds004504/snapshots/1.0.9/files/participants.tsv)). The Data descriptor, the ds006036 descriptor and the 2026 scoping review all repeat the error. Other gaps: the FTD subtype is not stated anywhere (UNVERIFIED whether all are bvFTD), no medication is reported, and sub-050's MMSE carries a trailing space ("30 ").

ds006036 is not an external cohort. It is the eyes-open photic run from the same session, with identical participant numbering, and its recent versions restructured the derivative files ([ds006036 README](https://openneuro.org/datasets/ds006036/versions/1.1.0)). Its LOSO baselines drop to an AD-CN accuracy of 0.625 ([Ntetska 2025](https://www.mdpi.com/2306-5729/10/5/64)). It is useful only as a condition-shift sensitivity check, grouped by participant.

### Only BrainLat offers an open external test for all three tasks

Of 17 datasets assessed, only two open cohorts contain both AD and FTD with controls: AHEPA, which means ds004504 and its photic re-recording ds006036, and **BrainLat**. Enumeration of BrainLat's Synapse EEG folder found **AD 35 (Argentina 16, Chile 19), bvFTD 19 and HC 46** with EEG ([Synapse REST](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340)). The recordings are ten minutes of eyes-closed rest on a Biosemi 128-channel cap, CC0, downloadable after a free Synapse login, with no access requirement on the EEG folder ([Prado 2023, BrainLat](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/); [Synapse wiki](https://www.synapse.org/Synapse:syn51549340/wiki/624187)). The costs are real. The montage needs a 128→19 projection; LEAD selects "the 19 closest channels in 3D coordinates" ([LEAD README](https://github.com/DL4mHealth/LEAD)). The paper describes 0.5–40 Hz filtering, but the released processing state is ambiguous. The whole-cohort AD group is older (72.2 vs 66.4 years). The EEG-subset demographics, and LEAD's count of 135 subjects against the folder count of 162, remain UNVERIFIED. The notes' normal-approximation CI half-widths at 80% accuracy are ±0.087 (AD-CN, n = 81), ±0.097 (FTD-CN, n = 65) and ±0.107 (AD-FTD, n = 54). BrainLat thus roughly doubles the subject-level evidence per task.

CAUEEG is the best second cohort for AD/dementia vs CN. It has 1,379 recordings from 1,155 patients on a native 19-channel 10-20 montage at 200 Hz. Its "dementia" class mixes AD and vascular dementia unless the `ad` codes are filtered, its FTD counts are unknown, and 28 subjects overlap between its official train and test splits; no-overlap files are provided ([caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset)). Access needs a request form plus local ethics approval, so the request should be filed now, off the critical path.

| Rank | Dataset | AD vs CN | FTD vs CN | AD vs FTD | Montage fit | Access |
|---|---|---|---|---|---|---|
| Primary | [ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.9) | 36 vs 29 | 23 vs 29 | 36 vs 23 | native 19-ch 10-20, 500 Hz | open, CC0 |
| 1 external | [BrainLat](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/) | 35 vs 46 | 19 (bvFTD) vs 46 | 35 vs 19 | 128 → 19 projection | free Synapse login, CC0 |
| 2 external | [CAUEEG](https://github.com/ipis-mjkim/caueeg-dataset) | 311 dementia vs 459 normal recordings (AD subset ?) | counts unknown | ? | native 19-ch, 200 Hz | request + ethics |
| 3 (stress test) | [P-ADIC](https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76pw) | 65 impairment (AD+MCI) vs 95 clinical controls | none | none | native 19-ch Nihon Kohden, 500 Hz | open, CC0 |
| Avoid as headline | APAVA, ADFSU/ADSZ | 12 vs 11; 80 vs 12 | none | none | 16 ch; 8-s segments at 128 Hz, ≤30 Hz | open |

ADFSU and ADSZ very probably share their Florida/Pritchard origin (overlap UNVERIFIED), so they should not count as two cohorts ([Alves 2022](https://arxiv.org/abs/2110.06140); [Vicchietti 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/)).

### Metrics must match how the literature reports

The comparison literature mostly reports accuracy, often with sensitivity, specificity and F1. The cleanest studies add balanced accuracy and AUC at the subject level ([Wang 2026](https://arxiv.org/html/2609.22092v1); [Mlinarič 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/)). The dataset authors report epoch-level LOSO accuracy ([Miltiadous 2023](https://www.mdpi.com/2306-5729/8/6/95)), and the multicentre and CAUEEG work reports AUC or macro-AUROC ([Belloli 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/); [Zare 2026, UNVERIFIED-abs](https://arxiv.org/abs/2607.24519)). A study comparable to all of them must report subject-level balanced accuracy, accuracy and AUC, epoch-level LOSO accuracy as a secondary bridge to the dataset authors, the majority-class baseline, and the confusion matrix. It should also check that its accuracy lies between its sensitivity and specificity, a sanity check that two widely cited ds004504 papers fail.

## Conclusion and recommendations

Two things have changed in this literature, and together they define the study. On the classical side, the field has moved from leaderboards to audits. The dataset authors' own review, a fully nested benchmark and the foundation-model papers now agree that clean subject-level accuracy on ds004504 tops out in the high 80s for AD-CN and drops steeply for AD-FTD. AD-FTD collapses to chance across sites. On the quantum side, the fair benchmarks (Bowles, QBioBench, Poudel, Cui) consistently show that tuned classical kernels match quantum kernels. Many "quantum" kernels are classical by construction or after bandwidth tuning. The scientifically interesting question is therefore no longer "does quantum beat classical on EEG dementia?" but whether the quantum component adds anything measurable once inputs, folds, tuning budgets and aggregation are held fixed. The study should answer that with an equivalence-capable design and de-quantized controls.

The most consequential practical choices are the following. Treat the subject as the unit everywhere. Hold the reduced feature vector identical across all models. Tune the quantum-kernel bandwidth. Report the minimum detectable effect next to every null. Show the drop from internal to external performance separately for classical and quantum models on a frozen BrainLat test. One engineering tension needs an explicit decision. Epoch-level training multiplies the number of kernel training points: at 4-s epochs with 50% overlap, ds004504 yields 14,515 AD and 12,011 CN epochs ([Zheng 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10661409/)). Shot-based kernel estimation scales with the number of pairs ([Havlíček 2019](https://arxiv.org/abs/1804.11326)), and the kernel SVM dual needs on the order of M^4.67 circuit evaluations ([Gentinetta 2024](https://arxiv.org/abs/2203.00031)). An equal, a-priori cap on clean epochs per subject, applied identically to every model, is therefore needed both for tractability and to stop long recordings from dominating. This is an inference from those sources, not a published recommendation. Spectral features are stable from 20 s of clean data upward ([Babiloni 2021](https://doi.org/10.1002/alz.12311)), so the cap costs little.

### R1. Features (recommended primary set; strengths per the clinical notes)

| Block | Definition | Aggregation | Rationale |
|---|---|---|---|
| Relative band power | Welch PSD, 4-s Hann windows, 50% overlap; δ 1–4, θ 4–8, α1 8–10.5, α2 10.5–13, β1 13–20, β2 20–30 Hz, normalized to 1–40 Hz total power | 5 ROIs (frontal Fp1/Fp2/F3/F4/F7/F8/Fz; central C3/C4/Cz; temporal T3/T4/T5/T6; parietal P3/P4/Pz; occipital O1/O2) | strongest, most replicated AD signature; ROIs capture AD posterior vs FTD frontal patterns ([Babiloni 2021](https://doi.org/10.1002/alz.12311); [Pan 2026, UNVERIFIED-abs](https://doi.org/10.1080/00207454.2025.2591129)) |
| Slowing ratios | θ/α, (δ+θ)/(α+β), θ/β | frontal and posterior | largest single contrasts ([Meghdadi 2021, UNVERIFIED-abs](https://doi.org/10.1371/journal.pone.0244180)) |
| Peak frequencies | posterior IAF (5–14 Hz peak and centre of gravity), 19-channel mean dominant peak, θ/α transition frequency | global / posterior | lower in AD than FTD and CN ([Goossens 2017, UNVERIFIED-abs](https://doi.org/10.3233/JAD-160188)) |
| Aperiodic | specparam fixed mode, 1–40 Hz, peak width limits [1, 12], min peak height 0.1; exponent, offset, fit R² (drop poor fits); periodic β/θ | 5 ROIs | de-confounds band power; AD > FTD on ds004504 (weak) ([Wang Z 2024, UNVERIFIED-abs](https://doi.org/10.1007/s11357-023-01041-8)) |
| Complexity | SampEn (m = 2, r = 0.2·SD), PermEn (order 3–5), LZC, Higuchi FD (kmax ≈ 10); rostro-caudal FD index | temporal, parietal, occipital; frontal minus posterior | reduced in AD; FD topography separates AD/FTD ([Ghassemkhani 2025](https://doi.org/10.1038/s41514-025-00243-y)); must beat band power in ablation |
| Connectivity | AEC-c in α and β; debiased wPLI in θ and α | global, frontal, posterior, interhemispheric means | most reproducible, power-robust coupling measures ([Briels 2020, UNVERIFIED-abs](https://doi.org/10.1186/s13195-020-00632-3)) |
| Excluded from features | MMSE (perfect label proxy); gamma (weak evidence; BrainLat filtered at 40 Hz); graph metrics (construction-dependent) except as exploratory | n/a | label leakage and external-test compatibility |

Run one sensitivity analysis with IAF-anchored bands ([Moretti 2004, UNVERIFIED-abs](https://doi.org/10.1016/s1388-2457(03)00345-6)). Then reduce to k features for the qubits. Pre-specify k (for example 8, with 4 and 12 as sensitivity values). Select the k features inside each training fold by a univariate filter such as an F-score, as in the nested grouped design of [Cui 2026](https://doi.org/10.3390/s26216840). Give the same k to every model, and also report classical models on the full set to show what the compression costs.

### R2. Datasets

| Role | Dataset | Use |
|---|---|---|
| Development (internal CV) | ds004504 v1.0.9, derivatives | all three tasks; cite v1.0.9 and state that the EEG is identical across versions; note the FTD-MMSE erratum (true SD 2.64) |
| Frozen external test | BrainLat (AD 35, bvFTD 19, HC 46) | apply the AHEPA-trained pipeline unchanged after 128→19 nearest-electrode projection, common reference, 0.5–40 Hz band and common sampling rate; no recalibration in the primary analysis; label any per-site standardization as secondary; caveat: bvFTD only, older AD |
| Second external (stretch) | CAUEEG | AD/dementia vs CN only, `ad` codes filtered, eyes-closed segments from event files, grouped by patient; file the request now |
| Sensitivity only | ds006036 (same 88 people) | condition-shift check, always grouped by `participant_id`; never "external" |
| Not for headline validation | APAVA, ADFSU, ADSZ, AD-Auditory | too short, band-limited, non-resting, or overlapping |

### R3. Metrics

| Metric | Level | Purpose |
|---|---|---|
| Balanced accuracy (primary) | subject (mean epoch probability) | class imbalance; matches [Wang 2026](https://arxiv.org/html/2609.22092v1) and [Jiang 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13204956/) |
| Accuracy, ROC-AUC, sensitivity, specificity, F1, confusion matrix | subject | comparability with Validity-1 means, [Mlinarič 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/), [Belloli 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/) |
| Epoch-level accuracy under LOSO | epoch | bridge to the dataset authors' 76–77% / 72–73% |
| Majority-class baseline and permutation p-value | subject | 55.4% / 55.8% / 61.0%; p = (b+1)/(m+1) |
| Per-subject accuracy distribution | subject | detects memorization ([Saini 2025, UNVERIFIED-abs](https://www.medrxiv.org/content/10.1101/2025.09.10.25334048v1)) |
| Calibration (Platt fitted inside folds) | subject | clinical use, as in [Belloli 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/) |
| Internal → external drop | subject | generalization, per model family |

### R4. Comparison numbers per task

| Task (n) | Majority baseline | Epoch-level LOSO reference | Credible subject-level references | Validity-1 mean | Suspicious if a subject-wise claim exceeds |
|---|---|---|---|---|---|
| AD vs CN (65) | 55.4% | RF 77.01%, LightGBM 76.43% ([Miltiadous 2023](https://www.mdpi.com/2306-5729/8/6/95)); DICE-Net 83.28% (abstract) | 87.69% ACC / 87.55% BAC / AUC 91.20 nested LOSO ([Wang 2026](https://arxiv.org/html/2609.22092v1)); 87.14 ± 5.35% subject-level, 72.59% sample-level ([ADformer](https://arxiv.org/html/2409.00032)); AUC 81.80% ensemble ([Mlinarič 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/)); external LOCO AUC 0.72–0.82 ([Belloli 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/)) | 82.11% | ≈92% |
| FTD vs CN (52) | 55.8% | LightGBM 72.43%, MLP 73.12% ([Miltiadous 2023](https://www.mdpi.com/2306-5729/8/6/95)) | 82.69% / 82.23% / AUC 86.74 ([Wang 2026](https://arxiv.org/html/2609.22092v1)); AUC 71.36% ([Mlinarič 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/)); AUC 0.67 entropy-ratio LR (UNVERIFIED-sec, [scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)) | 75.18% | ≈92% |
| AD vs FTD (59) | 61.0% | none published by the dataset authors; 73% LOPO on the 20-subject precursor ([Miltiadous 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391578/)) | 77.97% / 77.23% / AUC 82.31 ([Wang 2026](https://arxiv.org/html/2609.22092v1)); AUC 65.10% ([Mlinarič 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12873302/)); BA 64.8% ([Jiang 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13204956/)); 52.54% LOSO (UNVERIFIED-abs, [Akbari 2026](https://doi.org/10.1016/j.pscychresns.2026.112366)); external AUC 0.42–0.56 ([Belloli 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13484356/)) | 71.44% | ≈85% |
| 3-class (88), optional | 40.9% | none | 70.45% / BAC 70.36 ([Wang 2026](https://arxiv.org/html/2609.22092v1)); BA 63.9% ([Jiang 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13204956/)); 61.05% subject-level ([ADformer](https://arxiv.org/html/2409.00032)) | 69.99% | ≈80% |

The suspicion thresholds follow the ds004504 notes for binary (≈92%) and three-class (≈80%) tasks. The AD-FTD value is this report's extrapolation from the clean range. Do not compare against LEAD's merged RS+PS results or against any number obtained with epoch-level splits.

### R5. Experimental and statistical design

| Component | Recommendation |
|---|---|
| Epoching | non-overlapping epochs of a length fixed a priori (not chosen by accuracy); drop epochs that span ASR boundary events; equal cap of clean epochs per subject (the shortest recording is 5.1 min), identical for every model |
| Outer validation | stratified subject-grouped 5-fold × 10 repetitions with fixed seeds, the same folds for every model (50 paired scores per task); a secondary nested LOSO run for comparability with [Wang 2026](https://arxiv.org/html/2609.22092v1) |
| Inner validation | subject-grouped CV on training subjects only; fit scaling, k-feature selection, PCA, calibration and the threshold inside folds |
| Aggregation | mean epoch probability per subject; report subject- and epoch-level results |
| Classical arm | logistic regression, linear SVM, RBF-SVM (C, γ), random forest or gradient boosting, small MLP, on the k features and on the full set; optional Riemannian tangent-space baseline |
| Quantum arm | fidelity kernel (IQP/ZZ with a tuned input-scaling bandwidth on a log grid of about 0.01–1; exact map formula stated), projected kernel (γ, t), data re-uploading VQC (trainable input weights, local ⟨Z⟩ readout, shallow depth, layer count reported) |
| De-quantized controls | separable (no-entanglement) kernel and VQC; closed-form classical equivalent for Z/angle maps; random-Fourier-feature model over the VQC spectrum |
| Tuning budget | the same inner-CV protocol, metric and number of configurations for every model; report all configurations, not only the best |
| Execution | statevector simulation as primary; shot-noise sensitivity with R ∈ {10², 10³, 10⁴} using compute-uncompute estimation; optional noisy fake-backend sub-study; report simulator versions and wall-clock time |
| Diagnostics | off-diagonal kernel mean and variance against shot-noise variance (concentration); geometric difference g(K^RBF‖K^Q) against √N; Ojala Test 2 for feature-interaction use |
| Confirmatory tests | corrected repeated k-fold t-test (factor 1/50 + n₂/n₁ ≈ 0.27, df = 49) plus the Bayesian correlated t-test (`baycomp.two_on_single`, runs = 10) with a pre-registered ROPE of ±0.05 balanced accuracy (±0.02 as sensitivity); a confirmatory family of best quantum kernel vs best classical, and VQC vs its matched classical control, per task (6 contrasts), with Holm correction |
| Exploratory tests | BH (q = 0.05) over feature-map × bandwidth × k sweeps; no Friedman/Nemenyi over folds |
| Uncertainty | stratified subject-cluster bootstrap CIs from pooled out-of-fold predictions; MDE (≈1.49 σ_d) reported next to every null |
| Chance and confounds | subject-level label permutation (full nested pipeline, m ≥ 1,000 where computationally feasible); a demographic-only (age, sex) baseline model; MMSE excluded; for AD vs FTD, a severity sensitivity analysis, e.g., MMSE-overlapping subsets; medication listed as an unmeasured confounder |
| External test | frozen pipeline on BrainLat; report internal → external drop per model family |
| Reporting | release code, fold assignments, per-fold scores, kernel matrices and seeds; run the accuracy-between-sensitivity-and-specificity check; frame claims as equivalence or non-inferiority, not advantage ([Schuld & Killoran 2022](https://doi.org/10.1103/PRXQuantum.3.030101)) |
