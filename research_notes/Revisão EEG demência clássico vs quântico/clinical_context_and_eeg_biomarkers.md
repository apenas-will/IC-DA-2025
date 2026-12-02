# Clinical context of AD/FTD and established resting-state EEG biomarkers (for Background + feature design)

Compiled 2026-12-01. Scope: (a) clinical motivation for EEG-based screening of Alzheimer's disease (AD) and frontotemporal dementia (FTD); (b) the resting-state EEG (rsEEG) signatures of AD and FTD that justify a feature-extraction pipeline.

**Evidence tags used throughout**
- **[FT]**: verified in the full text (section noted where possible). I read open-access full texts through the NCBI BioC PMC-OA API.
- **[UNVERIFIED (abstract only)]**: I saw only the PubMed abstract.
- **[UNVERIFIED (secondary)]**: the claim comes from a secondary source or a search-engine summary, not the original paper.
- **[FOUNDATIONAL]**: published before 2018. Cited only for foundational or method claims.

## Search log (PRISMA-inspired)

Engines/databases used:
- **PubMed**, via NCBI E-utilities esearch/efetch. Sorted by relevance. Titles screened = top-N records retrieved per query. Abstracts were read for every included record.
- **NCBI BioC PMC-OA API**, for full texts.
- **Europe PMC REST**: the StatPearls record was found, but the full-text endpoint returned HTML, so it failed.
- **WebFetch** of who.int, ncbi.nlm.nih.gov/books and mdpi.com.
- **WebSearch**: 2 queries.

PubMed date filter is publication date (pdat). "Count" = total PubMed hits.

| # | Search string (PubMed unless stated) | Date filter | Count | Screened | Included | Main exclusion reasons |
|---|---|---|---|---|---|---|
| S1 | `(Alzheimer*[tiab] OR "mild cognitive impairment"[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (resting[tiab]) AND (power[tiab] OR spectral[tiab] OR slowing[tiab]) AND (review[pt] OR meta-analysis[pt] OR systematic[sb])` | 2018–2026 | 14 | 14 | 5 (Babiloni 2021; Lejko 2020; De Keulenaer 2025; Alfonsín 2026; Smailovic 2019) | DLB-only, COVID, exercise, diabetes, chronic pain, SCD-only or stimulation reviews |
| S2 | `(Alzheimer*[tiab] OR dementia[tiab] OR "cognitive impairment"[tiab] OR frontotemporal[tiab]) AND (aperiodic[tiab] OR "1/f"[tiab] OR FOOOF[tiab] OR specparam[tiab] OR "spectral slope"[tiab] OR "spectral exponent"[tiab]) AND (EEG[tiab] OR MEG[tiab] OR electroencephalogra*[tiab])` | 2015–2026 | 46 | 30 | 14 | non-dementia populations (MS, epilepsy, stroke, anaesthesia, PD-only, hypoxia), protocols, preprint duplicates |
| S3 | `(frontotemporal[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (Alzheimer*[tiab])` | none | 234 | 40 | 10 new | case reports, non-EEG reviews, animal models, architecture-only deep-learning papers, multimodal non-EEG studies |
| S4 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (entropy[tiab] OR complexity[tiab] OR "fractal dimension"[tiab] OR "Lempel-Ziv"[tiab]) AND (review[pt] OR meta-analysis[pt] OR systematic[sb])` | 2018–2026 | 21 | 20 | 3 (Sun 2020; Ahmadieh 2022; Cacciotti 2024) | TMS, general MCI reviews, anaesthesia, epilepsy, unrelated |
| S5 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (connectivity[tiab] OR coherence[tiab] OR "phase lag"[tiab] OR graph[tiab] OR network[tiab]) AND (review[pt] OR meta-analysis[pt] OR systematic[sb])` | 2018–2026 | 95 | 25 | 3 new (Buzi 2023; Fischer 2023; Miraglia 2022) | TMS, ERP/P300, MEG primers, epilepsy, sleep, speech |
| S6 | `(Alzheimer*[tiab] OR "mild cognitive impairment"[tiab]) AND ("peak frequency"[tiab] OR "individual alpha frequency"[tiab] OR "alpha peak"[tiab] OR "peak alpha"[tiab]) AND (EEG[tiab] OR MEG[tiab] OR electroencephalogra*[tiab])` | 2018–2026 | 42 | 20 | 2 new (Cecchetti 2024; Puttaert 2021) | epilepsy, sleep apnoea, neurofeedback, stimulation modelling |
| S7 | `(cholinesterase inhibitor*[tiab] OR donepezil[tiab] OR rivastigmine[tiab] OR galantamine[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (Alzheimer*[tiab]) AND (power[tiab] OR spectral[tiab] OR quantitative[tiab])` | none | 36 | 20 | 5 (Kogan 2001; Adler 2001; Rodriguez 2002; Reeves 2002; Gianotti 2008), all FOUNDATIONAL | other drugs, healthy volunteers, pharmacology reviews, DLB |
| S8 | `(frontotemporal dementia[tiab] OR frontotemporal lobar degeneration[tiab]) AND (prevalence[tiab] OR incidence[tiab]) AND (systematic review[pt] OR meta-analysis[pt] OR epidemiology[tiab])` | 2013–2026 | 82 | 20 | 3 (Urso 2025; Wang 2026; Hogan 2016) | not FTD epidemiology (MMSE accuracy, psychosis, ALS genetics, etc.) |
| S9 | `(IFCN[tiab] OR "International Federation of Clinical Neurophysiology"[tiab]) AND (EEG[tiab]) AND (resting[tiab] OR rhythms[tiab]) AND (recommendations[tiab] OR guidelines[tiab] OR panel[tiab])` | 2018–2026 | 2 | 2 | 2 (Babiloni 2020; Rossini 2020) | none |
| S10 | `(frontotemporal dementia[tiab] OR frontotemporal lobar[tiab] OR bvFTD[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (power[tiab] OR spectral[tiab] OR connectivity[tiab] OR entropy[tiab] OR complexity[tiab] OR classification[tiab] OR machine learning[tiab])` | 2018–2026 | 129 | 30 | 5 new (Zandbagleh 2024; Olğun 2024; Franciotti 2022; Wu 2024; Sanchez 2025) | generative/whole-brain modelling, brain clocks, discourse markers, federated/architecture-only ML |
| S11 | `(Alzheimer*[tiab] OR dementia[tiab] OR "mild cognitive impairment"[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab] OR MEG[tiab]) AND (meta-analysis[pt] OR meta-analy*[ti])` | 2018–2026 | 25 | 25 | 0 new (Lejko, Buzi, Ahmadieh already included) | sleep/PSG, acupuncture, boxing, microstates (out of scope), neurofeedback |
| S12 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND ("theta/alpha"[tiab] OR "alpha/theta"[tiab] OR "theta/beta"[tiab] OR ratio[tiab]) AND (power[tiab] OR spectral[tiab])` | 2018–2026 | 95 | 20 | 3 new (Chetty 2024; Özbek 2021; Flores-Sandoval 2023) | animal, sleep, tACS, VR, hardware, DLB-only |
| S13 | `(EEG[tiab] OR electroencephalogra*[tiab]) AND resting[tiab] AND (aging[tiab] OR ageing[tiab] OR age-related[tiab]) AND (aperiodic[tiab] OR "alpha frequency"[tiab] OR spectral[tiab]) AND (healthy[tiab])` | 2018–2026 | 57 | 15 | 3 (Tröndle 2023; Park 2025; Montemurro 2024) | paediatric, anaesthesia, depression, centenarians |
| S14 | `(Alzheimer*[tiab]) AND (frontotemporal[tiab]) AND (EEG[tiab]) AND (dataset[tiab] OR deep learning[tiab] OR classification[tiab])` | 2020–2026 | 96 | 25 | 2 new (Iqbal 2026; Cecchetti 2024 PPA) | architecture-only DL, recurrence plots, federated learning, embedded hardware |
| S15 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND ("median frequency"[tiab] OR "spectral edge"[tiab] OR "spectral entropy"[tiab] OR "mean frequency"[tiab])` | none | 46 | 15 | 1 (Coben 1983, FOUNDATIONAL) | task-based EEG, MCI conversion, ECT, sonification |
| S16 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND (Hjorth[tiab] OR "Lempel-Ziv"[tiab] OR Higuchi[tiab] OR Katz[tiab] OR "fractal dimension"[tiab])` | none | 53 | 20 | 3 (Smits 2016; Liu 2016; Nobukawa 2019) | dogs, task-based, TMS-EEG, light flicker, DLB |
| S17 | `(Alzheimer*[tiab]) AND (EEG[tiab] OR electroencephalogra*[tiab]) AND ("sex differences"[tiab] OR gender[tiab] OR sex-specific[tiab]) AND (resting[tiab] OR spectral[tiab] OR power[tiab])` | 2015–2026 | 35 | 12 | 1 (Chino-Vilca 2022) | sleep, animal, epilepsy, genetics |
| S18 | `(acetylcholinesterase inhibitor*[tiab] OR AChEI[tiab]) AND (EEG[tiab]) AND (resting[tiab] OR rhythms[tiab] OR sources[tiab]) AND Alzheimer*[tiab]` | none | 4 | 4 | 2 (Babiloni 2013 review; Babiloni 2006) | rodent pharmacology review; source-progression paper (off-question) |
| D1 | Targeted DOI retrieval (PubMed `"<doi>"[doi]`) of 61 pre-identified key/foundational papers (Jeong 2004, Cassani 2018, Babiloni 2020 IFCN, Donoghue 2020, Lindau 2003, Nishida 2011, Caso 2012, Stam 2007, Vinck 2011, Jack 2018/2024, McKhann 2011, etc.) | n/a | 61 DOIs | 61 | 58 correctly resolved (1 mismatch excluded); ~50 cited | Chan 2004 (Neurology) and Miltiadous 2023 (*Data*, not PubMed-indexed) unresolved; Barba 2005 was a DOI mismatch, excluded |
| W1 | WebFetch: WHO dementia fact sheet (who.int) | latest | 1 | 1 | 1 | – |
| W2 | WebFetch/curl: StatPearls "Alzheimer Disease" (NBK499922) | latest | 1 | 1 | partial | Full page blocked by reCAPTCHA (WebFetch and curl). Used the PubMed-indexed chapter record (PMID 29763097; Europe PMC record "Lui F, Tsao JW", 2024-02-12) |
| W3 | WebFetch: MDPI *Data* 2023 (Miltiadous dataset paper, OpenNeuro ds004504) | n/a | 1 | 1 | 1 | – |
| W4 | WebSearch: `amyloid PET scan cost per scan dollars cerebrospinal fluid test cost Alzheimer diagnosis` | n/a | ~30 links | ~30 titles | 1, used only as UNVERIFIED (secondary) | consumer/press sites, no peer-reviewed head-to-head EEG-vs-PET costing found |
| W5 | WebSearch: `Babiloni 2020 IFCN recommendations ... IAF delta theta alpha1 alpha2 transition frequency` + attempted full-text fetches (core.ac.uk, folia.unifr.ch) | n/a | 10 | 10 | 0 full texts | CORE returned HTML, folia returned 404, PMC/ScienceDirect blocked. IFCN band edges remain unverified (see last section) |

Full texts obtained via BioC: Babiloni 2021 (PMC8647863), Cassani 2018 (PMC6200063), Nardone 2018 (PMC6140274), Lejko 2020 (PMC7739973), Urso 2025 (PMC12418226), Onyike 2013 (PMC3932112), Jack 2024 (PMC11350039), Mlinarič 2026 (PMC12882448), Ghassemkhani 2025 (PMC12149297). The Wang Z 2024 Geroscience full text (PMC10828513) failed, so it is abstract only.

**Overall counts:** about 520 records screened by title across PubMed queries and DOI lookups. About 150 abstracts read. **118 sources cited** (114 PubMed-indexed plus 4 others). Every cited source is in the BibTeX list at the end.

## Q1. WHO dementia fact sheet: global burden (latest version)

### Takeaway
The current WHO fact sheet is the version dated 26 October 2026. It reports 57 million people living with dementia in 2021, more than 60% of them in low- and middle-income countries (LMICs). There are nearly 10 million new cases per year, and AD probably contributes to 60–70% of cases. Dementia is the 5th leading cause of death, and it cost US$1.3 trillion globally in 2019, about half of that in informal care.

### Cited Findings
- Version date of the fact sheet: **26 October 2026** [FT, page header] — [WHO Dementia fact sheet](https://www.who.int/news-room/fact-sheets/detail/dementia)
- "In 2021, 57 million people were living with dementia worldwide, over 60% of whom live in low-and middle-income countries." There are nearly 10 million new cases every year [FT, Key facts] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)
- "Alzheimer disease is the most common form of dementia and may contribute to 60–70% of cases." [FT, Key facts] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)
- "Dementia is currently the fifth leading cause of death." It is also a major cause of disability and dependency among older people [FT, Key facts] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)
- "In 2019, dementia cost economies globally US$ 1.3 trillion." About 50% of costs are attributable to informal carers, who provide on average 5 hours of care per day [FT, Key facts] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)
- Women are disproportionately affected, with higher DALYs and mortality, and they provide 70% of care hours [FT, Key facts] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)
- Young-onset dementia (onset <65 y) "accounts for up to 9% of cases" [FT, Signs and symptoms/Overview] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)
- "There is no cure for dementia". The fact sheet lists cholinesterase inhibitors (e.g., donepezil) for AD and memantine for severe AD and vascular dementia [FT, Treatment and care] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)
- The fact sheet gives no figure for diagnosis rates or the share of undiagnosed people [FT] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)

### Inferences
- The LMIC share above 60% is a direct argument for low-cost, widely deployable screening tools such as EEG. It pairs with the cost and access arguments in Q4.
- The 57 million figure refers to 2021, although the fact sheet version is dated 2026. The paper should say "57 million (2021 estimate; WHO fact sheet, version 26 Oct 2026)".

### Gaps
- The fact sheet gives no FTD-specific numbers and no undiagnosed fraction.
- I read the page through WebFetch, which returns a model-generated extraction of the page. The numbers matched across the extraction, but the paper should cite the page directly and re-check the quotes before submission.

## Q2. StatPearls "Alzheimer Disease" and current diagnostic criteria (NIA-AA 2011/2018 to AA 2024)

### Takeaway
The StatPearls chapter (NBK499922) itself was blocked by reCAPTCHA. Only its PubMed-indexed record could be read (Lui F, Tsao JW; version dated 2024-02-12). That record states that AD accounts for at least two-thirds of dementia in people aged 65 and over, ranked 7th among US causes of death in 2022, and is early-onset in about 5% of cases. It also states that biomarkers now include amyloid/tau PET, CSF and plasma. Current diagnosis is biological under the 2024 Alzheimer's Association revised criteria, where an abnormal "Core 1" biomarker (amyloid PET, approved CSF assays, or accurate plasma p-tau217) is sufficient. That framework explicitly names EEG as a widely available synaptic measure.

### Cited Findings
- StatPearls chapter record: "Alzheimer Disease", Lui F, Tsao JW, StatPearls Publishing, **2024 Feb 12** (PMID 29763097). The full chapter page at NBK499922 returned a reCAPTCHA challenge to WebFetch and to curl. [UNVERIFIED (abstract only)] — [StatPearls NBK499922](https://www.ncbi.nlm.nih.gov/books/NBK499922/); [PubMed 29763097](https://pubmed.ncbi.nlm.nih.gov/29763097/)
- "AD is the most prevalent type of dementia, accounting for at least two-thirds of cases in individuals aged 65 and older." [UNVERIFIED (abstract only)] — [StatPearls/PubMed 29763097](https://pubmed.ncbi.nlm.nih.gov/29763097/)
- "According to [CDC] data, AD is ranked as the seventh leading cause of death in the United States in 2022"; before COVID-19 it was 6th [UNVERIFIED (abstract only)] — [StatPearls/PubMed 29763097](https://pubmed.ncbi.nlm.nih.gov/29763097/)
- Early-onset AD (before 65) is "seen in about 5% of AD patients". It often has atypical symptoms and delayed diagnosis [UNVERIFIED (abstract only)] — [StatPearls/PubMed 29763097](https://pubmed.ncbi.nlm.nih.gov/29763097/)
- Biomarkers listed: "neuroimaging markers obtained through amyloid and tau PET scans, cerebrospinal fluid (CSF), and plasma markers, such as amyloid, tau, and phospho-tau levels". Stages: preclinical, MCI, then dementia (mild, moderate, severe). Episodic short-term memory loss is the most common first symptom [UNVERIFIED (abstract only)] — [StatPearls/PubMed 29763097](https://pubmed.ncbi.nlm.nih.gov/29763097/)
- Lineage of the NIA-AA criteria: work groups in 2011 (clinical criteria; McKhann et al.), 2012, and 2018 (Research Framework, "toward a biological definition of AD"), updated by the 2024 Alzheimer's Association workgroup [FT, Introduction] — [Jack 2024](https://doi.org/10.1002/alz.13859); [McKhann 2011](https://doi.org/10.1016/j.jalz.2011.03.005); [Jack 2018](https://doi.org/10.1016/j.jalz.2018.02.018)
- 2024 criteria: AD is "a biological process that begins with the appearance of AD neuropathologic change ... while people are asymptomatic". Core 1 biomarkers are amyloid PET, approved CSF biomarkers, and accurate plasma biomarkers, especially p-tau217. "An abnormal Core 1 biomarker result is sufficient to establish a diagnosis of AD." Core 2 biomarkers (biofluid, tau PET) carry prognostic value [FT, Highlights] — [Jack 2024](https://doi.org/10.1002/alz.13859)
- For a plasma test to stand alone it needs at least 90% accuracy for detecting abnormal amyloid PET (or CSF). Published plasma accuracies against PET/CSF "range from 0.6 (60%) to > 0.9 (90%)" [FT, Core 1 biofluid section] — [Jack 2024](https://doi.org/10.1002/alz.13859)
- Role of EEG in the 2024 framework: "Electroencephalography may be one of the synaptic measures because it provides insight into synaptic connectivity and is widely available." This sits among biomarkers of non-specific processes, not among diagnostic Core biomarkers [FT] — [Jack 2024](https://doi.org/10.1002/alz.13859)
- The ISTAART Electrophysiology PIA notes that "current international guidelines do not endorse the use of [EEG/MEG] biomarkers in clinical trials ... in patients with AD, despite a surge in recent validated evidence" [UNVERIFIED (abstract only)] — [Babiloni 2020 Neurobiol Aging](https://doi.org/10.1016/j.neurobiolaging.2019.09.008)

### Inferences
- In the paper, EEG should be framed as a functional, synaptic-level, low-cost triage or screening adjunct. It is not a diagnostic replacement for Core 1 biomarkers under the 2024 criteria.
- Under both the 2011 clinical criteria and the 2024 biological criteria, clinically diagnosed (non-biomarker-confirmed) cohorts carry label noise. This applies to the OpenNeuro ds004504 dataset (Miltiadous 2023), which used NINCDS-ADRDA and DSM/ICD criteria (Q9).

### Gaps
- I could not read StatPearls' own sections on pathophysiology, NIA-AA criteria, or EEG. Whether StatPearls mentions EEG is unknown. If the paper must cite StatPearls for these points, someone should open the page in a browser.
- I could not confirm whether a StatPearls update newer than 2024-02-12 exists.

## Q3. FTD: prevalence, onset age, clinical variants, and why AD vs FTD is hard to tell apart

### Takeaway
FTD is rare overall but is a leading cause of young-onset dementia. A 2025 meta-analysis pooled incidence at about 2.3/100,000 person-years and prevalence at about 9/100,000. FTD makes up about 10% of dementia under 65 versus about 3% at 65 and over. Onset is typically in the sixth decade, though about 25% of cases begin late in life. bvFTD is the commonest variant, followed by the PPAs. Differential diagnosis against AD is hard for several reasons: consensus criteria have low early sensitivity, behavioural or dysexecutive AD often meets possible-bvFTD criteria, and logopenic PPA is usually AD pathology.

### Cited Findings
- Urso 2025 meta-analysis (32 population-based studies; 1,854 screened): pooled crude **incidence 2.28/100,000 person-years (95% CI 1.55–3.36)** and **prevalence 9.17/100,000 (3.59–23.42)**. bvFTD: incidence 1.20, prevalence 9.74. PPA: incidence 0.52, prevalence 3.67. Under 65: incidence 1.84, prevalence 7.47. Heterogeneity I² was 91.6–99.2% [FT, Abstract/Results] — [Urso 2025](https://doi.org/10.1001/jamaneurol.2025.3307)
- "FTD is a leading cause of early-onset dementia, defined as symptom onset before the age of 65 years" [FT, Introduction] — [Urso 2025](https://doi.org/10.1001/jamaneurol.2025.3307)
- Wang 2026 meta-analysis (21 studies; ≈38.7 million individuals): pooled global prevalence **30/100,000 (0.03%; 95% CI 0.01–0.12%)**, I² = 100%. This conflicts with Urso's 9.17/100,000, a gap that reflects case-ascertainment heterogeneity [UNVERIFIED (abstract only)] — [Wang C 2026](https://doi.org/10.1007/s10072-026-09371-z); contrast [Urso 2025](https://doi.org/10.1001/jamaneurol.2025.3307)
- Hogan 2016 systematic review (26 studies): FTD was **2.7% of dementia (range 0–9.1%) in studies including people ≥65** versus **10.2% (2.8–15.7%) in studies restricted to <65**. The sexes were nearly equal (52.5% male). bvFTD was "almost four times as common as" PPA [UNVERIFIED (abstract only)] — [Hogan 2016](https://doi.org/10.1017/cjn.2016.25)
- FRONTIERS study (9 European countries; 11.0 M person-years; 267 cases; mean age 66.7 y): FTLD incidence 2.36/100,000 PY. Incidence peaked at age 71 (men 13.09, women 7.88/100,000 PY) and was higher in men (2.84 vs 1.91). bvFTD made up 40.1% of cases and PPA 28.5% [UNVERIFIED (abstract only)] — [Logroscino 2023](https://doi.org/10.1001/jamaneurol.2022.5128)
- UK two-county study: prevalence of FTD+PSP+CBS 10.8/100,000. Lifetime risk was 1 in 742. Age-adjusted prevalence peaked at 65–69 y (42.6/100,000). 15% carried a relevant mutation [UNVERIFIED (abstract only)] — [Coyle-Gilchrist 2016](https://doi.org/10.1212/WNL.0000000000002638)
- Onset age: FTD "typically develops in the sixth decade of life, but some cases arise in youth ... and others in later-life". "Some 25% are late-life onset cases". The behavioural variant accounts for "nearly 60% of cases of FTLD"; the largest series had 57% behavioural and 43% language variant [FT, Introduction/Results] — [Onyike & Diehl-Schmid 2013](https://doi.org/10.3109/09540261.2013.776523) [FOUNDATIONAL]
- Young-onset dementia overall: global age-standardised prevalence 119.0/100,000 at ages 30–64, about 3.9 million people [UNVERIFIED (abstract only)] — [Hendriks 2021](https://doi.org/10.1001/jamaneurol.2021.2161)
- Variants and criteria:
  - bvFTD is defined by the international revised criteria [FOUNDATIONAL] — [Rascovsky 2011](https://doi.org/10.1093/brain/awr179)
  - The PPAs are classified into nonfluent/agrammatic, semantic and logopenic variants [FOUNDATIONAL] — [Gorno-Tempini 2011](https://doi.org/10.1212/WNL.0b013e31821103e6)
  - bvFTD involves changes in social behaviour and conduct, loss of social awareness, poor impulse control, hyperorality, apathy and executive impairment [FT, Introduction] — [Nardone 2018](https://doi.org/10.1155/2018/6581490)
- Pathological overlap with AD: amyloid-β positivity is 86% in logopenic PPA versus 20% in nfvPPA and 16% in svPPA (n = 1,251). At autopsy, AD pathology is most common in lvPPA (76%) [UNVERIFIED (abstract only)] — [Bergeron 2018](https://doi.org/10.1002/ana.25333)
- Phenotypic overlap: in 55 patients with behavioural-variant AD (pathology- or biomarker-confirmed), 52% met criteria for possible bvFTD [UNVERIFIED (abstract only)] — [Ossenkoppele 2015](https://doi.org/10.1093/brain/awv191) [FOUNDATIONAL]
- Diagnostic accuracy at first assessment (134 suspected FTD):
  - Consensus criteria: sensitivity 36.5%, specificity 100%.
  - MRI: 63.5% / 70.4%.
  - SPECT/PET: 90.5% / 74.6%.
  [UNVERIFIED (abstract only)] — [Mendez 2007](https://doi.org/10.1001/archneur.64.6.830) [FOUNDATIONAL]
- "Misdiagnosis and late diagnosis occur frequently due to the complexity of the phenotypes, overlaps ... with other neurodegenerative syndromes and psychiatric disorders". Imaging is less sensitive in the earliest phases [UNVERIFIED (abstract only)] — [Sanchez 2025](https://doi.org/10.1093/braincomms/fcaf259)
- "Around 10% of dementia cases are difficult to diagnose with reasonable confidence and it is not uncommon in clinical practice to mix dementia diagnoses" [FT, Introduction] — [Cassani 2018](https://doi.org/10.1155/2018/5174815)
- FTD "accounts for up to 10% of middle-age-onset dementias" [UNVERIFIED (abstract only)] — [Antonioni 2023](https://doi.org/10.3390/ijms241411732)

### Inferences
- The AD-vs-FTD discrimination task is clinically meaningful because:
  1. Both are concentrated in the presenile range.
  2. Consensus criteria miss most early FTD.
  3. Molecular imaging is expensive and not universally available.
- The 2025 JAMA Neurology meta-analysis (9.17/100,000) is the most defensible prevalence figure for the paper. The Wang 2026 figure (30/100,000) should be cited as evidence of heterogeneity.

### Gaps
- No pooled mean onset age with a CI was found. Onyike's "sixth decade" statement and Logroscino's mean age at diagnosis (66.7 y) are the best available.
- Chan 2004 (Neurology), on visual EEG abnormalities in FTLD, could not be retrieved, so its figures are not reported.

## Q4. Diagnostic pathway and the cost/accessibility case for EEG vs PET/MRI/CSF/blood

### Takeaway
Expert panels (IFCN 2020, ISTAART EPIA 2021) and recent systematic reviews consistently describe the current biomarkers as expensive, poorly available outside tertiary centres, and/or invasive. In contrast they describe rsEEG as low-cost, non-invasive, repeatable and available worldwide, including in LMICs. However, EEG is not yet in routine diagnostic use, and I found no peer-reviewed head-to-head costing of EEG against PET or CSF. Concrete PET cost figures came only from secondary sources.

### Cited Findings
- "The current available markers, including volumetric [MRI], [PET], and [CSF] analysis are expensive, poorly available in community health facilities, and relatively invasive. Taking into account its low cost, widespread availability and non-invasiveness, [EEG] would represent a candidate for tracking the prodromal phases of cognitive decline in routine clinical settings" [UNVERIFIED (abstract only)] — [Rossini 2020 (IFCN panel)](https://doi.org/10.1016/j.clinph.2020.03.003)
- Neuroimaging in longitudinal AD trials "may be limited due to their high costs and invasiveness, especially in lower- and middle-income countries". rsEEG measures "are non-invasive, reproducible (without learning effects) until severe dementia, cost-effective, and based on recording techniques largely available worldwide including lower- and middle-income countries" [FT, Introduction] — [Babiloni 2021](https://doi.org/10.1002/alz.12311)
- "Although an EEG shows advantages in availability and cost compared to the current diagnostic tools, it is not routinely used in clinical practice". Across 70 eligible papers out of 12,010 screened (2000–2023, biomarker-proven AD/FTD/DLB), EEG "shows promise as a cost-effective, non-invasive tool for early detection and differential diagnosis" [UNVERIFIED (abstract only)] — [De Keulenaer 2025](https://doi.org/10.1007/s10072-025-08207-6)
- "AD diagnosis is carried out using standardized mental status examinations, which are commonly assisted by expensive neuroimaging scans and invasive laboratory tests, thus rendering the diagnosis time consuming and costly" [FT, Abstract] — [Cassani 2018](https://doi.org/10.1155/2018/5174815)
- Advanced neuroimaging and CSF biomarkers have "high costs, invasiveness, and limited accessibility [that] restrict universal screening" [UNVERIFIED (abstract only)] — [Papaliagkas 2025](https://doi.org/10.3390/diagnostics15151965)
- EEG is "cheap, highly available, and sensitive to changes in the functional state of the human brain" [FT, Introduction] — [Nardone 2018](https://doi.org/10.1155/2018/6581490)
- The 2024 criteria allow plasma p-tau217 as a Core 1 biomarker if accuracy is at least 90%, which lowers the cost barrier for amyloid status. EEG remains a synaptic/functional measure, not a diagnostic one [FT] — [Jack 2024](https://doi.org/10.1002/alz.13859)
- PET cost figures:
  - A UK economic model put amyloid-PET tracer at about £900 and the per-scan cost at about £1,130. Its annual cost estimates for 100,000 extra PET scans versus 100,000 extra CSF tests were £113 M versus £48 M.
  - US out-of-pocket amyloid PET is often quoted at $3,000 or more.
  [UNVERIFIED (secondary)] — [UCL Discovery PDF: "Economic impacts of introducing diagnostics for mild cognitive impairment Alzheimer's disease patients"](https://discovery-pp.ucl.ac.uk/10080525/11/Dickson_Economic%20impacts%20of%20introducing%20diagnostics%20for%20mild%20cognitive%20impairment%20Alzheimer%27s%20disease%20patients_VoR.pdf)

### Inferences
- A defensible framing is "EEG as a scalable first-line functional screen or triage that could prioritise who receives PET, CSF or plasma confirmation." This fits the 2024 criteria and the LMIC burden in Q1.
- If the paper quotes any monetary figure, verify it in the original economic paper first. Otherwise keep the comparison qualitative and cite Rossini 2020, Babiloni 2021 and De Keulenaer 2025.

### Gaps
- I found no peer-reviewed study reporting EEG per-test cost next to PET, CSF and plasma in the same health system.
- I found no data on diagnostic waiting times or the availability of PET scanners per capita.

## Q5. EEG slowing in AD: band powers, ratios, peak/individual alpha frequency, topography, effect sizes

### Takeaway
The most replicated rsEEG signature of AD is spectral slowing:
- Delta (<4 Hz) and theta (4–8 Hz) power increase, theta often first and global.
- Posterior alpha (8–12/13 Hz) and beta power decrease.
- The dominant (peak or individual) alpha frequency falls.
- Fast-frequency generators shift anteriorly.

Effects scale with severity and correlate with CSF amyloid and tau. The single meta-analytic effect size found for global alpha power is ES = −0.30 for AD vs MCI. Ratio indices (theta/alpha, the fast/slow ratio (α+β)/(δ+θ), beta/theta) consistently give the strongest single-feature contrasts. Individual-level accuracy is moderate: about 70–90% for AD vs controls and about 60% when used as a stand-alone diagnostic.

### Cited Findings
**Foundational reviews**
- [FOUNDATIONAL] "The hallmark of EEG abnormalities in AD patients is a shift of the power spectrum to lower frequencies and a decrease in coherence of fast rhythms". EEG abnormalities are "slowed mean frequency, less complex activity, and reduced coherences among cortical regions". These are attributed to cortical neuron loss, axonal pathology and cholinergic deficits [UNVERIFIED (abstract only)] — [Jeong 2004](https://doi.org/10.1016/j.clinph.2004.01.001)
- [FOUNDATIONAL] "Three major effects of AD on EEG have been observed: slowing of the EEG, reduced complexity of the EEG signals, and perturbations in EEG synchrony" [UNVERIFIED (abstract only)] — [Dauwels 2010](https://doi.org/10.2174/156720510792231720)
- [FOUNDATIONAL] In mild AD (40 vs 40 matched), the earliest resting changes were increased theta and decreased beta, with a lower "average mean frequency" [UNVERIFIED (abstract only)] — [Coben 1983](https://doi.org/10.1016/0013-4694(83)90124-4)

**Systematic reviews 2018–2026**
- Cassani 2018 reviewed 112 rsEEG-AD journal articles (2010–Feb 2018). It groups AD effects into four categories: slowing, complexity reduction, synchronization decrement, and neuromodulatory deficit. Typical bands were δ 0.1–4, θ 4–8, α 8–12, β 12–30, γ >30 Hz. Eyes-closed resting was the recording condition in **109 studies**; none used eyes-open only [FT, Introduction and Results 3.3] — [Cassani 2018](https://doi.org/10.1155/2018/5174815)
- Babiloni 2021 expert panel: "As most consistent findings, AD patients with [MCI] and dementia showed abnormalities in peak frequency, power, and 'interrelatedness' at posterior alpha (8-12 Hz) and widespread delta (< 4 Hz) and theta (4-8 Hz) rhythms in relation to disease progression and interventions" [FT, Abstract and Panel 2] — [Babiloni 2021](https://doi.org/10.1002/alz.12311)
- Babiloni 2021, multicentre evidence summarized [FT, Panel 2]:
  - NORDEEG: increased global theta in ADD (n=117) and ADMCI vs CU (n=138).
  - STOCKHOLM: decreased alpha and beta global field power, with "anteriorization of dipole source location fitting scalp alpha and beta rhythms" in ADD (n=38) vs ADMCI and CU.
  - ITALIAN: widespread delta source increase and posterior alpha source decrease in ADD (n=193) and ADMCI (n=155) vs CU (n=126), related to MMSE.
  - DESCRIPA: increased occipital-frontal theta and lower posterior alpha in ADMCI.
  - "Beta power density (13-25 Hz) was positively correlated with good cognitive functions in ADD patients".
  - [Babiloni 2021](https://doi.org/10.1002/alz.12311)
- Individual-level accuracy (Babiloni 2021 panel summary): combined synchronization and interrelatedness measures give binary ADD/ADMCI vs CU classification "with an accuracy ranging from 90% to 70%", but "mono-modal diagnostic purposes provided modest accuracy around 60%" [FT] — [Babiloni 2021](https://doi.org/10.1002/alz.12311)
- Smailovic & Jelic 2019 review: "generalized EEG slowing, reduced global synchronization and anteriorization of neuronal generators of fast-frequency resting-state EEG activity in patients along the AD continuum". qEEG measures also correlate with neuropathology surrogates and discriminate dementia types [UNVERIFIED (abstract only)] — [Smailovic 2019](https://doi.org/10.1007/s40120-019-00169-0)
- Biomarker-confirmed AD (Alfonsín 2026 systematic review, 30 studies, N=5,898): "Five of six electrophysiological studies reported increased delta/theta activity and three of six reduced alpha/beta activity". More low-frequency power was linked to worse global cognition and memory [UNVERIFIED (abstract only)] — [Alfonsín 2026](https://doi.org/10.1016/j.nicl.2026.104070)
- De Keulenaer 2025 systematic review (biomarker-proven): "Slowing of the frequency spectrum was a common observation across diseases, achieving excellent sensitivity in AD and DLB" [UNVERIFIED (abstract only)] — [De Keulenaer 2025](https://doi.org/10.1007/s10072-025-08207-6)

**Meta-analytic effect sizes (alpha)**
- Lejko 2020 meta-analysis (68 studies reviewed):
  - Global resting alpha power was **lower in AD than MCI (ES = −0.30; 95% CI −0.51 to −0.10; k = 6)**.
  - It was lower in MCI than in older adults (ES = −1.49; 95% CI −2.69 to −0.29; k = 5), but with **I² = 96%**, so the authors warn against over-interpreting it.
  - Lower- and upper-alpha MCI-vs-OA meta-analyses were non-significant (I² = 85% and 74%).
  - In all included studies EEG was recorded eyes-closed.
  - [FT, Abstract and Results] — [Lejko 2020](https://doi.org/10.3233/JAD-200962)

**CSF/biomarker links**
- In 210 SCD, 230 MCI and 197 AD patients, lower CSF Aβ42 correlated with higher theta and delta global field power. Higher p-tau and t-tau correlated with lower alpha and beta GFP and with lower alpha/beta global field synchronization [UNVERIFIED (abstract only)] — [Smailovic 2018](https://doi.org/10.1016/j.neurobiolaging.2017.11.005)
- Nordic multicentre study (138 HC, 117 MCI, 117 AD):
  - Relative theta increased globally, and high-frequency power fell in temporal regions (eyes closed).
  - Relative theta had the largest correlation with total tau.
  - AD vs HC individual classification reached 72.9%.
  - The authors suggest "the increase in relative theta power may be the first change".
  - [UNVERIFIED (abstract only)] — [Musaeus 2018](https://doi.org/10.3233/JAD-180300)

**Ratio indices**
- Theta/alpha ratio (TAR) "provided the largest and most significant differences between the AD group and controls". AD showed increased delta/theta power and coherence and decreased alpha. Normal ageing showed the opposite trend for slow power [UNVERIFIED (abstract only)] — [Meghdadi 2021](https://doi.org/10.1371/journal.pone.0244180)
- Frontal alpha/theta ratio separated early-onset AD (n=47) from young HC with AUC 0.881, sensitivity and specificity >80% [UNVERIFIED (abstract only)] — [Özbek 2021](https://doi.org/10.1016/j.clinph.2021.05.012)
- [FOUNDATIONAL] Alpha/theta at C3/O1 (50 AD vs 57 controls): AUC 0.92, sensitivity 76.4%, specificity 84.6% [UNVERIFIED (abstract only)] — [Schmidt 2013](https://doi.org/10.3389/fnagi.2013.00060)
- The spectral power ratio (fast/slow) was lower in amyloid-positive amnestic MCI than in cognitively unimpaired people and correlated with executive function [UNVERIFIED (abstract only)] — [Flores-Sandoval 2023](https://doi.org/10.1016/j.neurobiolaging.2023.05.010)
- A (alpha+beta)/(delta+theta) ratio was lower in AD in two independent cohorts. The effect was driven by periodic (oscillatory) alpha and beta decreases [UNVERIFIED (abstract only)] — [Kopčanová 2024](https://doi.org/10.1016/j.nbd.2023.106380)
- Theta/alpha and theta/beta ratios differed between AD and controls. Theta power was higher in AD. Prodromal AD instead showed increased gamma, gamma/alpha and gamma connectivity [UNVERIFIED (abstract only)] — [Chetty 2024](https://doi.org/10.1186/s13195-024-01582-w)
- Beta/theta ratio from periodic (aperiodic-removed) spectra separated MCI from HC over occipital sites (Bonferroni p = 0.036). It outperformed the full-spectrum ratio for AD vs HC/MCI classification (44 HC, 114 MCI, 41 AD) [UNVERIFIED (abstract only)] — [Azami 2023](https://doi.org/10.1186/s13195-023-01280-z)

**Peak / individual alpha frequency (IAF)**
- In 375 memory-clinic patients, IAF was higher in amyloid-negative people and varied across AT(N) groups. IAF was lower in AD and DLB than in MCI and other dementias, with "moderate discriminatory capability". Among A+ MCI patients, lower IAF predicted conversion within 2 years (R = 0.38) [UNVERIFIED (abstract only)] — [Cecchetti 2024 (IAF)](https://doi.org/10.1111/ene.16424)
- [FOUNDATIONAL] Individual frequencies were indexed by the theta/alpha transition frequency (TF) and IAF (peak in 5–14 Hz), with bands defined relative to TF and IAF. Mild AD (n=60) showed lower alpha2 and alpha3 power and higher delta than normal elderly. Vascular dementia showed alpha slowing (TF–IAF) [UNVERIFIED (abstract only)] — [Moretti 2004](https://doi.org/10.1016/s1388-2457(03)00345-6)
- In MEG, individual alpha peak frequency correlated positively with encoding efficiency, hippocampal volume and posterior-cingulate FDG metabolism [UNVERIFIED (abstract only)] — [Puttaert 2021](https://doi.org/10.3389/fnagi.2021.711375)
- IAF slowing in AD with cognitive decline (135 ADCD vs 118 controls; PDWAVES archive) was confirmed after spectral parameterization. It was more pronounced in Lewy body disease [UNVERIFIED (abstract only)] — [Carpi 2026](https://doi.org/10.1007/s11357-026-02325-5)
- Multicentre harmonized data (n=639; 11 sites; AD=186): "oscillatory extended alpha power was lower in AD comparisons", while lower oscillatory centre frequency was characteristic of LBD [UNVERIFIED (abstract only)] — [Jaramillo-Jimenez 2025](https://doi.org/10.1016/j.compbiomed.2025.111080)

**Topography**
- Posterior alpha reduction, widespread delta increase, and temporal/parieto-occipital theta increase are reported repeatedly. Alpha/beta source locations shift anteriorly [FT] — [Babiloni 2021](https://doi.org/10.1002/alz.12311); [Smailovic 2019](https://doi.org/10.1007/s40120-019-00169-0)
- Among 890 participants, "the most prominent effects of AD-linked neurodegeneration on EEG metrics were localized at parieto-occipital regions" [UNVERIFIED (abstract only)] — [Jiao 2023](https://doi.org/10.1186/s13195-023-01181-1)

### Inferences
- Features to keep:
  - Relative band powers in delta, theta, alpha (split into low and high alpha) and beta.
  - Slowing ratios: TAR, the fast/slow ratio (α+β)/(δ+θ), and beta/theta.
  - IAF/peak frequency.
- The anteriorization finding argues for regional (frontal vs posterior) feature aggregation, not only global averages.
- Relative theta is reported as the earliest-changing feature, while posterior alpha is the most specific. A pipeline should include both.
- Except for Lejko 2020, effect sizes are rarely pooled. The paper should state that most evidence comes from group-level significance tests, not standardized effect sizes.

### Gaps
- I found no recent (2018–2026) meta-analysis pooling delta, theta or beta power effect sizes for AD vs controls. Only alpha (Lejko 2020) has pooled ES.
- I did not find pooled effect sizes for IAF reduction in AD.

## Q6. Aperiodic (1/f) component in AD/MCI/FTD: exponent and offset (FOOOF/specparam)

### Takeaway
Spectral parameterization separates oscillatory peaks from the aperiodic 1/f background (offset and exponent). It matters because conventional band powers conflate the two, and because the exponent changes with age, vigilance and cholinergic tone. In AD the direction of aperiodic change is **inconsistent**:
- Two well-powered EEG studies found no aperiodic difference and attributed AD slowing to periodic changes.
- Others report a lower exponent (MEG, AD dementia) or a higher exponent and offset (EEG).
- The sign also varies by region in prodromal AD.

On the OpenNeuro AD/FTD/CN dataset (36/23/29), aperiodic exponent and offset were higher in AD than FTD over frontal, temporal, central and parietal channels, and adding them improved AD-vs-FTD classification.

### Cited Findings
**Method and physiology (foundational/methods)**
- Spectral parameterization (FOOOF, now specparam) models the power spectrum as an aperiodic component plus Gaussian peaks. "Standard analytic approaches can conflate periodic parameters (center frequency, power, bandwidth) with aperiodic ones (offset, exponent)". The aperiodic component "dynamically changes with age, task demands and cognitive states" [UNVERIFIED (abstract only)] — [Donoghue 2020](https://doi.org/10.1038/s41593-020-00744-x)
- [FOUNDATIONAL] A computational model shows E:I ratio can be estimated from the spectral exponent. Lowering E:I (with anaesthesia) produces steeper spectra. In other words, a flatter slope corresponds to a higher E:I ratio [UNVERIFIED (abstract only)] — [Gao 2017](https://doi.org/10.1016/j.neuroimage.2017.06.078); the flatter-slope-means-higher-E:I interpretation is restated [FT, Introduction] in [Mlinarič 2026](https://doi.org/10.1186/s13195-026-01953-5)
- [FOUNDATIONAL] Ageing is associated with a flatter 1/f spectrum ("1/f noise increases with aging") in ECoG and scalp EEG, at rest. 1/f noise mediated age-related working-memory decline [UNVERIFIED (abstract only)] — [Voytek 2015](https://doi.org/10.1523/JNEUROSCI.2332-14.2015)

**AD/MCI: null findings**
- Across two independent datasets, "alterations are purely periodic in nature, with decreases in oscillatory power at alpha and beta frequencies (AD < HC) leading to lower (alpha + beta) / (delta + theta) power ratios in AD. Aperiodic EEG features did not differ between AD and HC." [UNVERIFIED (abstract only)] — [Kopčanová 2024](https://doi.org/10.1016/j.nbd.2023.106380)
- "Aperiodic EEG components did not differ among the three groups" (44 HC, 114 MCI, 41 AD). Periodic relative delta, theta and gamma were higher and beta lower in AD [UNVERIFIED (abstract only)] — [Azami 2023](https://doi.org/10.1186/s13195-023-01280-z)
- MCI vs HC (19 vs 19, eyes open): no group differences in absolute power, 1/f-adjusted power, or 1/f slope [UNVERIFIED (abstract only)] — [Warren 2025](https://doi.org/10.3390/brainsci15121305)

**AD/MCI: lower exponent (flatter, more excitation)**
- In source-space MEG (51 AD dementia, 18 MCI, 17 SCD, 46 healthy elderly; all amyloid-confirmed patients), AD dementia showed "a shift towards higher excitation, by a higher fE/I and a lower aperiodic exponent". A lower exponent was associated with worse cognition. This was not seen in early-stage AD [UNVERIFIED (abstract only)] — [van Nifterick 2023](https://doi.org/10.1038/s41598-023-33973-8)

**AD/MCI: higher exponent and offset (steeper)**
- In 80 AD vs 80 HC, "higher aperiodic offsets and exponents were observed in AD patients, exhibiting upward trends with disease progression". Theta power was the strongest periodic marker. Male AD patients showed more pronounced abnormalities [UNVERIFIED (abstract only)] — [Zhang 2026](https://doi.org/10.1016/j.clinph.2025.2111437)
- "The aperiodic exponent was elevated in both groups" (135 AD with cognitive decline, 140 Lewy body cognitive decline, vs 118 controls), "suggesting steeper spectral profiles consistent with increased inhibitory cortical tone" [UNVERIFIED (abstract only)] — [Carpi 2026](https://doi.org/10.1007/s11357-026-02325-5)
- In multicentre harmonized data (n=639), significantly steeper aperiodic parameters were found in LBD versus the other neurodegenerative diseases. In AD the dominant abnormality was reduced oscillatory alpha power [UNVERIFIED (abstract only)] — [Jaramillo-Jimenez 2025](https://doi.org/10.1016/j.compbiomed.2025.111080)

**Preclinical/prodromal AD: region-dependent direction**
- Mlinarič 2026 used high-density EEG with tau PET (16 prodromal AD, 17 CU amyloid+, 31 CU amyloid−):
  - It found "a lower aperiodic exponent over occipital and posterior channels in the prodromal phase, and higher aperiodic exponent in temporal and frontal channels, which was also present in the asymptomatic AD stage (CU+) during resting state".
  - The exponent was negatively associated with tau PET.
  - FOOOF settings: 3–45 Hz, peak width limits (1, 12), fixed aperiodic mode, minimum peak height 0.1.
  - Offset was not analysed because spectra were normalized.
  - The authors also note that the literature shows mixed directions ("some studies report a lower exponent ... others find the opposite or no significant differences").
  - [FT, Discussion and Methods] — [Mlinarič 2026](https://doi.org/10.1186/s13195-026-01953-5)

**AD vs FTD**
- Wang Z 2024 (36 AD, 23 FTD, 29 CN; same group sizes as OpenNeuro ds004504):
  - Both AD and FTD showed "varying degrees of increased alpha power (both periodic and raw power) and theta alpha power ratio" vs CN, as stated in the abstract.
  - "Theta power ... in the frontal regions was higher in the AD group compared to the FTD group".
  - "Aperiodic parameters (both exponents and offsets) in the frontal, temporal, central, and parietal regions were higher in the AD group than in the FTD group".
  - "The inclusion of aperiodic parameters led to improved performance in distinguishing between the two disorders" (SVM).
  - [UNVERIFIED (abstract only)] — [Wang Z 2024](https://doi.org/10.1007/s11357-023-01041-8)
  - Note: the abstract's "increased alpha power" in patients contradicts other analyses of the same dataset, which report lower alpha in AD and FTD vs CN ([Iqbal 2026](https://doi.org/10.1038/s41598-026-42452-9); [Pan 2026](https://doi.org/10.1080/00207454.2025.2591129)). The paper should check the full text before citing that direction.
- Prefrontal FOOOF on ds004504 found "oscillatory peak detection within the alpha frequency band was more robust in control" than in AD (Cramér's V = 0.374) and FTD (V = 0.414) [UNVERIFIED (abstract only)] — [Schwerin 2025](https://doi.org/10.1007/s10877-025-01294-y)
- In dementia subtypes (AD, DLB, PDD), FOOOF modelling found "distinct and robust differences ... particularly strong for aperiodic parameters" [UNVERIFIED (abstract only)] — [Burelo 2024](https://doi.org/10.1016/j.jneumeth.2024.110195)

**Confounds specific to aperiodic features**
- Older adults (92 vs 85 young) had smaller exponent and offset. After aperiodic correction, peak alpha frequency was still slower in older adults, but the age difference in peak alpha power disappeared [UNVERIFIED (abstract only)] — [Merkin 2023](https://doi.org/10.1016/j.neurobiolaging.2022.09.003)
- In N=533 across three samples, ageing decreased the aperiodic intercept and exponent, and this broadband shift led "to an overestimation of the true age effects in conventional analyses of total alpha power" [UNVERIFIED (abstract only)] — [Tröndle 2023](https://doi.org/10.1016/j.cortex.2023.02.002)
- In the LEMON dataset (N=179), older adults had lower exponent, offset and IAPF, and education moderated cognition–aperiodic links [UNVERIFIED (abstract only)] — [Montemurro 2024](https://doi.org/10.1038/s41598-024-66049-2)
- "The 1/f signal depends on the vigilance state." When the exponent was corrected for vigilance a mild-AD/schizophrenia group difference appeared, and it disappeared without correction [UNVERIFIED (abstract only)] — [Østergaard 2024](https://doi.org/10.1371/journal.pone.0301406)
- Anticholinergic challenge (scopolamine) increased delta power, increased the "aperiodic slope ... and offset parameters" (steeper), and reduced Lempel-Ziv complexity. The authors read this as reduced E:I "reminiscent of Alzheimer's-like cholinergic disruption" [UNVERIFIED (abstract only)] — [Chen 2025](https://doi.org/10.1002/hup.70022)

### Inferences
- The aperiodic exponent and offset are justified as features because:
  1. They de-confound band powers.
  2. They carry independent information for AD vs FTD on the target dataset (Wang 2024).
  3. They index E:I balance.
- Expected direction for AD vs controls should be framed as uncertain or heterogeneous. For AD vs FTD, the one direct study reports AD > FTD.
- Periodic (aperiodic-adjusted) band powers and ratios should be computed alongside raw ones. Azami 2023 and Kopčanová 2024 suggest the periodic versions are more specific.
- Because the exponent tracks age, vigilance and cholinergic tone, age should be a covariate or matched variable. Medication status, which is unknown in ds004504, is a limitation.

### Gaps
- No study of the aperiodic component in bvFTD or PPA outside ds004504 was found.
- No meta-analysis of the aperiodic exponent in AD exists in what I retrieved.

## Q7. Complexity and entropy reduction in AD (and FTD)

### Takeaway
"Reduced complexity" is the second classic AD signature. Many studies, reviews and one meta-analysis report lower EEG complexity or irregularity in AD (sample, permutation, multiscale, quadratic sample and dispersion entropy; Lempel-Ziv; Higuchi FD), mainly at parietal, occipital and temporal sites. Most primary studies are small (often 11 vs 11 for the classic Valladolid series). One modern multi-feature study found entropy and complexity differences did not survive multiple-comparison correction. Spectral entropy did not separate AD from controls in the foundational study.

For FTD, evidence is limited to the ds004504 dataset:
- A multiscale dispersion-entropy beta/theta ratio was lower in AD than FTD, especially temporally.
- Fractal dimension showed opposite rostro-caudal dominance in AD and FTD.

### Cited Findings
**Foundational primary studies (Valladolid group)**
- [FOUNDATIONAL] Sample entropy was lower in AD than controls at P3, P4, O1 and O2 (p < 0.01; 11 vs 11). Spectral entropy showed no significant difference [UNVERIFIED (abstract only)] — [Abásolo 2006 (SampEn)](https://doi.org/10.1088/0967-3334/27/3/003)
- [FOUNDATIONAL] Multiscale entropy showed AD EEG "is less complex" than controls at F3, F7, Fp1, Fp2, T5, T6, P3, P4, O1 and O2 (p < 0.01; 11 vs 11) [UNVERIFIED (abstract only)] — [Escudero 2006](https://doi.org/10.1088/0967-3334/27/11/004)
- [FOUNDATIONAL] Lempel-Ziv complexity was lower in AD at P3 and O1 (binary coding) and at P3, P4, O1 and T5 (3-symbol coding). At O1, sensitivity was 90.9% and specificity 72.7% [UNVERIFIED (abstract only)] — [Abásolo 2006 (LZC)](https://doi.org/10.1016/j.medengphy.2005.07.004)
- [FOUNDATIONAL] With ApEn, SampEn, MSE, auto-mutual information and LZC applied to the same EEG/MEG databases, AD activity was "less complex and more regular" [UNVERIFIED (abstract only)] — [Hornero 2009](https://doi.org/10.1098/rsta.2008.0197)
- [FOUNDATIONAL] Quadratic sample entropy was lower in AD at P3, P4, O1 and O2. Maximum accuracy was 77.27% and AUC >80% (11 vs 11; the authors caution about small n) [UNVERIFIED (abstract only)] — [Simons 2015](https://doi.org/10.1049/htl.2014.0106)
- [FOUNDATIONAL] Higuchi FD followed an inverted U with age in healthy people (R² = 0.575), with decline starting around 60 y and most evident centro-parietally. AD (n=67) had reduced HFD vs matched controls, especially temporo-occipitally, and HFD correlated with MMSE [UNVERIFIED (abstract only)] — [Smits 2016](https://doi.org/10.1371/journal.pone.0149587)
- [FOUNDATIONAL] Multiscale LZC in the alpha band separated AD from controls, best at O1/O2, with 85.7% accuracy. Relative theta PSD was higher and alpha lower [UNVERIFIED (abstract only)] — [Liu 2016](https://doi.org/10.1007/s11571-015-9367-8)

**Reviews and meta-analysis (2018–2026)**
- Sun 2020 review (126 studies, 2000–2019): AD signals show "less complexity and more predictable oscillations, which are found mainly in the left parietal, occipital, right frontal, and temporal regions" [UNVERIFIED (abstract only)] — [Sun 2020](https://doi.org/10.3390/e22020239)
- Ahmadieh 2022 meta-analysis (18 articles, 25 entropy measures; SMD): "AD can significantly affect EEG signals and reduce the entropy of EEG signals". The pooled SMD value is not given in the abstract [UNVERIFIED (abstract only)] — [Ahmadieh 2022](https://doi.org/10.32598/bcn.2021.1144.3)
- Cacciotti 2024 review covers ApEn, SampEn, MSE and PermEn in ageing, AD and PD. Entropy may serve as a biomarker that captures nonlinear alterations missed by power spectra [UNVERIFIED (abstract only)] — [Cacciotti 2024](https://doi.org/10.1007/s11357-024-01185-1)

**Recent primary studies**
- In 51 HC, 51 MCI, 51 mild, 50 moderate and 50 severe AD, multiscale sample entropy and refined multiscale spectral entropy differed across groups at every scale (FDR-corrected) [UNVERIFIED (abstract only)] — [Maturana-Candelas 2019](https://doi.org/10.3390/e21060544)
- Permutation entropy was lower in AD and intermediate in MCI (85/85/85). The eyes-open condition increased MCI/AD discrimination [UNVERIFIED (abstract only)] — [Şeker 2021](https://doi.org/10.1016/j.cmpb.2021.106116)
- Temporal-scale-specific HFD showed reduced fractality in AD at slow and fast scales. Fast-scale fractality correlated with cognitive decline [UNVERIFIED (abstract only)] — [Nobukawa 2019](https://doi.org/10.1007/s11571-018-9509-x)
- Counter-evidence: of 41 features, "entropy and complexity measures after correcting for multiple electrode comparisons did not show differences in AD or prodromal AD groups" [UNVERIFIED (abstract only)] — [Chetty 2024](https://doi.org/10.1186/s13195-024-01582-w)
- Anticholinergic challenge reduced Lempel-Ziv complexity, which shows complexity is sensitive to cholinergic tone [UNVERIFIED (abstract only)] — [Chen 2025](https://doi.org/10.1002/hup.70022)

**FTD (all on ds004504, 36 AD / 23 FTD / 29 HC)**
- The beta-to-theta entropy ratio (multiscale dispersion entropy) "outperformed the beta-to-theta PSD approach in distinguishing between HC, FTD, and AD". AD had "a significantly lower beta-to-theta entropy ratio than FTD, especially in the temporal region, unlike its corresponding PSD-based ratio" [UNVERIFIED (abstract only)] — [Zandbagleh 2024](https://doi.org/10.1016/j.jagp.2024.06.009)
- Ghassemkhani 2025 [FT, Abstract/Results]:
  - Relative band power showed increased low-frequency activity in both disorders but "did not distinguish the two disorders after correction".
  - "AD exhibited rostral dominance in fractal dimension, whereas FTD showed caudal dominance". Higuchi FD was used.
  - Both showed reduced long-range temporal correlations (DFA), particularly caudally.
  - Bands used: δ 1–4, θ 4–8, α 8–13, β 13–30, γ 30–45 Hz.
  - [Ghassemkhani 2025](https://doi.org/10.1038/s41514-025-00243-y)
- Spectral entropy and permutation entropy (as anaesthesia-monitoring indices from the prefrontal montage) "did not show a clear trend" across AD, FTD and HC [UNVERIFIED (abstract only)] — [Schwerin 2025](https://doi.org/10.1007/s10877-025-01294-y)

### Inferences
- Complexity features (SampEn, PermEn, MSE, LZC, Higuchi/Katz FD) are justified mainly for AD vs HC (direction: lower in AD). The evidence is moderate: small samples, parameter sensitivity, and partial redundancy with slowing.
- Because slowing itself lowers entropy, complexity features should be tested for added value over band power, for example with partial correlations or ablations. They are also a natural choice for band-limited ratios (Zandbagleh).
- For AD vs FTD, the spatial pattern of complexity (rostral vs caudal aggregation) looks more informative than global averages.
- I found no AD-specific review evidence for Hjorth parameters (activity, mobility, complexity). They should be framed as generic time-domain descriptors. Hjorth mobility is mathematically related to mean frequency, so it is expected to fall with slowing; that is an inference, not a cited finding.
- Katz FD appears in ML pipelines on ds004504 but has little standalone clinical evidence in what I retrieved.

### Gaps
- No pooled effect sizes for specific entropy measures (e.g., SampEn) were obtained; only the Ahmadieh abstract was available.
- No FTD complexity studies outside ds004504 were retrieved.
- Hjorth and Katz FD evidence in AD/FTD was not found in reviews.

## Q8. Functional connectivity and graph measures in AD

### Takeaway
The most consistent connectivity finding in AD is **reduced alpha-band (and to a lesser extent beta-band) coupling**. Alpha coherence was decreased in 24 of 34 studies. AEC-c in alpha and beta is reproducible across two large cohorts (d ≈ −0.5 and −0.4). Alpha synchrony is already reduced in MCI (d ≈ −0.25). Phase-based, volume-conduction-robust measures (PLI/wPLI) instead show **increased theta connectivity** in AD (d ≈ 0.6), but this did not survive correction for relative power, so it is partly a by-product of slowing. Graph findings are heterogeneous: early hyperconnectivity versus later hypoconnectivity, loss of posterior hubs and small-world organization, and sensitivity to graph construction.

### Cited Findings
**Measures (methods, foundational)**
- [FOUNDATIONAL] The phase lag index (PLI) quantifies the asymmetry of phase differences. It is "much less affected by the influence of common sources and active reference electrodes". PLI and imaginary coherence were "superior to [phase coherence] in detecting changes in beta band connectivity in AD patients" [UNVERIFIED (abstract only)] — [Stam 2007 (PLI)](https://doi.org/10.1002/hbm.20346)
- [FOUNDATIONAL] The weighted PLI (wPLI) weights phase leads and lags by the imaginary cross-spectrum magnitude. This gives "reduced sensitivity to additional, uncorrelated noise sources and increased statistical power", and the paper also provides debiased estimators [UNVERIFIED (abstract only)] — [Vinck 2011](https://doi.org/10.1016/j.neuroimage.2011.01.055)

**Reviews and meta-analyses**
- Fischer 2023 systematic review (35 studies, magnitude-squared coherence): "Alpha coherence was significantly decreased in patients with AD in 24 out of 34 studies. Differences in other frequency bands were less consistent" [UNVERIFIED (abstract only)] — [Fischer 2023](https://doi.org/10.3233/JAD-220508)
- Buzi 2023 meta-analysis (M/EEG, 12 papers after screening 3,852): alpha synchrony was lower in MCI than HC between temporal-parietal (**d = −0.26**) and frontal-parietal (**d = −0.25**) areas [UNVERIFIED (abstract only)] — [Buzi 2023](https://doi.org/10.1016/j.clinph.2023.10.011)
- Lejko 2020: "People with MCI had both lower and higher functional connectivity than [older adults]" [FT, Abstract] — [Lejko 2020](https://doi.org/10.3233/JAD-200962)
- Babiloni 2021 panel:
  - ADD showed "lower 'spectral coherence' between electrode pairs at alpha (8-12 Hz) and beta (13-20 Hz) rhythms". The effect "was less clear at delta (< 4 Hz) and theta (4-7 Hz)".
  - Lagged linear connectivity showed widespread lower interhemispheric alpha connectivity in ADD, but higher occipital delta and occipito-temporal theta lagged connectivity in one cohort.
  - Divergence is attributed to differing measures and their sensitivity to volume conduction.
  - [FT, Panel 2] — [Babiloni 2021](https://doi.org/10.1002/alz.12311)
- Biomarker-confirmed AD (Alfonsín 2026): among 21 connectivity studies, 10 reported hyperconnectivity and 13 hypoconnectivity. Hyperconnectivity, especially in medial and anterior temporal circuits, was more frequent early. Posterior DMN and frontoparietal hypoconnectivity dominated later [UNVERIFIED (abstract only)] — [Alfonsín 2026](https://doi.org/10.1016/j.nicl.2026.104070)

**Reproducibility and effect sizes**
- Briels 2020 (two cohorts: SCD/AD n = 197/214 and 202/196; eyes-closed 21-channel EEG) [UNVERIFIED (abstract only)] — [Briels 2020 (ART)](https://doi.org/10.1186/s13195-020-00632-3):
  - Reproducible effects: **AEC-c alpha d = −0.53**, **AEC-c beta d = −0.37**, **PLI theta d = 0.59**, **wPLI theta d = 0.60**.
  - "Only effects of the AEC-c remained significant after statistical correction for the relative power".
- In the PQ912 trial, global alpha AEC-c increased with treatment vs placebo (p = 0.004, Cohen's d = 0.58), while PLI did not change. AEC-c "may be a robust and sensitive FC measure" [UNVERIFIED (abstract only)] — [Briels 2020 (Clin Neurophysiol)](https://doi.org/10.1016/j.clinph.2019.09.014)
- In 318 AD (mild, moderate and severe tertiles) vs 133 controls with PLI and minimum spanning tree: "functional connectivity decreases with increasing disease severity in the alpha band". Hub locations (betweenness centrality) shifted from posterior to anterior in higher bands [UNVERIFIED (abstract only)] — [Engels 2015](https://doi.org/10.1186/s12883-015-0400-7) [FOUNDATIONAL]

**Graph theory**
- [FOUNDATIONAL] In beta-band synchronization-likelihood graphs (15 AD, 13 controls), characteristic path length was longer in AD while the clustering coefficient was preserved, indicating "a loss of small-world network characteristics" [UNVERIFIED (abstract only)] — [Stam 2007 (Cereb Cortex)](https://doi.org/10.1093/cercor/bhj127)
- [FOUNDATIONAL] Across modalities, "a loss of highly connected areas in AD" was found, but "considerable variability in reported group differences of most graph properties". Confounders include graph construction methods [UNVERIFIED (abstract only)] — [Tijms 2013](https://doi.org/10.1016/j.neurobiolaging.2013.02.020)
- Graph theory on electrophysiological data is reviewed as suitable for large-population screening because EEG is "relatively low cost, largely available ... non-invasive" [UNVERIFIED (abstract only)] — [Miraglia 2022](https://doi.org/10.3390/brainsci12030402)
- On ds004504 (eyes closed; 36 AD, 23 FTD, 29 HC):
  - Theta-band PLI rose in both AD and FTD, with higher degree, clustering and efficiency.
  - Alpha-band AEC-c fell, with lower degree, clustering and efficiency.
  - AD showed occipital theta degree increase and alpha clustering decrease.
  - [UNVERIFIED (abstract only)] — [Wu 2024](https://doi.org/10.1186/s12868-024-00877-w)

### Inferences
- Connectivity features to include:
  - **AEC-c (orthogonalized) in alpha and beta**, the most reproducible and power-robust.
  - **wPLI/PLI in theta and alpha.** Expect a theta increase and an alpha decrease in AD.
  - Optionally magnitude-squared coherence in alpha, which is volume-conduction-sensitive.
- Graph metrics are weaker evidence and depend on thresholding. Prefer threshold-free or MST-based summaries and report the construction choices.
- Regress or partial out band power when interpreting phase-connectivity effects (Briels 2020).

### Gaps
- No meta-analytic pooled effect size for AD-dementia vs controls connectivity was found. Buzi 2023 covers MCI only; Fischer 2023 counts studies only.
- Directed connectivity (Granger, DTF) was not reviewed in depth.

## Q9. EEG differences between AD and FTD: which features separate them

### Takeaway
Classic studies agree that in mild-to-moderate stages **FTD shows a relatively preserved EEG**: no or little slowing, normal visual rating, normal synchronization likelihood. AD shows diffuse delta/theta increase, posterior alpha/beta loss, lower dominant frequency, and reduced alpha connectivity. The best-supported discriminators are:
- **Delta and theta power** (higher in AD).
- **Posterior alpha2/beta1 power** (lower in AD).
- **Dominant/peak frequency** (lower in AD).
- **Alpha-band connectivity** (lower in AD than bvFTD).
- In FTD, **frontal or orbitofrontal alpha/beta reductions and frontal network changes**.

Discrimination works at group level, but single-patient accuracy is modest. On ds004504, AD vs FTD is the hardest pairwise task (ROC-AUC ≈ 0.65 with LOSO connectivity). Aperiodic parameters, entropy ratios and rostro-caudal complexity are promising newer discriminators, but each rests on a single study of the same small dataset.

### Cited Findings
**Classic studies**
- [FOUNDATIONAL] Lindau 2003 (19 FTD, 16 AD, 19 controls; global field power) [UNVERIFIED (abstract only)] — [Lindau 2003](https://doi.org/10.1159/000067973):
  - Bands: δ 1.0–3.5, θ 4.0–7.5, α 8.0–11.0, β1 12.0–15.5, β2 16.0–19.5, β3 20.0–23.5 Hz, plus a fast/slow spectral ratio.
  - "FTD patients were marked by an absence of an increase in slow qEEG activities and a decrease in fast activities, whereas AD patients were marked by an increase in slow activities and a smaller decrease in fast activities."
  - Delta and theta plus neuropsychology gave 93.3% classification accuracy.
- [FOUNDATIONAL] Nishida 2011 (mild FTD n=19, AD n=19, NC n=22; GFP and sLORETA) [UNVERIFIED (abstract only)] — [Nishida 2011](https://doi.org/10.1016/j.clinph.2011.02.011):
  - Group effects in delta (1.5–6.0 Hz), alpha1 (8.5–10.0 Hz) and beta1 (12.5–18.0 Hz).
  - "Alpha1 band (NC > FTD) in the orbital frontal and temporal lobe".
  - "Delta band (AD > NC) in widespread areas including the frontal lobe".
  - "Beta1 band (FTD > AD) in the parietal lobe and sensorimotor area".
- [FOUNDATIONAL] Caso 2012 (39 FTD, 39 AD, 39 controls; δ, θ, α1, α2, β1–β3) [UNVERIFIED (abstract only)] — [Caso 2012](https://doi.org/10.1016/j.neurobiolaging.2011.12.011):
  - AD vs controls: diffuse delta/theta increase and central/posterior α1–β2 decrease.
  - FTD vs controls: diffuse theta increase. FTD vs AD: lower delta.
  - AD vs FTD: higher theta (spectral), and lower α2 and β1 in central/temporal regions (sLORETA).
  - "This differentiation was possible only at the group level". Nardone 2018 reports Caso's sensitivity 49% and specificity 85% [FT] — [Nardone 2018](https://doi.org/10.1155/2018/6581490).
- [FOUNDATIONAL] Pijnenburg 2008 (15 FTLD, 20 AD, 23 subjective memory complaint; visual GTE score plus synchronization likelihood) [UNVERIFIED (abstract only)] — [Pijnenburg 2008](https://doi.org/10.1016/j.clinph.2008.02.024):
  - FTLD "could not be discriminated from individuals with SMC by the GTE score".
  - SL was decreased in AD vs both FTLD and SMC in lower and upper alpha.
  - "In patients with mild to moderate FTLD both the visually rated EEG and EEG measures of resting-state functional connectivity are normal ... An abnormal EEG in a mildly demented subject favours a diagnosis of AD."
- [FOUNDATIONAL] Yu 2016 (69 AD, 48 bvFTD, 64 SCD; PLI plus MST) [UNVERIFIED (abstract only)] — [Yu 2016](https://doi.org/10.1016/j.neurobiolaging.2016.03.018):
  - Delta: bvFTD had the highest whole-brain PLI.
  - Theta: AD > bvFTD.
  - Alpha: AD lower than bvFTD and SCD.
  - "Frontal networks appear to be selectively involved in bvFTD against the background of preserved global efficiency, whereas parietal and occipital loss of network organization in AD is accompanied by global efficiency loss."
- [FOUNDATIONAL] Dominant frequency: the average of the largest dominant frequency peaks ("maxpeak") over 19 channels was "significantly lower in AD than FTLD patients and controls". Diagnostic accuracy was 78.9% (106 patients, 37 with definite diagnosis; 40 controls) [UNVERIFIED (abstract only)] — [Goossens 2017](https://doi.org/10.3233/JAD-160188)

**Reviews**
- Nardone 2018 narrative review [FT, EEG Studies and Discussion] — [Nardone 2018](https://doi.org/10.1155/2018/6581490):
  - "Qualitative evaluation of EEG recordings typically shows no abnormal slowing in FTD patients."
  - "The likelihood of abnormal EEG findings seems to increase late in FTD compared to AD."
  - Spectral and topographic analyses "differentiate the different dementias at group level", but "spectral and connectivity biomarkers able to differentiate single patients have not yet been identified".
  - It cites a three-way study with 88% AD-FTD accuracy, and a small study reporting 100% accuracy with Granger causality plus the θ/β1 ratio. The latter is likely optimistic given its sample size.
- Giustiniani 2023 review: an increase in slow-wave activity and "a general reduction in the power of faster frequency bands ... characterizes AD, VaD, and FTD". This contrasts with the classic "preserved EEG in FTD" view and probably reflects disease stage and heterogeneity [UNVERIFIED (abstract only)] — [Giustiniani 2023](https://doi.org/10.1515/revneuro-2022-0010)
- De Keulenaer 2025 (biomarker-proven only; 9 FTD studies): "Research on FTD was limited and with varying results in the discrimination from healthy controls, although connectivity analysis and microstates are promising avenues. In differential diagnosis, both spectral and connectivity metrics show encouraging results" [UNVERIFIED (abstract only)] — [De Keulenaer 2025](https://doi.org/10.1007/s10072-025-08207-6)

**Recent independent cohorts**
- Benussi 2026 (56 AD, 59 FTD, 26 DLB, 32 HC; AEC connectivity): "AD showed canonical slowing with delta/theta increases and posterior alpha loss. FTD exhibited preserved alpha but frontal beta reductions". Connectivity showed syndrome-specific, frequency-dependent reorganization [UNVERIFIED (abstract only)] — [Benussi 2026](https://doi.org/10.1002/dad2.70275)
- Olğun 2024 (23 AD, 28 DLB, 15 FTD, 22 HC; age-controlled ANOVA): "alpha power was decreased ... in AD compared to FTD". TAR was increased in AD vs HC. Alpha reactivity (EO/EC) was higher in DLB vs HC and FTD [UNVERIFIED (abstract only)] — [Olğun 2024](https://doi.org/10.1177/08919887241227410)
- Young-onset cohort (ARTEMIS; 103 YOAD, 28 YOFTD, 100 controls; visual EEG) [UNVERIFIED (abstract only)] — [Brown 2023](https://doi.org/10.1186/s12883-023-03248-w):
  - Slow-wave changes were more frequent (P < 0.00001) and more generalized (P = 0.001) in YOAD than YOFTD.
  - Epileptiform activity occurred in 38.8% of YOAD and 28.6% of YOFTD (P = 0.32).
  - EEG abnormality was highly specific (97–99%) but not sensitive for young-onset dementia.
- Franciotti 2022 (18 FTD, 18 AD, 20 HC, longitudinal; mutual-information graphs): in FTD the main parietal hub of HC "was lost ... at onset of dementia, substituted by provincial hubs in frontal leads". AD showed no global network changes [UNVERIFIED (abstract only)] — [Franciotti 2022](https://doi.org/10.1016/j.neurobiolaging.2021.10.016)
- PPA variants (sLORETA; 18 lvPPA, 21 nfvPPA, 9 svPPA, 21 HC): lvPPA, the variant usually caused by AD, had higher delta than HC and the other variants, plus left-posterior theta. nfvPPA had diffuse theta [UNVERIFIED (abstract only)] — [Cecchetti 2024 (PPA)](https://doi.org/10.1212/WNL.0000000000207993)

**ds004504 (Miltiadous et al.; the likely target dataset)**
- Dataset characteristics [FT via publisher page, Table 1 and Methods] — [Miltiadous 2023 (Data)](https://doi.org/10.3390/data8060095):
  - Groups: 36 AD (24 F; age 66.4 ± 7.9; MMSE 17.75 ± 4.5), 23 FTD (9 F; 63.6 ± 8.2; MMSE 22.17), 29 CN (11 F; 67.9 ± 5.4; MMSE 30).
  - Disease duration: median 25 months.
  - Recording: routine clinical EEG, eyes closed, Nihon Kohden 2100, 19 channels (10–20) plus A1/A2, 500 Hz.
  - Diagnosis: DSM-III-R/DSM-IV/ICD-10 and NINCDS-ADRDA.
  - Derivatives: 0.5–45 Hz Butterworth filter, A1–A2 re-reference, ASR, and ICA/ICLabel.
  - Baseline: relative power in δ 0.5–4, θ 4–8, α 8–13, β 13–25, γ 25–45 Hz with LOSO gave 77.01% for AD vs CN (RF) and 73.12% for FTD vs CN (MLP).
  - No medication information is reported.
  - The FTD MMSE SD (8.22) looks inconsistent with the individual scores in Table 1.
- Earlier classification on the same cohort: 78.5% for AD detection (decision trees) and 86.3% for FTD detection (random forests) [UNVERIFIED (abstract only)] — [Miltiadous 2021](https://doi.org/10.3390/diagnostics11081437)
- Spectral analyses of ds004504:
  - Pan 2026: "AD was characterized by a classic pattern of posterior alpha power decrease and frontal theta power increase. In contrast, FTD showed a more focused reduction of alpha power at frontal and central sites". This was robust in eyes-closed and eyes-open recordings; the eyes-open data presumably come from the companion recordings [UNVERIFIED (abstract only)] — [Pan 2026](https://doi.org/10.1080/00207454.2025.2591129)
  - Iqbal 2026: global alpha power was higher in CN than in both AD and FTD. AD had lower temporal and parietal alpha vs CN, and both had lower occipital alpha and beta. ISPC connectivity showed lower edge strength in AD in delta, theta, beta and gamma [UNVERIFIED (abstract only)] — [Iqbal 2026](https://doi.org/10.1038/s41598-026-42452-9)
  - Zikereya 2024: three stable oscillatory targets (theta ~5 Hz, alpha ~10 Hz, beta ~18 Hz). AD–HC differences were largest, "with FTD exhibiting intermediate characteristics". Relative theta correlated negatively with MMSE, and relative alpha and beta positively [UNVERIFIED (abstract only)] — [Zikereya 2024](https://doi.org/10.1016/j.neuroimage.2024.120945)
- Aperiodic: exponents and offsets were higher in AD than FTD (frontal, temporal, central, parietal), and frontal theta was higher in AD than FTD [UNVERIFIED (abstract only)] — [Wang Z 2024](https://doi.org/10.1007/s11357-023-01041-8)
- Prefrontal-only features [UNVERIFIED (abstract only)] — [Schwerin 2025](https://doi.org/10.1007/s10877-025-01294-y):
  - Alpha/theta ratio: controls 2.62 [95% CI 1.54–3.62] vs AD 0.55 [0.26–1.92] (AUC 0.765) and FTD 0.83 [0.33–1.65] (AUC 0.779).
  - **Spectral edge frequency was higher in FTD (23.68 Hz) than AD (16.60 Hz)**, P = 0.041, AUC 0.676.
- Entropy and complexity: the beta/theta MDE ratio was lower in AD than FTD, temporally [UNVERIFIED (abstract only)] — [Zandbagleh 2024](https://doi.org/10.1016/j.jagp.2024.06.009). Fractal dimension showed rostral dominance in AD vs caudal dominance in FTD, and relative band power did not separate AD from FTD after correction [FT] — [Ghassemkhani 2025](https://doi.org/10.1038/s41514-025-00243-y)
- Connectivity on ds004504:
  - Mlinarič 2026 (LOSO, stacked FgMDM ensemble): ROC-AUC 81.80% for AD vs HC, 71.36% for FTD vs HC, and **65.10% for AD vs FTD**. The alpha band was best vs HC and the **delta band was best for AD vs FTD** [UNVERIFIED (abstract only)] — [Mlinarič 2026 (Sci Rep)](https://doi.org/10.1038/s41598-026-35316-9)
  - Rostamikia 2024: "the Fp1 channel for FTD patients exhibited the most significant differences compared to AD". Delta and alpha connectivity were discriminative. Reported AD-vs-FTD accuracy was 87.8% (10-fold CV; whether folds were subject-wise is not stated in the abstract, so leakage risk is unknown) [UNVERIFIED (abstract only)] — [Rostamikia 2024](https://doi.org/10.1007/s11571-024-10152-7)
  - Sanchez 2025: a network "Sink-Index" from dynamic network models differed in frontal-temporal and central-parietal-occipital nodes between FTD, AD and HC [UNVERIFIED (abstract only)] — [Sanchez 2025](https://doi.org/10.1093/braincomms/fcaf259)
- Multicentre harmonized data had only 23 FTD. "Oscillatory alpha power reduction may better reflect AD abnormalities" [UNVERIFIED (abstract only)] — [Jaramillo-Jimenez 2025](https://doi.org/10.1016/j.compbiomed.2025.111080)

### Inferences
- For an AD-vs-FTD classifier, the evidence supports:
  1. Posterior vs frontal regional splits of alpha (alpha2) and beta (beta1) power. Expect AD lower posteriorly and FTD lower frontally.
  2. Delta and theta relative power and slowing ratios (AD > FTD).
  3. Peak or dominant frequency (AD < FTD).
  4. Alpha-band connectivity (AD < FTD), with delta-band connectivity for AD vs FTD on ds004504.
  5. Aperiodic exponent and offset (AD > FTD on ds004504).
  6. Rostro-caudal asymmetry indices of complexity (FD) and of power.
- The FTD group in ds004504 has a higher MMSE (≈22 vs ≈18) and somewhat younger age than AD. Some AD-FTD EEG differences may reflect severity rather than aetiology, which is a key caveat for the paper.
- Expect AD vs FTD to be harder than either vs controls (AUC ~0.65–0.8 in honest LOSO).

### Gaps
- Chan 2004 (the proportion of normal EEGs in FTLD) could not be retrieved.
- No meta-analysis of AD-vs-FTD EEG differences exists. De Keulenaer 2025 is a narrative synthesis of 9 FTD studies.
- No evidence was found separating bvFTD from PPA subtypes with spectral features, except the Cecchetti 2024 sLORETA study.

## Q10. Confounds for resting-state EEG features: age, sex, medication, vigilance/drowsiness, eyes-closed condition, site

### Takeaway
Five confounds matter most:
- **Age.** It slows the alpha peak, lowers alpha power, flattens the aperiodic spectrum (lower exponent and offset), and reduces fractal dimension after about 60. Age-matched controls or age covariates are mandatory, otherwise slowing is overestimated.
- **Cholinesterase inhibitors.** They reduce delta/theta and increase alpha, so they partially "normalize" the very features used for detection. Anticholinergic challenge steepens the aperiodic slope and lowers complexity.
- **Vigilance and drowsiness.** These change alpha and the aperiodic exponent. A vigilance-corrected exponent can reveal group differences that otherwise vanish.
- **Eyes-closed recording.** It is the de facto standard (109 of 112 studies) and more reproducible than eyes-open.
- **Sex and site.** Sex effects are reported but less studied. Site/batch effects need harmonization.

### Cited Findings
**Age**
- [FOUNDATIONAL] Ageing flattens the 1/f spectrum at rest [UNVERIFIED (abstract only)] — [Voytek 2015](https://doi.org/10.1523/JNEUROSCI.2332-14.2015)
- Older adults have smaller aperiodic exponent and offset. After aperiodic correction peak alpha frequency is still slower, but the age difference in peak alpha power disappears [UNVERIFIED (abstract only)] — [Merkin 2023](https://doi.org/10.1016/j.neurobiolaging.2022.09.003)
- Conventional total alpha power overestimates true age effects because of the aperiodic shift (N=533) [UNVERIFIED (abstract only)] — [Tröndle 2023](https://doi.org/10.1016/j.cortex.2023.02.002)
- After controlling for aperiodic components, older age is associated with "a progressive decrease in alpha power and a progressive increase in beta power from parietal to sensorimotor regions" (54 participants; high-density EEG, eyes closed) [UNVERIFIED (abstract only)] — [Park 2025](https://doi.org/10.3389/fnagi.2025.1488811)
- Older adults have lower exponent, offset and IAPF (LEMON, N=179) [UNVERIFIED (abstract only)] — [Montemurro 2024](https://doi.org/10.1038/s41598-024-66049-2)
- [FOUNDATIONAL] HFD follows an inverted U with age and declines from about 60 y [UNVERIFIED (abstract only)] — [Smits 2016](https://doi.org/10.1371/journal.pone.0149587)
- Normal ageing decreased slow-frequency power in controls, opposite to AD's increase, while AD's alpha decrease was "consistent with the same effect in normal aging" [UNVERIFIED (abstract only)] — [Meghdadi 2021](https://doi.org/10.1371/journal.pone.0244180)
- "Age-matched control groups are a necessary prerequisite for these studies; otherwise, the EEG-slowing effect will be overestimated" [FT] — [Nardone 2018](https://doi.org/10.1155/2018/6581490)
- Early-onset AD shows "more widespread and severe electrophysiological abnormalities than LOAD" [UNVERIFIED (abstract only)] — [Özbek 2021](https://doi.org/10.1016/j.clinph.2021.05.012)

**Sex**
- Male AD patients displayed more pronounced EEG abnormalities (80 AD vs 80 HC) [UNVERIFIED (abstract only)] — [Zhang 2026](https://doi.org/10.1016/j.clinph.2025.2111437)
- In MCI (12 F, 15 M), CSF–EEG correlations were sex-specific: in males, Aβ42 correlated with central-posterior theta and t-tau with alpha; in females, t-tau correlated with widespread beta [UNVERIFIED (abstract only)] — [Chino-Vilca 2022](https://doi.org/10.1016/j.clinph.2022.08.007)
- Sex composition of ds004504 differs by group: AD 24 F/12 M, FTD 9 F/14 M, CN 11 F/18 M [FT via publisher page, Table 1] — [Miltiadous 2023](https://doi.org/10.3390/data8060095)
- WHO notes women are disproportionately affected by dementia [FT] — [WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)
- FTD incidence is higher in men (2.84 vs 1.91/100,000 PY) [UNVERIFIED (abstract only)] — [Logroscino 2023](https://doi.org/10.1001/jamaneurol.2022.5128)

**Medication (cholinergic)**
- Babiloni 2013 review (PharmaCog): "After few weeks of successful treatment, delta (0-3 Hz) or theta (4-7 Hz) rhythms decrease, dominant alpha rhythms (8-10 Hz) increase, and cognitive functions slightly improve". Only one study examined long-term memantine, finding reduced theta [UNVERIFIED (abstract only)] — [Babiloni 2013](https://doi.org/10.1016/j.clinph.2012.09.017) [FOUNDATIONAL]
- [FOUNDATIONAL] Five days of rivastigmine decreased delta and theta power (n=15) [UNVERIFIED (abstract only)] — [Adler 2001](https://doi.org/10.1159/000054902)
- [FOUNDATIONAL] Three months of rivastigmine decreased delta and theta power, "a shift of the power spectrum towards 'normalization'" (n=16) [UNVERIFIED (abstract only)] — [Gianotti 2008](https://doi.org/10.1007/s00213-008-1111-1)
- [FOUNDATIONAL] Long-term donepezil reduced absolute theta in mild AD (n=5) [UNVERIFIED (abstract only)] — [Kogan 2001](https://doi.org/10.1007/s007020170006)
- [FOUNDATIONAL] Donepezil-treated patients showed a smaller 1-year decline in the qEEG ratio (6.5–12 / 2–6 Hz) than untreated historical controls [UNVERIFIED (abstract only)] — [Rodriguez 2002](https://doi.org/10.1159/000063576)
- [FOUNDATIONAL] Donepezil 5 mg for 1 month produced no significant power changes but did change mean alpha and delta frequencies [UNVERIFIED (abstract only)] — [Reeves 2002](https://doi.org/10.1177/155005940203300209)
- [FOUNDATIONAL] Donepezil responders vs non-responders differed in baseline posterior delta and alpha sources (bands δ 2–4, θ 4–8, α1 8–10.5, α2 10.5–13, β1 13–20, β2 20–30 Hz) [UNVERIFIED (abstract only)] — [Babiloni 2006](https://doi.org/10.1016/j.neuroimage.2006.02.015)
- Scopolamine (anticholinergic) increased delta and aperiodic slope and offset, and reduced LZC [UNVERIFIED (abstract only)] — [Chen 2025](https://doi.org/10.1002/hup.70022)
- ds004504 reports no medication information [FT via publisher page] — [Miltiadous 2023](https://doi.org/10.3390/data8060095)

**Vigilance, drowsiness and eyes-closed protocol**
- Babiloni 2021 recording conditions [FT, Panel 1] — [Babiloni 2021](https://doi.org/10.1002/alz.12311):
  1. Eyes closed for 5–15 min or more, probing low vigilance. This condition "also probes the transition to drowsiness and sleep, hence the experimenter ... should not alert the subject in case of sleep". Instructions: sit quietly, relaxed, mind-wandering, eyes closed.
  2. A sequence of 1-min eyes-open/eyes-closed blocks repeated 2–4 times (5–10 min).
  3. 3–5 min eyes closed plus 3–5 min eyes open.
- In the same panel, absolute and relative power "were quite consistent when computed from artifact-free rsEEG data lasting 20 s, 40 s, 60 s to 4 minutes". "Reproducibility of spectral rsEEG measures over sessions was higher in the eyes-closed than -open condition" [FT, Panel 1] — [Babiloni 2021](https://doi.org/10.1002/alz.12311)
- In quiet vigilance, high low-alpha (≈8–10 Hz) amplitude "may reflect low levels of general brain arousal". rsEEG measures probe ascending activating systems and thalamocortical circuits regulating quiet vigilance [FT, Panel 1] — [Babiloni 2021](https://doi.org/10.1002/alz.12311)
- The aperiodic exponent varies with vigilance state, and labelling vigilance changes group results [UNVERIFIED (abstract only)] — [Østergaard 2024](https://doi.org/10.1371/journal.pone.0301406)
- A "vigilance index" built from periodic alpha and beta was reduced in AD and LBD cognitive decline [UNVERIFIED (abstract only)] — [Carpi 2026](https://doi.org/10.1007/s11357-026-02325-5)
- Eyes closed was the recording condition in 109 of 112 rsEEG-AD studies (2010–2018) [FT, Results 3.3] — [Cassani 2018](https://doi.org/10.1155/2018/5174815). All alpha meta-analysis studies were eyes closed [FT] — [Lejko 2020](https://doi.org/10.3233/JAD-200962)
- Counterpoint: the eyes-open state "increases discrimination of MCI and AD" for permutation entropy [UNVERIFIED (abstract only)] — [Şeker 2021](https://doi.org/10.1016/j.cmpb.2021.106116)

**Site and batch effects; reference and volume conduction**
- Pooling 11 sites introduced batch effects in the power spectrum. These were mitigated by reComBat harmonization adjusted for age, sex and diagnosis [UNVERIFIED (abstract only)] — [Jaramillo-Jimenez 2025](https://doi.org/10.1016/j.compbiomed.2025.111080)
- Classic coherence and phase coherence are inflated by common sources and the reference. PLI, wPLI and AEC-c reduce this [UNVERIFIED (abstract only)] — [Stam 2007 (PLI)](https://doi.org/10.1002/hbm.20346); [Vinck 2011](https://doi.org/10.1016/j.neuroimage.2011.01.055); [Briels 2020 (ART)](https://doi.org/10.1186/s13195-020-00632-3)

### Inferences
- For ds004504: AD and CN are similar in age (66.4 vs 67.9) while FTD is slightly younger (63.6); sex distribution differs; MMSE differs between AD and FTD; medication is unknown. Include age and sex as covariates or in sensitivity analyses. Avoid MMSE as a feature, since it is label-leaking.
- Consider a vigilance proxy, for example the alpha/theta or posterior alpha drop across a recording, or epoch-wise exclusion of drowsy segments. At minimum, acknowledge drowsiness as a limitation of long (≈12–14 min) eyes-closed routine EEGs.
- Use subject-wise cross-validation (LOSO or grouped k-fold), because epochs from one subject are highly correlated. This is also flagged in the dataset paper's own LOSO comparison.

### Gaps
- I found no study quantifying how much cholinesterase-inhibitor use alters classification performance.
- No pooled data on sex effects on rsEEG in AD were found.

## Q11. Guidance on band definitions and analysis practice (IFCN 2020; ISTAART 2021; common practice)

### Takeaway
The IFCN 2020 workgroup recommendations (Babiloni et al., Clin Neurophysiol 131:285–307) cover recording, storage, artefact identification, spectral "synchronization" features, linear and nonlinear "connectivity" features, topography, source mapping and statistics. **I could not access the full text, so its exact recommended band edges are UNVERIFIED.** The ISTAART EPIA 2021 panel is open access and was verified in full; it uses delta <4 (1–4) Hz, theta 4–8 (sometimes 4–7) Hz, posterior alpha 8–12 Hz (low alpha ≈8–10, high alpha ≈10–13), low beta ≈12/13–20 Hz, high beta 20–30 Hz and gamma 30–70 Hz. The Babiloni group's standard fixed bands are δ 2–4, θ 4–8, α1 8–10.5, α2 10.5–13, β1 13–20, β2 20–30 Hz. Individually adjusted bands anchored on IAF and the theta/alpha transition frequency (TF) are an established alternative. Band edges vary widely across AD studies, which is itself a source of heterogeneity.

### Cited Findings
- IFCN 2020 scope [UNVERIFIED (abstract only)] — [Babiloni 2020 (IFCN)](https://doi.org/10.1016/j.clinph.2019.06.234):
  - Unanimous recommendations on: "(1) recording of rsEEGs (environmental conditions and instructions to participants; montage of the EEG electrodes; recording settings); (2) digital storage...; (3) computerized visualization ... (identification of artifacts and neuropathological rsEEG waveforms); (4) extraction of 'synchronization' features based on frequency analysis (band-pass filtering and computation of rsEEG amplitude/power density spectrum); (5) extraction of 'connectivity' features ... (linear and nonlinear measures); (6) extraction of 'topographic' features ...; and (7) statistical analysis and neurophysiological interpretation".
  - It updates the 1999 IFCN guidelines (Nuwer et al., 1999).
  - Open controversies listed: "electrode montages and linear vs. nonlinear and electrode vs. source levels of those analyses".
- An open-access copy is reportedly hosted at the Sapienza IRIS repository; I did not access it — [IRIS Sapienza handle 11573/1508293](https://iris.uniroma1.it/handle/11573/1508293)
- ISTAART EPIA 2021 band usage and recommendations [FT, Abstract and Panel 1–2] — [Babiloni 2021](https://doi.org/10.1002/alz.12311):
  - Posterior "dominant" alpha (about 8–12 Hz).
  - Low-frequency alpha (about 8–10 Hz) and high-frequency alpha (about 10–13 Hz).
  - Low-frequency beta (about 12–20 Hz) and high-frequency beta (20–30 Hz).
  - Gamma (30–70 Hz).
  - Delta (1–4 Hz, "< 4 Hz") and theta (4–7 Hz or 4–8 Hz).
  - Beta 13–25 Hz is correlated with cognition in ADD.
  - Consensus statements: "(1) Standardization of instructions to patients, [rsEEG] recording methods, and selection of artifact-free rsEEG periods are needed; (2) power density and 'interrelatedness' rsEEG measures (e.g., directed transfer function, phase lag index, linear lagged connectivity, etc.) at delta, theta, and alpha frequency bands may be use[d] for stratification of AD patients and monitoring".
- [FOUNDATIONAL] Babiloni-group fixed bands (LORETA studies): "delta (2-4 Hz), theta (4-8 Hz), alpha 1 (8-10.5 Hz), alpha 2 (10.5-13 Hz), beta 1 (13-20 Hz), and beta 2 (20-30 Hz)" [UNVERIFIED (abstract only)] — [Babiloni 2006](https://doi.org/10.1016/j.neuroimage.2006.02.015)
- [FOUNDATIONAL] Individually adjusted bands: IAF is the power peak in the extended alpha range (5–14 Hz) plus the theta/alpha transition frequency (TF). Relative power is computed for delta, theta, alpha1, alpha2 and alpha3 "on the basis of the TF and IAF" [UNVERIFIED (abstract only)] — [Moretti 2004](https://doi.org/10.1016/s1388-2457(03)00345-6)
- Typical bands in the 2010–2018 AD literature: δ 0.1–4, θ 4–8, α 8–12, β 12–30, γ >30 Hz [FT, Introduction] — [Cassani 2018](https://doi.org/10.1155/2018/5174815)
- Bandwidth practices across 112 studies: lower cut-off typically 0.1–4 Hz (most often 0.5 Hz, 36 studies); upper cut-off 20–200 Hz (most often 70 Hz, 31 studies; 26–50 Hz in 57 studies) [FT, Results 3.4 and Table] — [Cassani 2018](https://doi.org/10.1155/2018/5174815)
- Alpha band edges vary across AD/MCI studies in the Lejko meta-analysis tables: 8–13, 8–11.5, 8–12.99, and 8–10.5/10.5–13 Hz [FT, Tables] — [Lejko 2020](https://doi.org/10.3233/JAD-200962)
- Other study-specific band sets:
  - Lindau 2003: δ 1.0–3.5, θ 4.0–7.5, α 8.0–11.0, β1 12.0–15.5, β2 16.0–19.5, β3 20.0–23.5 Hz [UNVERIFIED (abstract only)] — [Lindau 2003](https://doi.org/10.1159/000067973)
  - Nishida 2011: δ 1.5–6.0, α1 8.5–10.0, β1 12.5–18.0 Hz [UNVERIFIED (abstract only)] — [Nishida 2011](https://doi.org/10.1016/j.clinph.2011.02.011)
  - Miltiadous 2023 (ds004504): δ 0.5–4, θ 4–8, α 8–13, β 13–25, γ 25–45 Hz; relative power normalized to 0.5–45 Hz; 4-s windows with 50% overlap [FT via publisher page] — [Miltiadous 2023](https://doi.org/10.3390/data8060095)
  - Ghassemkhani 2025: δ 1–4, θ 4–8, α 8–13, β 13–30, γ 30–45 Hz [FT] — [Ghassemkhani 2025](https://doi.org/10.1038/s41514-025-00243-y)
- Analysis cautions:
  - Divergent connectivity results are attributed to measures with "different sensitivity to head volume conduction and common drive effects" [FT] — [Babiloni 2021](https://doi.org/10.1002/alz.12311)
  - Graph-construction choices confound graph metrics [UNVERIFIED (abstract only)] — [Tijms 2013](https://doi.org/10.1016/j.neurobiolaging.2013.02.020)
  - Aperiodic activity confounds band power and should be parameterized [UNVERIFIED (abstract only)] — [Donoghue 2020](https://doi.org/10.1038/s41593-020-00744-x)

### Inferences
- A defensible primary band set for ds004504, which was filtered at 0.5–45 Hz:
  - δ 1–4 Hz (or 2–4 to reduce residual drift and filter roll-off; justify with Babiloni 2006)
  - θ 4–8, α1 8–10.5, α2 10.5–13, β1 13–20, β2 20–30, γ 30–45 Hz
- Total power for relative features: 1–45 Hz (or 0.5–45 Hz to match the dataset baseline).
- Run a sensitivity analysis with IAF-anchored bands (Moretti/Klimesch style), because IAF itself differs between groups. Fixed bands mix frequency shifts with power changes.
- In the paper, cite IFCN 2020 for the general framework (synchronization, connectivity and topography features; artefact control; standardized instructions). Do not attribute specific band edges to IFCN unless the full text is checked.

### Gaps
- **The exact IFCN 2020 band edges and IAF-based definitions remain unverified.** Full text was inaccessible (PMC/ScienceDirect blocked; CORE returned HTML; folia returned 404).
- The exact IAF/TF offsets used by Moretti 2004 (e.g., IAF−4 to IAF−2) are not in the abstract.

## BibTeX (every cited reference)

The PubMed-indexed entries below were generated from NCBI efetch metadata: title, journal, volume, pages, DOI and PMID. Author lists are truncated to 6 names plus "and others". Keys follow firstauthorYEARkeyword. Four entries were added by hand at the top.

```bibtex
@misc{who2026dementia,
  author = {{World Health Organization}},
  title = {{Dementia (Fact sheet)}},
  year = {2026},
  note = {Version dated 26 October 2026; accessed 2026-12-01},
  url = {https://www.who.int/news-room/fact-sheets/detail/dementia}
}

@incollection{lui2024alzheimer,
  author = {Lui, F. and Tsao, J. W.},
  title = {{Alzheimer Disease}},
  booktitle = {StatPearls},
  publisher = {StatPearls Publishing},
  address = {Treasure Island (FL)},
  year = {2024},
  note = {Version dated 2024 Feb 12; NCBI Bookshelf NBK499922; PMID 29763097. Full page not accessible (reCAPTCHA); only the PubMed record was read},
  url = {https://www.ncbi.nlm.nih.gov/books/NBK499922/}
}

@article{miltiadous2023dataset,
  author = {Miltiadous, Andreas and Tzimourta, Katerina D. and Afrantou, Theodora and Ioannidis, Panagiotis and Grigoriadis, Nikolaos and Tsalikakis, Dimitrios G. and others},
  title = {{A Dataset of Scalp EEG Recordings of Alzheimer's Disease, Frontotemporal Dementia and Healthy Subjects from Routine EEG}},
  journal = {Data},
  volume = {8},
  number = {6},
  pages = {95},
  year = {2023},
  doi = {10.3390/data8060095},
  note = {OpenNeuro ds004504, doi:10.18112/openneuro.ds004504.v1.0.2}
}

@misc{dicksonNDeconomic,
  title = {{Economic impacts of introducing diagnostics for mild cognitive impairment Alzheimer's disease patients}},
  note = {UNVERIFIED (secondary): cost figures taken from a search-engine summary. Authors, year and journal not verified; the file name suggests first author Dickson},
  url = {https://discovery-pp.ucl.ac.uk/10080525/11/Dickson_Economic%20impacts%20of%20introducing%20diagnostics%20for%20mild%20cognitive%20impairment%20Alzheimer%27s%20disease%20patients_VoR.pdf}
}

@article{urso2025incidence,
  author = {Urso, Daniele and Giannoni-Luza, Stefano and Brayne, Carol and Ray, Nicolas and Logroscino, Giancarlo},
  title = {{Incidence and Prevalence of Frontotemporal Dementia: A Systematic Review and Meta-Analysis}},
  journal = {JAMA Neurol},
  year = {2025},
  volume = {82},
  pages = {1144--1152},
  doi = {10.1001/jamaneurol.2025.3307},
  pmid = {40920400}
}

@article{wang2026prevalence,
  author = {Wang, Cuicui and Zhang, Yunpeng and Tao, Yichi and Huang, Ying},
  title = {{The prevalence of frontotemporal dementia: a systematic review and meta-analysis}},
  journal = {Neurol Sci},
  year = {2026},
  volume = {47},
  doi = {10.1007/s10072-026-09371-z},
  pmid = {42684472}
}

@article{hogan2016prevalence,
  author = {Hogan, David B and Jetté, Nathalie and Fiest, Kirsten M and Roberts, Jodie I and Pearson, Dawn and Smith, Eric E and others},
  title = {{The Prevalence and Incidence of Frontotemporal Dementia: a Systematic Review}},
  journal = {Can J Neurol Sci},
  year = {2016},
  volume = {43 Suppl 1},
  pages = {S96--S109},
  doi = {10.1017/cjn.2016.25},
  pmid = {27307130}
}

@article{logroscino2023incidence,
  author = {Logroscino, Giancarlo and Piccininni, Marco and Graff, Caroline and Hardiman, Orla and Ludolph, Albert C and Moreno, Fermin and others},
  title = {{Incidence of Syndromes Associated With Frontotemporal Lobar Degeneration in 9 European Countries}},
  journal = {JAMA Neurol},
  year = {2023},
  volume = {80},
  pages = {279--286},
  doi = {10.1001/jamaneurol.2022.5128},
  pmid = {36716024}
}

@article{coylegilchrist2016prevalence,
  author = {Coyle-Gilchrist, Ian T S and Dick, Katrina M and Patterson, Karalyn and Vázquez Rodríquez, Patricia and Wehmann, Eileen and Wilcox, Alicia and others},
  title = {{Prevalence, characteristics, and survival of frontotemporal lobar degeneration syndromes}},
  journal = {Neurology},
  year = {2016},
  volume = {86},
  pages = {1736--43},
  doi = {10.1212/WNL.0000000000002638},
  pmid = {27037234}
}

@article{mendez2007accuracy,
  author = {Mendez, Mario F and Shapira, Jill S and McMurtray, Aaron and Licht, Eliot and Miller, Bruce L},
  title = {{Accuracy of the clinical evaluation for frontotemporal dementia}},
  journal = {Arch Neurol},
  year = {2007},
  volume = {64},
  pages = {830--5},
  doi = {10.1001/archneur.64.6.830},
  pmid = {17562930}
}

@article{ossenkoppele2015behavioural,
  author = {Ossenkoppele, Rik and Pijnenburg, Yolande A L and Perry, David C and Cohn-Sheehy, Brendan I and Scheltens, Nienke M E and Vogel, Jacob W and others},
  title = {{The behavioural/dysexecutive variant of Alzheimer's disease: clinical, neuroimaging and pathological features}},
  journal = {Brain},
  year = {2015},
  volume = {138},
  pages = {2732--49},
  doi = {10.1093/brain/awv191},
  pmid = {26141491}
}

@article{jack2024revised,
  author = {Jack, Clifford R and Andrews, J Scott and Beach, Thomas G and Buracchio, Teresa and Dunn, Billy and Graf, Ana and others},
  title = {{Revised criteria for diagnosis and staging of Alzheimer's disease: Alzheimer's Association Workgroup}},
  journal = {Alzheimers Dement},
  year = {2024},
  volume = {20},
  pages = {5143--5169},
  doi = {10.1002/alz.13859},
  pmid = {38934362}
}

@article{hendriks2021global,
  author = {Hendriks, Stevie and Peetoom, Kirsten and Bakker, Christian and van der Flier, Wiesje M and Papma, Janne M and Koopmans, Raymond and others},
  title = {{Global Prevalence of Young-Onset Dementia: A Systematic Review and Meta-analysis}},
  journal = {JAMA Neurol},
  year = {2021},
  volume = {78},
  pages = {1080--1090},
  doi = {10.1001/jamaneurol.2021.2161},
  pmid = {34279544}
}

@article{bergeron2018prevalence,
  author = {Bergeron, David and Gorno-Tempini, Maria L and Rabinovici, Gil D and Santos-Santos, Miguel A and Seeley, William and Miller, Bruce L and others},
  title = {{Prevalence of amyloid-β pathology in distinct variants of primary progressive aphasia}},
  journal = {Ann Neurol},
  year = {2018},
  volume = {84},
  pages = {729--740},
  doi = {10.1002/ana.25333},
  pmid = {30255971}
}

@article{antonioni2023frontotemporal,
  author = {Antonioni, Annibale and Raho, Emanuela Maria and Lopriore, Piervito and Pace, Antonia Pia and Latino, Raffaela Rita and Assogna, Martina and others},
  title = {{Frontotemporal Dementia, Where Do We Stand? A Narrative Review}},
  journal = {Int J Mol Sci},
  year = {2023},
  volume = {24},
  doi = {10.3390/ijms241411732},
  pmid = {37511491}
}

@article{onyike2013epidemiology,
  author = {Onyike, Chiadi U and Diehl-Schmid, Janine},
  title = {{The epidemiology of frontotemporal dementia}},
  journal = {Int Rev Psychiatry},
  year = {2013},
  volume = {25},
  pages = {130--7},
  doi = {10.3109/09540261.2013.776523},
  pmid = {23611343}
}

@article{rascovsky2011sensitivity,
  author = {Rascovsky, Katya and Hodges, John R and Knopman, David and Mendez, Mario F and Kramer, Joel H and Neuhaus, John and others},
  title = {{Sensitivity of revised diagnostic criteria for the behavioural variant of frontotemporal dementia}},
  journal = {Brain},
  year = {2011},
  volume = {134},
  pages = {2456--77},
  doi = {10.1093/brain/awr179},
  pmid = {21810890}
}

@article{gornotempini2011classification,
  author = {Gorno-Tempini, M L and Hillis, A E and Weintraub, S and Kertesz, A and Mendez, M and Cappa, S F and others},
  title = {{Classification of primary progressive aphasia and its variants}},
  journal = {Neurology},
  year = {2011},
  volume = {76},
  pages = {1006--14},
  doi = {10.1212/WNL.0b013e31821103e6},
  pmid = {21325651}
}

@article{mckhann2011diagnosis,
  author = {McKhann, Guy M and Knopman, David S and Chertkow, Howard and Hyman, Bradley T and Jack, Clifford R and Kawas, Claudia H and others},
  title = {{The diagnosis of dementia due to Alzheimer's disease: recommendations from the National Institute on Aging-Alzheimer's Association workgroups on diagnostic guidelines for Alzheimer's disease}},
  journal = {Alzheimers Dement},
  year = {2011},
  volume = {7},
  pages = {263--9},
  doi = {10.1016/j.jalz.2011.03.005},
  pmid = {21514250}
}

@article{jack2018research,
  author = {Jack, Clifford R and Bennett, David A and Blennow, Kaj and Carrillo, Maria C and Dunn, Billy and Haeberlein, Samantha Budd and others},
  title = {{NIA-AA Research Framework: Toward a biological definition of Alzheimer's disease}},
  journal = {Alzheimers Dement},
  year = {2018},
  volume = {14},
  pages = {535--562},
  doi = {10.1016/j.jalz.2018.02.018},
  pmid = {29653606}
}

@article{sanchez2025sink,
  author = {Sanchez, Luis A and Pandiaraju, Surya and Williams, Autumn O and Daraie, Amir H and Onyike, Chiadi U and Sarma, Sridevi V},
  title = {{Sink-index: a network-based EEG marker for frontotemporal dementia and Alzheimer's disease}},
  journal = {Brain Commun},
  year = {2025},
  volume = {7},
  pages = {fcaf259},
  doi = {10.1093/braincomms/fcaf259},
  pmid = {40661328}
}

@article{babiloni2021measures,
  author = {Babiloni, Claudio and Arakaki, Xianghong and Azami, Hamed and Bennys, Karim and Blinowska, Katarzyna and Bonanni, Laura and others},
  title = {{Measures of resting state EEG rhythms for clinical trials in Alzheimer's disease: Recommendations of an expert panel}},
  journal = {Alzheimers Dement},
  year = {2021},
  volume = {17},
  pages = {1528--1553},
  doi = {10.1002/alz.12311},
  pmid = {33860614}
}

@article{babiloni2020international,
  author = {Babiloni, Claudio and Barry, Robert J and Başar, Erol and Blinowska, Katarzyna J and Cichocki, Andrzej and Drinkenburg, Wilhelmus H I M and others},
  title = {{International Federation of Clinical Neurophysiology (IFCN) - EEG research workgroup: Recommendations on frequency and topographic analysis of resting state EEG rhythms. Part 1: Applications in clinical research studies}},
  journal = {Clin Neurophysiol},
  year = {2020},
  volume = {131},
  pages = {285--307},
  doi = {10.1016/j.clinph.2019.06.234},
  pmid = {31501011}
}

@article{rossini2020early,
  author = {Rossini, P M and Di Iorio, R and Vecchio, F and Anfossi, M and Babiloni, C and Bozzali, M and others},
  title = {{Early diagnosis of Alzheimer's disease: the role of biomarkers including advanced EEG signal analysis. Report from the IFCN-sponsored panel of experts}},
  journal = {Clin Neurophysiol},
  year = {2020},
  volume = {131},
  pages = {1287--1310},
  doi = {10.1016/j.clinph.2020.03.003},
  pmid = {32302946}
}

@article{babiloni2020electrophysiology,
  author = {Babiloni, Claudio and Blinowska, Katarzyna and Bonanni, Laura and Cichocki, Andrej and De Haan, Willem and Del Percio, Claudio and others},
  title = {{What electrophysiology tells us about Alzheimer's disease: a window into the synchronization and connectivity of brain neurons}},
  journal = {Neurobiol Aging},
  year = {2020},
  volume = {85},
  pages = {58--73},
  doi = {10.1016/j.neurobiolaging.2019.09.008},
  pmid = {31739167}
}

@article{jeong2004dynamics,
  author = {Jeong, Jaeseung},
  title = {{EEG dynamics in patients with Alzheimer's disease}},
  journal = {Clin Neurophysiol},
  year = {2004},
  volume = {115},
  pages = {1490--505},
  doi = {10.1016/j.clinph.2004.01.001},
  pmid = {15203050}
}

@article{cassani2018systematic,
  author = {Cassani, Raymundo and Estarellas, Mar and San-Martin, Rodrigo and Fraga, Francisco J and Falk, Tiago H},
  title = {{Systematic Review on Resting-State EEG for Alzheimer's Disease Diagnosis and Progression Assessment}},
  journal = {Dis Markers},
  year = {2018},
  volume = {2018},
  pages = {5174815},
  doi = {10.1155/2018/5174815},
  pmid = {30405860}
}

@article{smailovic2019neurophysiological,
  author = {Smailovic, Una and Jelic, Vesna},
  title = {{Neurophysiological Markers of Alzheimer's Disease: Quantitative EEG Approach}},
  journal = {Neurol Ther},
  year = {2019},
  volume = {8},
  pages = {37--55},
  doi = {10.1007/s40120-019-00169-0},
  pmid = {31833023}
}

@article{lejko2020alpha,
  author = {Lejko, Nena and Larabi, Daouia I and Herrmann, Christoph S and Aleman, André and Ćurčić-Blake, Branislava},
  title = {{Alpha Power and Functional Connectivity in Cognitive Decline: A Systematic Review and Meta-Analysis}},
  journal = {J Alzheimers Dis},
  year = {2020},
  volume = {78},
  pages = {1047--1088},
  doi = {10.3233/JAD-200962},
  pmid = {33185607}
}

@article{alfonsin2026resting,
  author = {Alfonsín, Soraya and Chino, Brenda and de Frutos Lucas, Jaisalmer and Delgado-Losada, María Luisa and Ojeda, Natalia and Maestú, Fernando},
  title = {{Resting-state functional and spectral alterations underlying cognitive decline in biomarker-confirmed Alzheimer's disease: A systematic review}},
  journal = {Neuroimage Clin},
  year = {2026},
  volume = {52},
  pages = {104070},
  doi = {10.1016/j.nicl.2026.104070},
  pmid = {42810101}
}

@article{dekeulenaer2025diagnostic,
  author = {De Keulenaer, Stéphanie and Van Mossevelde, Sara and Van den Bossche, Tobi and Crosiers, David and Cras, Patrick and Ellender, Tommas and others},
  title = {{Diagnostic utility of electrophysiological markers for early and differential diagnosis of Alzheimer's, Frontotemporal, and Lewy Body dementias: A systematic review}},
  journal = {Neurol Sci},
  year = {2025},
  volume = {46},
  pages = {4103--4120},
  doi = {10.1007/s10072-025-08207-6},
  pmid = {40379988}
}

@article{musaeus2018theta,
  author = {Musaeus, Christian Sandøe and Engedal, Knut and Høgh, Peter and Jelic, Vesna and Mørup, Morten and Naik, Mala and others},
  title = {{EEG Theta Power Is an Early Marker of Cognitive Decline in Dementia due to Alzheimer's Disease}},
  journal = {J Alzheimers Dis},
  year = {2018},
  volume = {64},
  pages = {1359--1371},
  doi = {10.3233/JAD-180300},
  pmid = {29991135}
}

@article{moretti2004individual,
  author = {Moretti, Davide V and Babiloni, Claudio and Binetti, Giuliano and Cassetta, Emanuele and Dal Forno, Gloria and Ferreric, Florinda and others},
  title = {{Individual analysis of EEG frequency and band power in mild Alzheimer's disease}},
  journal = {Clin Neurophysiol},
  year = {2004},
  volume = {115},
  pages = {299--308},
  doi = {10.1016/s1388-2457(03)00345-6},
  pmid = {14744569}
}

@article{meghdadi2021resting,
  author = {Meghdadi, Amir H and Stevanović Karić, Marija and McConnell, Marissa and Rupp, Greg and Richard, Christian and Hamilton, Joanne and others},
  title = {{Resting state EEG biomarkers of cognitive decline associated with Alzheimer's disease and mild cognitive impairment}},
  journal = {PLoS One},
  year = {2021},
  volume = {16},
  pages = {e0244180},
  doi = {10.1371/journal.pone.0244180},
  pmid = {33544703}
}

@article{cecchetti2024analysis,
  author = {Cecchetti, Giordano and Agosta, Federica and Canu, Elisa and Basaia, Silvia and Rugarli, Giulia and Curti, Davide G and others},
  title = {{Analysis of individual alpha frequency in a large cohort from a tertiary memory center}},
  journal = {Eur J Neurol},
  year = {2024},
  volume = {31},
  pages = {e16424},
  doi = {10.1111/ene.16424},
  pmid = {39087560}
}

@article{puttaert2021decreased,
  author = {Puttaert, Delphine and Wens, Vincent and Fery, Patrick and Rovai, Antonin and Trotta, Nicola and Coquelet, Nicolas and others},
  title = {{Decreased Alpha Peak Frequency Is Linked to Episodic Memory Impairment in Pathological Aging}},
  journal = {Front Aging Neurosci},
  year = {2021},
  volume = {13},
  pages = {711375},
  doi = {10.3389/fnagi.2021.711375},
  pmid = {34475819}
}

@article{ozbek2021resting,
  author = {Özbek, Yağmur and Fide, Ezgi and Yener, Görsev G},
  title = {{Resting-state EEG alpha/theta power ratio discriminates early-onset Alzheimer's disease from healthy controls}},
  journal = {Clin Neurophysiol},
  year = {2021},
  volume = {132},
  pages = {2019--2031},
  doi = {10.1016/j.clinph.2021.05.012},
  pmid = {34284236}
}

@article{floressandoval2023spectral,
  author = {Flores-Sandoval, Aimee A and Davila-Pérez, Paula and Buss, Stephanie S and Donohoe, Kevin and O'Connor, Margaret and Shafi, Mouhsin M and others},
  title = {{Spectral power ratio as a measure of EEG changes in mild cognitive impairment due to Alzheimer's disease: a case-control study}},
  journal = {Neurobiol Aging},
  year = {2023},
  volume = {130},
  pages = {50--60},
  doi = {10.1016/j.neurobiolaging.2023.05.010},
  pmid = {37459658}
}

@article{schmidt2013index,
  author = {Schmidt, Magali T and Kanda, Paulo A M and Basile, Luis F H and da Silva Lopes, Helder Frederico and Baratho, Regina and Demario, Jose L C and others},
  title = {{Index of alpha/theta ratio of the electroencephalogram: a new marker for Alzheimer's disease}},
  journal = {Front Aging Neurosci},
  year = {2013},
  volume = {5},
  pages = {60},
  doi = {10.3389/fnagi.2013.00060},
  pmid = {24130529}
}

@article{chetty2024biomarkers,
  author = {Chetty, Chowtapalle Anuraag and Bhardwaj, Harsha and Kumar, G Pradeep and Devanand, T and Sekhar, C S Aswin and Aktürk, Tuba and others},
  title = {{EEG biomarkers in Alzheimer's and prodromal Alzheimer's: a comprehensive analysis of spectral and connectivity features}},
  journal = {Alzheimers Res Ther},
  year = {2024},
  volume = {16},
  pages = {236},
  doi = {10.1186/s13195-024-01582-w},
  pmid = {39449097}
}

@article{dauwels2010diagnosis,
  author = {Dauwels, J and Vialatte, F and Cichocki, A},
  title = {{Diagnosis of Alzheimer's disease from EEG signals: where are we standing?}},
  journal = {Curr Alzheimer Res},
  year = {2010},
  volume = {7},
  pages = {487--505},
  doi = {10.2174/156720510792231720},
  pmid = {20455865}
}

@article{smailovic2018quantitative,
  author = {Smailovic, Una and Koenig, Thomas and Kåreholt, Ingemar and Andersson, Thomas and Kramberger, Milica Gregoric and Winblad, Bengt and others},
  title = {{Quantitative EEG power and synchronization correlate with Alzheimer's disease CSF biomarkers}},
  journal = {Neurobiol Aging},
  year = {2018},
  volume = {63},
  pages = {88--95},
  doi = {10.1016/j.neurobiolaging.2017.11.005},
  pmid = {29245058}
}

@article{papaliagkas2025role,
  author = {Papaliagkas, Vasileios},
  title = {{The Role of Quantitative EEG in the Diagnosis of Alzheimer's Disease}},
  journal = {Diagnostics (Basel)},
  year = {2025},
  volume = {15},
  doi = {10.3390/diagnostics15151965},
  pmid = {40804929}
}

@article{jiao2023neural,
  author = {Jiao, Bin and Li, Rihui and Zhou, Hui and Qing, Kunqiang and Liu, Hui and Pan, Hefu and others},
  title = {{Neural biomarker diagnosis and prediction to mild cognitive impairment and Alzheimer's disease using EEG technology}},
  journal = {Alzheimers Res Ther},
  year = {2023},
  volume = {15},
  pages = {32},
  doi = {10.1186/s13195-023-01181-1},
  pmid = {36765411}
}

@article{giustiniani2023functional,
  author = {Giustiniani, Andreina and Danesin, Laura and Bozzetto, Beatrice and Macina, AnnaRita and Benavides-Varela, Silvia and Burgio, Francesca},
  title = {{Functional changes in brain oscillations in dementia: a review}},
  journal = {Rev Neurosci},
  year = {2023},
  volume = {34},
  pages = {25--47},
  doi = {10.1515/revneuro-2022-0010},
  pmid = {35724724}
}

@article{coben1983frequency,
  author = {Coben, L A and Danziger, W L and Berg, L},
  title = {{Frequency analysis of the resting awake EEG in mild senile dementia of Alzheimer type}},
  journal = {Electroencephalogr Clin Neurophysiol},
  year = {1983},
  volume = {55},
  pages = {372--80},
  doi = {10.1016/0013-4694(83)90124-4},
  pmid = {6187529}
}

@article{smits2016electroencephalographic,
  author = {Smits, Fenne Margreeth and Porcaro, Camillo and Cottone, Carlo and Cancelli, Andrea and Rossini, Paolo Maria and Tecchio, Franca},
  title = {{Electroencephalographic Fractal Dimension in Healthy Ageing and Alzheimer's Disease}},
  journal = {PLoS One},
  year = {2016},
  volume = {11},
  pages = {e0149587},
  doi = {10.1371/journal.pone.0149587},
  pmid = {26872349}
}

@article{abasolo2006analysis,
  author = {Abásolo, Daniel and Hornero, Roberto and Gómez, Carlos and García, María and López, Miguel},
  title = {{Analysis of EEG background activity in Alzheimer's disease patients with Lempel-Ziv complexity and central tendency measure}},
  journal = {Med Eng Phys},
  year = {2006},
  volume = {28},
  pages = {315--22},
  doi = {10.1016/j.medengphy.2005.07.004},
  pmid = {16122963}
}

@article{liu2016multiple,
  author = {Liu, Xiaokun and Zhang, Chunlai and Ji, Zheng and Ma, Yi and Shang, Xiaoming and Zhang, Qi and others},
  title = {{Multiple characteristics analysis of Alzheimer's electroencephalogram by power spectral density and Lempel-Ziv complexity}},
  journal = {Cogn Neurodyn},
  year = {2016},
  volume = {10},
  pages = {121--33},
  doi = {10.1007/s11571-015-9367-8},
  pmid = {27066150}
}

@article{nobukawa2019atypical,
  author = {Nobukawa, Sou and Yamanishi, Teruya and Nishimura, Haruhiko and Wada, Yuji and Kikuchi, Mitsuru and Takahashi, Tetsuya},
  title = {{Atypical temporal-scale-specific fractal changes in Alzheimer's disease EEG and their relevance to cognitive decline}},
  journal = {Cogn Neurodyn},
  year = {2019},
  volume = {13},
  pages = {1--11},
  doi = {10.1007/s11571-018-9509-x},
  pmid = {30728867}
}

@article{babiloni2013effects,
  author = {Babiloni, Claudio and Del Percio, Claudio and Bordet, Regis and Bourriez, Jean-Luis and Bentivoglio, Marina and Payoux, Pierre and others},
  title = {{Effects of acetylcholinesterase inhibitors and memantine on resting-state electroencephalographic rhythms in Alzheimer's disease patients}},
  journal = {Clin Neurophysiol},
  year = {2013},
  volume = {124},
  pages = {837--50},
  doi = {10.1016/j.clinph.2012.09.017},
  pmid = {23098644}
}

@article{babiloni2006donepezil,
  author = {Babiloni, Claudio and Cassetta, Emanuele and Dal Forno, Gloria and Del Percio, Claudio and Ferreri, Florinda and Ferri, Raffaele and others},
  title = {{Donepezil effects on sources of cortical rhythms in mild Alzheimer's disease: Responders vs. Non-Responders}},
  journal = {Neuroimage},
  year = {2006},
  volume = {31},
  pages = {1650--65},
  doi = {10.1016/j.neuroimage.2006.02.015},
  pmid = {16600641}
}

@article{chinovilca2022specific,
  author = {Chino-Vilca, Brenda and Rodríguez-Rojo, Inmaculada Concepción and Torres-Simón, Lucía and Cuesta, Pablo and Vendrell, Anna Carnes and Piñol-Ripoll, Gerard and others},
  title = {{Sex specific EEG signatures associated with cerebrospinal fluid biomarkers in mild cognitive impairment}},
  journal = {Clin Neurophysiol},
  year = {2022},
  volume = {142},
  pages = {190--198},
  doi = {10.1016/j.clinph.2022.08.007},
  pmid = {36063668}
}

@article{donoghue2020parameterizing,
  author = {Donoghue, Thomas and Haller, Matar and Peterson, Erik J and Varma, Paroma and Sebastian, Priyadarshini and Gao, Richard and others},
  title = {{Parameterizing neural power spectra into periodic and aperiodic components}},
  journal = {Nat Neurosci},
  year = {2020},
  volume = {23},
  pages = {1655--1665},
  doi = {10.1038/s41593-020-00744-x},
  pmid = {33230329}
}

@article{voytek2015related,
  author = {Voytek, Bradley and Kramer, Mark A and Case, John and Lepage, Kyle Q and Tempesta, Zechari R and Knight, Robert T and others},
  title = {{Age-Related Changes in 1/f Neural Electrophysiological Noise}},
  journal = {J Neurosci},
  year = {2015},
  volume = {35},
  pages = {13257--65},
  doi = {10.1523/JNEUROSCI.2332-14.2015},
  pmid = {26400953}
}

@article{gao2017inferring,
  author = {Gao, Richard and Peterson, Erik J and Voytek, Bradley},
  title = {{Inferring synaptic excitation/inhibition balance from field potentials}},
  journal = {Neuroimage},
  year = {2017},
  volume = {158},
  pages = {70--78},
  doi = {10.1016/j.neuroimage.2017.06.078},
  pmid = {28676297}
}

@article{jaramillojimenez2025characterizing,
  author = {Jaramillo-Jimenez, Alberto and Mantilla-Ramos, Yorguin-Jose and Tovar-Rios, Diego A and Lopera, Francisco and Aguillón, David and Ochoa-Gomez, John Fredy and others},
  title = {{Characterizing resting-state EEG oscillatory and aperiodic activity in neurodegenerative diseases: A multicentric study}},
  journal = {Comput Biol Med},
  year = {2025},
  volume = {197},
  pages = {111080},
  doi = {10.1016/j.compbiomed.2025.111080},
  pmid = {40967145}
}

@article{vannifterick2023resting,
  author = {van Nifterick, Anne M and Mulder, Danique and Duineveld, Denise J and Diachenko, Marina and Scheltens, Philip and Stam, Cornelis J and others},
  title = {{Resting-state oscillations reveal disturbed excitation-inhibition ratio in Alzheimer's disease patients}},
  journal = {Sci Rep},
  year = {2023},
  volume = {13},
  pages = {7419},
  doi = {10.1038/s41598-023-33973-8},
  pmid = {37150756}
}

@article{wang2024effect,
  author = {Wang, Zhuyong and Liu, Anyang and Yu, Jianshen and Wang, Pengfei and Bi, Yuewei and Xue, Sha and others},
  title = {{The effect of aperiodic components in distinguishing Alzheimer's disease from frontotemporal dementia}},
  journal = {Geroscience},
  year = {2024},
  volume = {46},
  pages = {751--768},
  doi = {10.1007/s11357-023-01041-8},
  pmid = {38110590}
}

@article{kopcanova2024resting,
  author = {Kopčanová, Martina and Tait, Luke and Donoghue, Thomas and Stothart, George and Smith, Laura and Flores-Sandoval, Aimee Arely and others},
  title = {{Resting-state EEG signatures of Alzheimer's disease are driven by periodic but not aperiodic changes}},
  journal = {Neurobiol Dis},
  year = {2024},
  volume = {190},
  pages = {106380},
  doi = {10.1016/j.nbd.2023.106380},
  pmid = {38114048}
}

@article{mlinaric2026early,
  author = {Mlinarič, Tjaša and Spruyt, Laure and Khachatryan, Elvira and Wittevrongel, Benjamin and Reinartz, Mariska and Van Laere, Koen and others},
  title = {{Early aperiodic EEG changes in preclinical and prodromal Alzheimer's disease}},
  journal = {Alzheimers Res Ther},
  year = {2026},
  volume = {18},
  pages = {28},
  doi = {10.1186/s13195-026-01953-5},
  pmid = {41501948}
}

@article{azami2023beta,
  author = {Azami, Hamed and Zrenner, Christoph and Brooks, Heather and Zomorrodi, Reza and Blumberger, Daniel M and Fischer, Corinne E and others},
  title = {{Beta to theta power ratio in EEG periodic components as a potential biomarker in mild cognitive impairment and Alzheimer's dementia}},
  journal = {Alzheimers Res Ther},
  year = {2023},
  volume = {15},
  pages = {133},
  doi = {10.1186/s13195-023-01280-z},
  pmid = {37550778}
}

@article{zhang2026decoding,
  author = {Zhang, Mingyang and Liu, Xia and Ren, Yanan and Li, Lixuan and Wang, Ruoyu and Sun, Lihui and others},
  title = {{Decoding alzheimer's: The role of EEG rhythms and aperiodic components in cognitive decline}},
  journal = {Clin Neurophysiol},
  year = {2026},
  volume = {181},
  pages = {2111437},
  doi = {10.1016/j.clinph.2025.2111437},
  pmid = {41270541}
}

@article{warren2025resting,
  author = {Warren, Teresa S and Shende, Shraddha A and Ashrafi, Jaya and Clements, Grace M and Mudar, Raksha A},
  title = {{Resting-State EEG Power and Aperiodic Activity in Individuals with Mild Cognitive Impairment and Cognitively Healthy Controls}},
  journal = {Brain Sci},
  year = {2025},
  volume = {15},
  doi = {10.3390/brainsci15121305},
  pmid = {41440101}
}

@article{merkin2023related,
  author = {Merkin, Ashley and Sghirripa, Sabrina and Graetz, Lynton and Smith, Ashleigh E and Hordacre, Brenton and Harris, Richard and others},
  title = {{Do age-related differences in aperiodic neural activity explain differences in resting EEG alpha?}},
  journal = {Neurobiol Aging},
  year = {2023},
  volume = {121},
  pages = {78--87},
  doi = {10.1016/j.neurobiolaging.2022.09.003},
  pmid = {36379095}
}

@article{ostergaard2024aperiodic,
  author = {Østergaard, Freja Gam and Penninx, Brenda W J H and Das, Neetha and Arango, Celso and van der Wee, Nic and Winter-van Rossum, Inge and others},
  title = {{The aperiodic exponent of neural activity varies with vigilance state in mice and men}},
  journal = {PLoS One},
  year = {2024},
  volume = {19},
  pages = {e0301406},
  doi = {10.1371/journal.pone.0301406},
  pmid = {39121107}
}

@article{carpi2026abnormal,
  author = {Carpi, Matteo and Afragola, Antonio Pio and De Bartolo, Mina and Lopez, Susanna and Bölükbaş, Burcu and Del Percio, Claudio and others},
  title = {{Abnormal periodic and aperiodic resting-state electroencephalographic markers in Lewy body and Alzheimer's diseases with cognitive decline}},
  journal = {Geroscience},
  year = {2026},
  doi = {10.1007/s11357-026-02325-5},
  pmid = {42168727}
}

@article{chen2025scopolamines,
  author = {Chen, Joseph C C and Sumner, Rachael L and Thorstensen, Eric B and Hannam, Jacqueline A and Hoeh, Nicholas and Ayeni, Hafis Adetokunbo and others},
  title = {{Scopolamine's Anticholinergic Effects on EEG Spectral, Aperiodic, Complexity, Microstates, and Heart Rate Variability}},
  journal = {Hum Psychopharmacol},
  year = {2025},
  volume = {40},
  pages = {e70022},
  doi = {10.1002/hup.70022},
  pmid = {41122044}
}

@article{burelo2024advanced,
  author = {Burelo, Masha and Bray, Jack and Gulka, Olga and Firbank, Michael and Taylor, John-Paul and Platt, Bettina},
  title = {{Advanced qEEG analyses discriminate between dementia subtypes}},
  journal = {J Neurosci Methods},
  year = {2024},
  volume = {409},
  pages = {110195},
  doi = {10.1016/j.jneumeth.2024.110195},
  pmid = {38889843}
}

@article{abasolo2006entropy,
  author = {Abásolo, D and Hornero, R and Espino, P and Alvarez, D and Poza, J},
  title = {{Entropy analysis of the EEG background activity in Alzheimer's disease patients}},
  journal = {Physiol Meas},
  year = {2006},
  volume = {27},
  pages = {241--53},
  doi = {10.1088/0967-3334/27/3/003},
  pmid = {16462011}
}

@article{escudero2006analysis,
  author = {Escudero, J and Abásolo, D and Hornero, R and Espino, P and López, M},
  title = {{Analysis of electroencephalograms in Alzheimer's disease patients with multiscale entropy}},
  journal = {Physiol Meas},
  year = {2006},
  volume = {27},
  pages = {1091--106},
  doi = {10.1088/0967-3334/27/11/004},
  pmid = {17028404}
}

@article{hornero2009nonlinear,
  author = {Hornero, Roberto and Abásolo, Daniel and Escudero, Javier and Gómez, Carlos},
  title = {{Nonlinear analysis of electroencephalogram and magnetoencephalogram recordings in patients with Alzheimer's disease}},
  journal = {Philos Trans A Math Phys Eng Sci},
  year = {2009},
  volume = {367},
  pages = {317--36},
  doi = {10.1098/rsta.2008.0197},
  pmid = {18940776}
}

@article{sun2020complexity,
  author = {Sun, Jie and Wang, Bin and Niu, Yan and Tan, Yuan and Fan, Chanjuan and Zhang, Nan and others},
  title = {{Complexity Analysis of EEG, MEG, and fMRI in Mild Cognitive Impairment and Alzheimer's Disease: A Review}},
  journal = {Entropy (Basel)},
  year = {2020},
  volume = {22},
  doi = {10.3390/e22020239},
  pmid = {33286013}
}

@article{maturanacandelas2019characterization,
  author = {Maturana-Candelas, Aarón and Gómez, Carlos and Poza, Jesús and Pinto, Nadia and Hornero, Roberto},
  title = {{EEG Characterization of the Alzheimer's Disease Continuum by Means of Multiscale Entropies}},
  journal = {Entropy (Basel)},
  year = {2019},
  volume = {21},
  doi = {10.3390/e21060544},
  pmid = {33267258}
}

@article{simons2015classification,
  author = {Simons, Samantha and Abasolo, Daniel and Escudero, Javier},
  title = {{Classification of Alzheimer's disease from quadratic sample entropy of electroencephalogram}},
  journal = {Healthc Technol Lett},
  year = {2015},
  volume = {2},
  pages = {70--3},
  doi = {10.1049/htl.2014.0106},
  pmid = {26609408}
}

@article{seker2021complexity,
  author = {Şeker, Mesut and Özbek, Yağmur and Yener, Görsev and Özerdem, Mehmet Siraç},
  title = {{Complexity of EEG Dynamics for Early Diagnosis of Alzheimer's Disease Using Permutation Entropy Neuromarker}},
  journal = {Comput Methods Programs Biomed},
  year = {2021},
  volume = {206},
  pages = {106116},
  doi = {10.1016/j.cmpb.2021.106116},
  pmid = {33957376}
}

@article{ahmadieh2022assessing,
  author = {Ahmadieh, Hajar and Ghassemi, Farnaz},
  title = {{Assessing the Effects of Alzheimer Disease on EEG Signals Using the Entropy Measure: A Meta-analysis}},
  journal = {Basic Clin Neurosci},
  year = {2022},
  volume = {13},
  pages = {153--164},
  doi = {10.32598/bcn.2021.1144.3},
  pmid = {36425952}
}

@article{cacciotti2024entropy,
  author = {Cacciotti, Alessia and Pappalettera, Chiara and Miraglia, Francesca and Rossini, Paolo Maria and Vecchio, Fabrizio},
  title = {{EEG entropy insights in the context of physiological aging and Alzheimer's and Parkinson's diseases: a comprehensive review}},
  journal = {Geroscience},
  year = {2024},
  volume = {46},
  pages = {5537--5557},
  doi = {10.1007/s11357-024-01185-1},
  pmid = {38776044}
}

@article{zandbagleh2024beta,
  author = {Zandbagleh, Ahmad and Miltiadous, Andreas and Sanei, Saeid and Azami, Hamed},
  title = {{Beta-to-Theta Entropy Ratio of EEG in Aging, Frontotemporal Dementia, and Alzheimer's Dementia}},
  journal = {Am J Geriatr Psychiatry},
  year = {2024},
  volume = {32},
  pages = {1361--1382},
  doi = {10.1016/j.jagp.2024.06.009},
  pmid = {39004533}
}

@article{ghassemkhani2025evaluating,
  author = {Ghassemkhani, Kassra and Saroka, Kevin S and Dotta, Blake T},
  title = {{Evaluating EEG complexity and spectral signatures in Alzheimer's disease and frontotemporal dementia: evidence for rostrocaudal asymmetry}},
  journal = {NPJ Aging},
  year = {2025},
  volume = {11},
  pages = {50},
  doi = {10.1038/s41514-025-00243-y},
  pmid = {40490479}
}

@article{schwerin2025features,
  author = {Schwerin, Stefan and Dragovic, Srdjan Z and Ostertag, Julian and Nguyen, Duy-Minh and Schneider, Gerhard and Kreuzer, Matthias},
  title = {{EEG features associated with Alzheimer's disease and Frontotemporal dementia are not reflected by processed indices used in anesthesia monitoring}},
  journal = {J Clin Monit Comput},
  year = {2025},
  volume = {39},
  pages = {681--696},
  doi = {10.1007/s10877-025-01294-y},
  pmid = {40259140}
}

@article{stam2007small,
  author = {Stam, C J and Jones, B F and Nolte, G and Breakspear, M and Scheltens, Ph},
  title = {{Small-world networks and functional connectivity in Alzheimer's disease}},
  journal = {Cereb Cortex},
  year = {2007},
  volume = {17},
  pages = {92--9},
  doi = {10.1093/cercor/bhj127},
  pmid = {16452642}
}

@article{stam2007phase,
  author = {Stam, Cornelis J and Nolte, Guido and Daffertshofer, Andreas},
  title = {{Phase lag index: assessment of functional connectivity from multi channel EEG and MEG with diminished bias from common sources}},
  journal = {Hum Brain Mapp},
  year = {2007},
  volume = {28},
  pages = {1178--93},
  doi = {10.1002/hbm.20346},
  pmid = {17266107}
}

@article{vinck2011improved,
  author = {Vinck, Martin and Oostenveld, Robert and van Wingerden, Marijn and Battaglia, Franscesco and Pennartz, Cyriel M A},
  title = {{An improved index of phase-synchronization for electrophysiological data in the presence of volume-conduction, noise and sample-size bias}},
  journal = {Neuroimage},
  year = {2011},
  volume = {55},
  pages = {1548--65},
  doi = {10.1016/j.neuroimage.2011.01.055},
  pmid = {21276857}
}

@article{briels2020pursuit,
  author = {Briels, C T and Stam, C J and Scheltens, P and Bruins, S and Lues, I and Gouw, A A},
  title = {{In pursuit of a sensitive EEG functional connectivity outcome measure for clinical trials in Alzheimer's disease}},
  journal = {Clin Neurophysiol},
  year = {2020},
  volume = {131},
  pages = {88--95},
  doi = {10.1016/j.clinph.2019.09.014},
  pmid = {31759193}
}

@article{briels2020reproducibility,
  author = {Briels, Casper T and Schoonhoven, Deborah N and Stam, Cornelis J and de Waal, Hanneke and Scheltens, Philip and Gouw, Alida A},
  title = {{Reproducibility of EEG functional connectivity in Alzheimer's disease}},
  journal = {Alzheimers Res Ther},
  year = {2020},
  volume = {12},
  pages = {68},
  doi = {10.1186/s13195-020-00632-3},
  pmid = {32493476}
}

@article{engels2015declining,
  author = {Engels, Marjolein M A and Stam, Cornelis J and van der Flier, Wiesje M and Scheltens, Philip and de Waal, Hanneke and van Straaten, Elisabeth C W},
  title = {{Declining functional connectivity and changing hub locations in Alzheimer's disease: an EEG study}},
  journal = {BMC Neurol},
  year = {2015},
  volume = {15},
  pages = {145},
  doi = {10.1186/s12883-015-0400-7},
  pmid = {26289045}
}

@article{tijms2013alzheimers,
  author = {Tijms, Betty M and Wink, Alle Meije and de Haan, Willem and van der Flier, Wiesje M and Stam, Cornelis J and Scheltens, Philip and others},
  title = {{Alzheimer's disease: connecting findings from graph theoretical studies of brain networks}},
  journal = {Neurobiol Aging},
  year = {2013},
  volume = {34},
  pages = {2023--36},
  doi = {10.1016/j.neurobiolaging.2013.02.020},
  pmid = {23541878}
}

@article{buzi2023functional,
  author = {Buzi, Giulia and Fornari, Chiara and Perinelli, Alessio and Mazza, Veronica},
  title = {{Functional connectivity changes in mild cognitive impairment: A meta-analysis of M/EEG studies}},
  journal = {Clin Neurophysiol},
  year = {2023},
  volume = {156},
  pages = {183--195},
  doi = {10.1016/j.clinph.2023.10.011},
  pmid = {37967512}
}

@article{fischer2023systematic,
  author = {Fischer, Michael Hén Forbord and Zibrandtsen, Ivan Chrilles and Høgh, Peter and Musaeus, Christian Sandøe},
  title = {{Systematic Review of EEG Coherence in Alzheimer's Disease}},
  journal = {J Alzheimers Dis},
  year = {2023},
  volume = {91},
  pages = {1261--1272},
  doi = {10.3233/JAD-220508},
  pmid = {36641665}
}

@article{miraglia2022brain,
  author = {Miraglia, Francesca and Vecchio, Fabrizio and Pappalettera, Chiara and Nucci, Lorenzo and Cotelli, Maria and Judica, Elda and others},
  title = {{Brain Connectivity and Graph Theory Analysis in Alzheimer's and Parkinson's Disease: The Contribution of Electrophysiological Techniques}},
  journal = {Brain Sci},
  year = {2022},
  volume = {12},
  doi = {10.3390/brainsci12030402},
  pmid = {35326358}
}

@article{wu2024changes,
  author = {Wu, Shijing and Zhan, Ping and Wang, Guojing and Yu, Xiaohua and Liu, Hongyun and Wang, Weidong},
  title = {{Changes of brain functional network in Alzheimer's disease and frontotemporal dementia: a graph-theoretic analysis}},
  journal = {BMC Neurosci},
  year = {2024},
  volume = {25},
  pages = {30},
  doi = {10.1186/s12868-024-00877-w},
  pmid = {38965489}
}

@article{lindau2003quantitative,
  author = {Lindau, M and Jelic, V and Johansson, S-E and Andersen, C and Wahlund, L-O and Almkvist, O},
  title = {{Quantitative EEG abnormalities and cognitive dysfunctions in frontotemporal dementia and Alzheimer's disease}},
  journal = {Dement Geriatr Cogn Disord},
  year = {2003},
  volume = {15},
  pages = {106--14},
  doi = {10.1159/000067973},
  pmid = {12566600}
}

@article{nishida2011differences,
  author = {Nishida, K and Yoshimura, M and Isotani, T and Yoshida, T and Kitaura, Y and Saito, A and others},
  title = {{Differences in quantitative EEG between frontotemporal dementia and Alzheimer's disease as revealed by LORETA}},
  journal = {Clin Neurophysiol},
  year = {2011},
  volume = {122},
  pages = {1718--25},
  doi = {10.1016/j.clinph.2011.02.011},
  pmid = {21396882}
}

@article{caso2012quantitative,
  author = {Caso, Francesca and Cursi, Marco and Magnani, Giuseppe and Fanelli, Giovanna and Falautano, Monica and Comi, Giancarlo and others},
  title = {{Quantitative EEG and LORETA: valuable tools in discerning FTD from AD?}},
  journal = {Neurobiol Aging},
  year = {2012},
  volume = {33},
  pages = {2343--56},
  doi = {10.1016/j.neurobiolaging.2011.12.011},
  pmid = {22244088}
}

@article{pijnenburg2008investigation,
  author = {Pijnenburg, Yolande A L and Strijers, Rob L M and Made, Yolande Vd and van der Flier, Wiesje M and Scheltens, Philip and Stam, Cornelis J},
  title = {{Investigation of resting-state EEG functional connectivity in frontotemporal lobar degeneration}},
  journal = {Clin Neurophysiol},
  year = {2008},
  volume = {119},
  pages = {1732--1738},
  doi = {10.1016/j.clinph.2008.02.024},
  pmid = {18490193}
}

@article{yu2016different,
  author = {Yu, Meichen and Gouw, Alida A and Hillebrand, Arjan and Tijms, Betty M and Stam, Cornelis Jan and van Straaten, Elisabeth C W and others},
  title = {{Different functional connectivity and network topology in behavioral variant of frontotemporal dementia and Alzheimer's disease: an EEG study}},
  journal = {Neurobiol Aging},
  year = {2016},
  volume = {42},
  pages = {150--62},
  doi = {10.1016/j.neurobiolaging.2016.03.018},
  pmid = {27143432}
}

@article{nardone2018usefulness,
  author = {Nardone, Raffaele and Sebastianelli, Luca and Versace, Viviana and Saltuari, Leopold and Lochner, Piergiorgio and Frey, Vanessa and others},
  title = {{Usefulness of EEG Techniques in Distinguishing Frontotemporal Dementia from Alzheimer's Disease and Other Dementias}},
  journal = {Dis Markers},
  year = {2018},
  volume = {2018},
  pages = {6581490},
  doi = {10.1155/2018/6581490},
  pmid = {30254710}
}

@article{miltiadous2021alzheimers,
  author = {Miltiadous, Andreas and Tzimourta, Katerina D and Giannakeas, Nikolaos and Tsipouras, Markos G and Afrantou, Theodora and Ioannidis, Panagiotis and others},
  title = {{Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification Method of EEG Signals and a Comparison of Validation Methods}},
  journal = {Diagnostics (Basel)},
  year = {2021},
  volume = {11},
  doi = {10.3390/diagnostics11081437},
  pmid = {34441371}
}

@article{goossens2017dominant,
  author = {Goossens, Joery and Laton, Jorne and Van Schependom, Jeroen and Gielen, Jeroen and Struyfs, Hanne and Van Mossevelde, Sara and others},
  title = {{EEG Dominant Frequency Peak Differentiates Between Alzheimer's Disease and Frontotemporal Lobar Degeneration}},
  journal = {J Alzheimers Dis},
  year = {2017},
  volume = {55},
  pages = {53--58},
  doi = {10.3233/JAD-160188},
  pmid = {27636837}
}

@article{zikereya2024different,
  author = {Zikereya, Talifu and Lin, Yuchen and Zhang, Zhizhen and Taguas, Ignacio and Shi, Kaixuan and Han, Chuanliang},
  title = {{Different oscillatory mechanisms of dementia-related diseases with cognitive impairment in closed-eye state}},
  journal = {Neuroimage},
  year = {2024},
  volume = {304},
  pages = {120945},
  doi = {10.1016/j.neuroimage.2024.120945},
  pmid = {39586346}
}

@article{pan2026spectral,
  author = {Pan, Yue and Zhu, Li and Wang, Zi-Liang},
  title = {{EEG spectral power differences in Alzheimer's disease and frontotemporal dementia}},
  journal = {Int J Neurosci},
  year = {2026},
  volume = {136},
  pages = {538--546},
  doi = {10.1080/00207454.2025.2591129},
  pmid = {41246936}
}

@article{iqbal2026quantitative,
  author = {Iqbal, Shahid and Nisar, Humaira and Yeap, Kim Ho},
  title = {{Quantitative EEG signatures of power and functional connectivity alterations in Alzheimer's disease and frontotemporal dementia}},
  journal = {Sci Rep},
  year = {2026},
  volume = {16},
  doi = {10.1038/s41598-026-42452-9},
  pmid = {41786925}
}

@article{rostamikia2024based,
  author = {Rostamikia, Mehran and Sarbaz, Yashar and Makouei, Somaye},
  title = {{EEG-based classification of Alzheimer's disease and frontotemporal dementia: a comprehensive analysis of discriminative features}},
  journal = {Cogn Neurodyn},
  year = {2024},
  volume = {18},
  pages = {3447--3462},
  doi = {10.1007/s11571-024-10152-7},
  pmid = {39712091}
}

@article{mlinaric2026based,
  author = {Mlinarič, Tjaša and Van Den Kerchove, Arne and Barinaga, Zoe I and Van Hulle, Marc M},
  title = {{EEG-based classification of alzheimer's disease and frontotemporal dementia using functional connectivity}},
  journal = {Sci Rep},
  year = {2026},
  volume = {16},
  pages = {4903},
  doi = {10.1038/s41598-026-35316-9},
  pmid = {41513739}
}

@article{olgun2024quantitative,
  author = {Olğun, Yeşim and Aksoy Poyraz, Cana and Bozluolçay, Melda and Poyraz, Burç Çağrı},
  title = {{Quantitative EEG in the Differential Diagnosis of Dementia Subtypes}},
  journal = {J Geriatr Psychiatry Neurol},
  year = {2024},
  volume = {37},
  pages = {368--378},
  doi = {10.1177/08919887241227410},
  pmid = {38217438}
}

@article{franciotti2022cortical,
  author = {Franciotti, Raffaella and Moretti, Davide V and Benussi, Alberto and Ferri, Laura and Russo, Mirella and Carrarini, Claudia and others},
  title = {{Cortical network modularity changes along the course of frontotemporal and Alzheimer's dementing diseases}},
  journal = {Neurobiol Aging},
  year = {2022},
  volume = {110},
  pages = {37--46},
  doi = {10.1016/j.neurobiolaging.2021.10.016},
  pmid = {34847523}
}

@article{benussi2026network,
  author = {Benussi, Alberto and Cantoni, Valentina and Palacino, Federica and Altomare, Daniele and Moretti, Davide Vito and Manganotti, Paolo and others},
  title = {{EEG network reorganization across Alzheimer's disease, frontotemporal dementia, and dementia with Lewy bodies}},
  journal = {Alzheimers Dement (Amst)},
  year = {2026},
  volume = {18},
  pages = {e70275},
  doi = {10.1002/dad2.70275},
  pmid = {41700307}
}

@article{brown2023electroencephalography,
  author = {Brown, Casey W and Chen, Huei-Yang and Panegyres, Peter K},
  title = {{Electroencephalography in young onset dementia}},
  journal = {BMC Neurol},
  year = {2023},
  volume = {23},
  pages = {202},
  doi = {10.1186/s12883-023-03248-w},
  pmid = {37221470}
}

@article{cecchetti2024correlates,
  author = {Cecchetti, Giordano and Basaia, Silvia and Canu, Elisa and Cividini, Camilla and Cursi, Marco and Caso, Francesca and others},
  title = {{EEG Correlates in the 3 Variants of Primary Progressive Aphasia}},
  journal = {Neurology},
  year = {2024},
  volume = {102},
  pages = {e207993},
  doi = {10.1212/WNL.0000000000207993},
  pmid = {38165298}
}

@article{kogan2001changes,
  author = {Kogan, E A and Korczyn, A D and Virchovsky, R G and Klimovizky SSh and Treves, T A and Neufeld, M Y},
  title = {{EEG changes during long-term treatment with donepezil in Alzheimer's disease patients}},
  journal = {J Neural Transm (Vienna)},
  year = {2001},
  volume = {108},
  pages = {1167--73},
  doi = {10.1007/s007020170006},
  pmid = {11725819}
}

@article{adler2001short,
  author = {Adler, G and Brassen, S},
  title = {{Short-term rivastigmine treatment reduces EEG slow-wave power in Alzheimer patients}},
  journal = {Neuropsychobiology},
  year = {2001},
  volume = {43},
  pages = {273--6},
  doi = {10.1159/000054902},
  pmid = {11340368}
}

@article{rodriguez2002quantitative,
  author = {Rodriguez, Guido and Vitali, Paolo and De Leo, Caterina and De Carli, Fabrizio and Girtler, Nicola and Nobili, Flavio},
  title = {{Quantitative EEG changes in Alzheimer patients during long-term donepezil therapy}},
  journal = {Neuropsychobiology},
  year = {2002},
  volume = {46},
  pages = {49--56},
  doi = {10.1159/000063576},
  pmid = {12207147}
}

@article{gianotti2008rivastigmine,
  author = {Gianotti, Lorena R R and Künig, Gabriella and Faber, Pascal L and Lehmann, Dietrich and Pascual-Marqui, Roberto D and Kochi, Kieko and others},
  title = {{Rivastigmine effects on EEG spectra and three-dimensional LORETA functional imaging in Alzheimer's disease}},
  journal = {Psychopharmacology (Berl)},
  year = {2008},
  volume = {198},
  pages = {323--32},
  doi = {10.1007/s00213-008-1111-1},
  pmid = {18446328}
}

@article{reeves2002effects,
  author = {Reeves, Roy R and Struve, Frederick A and Patrick, Gloria},
  title = {{The effects of donepezil on quantitative EEG in patients with Alzheimer's disease}},
  journal = {Clin Electroencephalogr},
  year = {2002},
  volume = {33},
  pages = {93--6},
  doi = {10.1177/155005940203300209},
  pmid = {12025738}
}

@article{trondle2023decomposing,
  author = {Tröndle, Marius and Popov, Tzvetan and Pedroni, Andreas and Pfeiffer, Christian and Barańczuk-Turska, Zofia and Langer, Nicolas},
  title = {{Decomposing age effects in EEG alpha power}},
  journal = {Cortex},
  year = {2023},
  volume = {161},
  pages = {116--144},
  doi = {10.1016/j.cortex.2023.02.002},
  pmid = {36933455}
}

@article{park2025related,
  author = {Park, Jinhan and Ho, Rachel L M and Wang, Wei-En and Chiu, Shannon Y and Shin, Young Seon and Coombes, Stephen A},
  title = {{Age-related changes in neural oscillations vary as a function of brain region and frequency band}},
  journal = {Front Aging Neurosci},
  year = {2025},
  volume = {17},
  pages = {1488811},
  doi = {10.3389/fnagi.2025.1488811},
  pmid = {40040743}
}

@article{montemurro2024aperiodic,
  author = {Montemurro, Sonia and Borek, Daniel and Marinazzo, Daniele and Zago, Sara and Masina, Fabio and Napoli, Ettore and others},
  title = {{Aperiodic component of EEG power spectrum and cognitive performance are modulated by education in aging}},
  journal = {Sci Rep},
  year = {2024},
  volume = {14},
  pages = {15111},
  doi = {10.1038/s41598-024-66049-2},
  pmid = {38956186}
}
```

## Implications for feature design

Strength flags:
- **[STRONG]**: replicated in reviews or meta-analyses and in multicentre cohorts.
- **[MODERATE]**: consistent but small or heterogeneous studies, or a single good cohort.
- **[WEAK/EXPLORATORY]**: a single study, mixed direction, or no disease-specific evidence.

Defaults assume ds004504: eyes closed, 19 channels, 500 Hz, derivatives already filtered 0.5–45 Hz. Use Welch PSD with 4-s Hann windows and 50% overlap. Regions of interest (ROIs):
- frontal: Fp1, Fp2, F3, F4, F7, F8, Fz
- central: C3, C4, Cz
- temporal: T3, T4, T5, T6
- parietal: P3, P4, Pz
- occipital: O1, O2

1. **Relative band power [STRONG].**
   - Bands: δ 1–4 Hz (2–4 Hz as a sensitivity variant), θ 4–8, α1 8–10.5, α2 10.5–13, β1 13–20, β2 20–30, γ 30–45 Hz. Gamma is WEAK and edge-limited by the 45 Hz filter.
   - Normalize by total power over 1–45 Hz. Compute per channel and per ROI. Add log10 absolute power as a secondary set.
   - Expected AD vs CN: δ and θ up (global, temporo-parietal); α2 and β1 down (posterior).
   - Expected FTD: alpha and beta reduced frontally and centrally, with milder slowing ([Babiloni 2021](https://doi.org/10.1002/alz.12311); [Lejko 2020](https://doi.org/10.3233/JAD-200962); [Caso 2012](https://doi.org/10.1016/j.neurobiolaging.2011.12.011); [Pan 2026](https://doi.org/10.1080/00207454.2025.2591129)).
2. **Slowing ratios [STRONG].**
   - TAR = θ(4–8)/α(8–13).
   - Slowing index = (δ+θ)(1–8)/(α+β)(8–30), or its inverse, the spectral power ratio.
   - θ/β = (4–8)/(13–30).
   - Compute frontal and posterior ROIs separately. Expected: TAR and slowing index higher in AD, and higher in AD than FTD ([Meghdadi 2021](https://doi.org/10.1371/journal.pone.0244180); [Kopčanová 2024](https://doi.org/10.1016/j.nbd.2023.106380); [Schwerin 2025](https://doi.org/10.1007/s10877-025-01294-y)).
3. **Peak/individual alpha frequency [STRONG for AD vs CN; MODERATE for AD vs FTD].**
   - IAF = PSD peak (and centre of gravity) in 5–14 Hz at posterior channels (P3, P4, Pz, O1, O2), or the specparam alpha centre frequency.
   - Add the 19-channel mean dominant-peak frequency ("maxpeak") over 4–15 Hz, and the theta/alpha transition frequency.
   - Expected: lower in AD than FTD and CN ([Cecchetti 2024](https://doi.org/10.1111/ene.16424); [Goossens 2017](https://doi.org/10.3233/JAD-160188); [Moretti 2004](https://doi.org/10.1016/s1388-2457(03)00345-6)).
4. **Functional connectivity [STRONG for alpha/beta AEC-c and alpha coherence; MODERATE for theta wPLI].**
   - AEC-c (leakage-corrected or orthogonalized amplitude-envelope correlation) in α 8–13 and β 13–30 Hz: AD lower.
   - Debiased wPLI in θ 4–8 Hz (AD higher) and α (AD lower).
   - Magnitude-squared coherence in α as a classical but volume-conduction-sensitive comparator.
   - Summarize as global mean plus frontal, posterior and interhemispheric means. Control for band power ([Briels 2020](https://doi.org/10.1186/s13195-020-00632-3); [Fischer 2023](https://doi.org/10.3233/JAD-220508)).
   - Delta-band connectivity for AD vs FTD is [WEAK]; it rests on one LOSO study on ds004504 ([Mlinarič 2026](https://doi.org/10.1038/s41598-026-35316-9)).
5. **Aperiodic 1/f [MODERATE; direction uncertain for AD vs CN].**
   - specparam settings: fixed mode, fit range 1–40 Hz (sensitivity 3–45 Hz), peak_width_limits [1, 12], max_n_peaks about 6, min_peak_height 0.1. Report R² and drop poor fits.
   - Features: exponent and offset per ROI. Also periodic (aperiodic-removed) band powers and a periodic β/θ ratio ([Donoghue 2020](https://doi.org/10.1038/s41593-020-00744-x); [Azami 2023](https://doi.org/10.1186/s13195-023-01280-z)).
   - AD vs FTD: exponent and offset higher in AD over frontal, temporal, central and parietal regions. This is [WEAK]: a single study on the same dataset ([Wang Z 2024](https://doi.org/10.1007/s11357-023-01041-8)).
   - Always include age as a covariate, because age flattens the spectrum ([Merkin 2023](https://doi.org/10.1016/j.neurobiolaging.2022.09.003)).
6. **Complexity/entropy [MODERATE for AD vs CN; WEAK for AD vs FTD].**
   - Measures: SampEn (m = 2, r = 0.2·SD); PermEn (order 3–5, delay 1, normalized); MSE (scales 1–20; report area and slope); LZC (median binarization, normalized); Higuchi FD (kmax about 10); Katz FD.
   - ROIs: parietal, occipital and temporal. Expected: all lower in AD ([Sun 2020](https://doi.org/10.3390/e22020239); [Ahmadieh 2022](https://doi.org/10.32598/bcn.2021.1144.3); [Smits 2016](https://doi.org/10.1371/journal.pone.0149587)).
   - For AD vs FTD, add a rostro-caudal index (frontal minus posterior FD) and a band-limited entropy ratio such as β/θ multiscale dispersion entropy ([Ghassemkhani 2025](https://doi.org/10.1038/s41514-025-00243-y); [Zandbagleh 2024](https://doi.org/10.1016/j.jagp.2024.06.009)).
   - Fix epoch length and sampling rate across subjects, and test added value over band power, since slowing alone lowers entropy ([Chetty 2024](https://doi.org/10.1186/s13195-024-01582-w)).
7. **Spectral shape summaries [WEAK/EXPLORATORY].**
   - Normalized spectral entropy over 1–45 Hz. It was null in [Abásolo 2006](https://doi.org/10.1088/0967-3334/27/3/003).
   - Median frequency (SEF50), mean frequency, and SEF90/95 over 1–45 Hz. Mean frequency is lower in AD (foundational, [Coben 1983](https://doi.org/10.1016/0013-4694(83)90124-4)), and SEF was higher in FTD than AD in one study ([Schwerin 2025](https://doi.org/10.1007/s10877-025-01294-y)).
   - Hjorth activity, mobility and complexity: no AD-specific review evidence. Mobility is expected to fall with slowing (inference only).
8. **Graph measures [WEAK–MODERATE].**
   - Compute on wPLI and AEC-c matrices: clustering coefficient, characteristic path length, global and local efficiency, and MST metrics (leaf fraction, betweenness-based hub location).
   - Expected AD changes: loss of small-world organization, alpha efficiency loss, and a posterior-to-anterior hub shift. In bvFTD, frontal network changes with preserved global efficiency.
   - Use MST or proportional thresholds and report construction choices ([Stam 2007](https://doi.org/10.1093/cercor/bhj127); [Engels 2015](https://doi.org/10.1186/s12883-015-0400-7); [Yu 2016](https://doi.org/10.1016/j.neurobiolaging.2016.03.018); [Tijms 2013](https://doi.org/10.1016/j.neurobiolaging.2013.02.020)).
9. **Pipeline safeguards [STRONG, methodological].**
   - Use subject-wise cross-validation (LOSO or grouped k-fold).
   - Treat age and sex as covariates or sensitivity analyses. Do not use MMSE as a feature.
   - Use one fixed band set throughout, plus an IAF-anchored sensitivity analysis.
   - Screen for drowsy epochs, for example posterior alpha drop with theta rise.
   - Report medication status as unknown (a limitation of ds004504).
   - FDR-correct channel-level statistics.
   - Expect AD vs FTD to be the hardest contrast (honest-validation AUC about 0.65–0.8).
