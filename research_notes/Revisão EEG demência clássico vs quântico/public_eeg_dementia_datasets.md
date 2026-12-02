# Public EEG datasets for AD / MCI / FTD vs healthy controls — should ds004504 stay primary, be replaced, or be complemented by an external validation cohort?

Notes compiled 2026-12-01. Scope: datasets that are open or available on request, with scalp EEG from Alzheimer's disease (AD), frontotemporal dementia (FTD), mild cognitive impairment (MCI) and cognitively normal controls (CN). The study they serve uses classical vs quantum ML on extracted features, trains on epochs and evaluates per subject, and has three tasks: AD vs CN, FTD vs CN, AD vs FTD.

## Search and screening log (PRISMA-inspired)

### Takeaway
I screened 60+ repository hits and literature candidates and kept 17 datasets for full assessment. Only two openly downloadable cohorts contain **both AD and FTD** with controls: AHEPA (ds004504, and ds006036, which re-records the same 88 people) and **BrainLat** (Synapse). That makes BrainLat the only possible open external test set for FTD vs CN and AD vs FTD.

### Cited Findings
**Repositories and engines searched (2026-12-01)**
- OpenNeuro GraphQL API (`https://openneuro.org/crn/graphql`). I used `advancedSearch(query:{keywords:[…], modality:"EEG"})` on the keywords "Alzheimer", "Alzheimer's", "dementia", "mild cognitive impairment", "MCI", "frontotemporal", "cognitive decline", "aging", "neurodegeneration" and "Parkinson", with and without the EEG modality filter. Files came from `https://openneuro.org/crn/datasets/<id>/snapshots/<tag>/files/<file>`. Version diffs came from the GitHub mirror (`https://github.com/OpenNeuroDatasets/<id>/compare/<a>...<b>`). — [OpenNeuro API](https://openneuro.org/crn/graphql)
- The Synapse REST API, for the entity, wiki, children and accessRequirement endpoints of BrainLat (syn51549340) and TDBRAIN (syn25671079). — [Synapse REST](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340)
- The figshare API (ADSZ), the OSF API (APAVA, ADFSU), the Dryad API (P-ADIC), the Zenodo API (Lazarou HD-EEG), the Mendeley Data public API (Meghdadi), the MISP website (Isfahan MCI), and GitHub READMEs (LEAD, Medformer, CAUEEG, CEEDNet).
- Literature: OpenAlex (metadata and citation counts), PMC full texts, arXiv (LEAD 2502.01678, ADformer 2409.00032, Alves 2110.06140, Zare 2607.24519), MDPI *Data*, and the CAUEEG NeuroImage PDF from the CAU repository.
- Web search strings: "CAUEEG dataset 1,155 subjects normal MCI dementia EEG Chung-Ang University"; "public EEG dataset mild cognitive impairment Alzheimer open access 2025"; "Cognision ERP rsEEG Alzheimer dataset access"; "\"Cognision-rsEEG\" OR \"Cognision-ERP\" dataset Alzheimer EEG"; "Isfahan MISP MCI EEG dataset Kashefpoor 19 channels"; "Alves 2022 EEG functional connectivity deep learning Alzheimer schizophrenia dataset".

**Screening flow**
- OpenNeuro keyword search returned 70 EEG, MEG or iEEG datasets. Keyword matching is fuzzy, so most hits are unrelated (TBI, sleep, BCI, PD tasks). I kept every dataset whose participants include diagnosed AD, FTD or MCI, or which is a dementia-risk or lifespan cohort cited by LEAD: ds004504, ds006036, ds005048, ds003800, ds007427, ds004796 and ds005385. — [OpenNeuro API](https://openneuro.org/crn/graphql)
- The LEAD dataset list: 9 AD datasets (AD-Auditory, ADFSU, ADFTD-RS, ADFTD-PS, ADSZ, APAVA, BrainLat, P-ADIC, CAUEEG, plus the private CNBPM) and 9–10 non-AD pre-training datasets (BACA-RS, Depression, FEPCR, MCEF-RS, PD-RS, PEARL-Neuro, SRM-RS, TDBrain, TUEP). — [LEAD GitHub README](https://github.com/DL4mHealth/LEAD)
- Additional candidates from web search: Isfahan MCI (MISP), Lazarou HD-EEG (Zenodo), Meghdadi features (Mendeley), and the Cognision/Neuronetrix studies.

**Included for full assessment (17):** ds004504; ds006036; BrainLat; CAUEEG; APAVA; ADFSU (Florida/Pritchard); ADSZ; P-ADIC; AD-Auditory (ds005048, plus its subset ds003800); CNBPM (private); Isfahan MCI; Lazarou HD-EEG (Zenodo); TDBRAIN; PEARL-Neuro (ds004796); ds007427 (Colombian PSEN1); Meghdadi (Mendeley); Cognision (no dataset found).

**Excluded, with reasons**
- Non-dementia LEAD pre-training sets (Depression ds003478, FEPCR ds003944/ds003947, MCEF ds005305, PD-RS ds004584, SRM ds003775, TUEP). They have no AD, MCI or FTD participants, so they are useful only for pre-training. — [LEAD GitHub README](https://github.com/DL4mHealth/LEAD)
- ds005385 (BACA-RS, 608 healthy adults across the lifespan). There are no patients. — [LEAD GitHub README](https://github.com/DL4mHealth/LEAD)
- Unrelated OpenNeuro keyword hits: ds003522/ds003523/ds005114 (TBI), ds004902 (sleep deprivation), ds004148 (healthy test-retest), ds003490/ds003506/ds003509/ds004574–ds004584/ds007020/ds007526 (Parkinson's), and others. None includes dementia diagnoses. — [OpenNeuro API](https://openneuro.org/crn/graphql)
- "Cognision-ERP / Cognision-rsEEG". No public record exists. Cognision (Neuronetrix) appears only as a commercial ERP system in clinical trials. — [ClinicalTrials NCT00938665](https://clinicaltrials.gov/study/NCT00938665)
- A "Brazilian AD EEG dataset". None found. The ADFSU (Vicchietti) and ADSZ (Alves/Pineda) authors are based in Brazil, but their AD recordings come from Florida State University (Pritchard et al.). — [Vicchietti 2023, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/); [Alves 2022 arXiv](https://arxiv.org/abs/2110.06140)
- The Fiscon et al. 2018 cohort (23 HC, 37 MCI, 49 AD) and the IRCCS Messina cohorts behind CNBPM and Ieracitano. These are not public. CNBPM is described by LEAD as private ("can be obtained by contacting the original authors"). — [CAUEEG paper PDF (lit. review)](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf); [LEAD arXiv](https://arxiv.org/html/2502.01678)

### Inferences
- The "Florida AD dataset" is the Pritchard/Duke FSU EEG, redistributed on OSF by Vicchietti et al. (LEAD calls it "ADFSU"). It is not Fiscon's dataset, which is Italian and private.
- The "Iranian AD dataset" is AD-Auditory (ds005048, Tehran). The "Iranian MCI dataset" is Isfahan/MISP.

### Gaps
- I did not search Kaggle, IEEE DataPort or PhysioNet exhaustively. PhysioNet has no AD resting-EEG corpus that I know of (UNVERIFIED). Kaggle copies are usually re-uploads of the datasets above.
- OpenNeuro keyword search can miss datasets that don't mention dementia terms in their metadata.

## Q1 — Verified facts per candidate dataset (comparison table + per-dataset records)

### Takeaway
ds004504 is still the best primary cohort. It is the only fully open, CC0, BIDS dataset with AD, FTD and CN recorded under one protocol: 19-channel 10-20 montage, eyes closed, about 13 minutes per subject. It is also the de facto benchmark, with 445 citations of its descriptor and 46 ML papers in a 2026 scoping review. None of its version bumps (1.0.0 to 1.0.9) changed the EEG data. Among external cohorts, BrainLat is open after a free Synapse login: AD 35, bvFTD 19 and HC 46 subjects with EEG, resting eyes-closed, but on a Biosemi 128-channel cap. CAUEEG is much larger (1,379 recordings, 1,155 patients) but needs a request plus ethics approval, and it has no clean FTD class.

### Comparison table (facts per row are sourced in the per-dataset records below; "?" = not verified)

| Dataset (ID) | Diagnoses (subjects with EEG) | Condition | Ch / montage | Fs | Duration / subject | Format | Access / licence | Usable for |
|---|---|---|---|---|---|---|---|---|
| **AHEPA-RS, OpenNeuro ds004504 v1.0.9** | AD 36, FTD 23, CN 29 | resting, eyes closed | 19, 10-20 (raw ref Cz; derivatives A1-A2) | 500 Hz | AD 13.5 min (5.1–21.3), FTD 12.0, CN 13.8 | BIDS, EEGLAB .set; raw + derivatives (ASR+ICA) | fully open, CC0 | primary: all 3 tasks |
| **AHEPA-PS, OpenNeuro ds006036 v1.1.0** | same 88 people as ds004504 | eyes open, photic 5–30 Hz | 19, 10-20 | 500 Hz | AD 4.86, FTD 4.42, CN 6.43 min | BIDS .set/.fdt; raw + derivatives | fully open, CC0 | NOT independent; condition-shift check only |
| **BrainLat (Synapse syn51549340)** | AD 35, bvFTD 19, PD 29, MS 33 folders, HC 46 (AR + CL sites) | resting, eyes closed, 10 min | Biosemi 128 (not 10-20); linked-mastoid acquisition | 512 Hz (released; downsampled) | ~10 min | EEG-BIDS .set | free Synapse login; no access requirement on EEG; CC0 (wiki) | **external AD vs CN, FTD vs CN, AD vs FTD** |
| **CAUEEG (Chung-Ang Univ.)** | 1,379 recordings / 1,155 patients; Dementia task: normal 459, MCI 417, dementia 311 recordings; subtypes include AD, VD, FTD, bvFTD, PDD… | routine clinical: EO/EC + photic (+HV) with event file | 19 EEG (10-20, average ref) + EKG + photic | 200 Hz | 13.34 ± 2.83 min | EDF + JSON events | request form + local ethics approval; academic only | external AD (dementia) vs CN, after event-based extraction of eyes-closed segments |
| **APAVA (OSF jbysn)** | AD 12, HC 11 | artefact-free 5-s epochs (condition not stated) | 16, 10-20 (labels not given) | 256 Hz | ~29 epochs × 5 s ≈ 2.4 min | .mat in tar.gz (?) | open on OSF; licence not stated | small external AD vs CN |
| **ADFSU / Florida (OSF 2v5md)** | 160 probable AD (80 EO + 80 EC), 24 HC (12 EO + 12 EC) | EO or EC | 19, 10-20 | 128 Hz, 0.5–30 Hz | **8 s** | zip (format ?) | open on OSF; licence not stated | weak external AD vs CN (<30 Hz features only) |
| **ADSZ (figshare 19091771)** | AD 24, HC 24 (+ schizophrenia set) | resting (EO/EC ?) | 19, 10-20 | 128 Hz | **8 s** | zip | open, CC0 | probably overlaps ADFSU (same Pritchard source) |
| **P-ADIC (Dryad 8gtht76pw)** | 65 cognitive impairment (MCI or AD), 95 clinical controls, 42 SCZ, 28 MDD (LEAD counts 249) | routine EEG, eyes open and closed | 19, 10-20 (Nihon Kohden) | 500 Hz | ? (LEAD: 75.4 h total) | ? | open, CC0 | possible external impairment vs control (AD/MCI split ?) |
| **AD-Auditory (OpenNeuro ds005048 v1.0.1)** | Normal 10, MCI 6, mild AD 16, moderate AD 1, unlabeled 2 | 40-Hz auditory steady-state stimulation | 19, 10-20, earlobe ref | 250 Hz | ~340 s stimulation protocol (long/short sessions) | BIDS | open, CC0 | not resting-state; robustness only |
| **CNBPM (IRCCS Messina)** | 189: HC/MCI/AD | resting | 19 | 256 Hz | LEAD: 19.5 h total | ? | private (contact authors) | n/a |
| **Isfahan MCI (MISP)** | 16 normal, 11 MCI (+34 extra subjects) | resting, eyes closed, 30 min | 19, 10-20 | 256 Hz | 30 min | EDF | open Google Drive; licence not stated | MCI only (outside our tasks) |
| **Lazarou HD-EEG (Zenodo 4316608)** | full: 33 HC elders, 34 SCD, 79 MCI, 48 AD, 36 young; open: 4 sample subjects | resting EO + EC | 256 (EGI GES 300) | ? | 15 min | .mat | samples CC BY 4.0; full set on request | external AD vs CN if granted (same city as AHEPA) |
| **TDBRAIN** | 1,274 psychiatric (MDD 378, ADHD 253, SMC 63, OCD 70…) | 2 min EO + 2 min EC | 26 (LEAD aligns to 19) | 500 Hz | 4 min | BIDS-like | ORCID login + DUA (brainclinics.com) | pre-training / negative control only |
| **PEARL-Neuro (ds004796 v1.1.0)** | 79 healthy middle-aged APOE/PICALM-genotyped | rest EO/EC + MSIT + Sternberg | 128 (BrainProducts) (LEAD: 19 aligned) | 1000 Hz | ? | BIDS | open, CC0 | pre-training only |
| **ds007427 v1.0.2 (Colombia)** | asymptomatic PSEN1-E280A carriers vs non-carriers (+ "DCL" rows) | task "CE" (?) | ? | ? | ? | BIDS | open, CC0 | preclinical, not AD vs CN |
| **Meghdadi (Mendeley wttpypkctg v2)** | AD/MCI/CN derived EEG features only | resting | — | — | — | CSV features | open, CC BY 4.0 | no raw EEG; excluded from pipeline |

### Record: OpenNeuro ds004504, AHEPA resting-state (the current primary)
- **Name / ID / version.** "A dataset of EEG recordings from: Alzheimer's disease, Frontotemporal dementia and Healthy subjects". The latest snapshot is **1.0.9, created 2026-05-20**, with DOI 10.18112/openneuro.ds004504.v1.0.9, licence CC0, 88 subjects, task `eyesclosed`, 2.83 GB, 269 files. — [OpenNeuro API record](https://openneuro.org/datasets/ds004504/versions/1.0.9)
- **Version history.** 1.0.0 to 1.0.2 (Feb–Mar 2023), 1.0.3 (2023-04-24), 1.0.4 (2023-04-27), 1.0.5 (2023-05-29), 1.0.6 (2023-07-13), 1.0.7 (2024-02-27), 1.0.8 (2024-10-30), 1.0.9 (2026-05-20). — [OpenNeuro API](https://openneuro.org/crn/graphql)
- **CHANGES file.** 1.0.9: "Added in 'How to cite' section". 1.0.8: "Grammatical Fixes". 1.0.7: "Bug fix". 1.0.6: "Study added for acknowledgments". 1.0.5: "Data Descriptor paper published…". 1.0.4: "Updated Ethics Approval". 1.0.3: "Title Name change (Removed the number 88)". — [CHANGES v1.0.9](https://openneuro.org/crn/datasets/ds004504/snapshots/1.0.9/files/CHANGES)
- **What the 1.0.7 "Bug fix" was.** The GitHub mirror diff 1.0.6→1.0.7 touches only `CHANGES`, `README` (whitespace clean-up) and `dataset_description.json`, where a duplicated "Acknowledgments" field was removed and the DOI bumped. Commit messages: "Remove duplicate Acknowledgments", "clean up whitespace". **No EEG file changed.** — [GitHub compare 1.0.6...1.0.7](https://github.com/OpenNeuroDatasets/ds004504/compare/1.0.6...1.0.7)
- **Data unchanged across all versions.** The diff 1.0.0→1.0.9 modifies only 3 files (CHANGES, README, dataset_description.json). Results obtained on v1.0.6 (Medformer), v1.0.8 (LEAD) and v1.0.9 therefore use identical signals. — [GitHub compare 1.0.0...1.0.9](https://github.com/OpenNeuroDatasets/ds004504/compare/1.0.0...1.0.9)
- **Cohort.** 36 AD, 23 FTD, 29 CN. Mean MMSE is AD 17.75 (sd 4.5) and CN 30. Mean age is AD 66.4 (7.9), FTD 63.6 (8.2), CN 67.9 (5.4). Median disease duration is 25 months (IQR 24–28.5). — [README v1.0.9](https://openneuro.org/datasets/ds004504/versions/1.0.9)
- **Per-subject metadata.** `participants.tsv` holds participant_id, Gender, Age, Group (A/C/F) and MMSE. My recomputation from that file: AD 24F/12M, age 66.4 ± 7.9, MMSE 17.75 ± 4.50 (range 4–23). CN 11F/18M, age 67.9 ± 5.4, **MMSE = 30 for all 29**. FTD 9F/14M, age 63.7 ± 8.2, MMSE **22.17 ± 2.64** (range 18–27). — [participants.tsv v1.0.9](https://openneuro.org/crn/datasets/ds004504/snapshots/1.0.9/files/participants.tsv)
- **Erratum to note.** The README, and the Data descriptor and ds006036 descriptor that repeat it, state the FTD MMSE sd as **8.22**. That is impossible given the participants.tsv range of 18–27; the actual sd is 2.64 by my calculation. The 2026 AHEPA scoping review also repeats 8.22. — [README](https://openneuro.org/datasets/ds004504/versions/1.0.9); [Data 2025 descriptor](https://www.mdpi.com/2306-5729/10/5/64); [AHEPA review PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)
- **Minor parsing issue.** sub-050's MMSE in participants.tsv is "30 " with a trailing space. — [participants.tsv](https://openneuro.org/crn/datasets/ds004504/snapshots/1.0.9/files/participants.tsv)
- **Recording.** Nihon Kohden EEG 2100, 19 scalp electrodes (Fp1, Fp2, F7, F3, Fz, F4, F8, T3, C3, Cz, C4, T4, T5, P3, Pz, P4, T6, O1, O2), with A1/A2 on the mastoids. Seated, eyes closed, impedance <5 kΩ, 500 Hz. The shared referential montage uses Cz as reference. Amplifier settings: time constant 0.3 s, high-frequency filter 70 Hz. — [README](https://openneuro.org/datasets/ds004504/versions/1.0.9)
- **Duration.** AD ≈13.5 min (5.1–21.3), FTD ≈12 min (7.9–16.9), CN ≈13.8 min (12.5–16.5). Totals: 485.5 / 276.5 / 402 min. The coordinator's local measurement gives CN a mean of 13.9 min, consistent with this. — [README](https://openneuro.org/datasets/ds004504/versions/1.0.9)
- **Format and preprocessing.** Raw files are in sub-0XX as BIDS EEGLAB .set. `derivatives/` holds cleaned data: Butterworth 0.5–45 Hz band-pass, re-reference to A1-A2, ASR with a 0.5-s window SD threshold of 17, RunICA, and ICLabel rejection of "eye" and "jaw" components. The Nihon Kohden automatic artefact annotations were not exported. The README warns that "eye artifacts of eye movement were still found at some EEG recordings". — [README](https://openneuro.org/datasets/ds004504/versions/1.0.9)
- **Usage in the literature.**
  - The Data descriptor (doi:10.3390/data8060095) has **445 citations** in OpenAlex as of 2026-12-01. — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.3390/data8060095)
  - The 2026 AHEPA scoping review found **46 empirical ML studies** using the dataset (Scopus, retrieved 2025-08-26). Of these, 40 study AD vs CN, 25 FTD vs CN, 12 AD vs FTD and 12 the three-class task. — [AHEPA review PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)
  - Example papers: DICE-net (268 citations). — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1109/ACCESS.2023.3294618)
  - Medformer (NeurIPS 2024; uses v1.0.6, 69,752 one-second samples). — [Medformer README](https://github.com/DL4mHealth/Medformer)
  - LEAD (TMLR 2026; v1.0.8). — [LEAD README](https://github.com/DL4mHealth/LEAD)
  - ADformer. — [ADformer arXiv](https://arxiv.org/html/2409.00032)
- **Leakage in the literature.**
  - The review rates 12 studies Validity 1, 12 Validity 2 and 22 Validity 3; Validity 3 means epoch-level or ungrouped splits. Mean AD vs CN accuracy is 97.07% in Validity 3 studies versus **82.11% in Validity 1 studies**, which use subject-independent evaluation.
  - For FTD vs CN, Validity 1 averages 75.18%. For the three-class task, Validity 1 averages 69.99%.
  - The authors conclude that "methodological rigor is inversely correlated with reported accuracy".
  - (Table 3 of the review labels the 86.53%/75.18% row as AD vs FTD, but the text calls it FTD vs CN. This is an internal inconsistency in the review.) — [AHEPA review PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)
- **Other known issues.**
  - Sex imbalance: CN is 38% female while AD is 67% female. — [participants.tsv](https://openneuro.org/crn/datasets/ds004504/snapshots/1.0.9/files/participants.tsv)
  - CN MMSE has zero variance, so MMSE cannot serve as a covariate within CN.
  - The FTD subtype is not stated anywhere in the README (UNVERIFIED whether all are bvFTD). — [README](https://openneuro.org/datasets/ds004504/versions/1.0.9)

### Record: OpenNeuro ds006036, AHEPA photic stimulation (same subjects)
- **ID and version.** "A complementary dataset of open-eyes EEG recordings in a photo-stimulation setting…". The latest version is **1.1.0 (2026-11-12)**, DOI 10.18112/openneuro.ds006036.v1.1.0, CC0, task `photomark`, 88 subjects, 1.09 GB, 446 files. — [OpenNeuro ds006036](https://openneuro.org/datasets/ds006036/versions/1.1.0)
- **CHANGES.** 1.1.0: "Fixes on filenames". 1.0.7 (2026-11-06): "Fixed BIDS validation errors in events.tsv". 1.0.6 (2026-03-31): "fixes". 1.0.1: "Fixed title and participants.tsv". — [CHANGES v1.1.0](https://openneuro.org/crn/datasets/ds006036/snapshots/1.1.0/files/CHANGES)
- **What changed in the data.** Unlike ds004504, the recent versions did change data storage. The diff 1.0.5→1.1.0 touches 300 files: 118 derivative `.set` files modified and 118 `.fdt` files added (the data were split into header plus binary), 31 json and 31 tsv files modified, and `derivatives/eeglab/Alzheimer.study` removed. — [GitHub compare 1.0.5...1.1.0](https://github.com/OpenNeuroDatasets/ds006036/compare/1.0.5...1.1.0)
  - ADformer states that the photic subset requires v1.1.0 or later. — [ADformer arXiv](https://arxiv.org/html/2409.00032)
- **Same cohort.** The README says "The participant numbers match the respective participant numbers of the aforementioned dataset", and the photic run followed the eyes-closed run in the same session. participants.tsv is identical to ds004504's. — [ds006036 README](https://openneuro.org/datasets/ds006036/versions/1.1.0); [participants.tsv](https://openneuro.org/crn/datasets/ds006036/snapshots/1.1.0/files/participants.tsv)
- **Protocol.** Eyes open with photic stimulation at 5, 10, 15 Hz and in some cases up to 30 Hz, in 5-Hz steps. 19 channels at 500 Hz, Nihon Kohden 2100. Duration: AD 4.86 min (1.30–8.77), FTD 4.42 (1.25–10.05), CN 6.43 (3.17–9.17). Derivatives use ASR with SD 15, compared with 17 in ds004504. — [ds006036 README](https://openneuro.org/datasets/ds006036/versions/1.1.0)
- **Descriptor.** Ntetska et al., *Data* 2025, 10(5):64, doi:10.3390/data10050064, with 26 OpenAlex citations. Baselines under LOSO: AD vs CN best accuracy 0.625 (SVM), FTD vs CN 0.710 (LightGBM). Spontaneous eye closures are annotated, and the maximum photic frequency varies by subject. — [MDPI Data](https://www.mdpi.com/2306-5729/10/5/64); [OpenAlex](https://api.openalex.org/works/https://doi.org/10.3390/data10050064)
- **README copy-paste errors.** The README says participants were "in a sitting position having their eyes closed" and refers to a "resting state, eyes-closed condition", contradicting the eyes-open photic design. — [ds006036 README](https://openneuro.org/datasets/ds006036/versions/1.1.0)
- **LEAD's use.** LEAD's "ADFTD" merges ADFTD-RS (ds004504 v1.0.8) and ADFTD-PS (ds006036 v1.0.5) from the same 88 subjects: 26.64 h in total, 19.40 h resting plus 7.25 h photic. — [LEAD README](https://github.com/DL4mHealth/LEAD); [LEAD arXiv](https://arxiv.org/html/2502.01678)

### Record: BrainLat (Synapse syn51549340), Latin American multimodal neurodegeneration dataset
- **Descriptor.** Prado et al. 2023, *Scientific Data* 10:889, doi:10.1038/s41597-023-02806-8 (98 OpenAlex citations). A correction followed in Sci Data 2024;11:19. Data DOI: 10.7303/syn51549340. — [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/); [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1038/s41597-023-02806-8)
- **Whole cohort (all modalities).** 780 participants: AD 278, bvFTD 163, PD 57, MS 32, HC 250, from five ReDLat countries (Argentina, Chile, Colombia, Mexico, Peru). — [Synapse wiki (REST)](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340/wiki/624187)
  - Whole-cohort demographics: AD age 72.2 (7.9), 167F:111M. bvFTD 65.1 (10.5). HC 67.9 (8.9), 164F:86M. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
  - Table 3 of the paper lists 279 AD, versus 278 in the text (inconsistency).
- **Subjects with EEG, by my enumeration of the Synapse "EEG data" folder (syn53972960) via the REST API on 2026-12-01:**
  - **AD 35** (Argentina 16, Chile 19)
  - **bvFTD 19** (AR 13, CL 6)
  - **PD 29** (AR 7, CL 22)
  - **MS 33** (AR only; folders named `suj_5xx`, not `sub-*`)
  - **HC 46** (AR 19, CL 27)
  - Each diagnosis folder also holds `Cognition_*_EEG_data.csv`, `Demographics_*_EEG_data.csv` and `Records_*_EEG_data.csv`. Example file: `1_AD/AR/sub-30001/eeg/s6_sub-30001_rs-HEP_eeg.set`. — [Synapse REST children endpoint](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340)
  - LEAD counts 135 BrainLat EEG subjects (AD, FTD, PD, MS, HC; 512 Hz; aligned to 19 channels; 17.26 h), which does not match my folder count of 162. The difference is probably due to exclusions or MS naming (UNVERIFIED). — [LEAD arXiv](https://arxiv.org/html/2502.01678)
- **EEG acquisition.**
  - Biosemi Active-Two, **128 channels**, the same amplifier at every centre. Linked-mastoid reference, analog 0.03–100 Hz, periocular EOG electrodes. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
  - "Ongoing (resting-state), **eyes-closed** EEG was recorded for ten minutes". — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
  - Preprocessing described in the paper: average reference, 0.5–40 Hz band-pass, downsampling to 512 Hz, ICA for ocular artefacts, and interpolation of bad channels (3.2 ± 1.1 per recording). The Code availability section nonetheless says "This dataset only comprised raw data", so the processing state of the released files is ambiguous (UNVERIFIED which state is on Synapse). — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
- **Format.** EEG-BIDS, EEGLAB `.set`. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
- **Clinical variables.** MoCA and IFS for everyone. MMSE was used only as an inclusion/exclusion criterion (HC >25, exclusion <14), and scores are not reported in the paper. CDR is given for AD and FTLD-CDR for bvFTD. Disease duration is not available. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
- **Access, which contradicts the brief's assumption of "Synapse with DUA".**
  - The Synapse wiki says: "EEG data can be accessed directly in the data folder. To access the MRI data, kindly fill out the form… or directly email…". The licence is "CC0" ("© 2023 by Pavel Prado, Vicente Medel and Agustín Ibañez is licensed under CC0"). — [Synapse wiki (REST)](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340/wiki/624187)
  - The `accessRequirement` endpoint returns **0 requirements** for both the project and the EEG folder.
  - Anonymous file-handle requests return HTTP 403, so a (free) Synapse account login is needed to download. — [Synapse REST](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340/accessRequirement)
  - The project was last modified 2026-07-14. — [Synapse REST entity](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340)
- **Known issues.**
  - "Neuroimaging records have not been harmonized".
  - No late-onset or atypical AD presentations.
  - PD patients were recorded "on" medication, with no further details. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
- **Use in ML.** LEAD uses BrainLat for pre-training. — [LEAD README](https://github.com/DL4mHealth/LEAD)

### Record: CAUEEG (Chung-Ang University Hospital, Seoul)
- **Descriptor.** Kim, Youn & Paik 2023, *NeuroImage* 272:120054, doi:10.1016/j.neuroimage.2023.120054 (149 OpenAlex citations). — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1016/j.neuroimage.2023.120054)
- **Size.** "1379 EEG recording signals acquired from 1155 patients at Chung-Ang University Hospital from 24th August 2012 to 12th March 2020". — [CAUEEG paper PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf)
- **Signals.** 21 channels: 19 EEG plus EKG and photic. Analog 0.5–70 Hz, **200 Hz**, Comet AS40 amplifier (Grass/Telefactor), converted to common average reference and saved as EDF. The header channels are Fp1, F3, C3, P3, O1, Fp2, F4, C4, P4, O2, F7, T3, T5, F8, T4, T6, Fz, Cz, Pz (all "-AVG"), so this is a standard 19-channel 10-20 montage. — [CAUEEG paper PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf); [caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset)
- **Duration and demographics.** Recording length is 13.34 ± 2.83 min. Age is 70.77 ± 9.90, with about 60 males per 100 females. — [CAUEEG PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf)
- **Condition.** These are routine clinical recordings with alternating eyes open/closed, photic stimulation (3–30 Hz) and movement events, all logged in per-recording JSON event files (e.g. "Eyes Closed" 16,820 events, "Photic On – 3.0 Hz" 1,067). — [CAUEEG PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf); [caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset)
  - ADformer lists the paradigms as resting-state, photic and hyperventilation. — [ADformer](https://arxiv.org/html/2409.00032)
- **Labels.** There are 28 diagnosis codes, including dementia, ad, load, eoad, vd, sivd, ad-vd-mixed, mci (and amnestic, non-amnestic, vascular and amyloid-positive subtypes), normal, cb-normal, hc-normal, **ftd, bvftd**, parkinson-synd, parkinson-disease, parkinson-dementia and nph. — [CAUEEG PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf)
  - Dementia diagnoses follow NINCDS-ADRDA and DSM-IV.
  - Only age (no MMSE) is shown in the loader output. — [caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset)
- **Benchmarks.**
  - CAUEEG-Dementia: normal 459 / MCI 417 / dementia 311, total 1,187 recordings, split 950/119/118.
  - CAUEEG-Abnormal: 459 normal vs 920 abnormal, 1,379 recordings.
  - **Patient overlap:** 28 subjects appear in both train and test, which is 23.73% of test recordings. The repository provides `dementia-no-overlap.json` and `abnormal-no-overlap.json`. — [CAUEEG PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf); [caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset)
  - Other papers report other subset counts (1,122 participants; 441/385/292 after artefact removal). — [web search summary of arXiv papers, UNVERIFIED individually](https://arxiv.org/pdf/2509.02568)
- **Access.** "The use of the CAUEEG dataset is allowed for only academic and research purposes… Researchers wishing to utilize the CAUEEG dataset should [fill out] this form as approval from the local ethics committee is required. After reviewing the response, we will send you a mail with a download link and password." The README states no licence and no response time. — [caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset); [request form](https://forms.gle/gqas9pXfDZLPWqX97)
- **External-cohort evidence.** Zare 2026 (arXiv) found that classical features beat EEG foundation models on CAUEEG (macro-AUROC 0.734 vs REVE 0.568). Dataset identity was decodable at 1.000 accuracy across datasets, a strong site/dataset signature that argues for true external testing. — [arXiv 2607.24519](https://arxiv.org/abs/2607.24519)

### Record: APAVA (OSF jbysn), Valladolid, Spain
- **Origin.** The OSF project is "Data for 'Accounting for the complex hierarchical topology of EEG phase-based functional connectivity in network binarisation'", created 2017-10-09. It contains `AD_Data.tar.gz` (51 MB) and the NBT healthy demo set. No licence is set on OSF. — [OSF API jbysn](https://api.osf.io/v2/nodes/jbysn/)
- **Cohort.** 12 AD patients (5M/7F, age 72.8 ± 8.0) and 11 controls, recruited through the Alzheimer's Patients' Relatives Association of Valladolid (spelled "AFAVA" in the paper; ML papers call it "APAVA"). Recorded at the University Hospital of Valladolid on Oxford Instruments Profile Study Room 2.3.411 equipment. **16 channels** in the 10-20 system (labels not given). A specialist selected artefact-minimal **5-s epochs of 1,280 points** (implying 256 Hz), 28.8 ± 15.5 epochs per subject. MMSE was done but scores are not given. — [Smith et al. 2017 PLoS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0186164)
- **Medformer's description.** "23 subjects, including 12 Alzheimer's disease patients and 11 healthy control subjects… 30.0 ± 12.5 trials… 5-second… 1280 timestamps across 16 channels". Medformer uses a fixed subject split (validation {15,16,19,20}, test {1,2,17,18}). — [Medformer README](https://github.com/DL4mHealth/Medformer)
- **Original source.** Escudero et al. 2006, *Physiol. Meas.* 27(11):1091–1106 (318 citations; that paper reported 11 AD + 11 controls, UNVERIFIED). — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1088/0967-3334/27/11/004)
- **Issues.**
  - The AD count is 12 in Smith 2017 and Medformer versus 11 in the original paper (UNVERIFIED).
  - The 16-channel montage lacks 3 of the 19 standard positions.
  - Only pre-selected artefact-free epochs exist, totalling about 2.4 min per subject; the eye condition is not stated.

### Record: ADFSU, the "Florida" dataset (OSF 2v5md)
- **OSF project.** "Data from: Computational methods of EEG signals analysis for Alzheimer's disease classification", created 2023-01-25, public, one file `EEG_data.zip` (6.6 MB), no licence set. — [OSF API 2v5md](https://api.osf.io/v2/nodes/2v5md/)
- **Provenance.** "Researchers at Florida State University provided the data" (credit to Dr Dennis Duke). The original recordings are from Pritchard et al. 1991/1994.
- **Content.** 160 probable AD (80 eyes open, 80 eyes closed) and 24 healthy elderly (12 EO, 12 EC). Diagnoses follow NINCDS-ADRDA and DSM-III-R. **19 channels** in the 10-20 system, **128 Hz**, band-limited 0.5–30 Hz with technician artefact removal, delivered as **8-s segments**. No age, sex or MMSE is given. — [Vicchietti et al. 2023 Sci Rep, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/)
- **Use.** LEAD uses ADFSU for fine-tuning: 92 subjects (= 80 + 12, i.e. one eye condition), 128 Hz, 19 channels, **24.53 min in total**. — [LEAD arXiv](https://arxiv.org/html/2502.01678)
- **Citations.** Vicchietti 2023 has 141 OpenAlex citations. — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1038/s41598-023-32664-8)

### Record: ADSZ (figshare 19091771)
- **Repository.** "Alzheimer's disease and Schizophrenia" by Aruane Pineda and Caroline Alves, v1, 2022-01-29, **CC0**, one file `dataset.zip` (18 MB). The schizophrenia part is a copy of the Moscow State University set. — [figshare API](https://api.figshare.com/v2/articles/19091771)
- **AD part (Alves et al. 2022).** "128 Hz and a duration of eight seconds for each individual and at 19 channels (Fp1…O2)". It is split into 24 healthy elderly (72 ± 11 y) and 24 AD (69 ± 16 y) diagnosed by NINCDS-ADRDA and DSM-III-R. It cites Pritchard, Duke & Coburn 1991 and the Campanharo group's earlier work as sources. — [Alves et al. arXiv 2110.06140 (PDF text)](https://arxiv.org/abs/2110.06140)
- **Likely overlap.** ADSZ and ADFSU share the same origin (FSU/Pritchard), the same 128 Hz, 19 channels and 8-s format, and the same research group (Campanharo co-authors). The subject-level overlap is UNVERIFIED but **highly likely**, so the two should not be treated as independent cohorts. LEAD nevertheless uses both as separate downstream datasets (ADSZ: 48 subjects, 6.80 min in total). — [LEAD arXiv](https://arxiv.org/html/2502.01678)

### Record: P-ADIC (Dryad doi:10.5061/dryad.8gtht76pw), Israel
- **Repository.** "EEG p-adic quantum potential accurately identifies depression, schizophrenia and cognitive decline". Dryad version 6, published 2022-10-27, **CC0**. — [Dryad API](https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76pw)
- **Cohort.** "230 participants including 28 with major depression, 42 with schizophrenia, 65 with cognitive impairment, and 95 controls". The cognitive-impairment group is MCI or AD by NIA-AA criteria; the dataset abstract does not give the AD/MCI split. Controls are people who had a routine EEG "due to indications unrelated to neuropsychiatric diseases", so they are clinical referrals, not volunteers. — [Dryad API](https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76pw)
- **Recordings.** Retrospective routine EEGs from 2011–2019. "Nihon Koden surface EEG (19-electrode standard…10-20) with a sampling frequency of 500 Hz… resting with open and closed eyes". — [Dryad API](https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76pw)
- **Use.** LEAD counts 249 subjects and 75.39 h, and uses P-ADIC for pre-training. — [LEAD arXiv](https://arxiv.org/html/2502.01678)
- **Paper.** Shor et al. 2021 PLoS ONE (48 citations). — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1371/journal.pone.0255529)

### Record: AD-Auditory (OpenNeuro ds005048 v1.0.1; subset ds003800 v1.0.0), Tehran, Iran
- **ds005048.** "40Hz Auditory Entrainment", v1.0.1 (2025-04-10), CC0, task `40HzAuditoryEntrainment`, 35 subjects. — [OpenNeuro ds005048](https://openneuro.org/datasets/ds005048/versions/1.0.1)
  - Groups in participants.tsv: Normal 10, MCI 6, Mild AD 16, Moderate AD 1, and 2 with "-" (no label). — [participants.tsv](https://openneuro.org/crn/datasets/ds005048/snapshots/1.0.1/files/participants.tsv)
  - **Label/MMSE inconsistencies:** sub-21 is "Mild AD" with MMSE 30, sub-24 is "Moderate AD" with MMSE 23, and some "Normal" subjects have MMSE 24. — [participants.tsv](https://openneuro.org/crn/datasets/ds005048/snapshots/1.0.1/files/participants.tsv)
- **ds003800.** The earlier release covers 13 subjects with no group labels (Group = n/a). Recordings are 19 monopolar channels in the 10-20 system, earlobe reference, 250 Hz, impedance <20 kΩ. The protocol has six 40-s trials of 40-Hz amplitude-modulated 5-kHz tone, interleaved with 20-s silences (340 s), plus a **1-min eyes-open rest** (missing for subjects 6 and 13). Files are preprocessed with Makoto's pipeline (1-Hz high-pass, ASR, average reference). — [OpenNeuro ds003800](https://openneuro.org/datasets/ds003800/versions/1.0.0)
- **Paper.** Lahijanian, Aghajan & Vahabi 2024, Sci Rep 14:13153 (32 citations). — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1038/s41598-024-63727-z)
- **Use.** LEAD uses it for pre-training (35 subjects, 5.20 h, ASSR paradigm). — [LEAD arXiv](https://arxiv.org/html/2502.01678)

### Record: CNBPM (private)
- **Description.** 189 subjects (HC/MCI/AD), resting-state, 19 channels, 256 Hz, 19.51 h. LEAD: "a private dataset and can be obtained by contacting the original authors". The source paper is Amezquita-Sanchez et al. 2019, J Neurosci Methods 322:88–95 (128 citations). — [LEAD arXiv](https://arxiv.org/html/2502.01678); [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1016/j.jneumeth.2019.04.013)

### Record: Isfahan MCI (MISP, Isfahan University of Medical Sciences, Iran)
- **Description.** 27 subjects (16 normal, 11 MCI) aged 60–77, recruited from cardiac catheterization units at Sina and Nour hospitals. Diagnosis by Petersen criteria, with MMSE 21–26 for MCI and >26 for normal. **Eyes closed, 30 min**, 19 channels in the 10-20 system on a Galileo NT (EBneuro), 256 Hz, EDF. Download is a public Google Drive link, with an extra 34-patient set on a separate link. No licence is stated. Users are asked to cite Kashefpoor et al. 2016 (J Med Signals Sens 6:25–32) and 2019 (BSPC 53:101559). — [MISP page](https://misp.mui.ac.ir/en/eeg-data)

### Record: Lazarou HD-EEG (Zenodo 10.5281/zenodo.4316608), Thessaloniki
- **Description.** Open part: 4 sample subjects (AD, MCI, SCD, HC), CC BY 4.0, published 2020-12-23. Full set on request: 33 healthy elders, 34 SCD, 79 MCI, 48 AD and 36 healthy young participants, from GAADRD and the **1st Dept. of Neurology, AHEPA**, Thessaloniki. 15-min resting EEG (EO and EC), EGI GES 300 with 256 channels. AD diagnosed by NINCDS-ADRDA and DSM-V. — [Zenodo API](https://zenodo.org/api/records/4316608)
- **Paper.** Lazarou et al. 2020, Brain Sci 10:392. — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.3390/brainsci10060392)

### Record: TDBRAIN (brainclinics.com; Synapse syn25671079)
- **Description.** 1,274 psychiatric patients (5–89 y), collected 2001–2021: MDD 378, ADHD 253, SMC 63, OCD 70. Each has 2 min eyes open and 2 min eyes closed of raw EEG. "Thirty percent of clinical and treatment outcome data will remain blinded". Download is via brainclinics.com/resources and needs ORCID credentials. "Access… requires that you are a registered Synapse user and agree to the [DUA]". — [Synapse wiki (REST)](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25671079/wiki/610278)
- **Paper.** van Dijk et al. 2022 Sci Data 9:333 (158 citations). — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1038/s41597-022-01409-z)
- **Use.** LEAD: 1,273 subjects at 500 Hz, aligned to 19 channels, used for pre-training. — [LEAD arXiv](https://arxiv.org/html/2502.01678)
- **Channel count.** I recall the native montage as 26 channels; Medformer instead says "33 channels" (which likely counts EOG/EMG etc.). UNVERIFIED. — [Medformer README](https://github.com/DL4mHealth/Medformer)

### Record: PEARL-Neuro (OpenNeuro ds004796 v1.1.0), Poland
- **Description.** 192 healthy middle-aged adults (50–63) genotyped for APOE/PICALM, with an EEG and fMRI subgroup of 79. Tasks: rest (EO/EC), MSIT and Sternberg. CC0. Version 1.1.0 (06/2025) corrected markers in the resting-state files. — [OpenNeuro ds004796](https://openneuro.org/datasets/ds004796/versions/1.1.0)
- **Descriptor.** Dzianok & Kublik 2024, Sci Data 11:276. — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1038/s41597-024-03106-5)
- **Unverified details.** The 128-channel BrainProducts montage is UNVERIFIED; LEAD lists 1000 Hz and 19 aligned channels. — [LEAD arXiv](https://arxiv.org/html/2502.01678)

### Record: OpenNeuro ds007427 v1.0.2 (Colombia, PSEN1-E280A)
- **Description.** "Comprehensive methodology for sample enrichment in EEG biomarker studies for Alzheimer's risk classification", v1.0.2 (2026-08-12), CC0, task "CE". The README defines groups G1 (asymptomatic PSEN1-E280A carriers) and G2 (matched non-carriers). However, participants.tsv uses `CTR` and `DCL` prefixes, and many rows are empty. — [OpenNeuro ds007427](https://openneuro.org/datasets/ds007427/versions/1.0.2); [participants.tsv](https://openneuro.org/crn/datasets/ds007427/snapshots/1.0.2/files/participants.tsv)
- **Paper.** Henao Isaza et al. 2026, PLoS ONE 21(3):e0343722. — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1371/journal.pone.0343722)

### Record: Meghdadi features (Mendeley Data 10.17632/wttpypkctg.2)
- **Description.** "Resting State EEG Biomarkers of Cognitive Decline (PLOS ONE – INSPECDS)", v2 (2020-12-14), CC BY 4.0, from Advanced Brain Monitoring Inc. One CSV (16.8 MB) of EEG measurements, i.e. derived features, not raw EEG. — [Mendeley API](https://data.mendeley.com/public-api/datasets/wttpypkctg)
- **Paper.** Meghdadi et al. 2021 PLoS ONE 16(2):e0244180 (283 citations). — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1371/journal.pone.0244180)

### Record: "Cognision" datasets
- **Status.** I found no public dataset named Cognision-ERP or Cognision-rsEEG. COGNISION is Neuronetrix's handheld ERP/qEEG system, evaluated as an AD biomarker in a sponsored trial (NCT00938665). — [ClinicalTrials.gov NCT00938665](https://clinicaltrials.gov/study/NCT00938665)
- **Not in LEAD.** The current LEAD dataset list does not include Cognision data. Marco Cecchi (Cognision) is a co-author. — [LEAD README](https://github.com/DL4mHealth/LEAD)
- **Not in ADformer.** ADformer v1 used "5 datasets with 525 subjects" without naming them. v3 uses ADFTD, CNBPM, P-ADIC and CAUEEG (1,713 subjects). — [ADformer v1 abstract](https://arxiv.org/abs/2409.00032v1); [ADformer HTML](https://arxiv.org/html/2409.00032)

### Inferences (Q1)
- No version of ds004504 changes the signals, so the version only matters for citation. Cite v1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9) and state that the EEG data are identical to v1.0.0–1.0.8, which lets results be compared with Medformer (v1.0.6) and LEAD (v1.0.8).
- The FTD MMSE sd of 8.22 should be reported as an erratum (the correct value is 2.64) in our methods table.
- CN MMSE is uniformly 30, so MMSE is a perfect label proxy and must never enter the feature set.
- ds006036 is a second recording of the same people, so combining it with ds004504 without grouping by `participant_id` would leak subjects. LEAD's merged "ADFTD" must be read with this in mind.
- ADFSU, ADSZ and APAVA are too short (8 s, 8 s, ~2.4 min of pre-selected epochs) and too narrow-band (ADFSU 0.5–30 Hz) to reproduce a pipeline built on ~13-min, 0.5–45 Hz recordings. They are usable at most as small "stress tests" for AD vs CN.

### Gaps (Q1)
- I could not download BrainLat files anonymously (HTTP 403). So the EEG-subset demographics and MMSE/MoCA values, the released sampling rate, the channel count (128 plus EOG?) and per-file duration are UNVERIFIED and need checking after login.
- CAUEEG: the number of recordings labelled `ad` (vs other dementias) and `ftd`/`bvftd` is not reported in the paper (it is in `annotation.json` after access). The CAUEEG licence text is not public.
- P-ADIC: whether the AD vs MCI split is in the files is unverified.
- APAVA: channel labels and eye condition are unverified.
- ADFSU/ADSZ: subject overlap is unverified.

## Q2 — Which datasets can serve as an independent external test set (19-ch 10-20, resting eyes-closed)?

### Takeaway
- **BrainLat** is the only openly downloadable cohort that is independent of AHEPA (different continent, device and team), records resting eyes-closed, and contains AD, FTD and CN. It supports external tests for all three tasks: AD vs CN (35 vs 46), FTD vs CN (19 vs 46) and AD vs FTD (35 vs 19). The price is projecting the Biosemi 128-channel cap onto the 19 standard 10-20 positions.
- **CAUEEG** is the best second external cohort for AD/dementia vs CN. It has a native 19-channel 10-20 montage and large n, and eyes-closed segments can be pulled out with its event files. But access is by request with ethics approval, and its "dementia" class mixes AD and vascular dementia.
- Everything else is either not independent (ds006036), not resting (ds005048), too short or band-limited (ADFSU, ADSZ, APAVA), MCI-only (Isfahan), or private or only available on request (CNBPM, Lazarou full set).

### Cited Findings
- **BrainLat compatibility.**
  - Condition matches: "resting-state, eyes-closed EEG was recorded for ten minutes". — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
  - Montage does not match natively: 128-channel Biosemi Active-Two with linked-mastoid acquisition. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
  - LEAD shows a workable mapping: "For datasets employing different montages (e.g., Biosemi), we select the 19 closest channels in 3D coordinates" to Fp1…O2. — [LEAD README](https://github.com/DL4mHealth/LEAD)
  - EEG subjects per group: AD 35 / bvFTD 19 / HC 46, recorded at 2 sites (Argentina, Chile). — [Synapse REST](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340)
- **Age shift.** In the whole BrainLat cohort, AD patients are older (72.2 ± 7.9) than ds004504 AD (66.4 ± 7.9). Age is not given for the EEG subset. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/); [ds004504 README](https://openneuro.org/datasets/ds004504/versions/1.0.9)
- **CAUEEG compatibility.** 19 EEG channels with standard 10-20 names, average reference, 200 Hz, EDF. Events include "Eyes Closed"/"Eyes Open"/"Photic On" with sample indices, so eyes-closed resting segments can be extracted. — [caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset); [CAUEEG PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf)
- **CAUEEG FTD labels.** `ftd` and `bvftd` codes exist, but their counts are not reported. — [CAUEEG PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf)
- **ds006036 is the same people.** It has the same participant IDs and the same session as ds004504, so it is not an independent cohort. — [ds006036 README](https://openneuro.org/datasets/ds006036/versions/1.1.0)
- **P-ADIC.** 19-channel Nihon Kohden at 500 Hz (the same brand and rate as AHEPA), routine EEG with eyes open and closed. Its 65 "cognitive impairment" subjects pool MCI and AD, and its controls are clinical referrals. — [Dryad API](https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76pw)
- **APAVA.** 16 channels, 5-s pre-selected epochs, 12 AD vs 11 HC. — [Smith 2017](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0186164)
- **ADFSU and ADSZ.** 19 channels at 128 Hz, but 8-s segments only, band-limited to 30 Hz. — [Vicchietti 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10199940/); [Alves 2022](https://arxiv.org/abs/2110.06140)
- **AD-Auditory.** 19 channels at 250 Hz, but recorded during 40-Hz auditory stimulation, with a 1-min eyes-open rest only in ds003800. — [ds003800](https://openneuro.org/datasets/ds003800/versions/1.0.0)
- **Literature on external testing.** Datasets are trivially separable by "dataset identity" (1.000 decoding accuracy). This strongly motivates training on one cohort and testing on another rather than pooling cohorts. — [Zare 2026 arXiv](https://arxiv.org/abs/2607.24519)

### Inferences
- **Ranking of external candidates.**

| Rank | Dataset | AD vs CN | FTD vs CN | AD vs FTD | Montage fit | Condition fit | Access effort |
|---|---|---|---|---|---|---|---|
| 1 | BrainLat | 35 vs 46 | 19 vs 46 (bvFTD) | 35 vs 19 | 128→19 nearest-electrode projection needed | ✔ EC rest, 10 min | low: free Synapse login |
| 2 | CAUEEG | dementia 311 vs normal 459 recordings (AD subset ?) | ftd/bvftd counts ? (likely small) | ? | ✔ native 19-ch 10-20 | partial: extract EC segments from routine EEG | medium/high: form + local ethics approval |
| 3 | P-ADIC | impairment 65 (AD+MCI) vs 95 clinical controls | ✘ | ✘ | ✔ native 19-ch, Nihon Kohden, 500 Hz | partial: EO+EC routine | low: open CC0 |
| 4 | APAVA | 12 vs 11 | ✘ | ✘ | 16 of 19 channels | epochs only | low |
| 5 | ADFSU (or ADSZ, not both) | 80 vs 12 (one eye condition) | ✘ | ✘ | ✔ 19-ch | 8 s only, ≤30 Hz | low |

- **Precision of an external test (my normal-approximation calculation, assuming accuracy ≈ 0.80).**
  - BrainLat AD vs CN (n = 81): 95% CI half-width ≈ ±0.087.
  - BrainLat FTD vs CN (n = 65): ≈ ±0.097.
  - BrainLat AD vs FTD (n = 54): ≈ ±0.107.
  - For comparison, internal LOSO on ds004504: AD vs CN (n = 65) ≈ ±0.097, FTD vs CN (n = 52) ≈ ±0.109, AD vs FTD (n = 59) ≈ ±0.102.
  - So BrainLat roughly doubles the subject-level evidence per task.
- **Harmonisation needed for a frozen-model external test.** All of these steps must be fitted on AHEPA training folds only:
  - common 19 channels (nearest Biosemi electrode to each 10-20 position, or spherical-spline interpolation to the 10-20 positions);
  - a common reference (average or linked-mastoid);
  - a common band (0.5–40 Hz, since BrainLat was filtered to 40 Hz) and resampling (e.g. 250 Hz or 200 Hz, so CAUEEG's 200 Hz can be included);
  - identical epoch length and artefact handling.
- **Reporting.** Report the results with no recalibration. Separately and clearly labelled, optionally report per-site feature standardisation, which uses only unlabeled target-site statistics.
- **FTD caveat.** BrainLat's FTD group is bvFTD by design, while the AHEPA FTD subtype is unspecified. Any FTD external-validation result should carry this caveat.

### Gaps
- The BrainLat EEG subset's age, sex and MoCA by group, and its exact channel count after BIDS conversion, need checking once logged in.
- CAUEEG's counts of `ad` and `ftd` recordings, and how many recordings have ≥2–3 min of clean eyes-closed signal, are unknown.
- No open external cohort uses the 19-channel Nihon Kohden setup *and* includes FTD. The perfect montage match exists only for AD/dementia (CAUEEG, P-ADIC).

## Q3 — Practical access requirements and timelines (request-based / login datasets)

### Takeaway
BrainLat EEG can be downloaded the same day after a free Synapse login: no DUA or access requirement is attached to the EEG folder, and the licence is CC0. CAUEEG needs a Google-form request **plus proof of local ethics-committee approval**. In practice the timeline is set by the requester's own IRB (for a Brazilian group, CEP/CONEP), and the providers publish no turnaround time. TDBRAIN needs an ORCID login and a DUA. The Lazarou full set and CNBPM are available only by e-mail to the authors.

### Cited Findings
- **BrainLat.** "EEG data can be accessed directly in the data folder". The MRI needs a Google form or an e-mail to Guido Roccati. The licence is CC0. — [Synapse wiki (REST)](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340/wiki/624187)
  - The accessRequirement endpoint returns 0 for the project and for the EEG folder, and anonymous download gives HTTP 403, so a Synapse login is needed. — [Synapse REST](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51549340/accessRequirement)
- **CAUEEG.** "approval from the local ethics committee is required. After reviewing the response, we will send you a mail with a download link and password". Use is "only academic and research purposes". — [caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset)
  - A third-party paper says access is "available to qualified academic researchers upon reasonable request". — [web search summary](https://arxiv.org/html/2502.01678v4)
- **TDBRAIN.** Download through brainclinics.com/resources, which needs ORCID credentials. Access requires "that you are a registered Synapse user and agree to the following terms and conditions" (DUA PDF). — [Synapse wiki (REST)](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn25671079/wiki/610278)
- **Lazarou HD-EEG.** Only 4 sample recordings are open. The rest are by request (per the Zenodo description and web-search summary). — [Zenodo API](https://zenodo.org/api/records/4316608)
- **CNBPM.** "can be obtained by contacting the original authors". — [LEAD arXiv](https://arxiv.org/html/2502.01678)

### Inferences
- **Suggested timeline (estimates, not provider commitments).**
  - BrainLat: day 0–1 (create a Synapse account, download about 135–160 recordings).
  - CAUEEG: weeks to months. The form itself is quick; the bottleneck is obtaining or adapting a local ethics approval for secondary use of anonymised data.
  - Because of that lag, the CAUEEG request should be filed now, in parallel, so it does not become the critical path.
- **Licence note.** Neither ADFSU (OSF 2v5md) nor APAVA (OSF jbysn) has a licence set on OSF. Redistributing derived files would need care, though analysing and citing them is standard practice.

### Gaps
- No published turnaround time exists for CAUEEG or the BrainLat MRI forms.
- I did not verify whether Synapse requires "certified user" status for this project's downloads. The API shows no access requirement, but I did not test this logged in.

## BibTeX — dataset descriptors, dataset DOIs and papers cited

### Takeaway
Bibliographic data comes from the OpenAlex records and publisher/repository pages linked above. Entries whose DOI or details I could not confirm on a primary page are flagged `note = {UNVERIFIED ...}`.

### Cited Findings
Metadata sources: [OpenAlex API](https://api.openalex.org/), [OpenNeuro API](https://openneuro.org/crn/graphql), [figshare](https://api.figshare.com/v2/articles/19091771), [Dryad](https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76pw), [Zenodo](https://zenodo.org/api/records/4316608), [Mendeley](https://data.mendeley.com/public-api/datasets/wttpypkctg), [OSF](https://osf.io/jbysn/), [Synapse](https://www.synapse.org/Synapse:syn51549340/wiki/624187).

```bibtex
% ---------- AHEPA (ds004504 / ds006036) ----------
@article{miltiadous2023dataset,
  author  = {Miltiadous, Andreas and Tzimourta, Katerina D. and Afrantou, Theodora and Ioannidis, Panagiotis and Grigoriadis, Nikolaos and Tsalikakis, Dimitrios G. and Angelidis, Pantelis and Tsipouras, Markos G. and Glavas, Euripidis and Giannakeas, Nikolaos and Tzallas, Alexandros T.},
  title   = {A Dataset of Scalp {EEG} Recordings of {Alzheimer's} Disease, Frontotemporal Dementia and Healthy Subjects from Routine {EEG}},
  journal = {Data}, year = {2023}, volume = {8}, number = {6}, pages = {95},
  doi     = {10.3390/data8060095}
}
@misc{ds004504_v109,
  author = {Miltiadous, Andreas and Tzimourta, Katerina D. and Afrantou, Theodora and Ioannidis, Panagiotis and Grigoriadis, Nikolaos and Tsalikakis, Dimitrios G. and Angelidis, Pantelis and Tsipouras, Markos G. and Glavas, Evripidis and Giannakeas, Nikolaos and Tzallas, Alexandros T.},
  title  = {A dataset of {EEG} recordings from: {Alzheimer's} disease, Frontotemporal dementia and Healthy subjects},
  howpublished = {OpenNeuro, dataset ds004504, version 1.0.9}, year = {2026},
  doi    = {10.18112/openneuro.ds004504.v1.0.9}
}
@article{miltiadous2023dicenet,
  author  = {Miltiadous, Andreas and Gionanidis, Emmanouil and Tzimourta, Katerina D. and Giannakeas, Nikolaos and Tzallas, Alexandros T.},
  title   = {{DICE-Net}: A Novel Convolution-Transformer Architecture for {Alzheimer} Detection in {EEG} Signals},
  journal = {IEEE Access}, year = {2023}, volume = {11}, pages = {71840--71858},
  doi     = {10.1109/ACCESS.2023.3294618}
}
@article{ntetska2025complementary,
  author  = {Ntetska, Aimilia and Miltiadous, Andreas and Tsipouras, Markos G. and Tzimourta, Katerina D. and Afrantou, Theodora and Ioannidis, Panagiotis and Tsalikakis, Dimitrios G. and Sakkas, Konstantinos and Oikonomou, Emmanouil D. and Grigoriadis, Nikolaos and Angelidis, Pantelis and Giannakeas, Nikolaos and Tzallas, Alexandros T.},
  title   = {A Complementary Dataset of Scalp {EEG} Recordings Featuring Participants with {Alzheimer's} Disease, Frontotemporal Dementia, and Healthy Controls, Obtained from Photostimulation {EEG}},
  journal = {Data}, year = {2025}, volume = {10}, number = {5}, pages = {64},
  doi     = {10.3390/data10050064}
}
@misc{ds006036_v110,
  author = {Ntetska, Aimilia and Miltiadous, Andreas and Tzallas, Alexandros T. and Tzimourta, Katerina D. and others},
  title  = {A complementary dataset of open-eyes {EEG} recordings in a photo-stimulation setting from: {Alzheimer's} disease, Frontotemporal dementia and Healthy subjects},
  howpublished = {OpenNeuro, dataset ds006036, version 1.1.0}, year = {2026},
  doi    = {10.18112/openneuro.ds006036.v1.1.0}
}
@article{miltiadous2026ahepa,
  author  = {Miltiadous, Andreas and Ntetska, Aimilia and Aspiotis, Vasileios and Moustakli, Efthalia and Tsipouras, Markos G. and Tzallas, Alexandros T. and Giannakeas, Nikolaos and Glavas, Euripidis and Angelidis, Pantelis and Tzimourta, Katerina D.},
  title   = {The {AHEPA} {EEG} benchmark: setting the standard for machine learning in dementia diagnosis, a scoping review},
  journal = {Cognitive Neurodynamics}, year = {2026}, volume = {20}, number = {1}, pages = {95},
  doi     = {10.1007/s11571-026-10464-w}
}
% ---------- BrainLat ----------
@article{prado2023brainlat,
  author  = {Prado, Pavel and Medel, Vicente and Gonzalez-Gomez, Raul and Sainz-Ballesteros, Agust{\'i}n and Vidal, Victor and Santamar{\'i}a-Garc{\'i}a, Hernando and Moguilner, Sebastian and Mejia, Jhony and Slachevsky, Andrea and Behrens, Maria Isabel and Aguillon, David and Lopera, Francisco and Parra, Mario A. and Matallana, Diana and Maito, Marcelo Adri{\'a}n and Garcia, Adolfo M. and Custodio, Nilton and Funes, Alberto {\'A}vila and Pi{\~n}a-Escudero, Stefanie and Birba, Agustina and Fittipaldi, Sol and Legaz, Agustina and Iba{\~n}ez, Agust{\'i}n},
  title   = {The {BrainLat} project, a multimodal neuroimaging dataset of neurodegeneration from underrepresented backgrounds},
  journal = {Scientific Data}, year = {2023}, volume = {10}, pages = {889},
  doi     = {10.1038/s41597-023-02806-8}
}
@misc{brainlat_synapse,
  author = {Prado, Pavel and Medel, Vicente and Iba{\~n}ez, Agust{\'i}n},
  title  = {{BrainLat} dataset},
  howpublished = {Synapse, syn51549340}, year = {2023},
  doi    = {10.7303/syn51549340}
}
% ---------- CAUEEG ----------
@article{kim2023caueeg,
  author  = {Kim, Min-jae and Youn, Young Chul and Paik, Joonki},
  title   = {Deep learning-based {EEG} analysis to classify normal, mild cognitive impairment, and dementia: Algorithms and dataset},
  journal = {NeuroImage}, year = {2023}, volume = {272}, pages = {120054},
  doi     = {10.1016/j.neuroimage.2023.120054}
}
% ---------- APAVA ----------
@article{escudero2006mse,
  author  = {Escudero, Javier and Ab{\'a}solo, Daniel and Hornero, Roberto and Espino, Pedro and L{\'o}pez, Miguel},
  title   = {Analysis of electroencephalograms in {Alzheimer's} disease patients with multiscale entropy},
  journal = {Physiological Measurement}, year = {2006}, volume = {27}, number = {11}, pages = {1091--1106},
  doi     = {10.1088/0967-3334/27/11/004}
}
@article{smith2017binarisation,
  author  = {Smith, Keith and Ab{\'a}solo, Daniel and Escudero, Javier},
  title   = {Accounting for the complex hierarchical topology of {EEG} phase-based functional connectivity in network binarisation},
  journal = {PLoS ONE}, year = {2017}, volume = {12}, number = {10}, pages = {e0186164},
  doi     = {10.1371/journal.pone.0186164}
}
@misc{apava_osf,
  author = {Smith, Keith and Ab{\'a}solo, Daniel and Escudero, Javier},
  title  = {Data for 'Accounting for the complex hierarchical topology of {EEG} phase-based functional connectivity in network binarisation'},
  howpublished = {Open Science Framework, https://osf.io/jbysn/}, year = {2017},
  doi    = {10.17605/OSF.IO/JBYSN}
}
% ---------- ADFSU (Florida) and ADSZ ----------
@article{vicchietti2023computational,
  author  = {Vicchietti, M{\'a}rio Lucas and Ramos, Fernando Manuel and Betting, Luiz Eduardo and Campanharo, Andriana S. L. O.},
  title   = {Computational methods of {EEG} signals analysis for {Alzheimer's} disease classification},
  journal = {Scientific Reports}, year = {2023}, volume = {13}, pages = {8184},
  doi     = {10.1038/s41598-023-32664-8}
}
@misc{adfsu_osf,
  author = {Vicchietti, M{\'a}rio Lucas and others},
  title  = {Data from: Computational methods of {EEG} signals analysis for {Alzheimer's} disease classification},
  howpublished = {Open Science Framework, https://osf.io/2v5md/}, year = {2023},
  note   = {UNVERIFIED whether a DOI (10.17605/OSF.IO/2V5MD) was minted for this OSF project}
}
@article{pritchard1991altered,
  author  = {Pritchard, W. S. and Duke, D. W. and Coburn, K. L.},
  title   = {Altered {EEG} dynamical responsivity associated with normal aging and probable {Alzheimer's} disease},
  journal = {Dementia and Geriatric Cognitive Disorders}, year = {1991}, volume = {2}, pages = {102},
  note    = {Original source of the FSU recordings; DOI UNVERIFIED (not checked on a primary page)}
}
@article{alves2022adsz,
  author  = {Alves, Caroline L. and Pineda, Aruane M. and Roster, Kirstin and Thielemann, Christiane and Rodrigues, Francisco A.},
  title   = {{EEG} functional connectivity and deep learning for automatic diagnosis of brain disorders: {Alzheimer's} disease and schizophrenia},
  journal = {Journal of Physics: Complexity}, year = {2022}, volume = {3}, number = {2},
  doi     = {10.1088/2632-072X/ac5f8d},
  note    = {Article number (025001) UNVERIFIED}
}
@misc{adsz_figshare,
  author = {Pineda, Aruane and Alves, Caroline},
  title  = {{Alzheimer's} disease and Schizophrenia},
  howpublished = {figshare, dataset}, year = {2022},
  doi    = {10.6084/m9.figshare.19091771.v1}
}
% ---------- P-ADIC ----------
@article{shor2021padic,
  author  = {Shor, Oded and Glik, Amir and Yaniv-Rosenfeld, Amit and Valevski, Avi and Weizman, Abraham and Khrennikov, Andrei and Benninger, Felix},
  title   = {{EEG} p-adic quantum potential accurately identifies depression, schizophrenia and cognitive decline},
  journal = {PLoS ONE}, year = {2021}, volume = {16}, number = {8}, pages = {e0255529},
  doi     = {10.1371/journal.pone.0255529}
}
@misc{padic_dryad,
  author = {Benninger, Felix and Shor, Oded and Glik, Amir and Yaniv-Rosenfeld, Amit and Valevski, Avi and Weizman, Abraham and Khrennikov, Andrei},
  title  = {{EEG} p-adic quantum potential accurately identifies depression, schizophrenia and cognitive decline},
  howpublished = {Dryad, dataset}, year = {2022},
  doi    = {10.5061/dryad.8gtht76pw}
}
% ---------- AD-Auditory (Tehran) ----------
@article{lahijanian2024gamma,
  author  = {Lahijanian, Mojtaba and Aghajan, Hamid and Vahabi, Zahra},
  title   = {Auditory gamma-band entrainment enhances default mode network connectivity in dementia patients},
  journal = {Scientific Reports}, year = {2024}, volume = {14}, pages = {13153},
  doi     = {10.1038/s41598-024-63727-z}
}
@misc{ds005048,
  author = {Lahijanian, Mojtaba and Aghajan, Hamid and Vahabi, Zahra},
  title  = {40Hz Auditory Entrainment},
  howpublished = {OpenNeuro, dataset ds005048, version 1.0.1}, year = {2025},
  doi    = {10.18112/openneuro.ds005048.v1.0.1},
  note   = {Author list taken from the linked paper; dataset author field UNVERIFIED}
}
@misc{ds003800,
  title  = {Auditory Gamma Entrainment},
  howpublished = {OpenNeuro, dataset ds003800, version 1.0.0}, year = {2021},
  doi    = {10.18112/openneuro.ds003800.v1.0.0}
}
% ---------- CNBPM (private) ----------
@article{amezquita2019cnbpm,
  author  = {Am{\'e}zquita-S{\'a}nchez, Juan P. and Mammone, Nadia and Morabito, Francesco Carlo and Marino, Silvia and Adeli, Hojjat},
  title   = {A novel methodology for automated differential diagnosis of mild cognitive impairment and the {Alzheimer's} disease using {EEG} signals},
  journal = {Journal of Neuroscience Methods}, year = {2019}, volume = {322}, pages = {88--95},
  doi     = {10.1016/j.jneumeth.2019.04.013}
}
% ---------- Isfahan MCI ----------
@article{kashefpoor2016mci,
  author  = {Kashefpoor, Masoud and Rabbani, Hossein and Barekatain, Majid},
  title   = {Automatic Diagnosis of Mild Cognitive Impairment Using Electroencephalogram Spectral Features},
  journal = {Journal of Medical Signals and Sensors}, year = {2016}, volume = {6}, pages = {25--32},
  note    = {DOI UNVERIFIED (possibly 10.4103/2228-7477.175869)}
}
@article{kashefpoor2019dictionary,
  author  = {Kashefpoor, Masoud and Rabbani, Hossein and Barekatain, Majid},
  title   = {Supervised dictionary learning of {EEG} signals for mild cognitive impairment diagnosis},
  journal = {Biomedical Signal Processing and Control}, year = {2019}, volume = {53}, pages = {101559},
  note    = {DOI UNVERIFIED (expected 10.1016/j.bspc.2019.101559)}
}
% ---------- Lazarou HD-EEG ----------
@article{lazarou2020scd,
  author  = {Lazarou, Ioulietta and Georgiadis, Kostas and Nikolopoulos, Spiros and Oikonomou, Vangelis P. and Tsolaki, Anthoula and Kompatsiaris, Ioannis and Tsolaki, Magda and Kugiumtzis, Dimitris},
  title   = {A Novel Connectome-based Electrophysiological Study of Subjective Cognitive Decline Related to {Alzheimer's} Disease by Using Resting-state High-density {EEG} {EGI} {GES} 300},
  journal = {Brain Sciences}, year = {2020}, volume = {10}, number = {6}, pages = {392},
  doi     = {10.3390/brainsci10060392}
}
@misc{lazarou_zenodo,
  author = {Lazarou, Ioulietta and Georgiadis, Kostas and Nikolopoulos, Spiros and Oikonomou, Vangelis and Kompatsiaris, Ioannis},
  title  = {Resting-State High-Density {EEG} using {EGI} {GES} 300 with 256 Channels of Healthy Elders, People with Subjective and Mild Cognitive Impairment and {Alzheimer's} Disease},
  howpublished = {Zenodo}, year = {2020},
  doi    = {10.5281/zenodo.4316608}
}
% ---------- TDBRAIN, PEARL-Neuro, ds007427, Meghdadi ----------
@article{vandijk2022tdbrain,
  author  = {van Dijk, Hanneke and van Wingen, Guido and Denys, Damiaan and Olbrich, Sebastian and van Ruth, Rosalinde and Arns, Martijn},
  title   = {The two decades brainclinics research archive for insights in neurophysiology ({TDBRAIN}) database},
  journal = {Scientific Data}, year = {2022}, volume = {9}, pages = {333},
  doi     = {10.1038/s41597-022-01409-z}
}
@article{dzianok2024pearl,
  author  = {Dzianok, Patrycja and Kublik, Ewa},
  title   = {{PEARL-Neuro} Database: {EEG}, {fMRI}, health and lifestyle data of middle-aged people at risk of dementia},
  journal = {Scientific Data}, year = {2024}, volume = {11}, pages = {276},
  doi     = {10.1038/s41597-024-03106-5}
}
@misc{ds004796,
  author = {Dzianok, Patrycja and Kublik, Ewa},
  title  = {A Polish Electroencephalography, {Alzheimer's} Risk-genes, Lifestyle and Neuroimaging ({PEARL-Neuro}) Database},
  howpublished = {OpenNeuro, dataset ds004796, version 1.1.0}, year = {2025},
  doi    = {10.18112/openneuro.ds004796.v1.1.0}
}
@article{henaoisaza2026sample,
  author  = {Henao Isaza, Ver{\'o}nica and Aguillon, David and Tob{\'o}n Quintero, Carlos Andr{\'e}s and Lopera, Francisco and Ochoa G{\'o}mez, John Fredy},
  title   = {Comprehensive methodology for sample enrichment in {EEG} biomarker studies for {Alzheimer's} risk classification},
  journal = {PLoS ONE}, year = {2026}, volume = {21}, number = {3}, pages = {e0343722},
  doi     = {10.1371/journal.pone.0343722}
}
@misc{ds007427,
  title  = {Comprehensive methodology for sample enrichment in {EEG} biomarker studies for {Alzheimer's} risk classification},
  howpublished = {OpenNeuro, dataset ds007427, version 1.0.2}, year = {2026},
  doi    = {10.18112/openneuro.ds007427.v1.0.2}
}
@article{meghdadi2021rseeg,
  author  = {Meghdadi, Amir H. and Stevanovi{\'c} Kari{\'c}, Marija and McConnell, Marissa and Rupp, Greg and Richard, Christian and Hamilton, Joanne and Salat, David and Berka, Chris},
  title   = {Resting state {EEG} biomarkers of cognitive decline associated with {Alzheimer's} disease and mild cognitive impairment},
  journal = {PLoS ONE}, year = {2021}, volume = {16}, number = {2}, pages = {e0244180},
  doi     = {10.1371/journal.pone.0244180}
}
@misc{meghdadi_mendeley,
  author = {Meghdadi, Amir},
  title  = {Resting State {EEG} Biomarkers of Cognitive Decline ({PLOS ONE} - {INSPECDS})},
  howpublished = {Mendeley Data, V2}, year = {2020},
  doi    = {10.17632/wttpypkctg.2}
}
% ---------- Benchmark / method papers documenting dataset sources ----------
@inproceedings{wang2024medformer,
  author    = {Wang, Yihe and Huang, Nan and Li, Taida and Yan, Yujun and Zhang, Xiang},
  title     = {Medformer: A Multi-Granularity Patching Transformer for Medical Time-Series Classification},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)}, year = {2024},
  doi       = {10.48550/arXiv.2405.19363}
}
@article{wang2026lead,
  author  = {Wang, Yihe and Huang, Nan and Mammone, Nadia and Cecchi, Marco and Zhang, Xiang},
  title   = {{LEAD}: An {EEG} Foundation Model for {Alzheimer's} Disease Detection},
  journal = {Transactions on Machine Learning Research}, year = {2026},
  doi     = {10.48550/arXiv.2502.01678}
}
@misc{wang2024adformer,
  author = {Wang, Yihe and others},
  title  = {{ADformer}: A Multi-Granularity Spatial-Temporal Transformer for {EEG}-Based {Alzheimer} Detection},
  howpublished = {arXiv:2409.00032}, year = {2024},
  doi    = {10.48550/arXiv.2409.00032},
  note   = {Full author list UNVERIFIED}
}
@misc{zare2026negative,
  author = {Zare, Marzieh},
  title  = {A Negative-Control Protocol for Clinical {EEG} Foundation-Model Benchmarks: Dataset Identity and External-Cohort Stress Testing},
  howpublished = {arXiv:2607.24519}, year = {2026},
  doi    = {10.48550/arXiv.2607.24519}
}
```

### Inferences
- If the paper cites only one dataset version, use `ds004504_v109`, with a footnote that its EEG content is byte-identical to the v1.0.6/v1.0.8 versions used by Medformer and LEAD.

### Gaps
- DOIs for Kashefpoor 2016/2019 and Pritchard 1991 were not confirmed on primary pages, nor was an OSF DOI for 2v5md. They are flagged in the entries.

## Recommendation — keep, replace, or add?

### Takeaway
**Keep ds004504 as the primary training/development cohort, and add BrainLat as an independent external test set for all three tasks.** Optionally, file a CAUEEG request now as a second external cohort for AD/dementia vs CN. Do **not** replace ds004504. Do **not** present ds006036 as external validation, because it is the same 88 people.

### Cited Findings
- ds004504 is the only open, CC0 cohort with AD, FTD and CN under one eyes-closed 19-channel protocol, with about 13 min per subject. — [README](https://openneuro.org/datasets/ds004504/versions/1.0.9)
- It is the community benchmark: 445 descriptor citations, 46 ML studies, and subject-independent ("Validity 1") reference accuracies of AD vs CN 82.11%, FTD vs CN 75.18% and three-class 69.99%. — [OpenAlex](https://api.openalex.org/works/https://doi.org/10.3390/data8060095); [AHEPA review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13184051/)
- BrainLat's EEG has AD 35 / bvFTD 19 / HC 46, resting eyes-closed for 10 min, CC0, free Synapse login, Biosemi 128-channel cap. — [Synapse](https://www.synapse.org/Synapse:syn51549340/wiki/624187); [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10710425/)
- CAUEEG has 1,379 recordings / 1,155 patients with a native 19-channel 10-20 montage at 200 Hz. It is available by request with ethics approval, and contains mixed EO/EC/photic segments. — [caueeg-dataset README](https://github.com/ipis-mjkim/caueeg-dataset); [CAUEEG PDF](https://cau.scholarworks.kr/bitstream/2019.sw.cau/67619/1/Deep%20learning-based%20EEG%20analysis%20to%20classify%20normal,%20mild%20cognitive%20impairment,%20and%20dementia;%20Algorithms%20and%20dataset.pdf)
- ds006036 uses the same participants. — [ds006036 README](https://openneuro.org/datasets/ds006036/versions/1.1.0)
- Datasets carry a strong identity signature (decodable at 1.000), so pooled cross-dataset CV overstates generalisation. — [Zare 2026](https://arxiv.org/abs/2607.24519)

### Inferences — options with pros and cons for our study

**Option A — KEEP ds004504 only (status quo).**
- Pros:
  - Zero access effort.
  - Maximum comparability with 46+ papers, Medformer, LEAD and ADformer.
  - Native 19-channel 10-20 at 500 Hz, about 13 min per subject, which supports epoch-level training with subject-level aggregation.
  - Every version contains the same data.
- Cons:
  - Small subject-level n: AD vs CN 65, FTD vs CN 52, AD vs FTD 59, so LOSO accuracy CIs are about ±0.10.
  - Single site and single device.
  - Sex imbalance (CN 38% female vs AD 67%).
  - MMSE is a label proxy.
  - The README MMSE erratum.
  - Reviewers increasingly expect external validation.

**Option B — REPLACE ds004504 with another primary dataset.**
- Pros:
  - CAUEEG would give much larger n for AD/dementia vs CN and MCI.
- Cons:
  - No open alternative has AD, FTD and CN together with comparable recording length. BrainLat comes closest but has a non-10-20 montage and smaller per-group n for FTD (19).
  - CAUEEG lacks a usable FTD class (counts unknown), mixes conditions, and needs ethics approval.
  - Replacing would forfeit comparability with the existing benchmark literature.
- **Not recommended.**

**Option C — KEEP ds004504 + ADD BrainLat as a frozen external test set (recommended).**
- Pros:
  - The only open independent cohort enabling external AD vs CN (35/46), FTD vs CN (19/46) and AD vs FTD (35/19).
  - Different continent, amplifier and team, which tests real generalisation of both the classical and quantum classifiers.
  - Same condition (eyes-closed rest).
  - CC0, same-day access.
  - Subject-level evidence per task roughly doubles.
- Cons:
  - Needs a 128→19 channel projection (nearest electrode or spherical-spline), a common reference, band and sampling rate.
  - BrainLat's 0.5–40 Hz filtering caps features at 40 Hz.
  - Two sites (AR/CL) introduce extra heterogeneity.
  - AD patients are older (cohort mean 72.2 vs 66.4).
  - The FTD subtype is bvFTD only.
  - Expect a performance drop, which is itself a publishable finding.
- Effort: low access, moderate preprocessing.

**Option D — Option C + CAUEEG as a second external cohort (stretch).**
- Pros:
  - Native 19-channel 10-20 montage.
  - Hundreds of normal and dementia recordings, giving tight CIs for AD/dementia vs CN.
  - An Asian cohort adds diversity.
  - Literature shows classical features are competitive on CAUEEG (AUROC 0.734), a useful anchor for classical vs quantum comparisons.
- Cons:
  - Request plus local ethics approval, an uncertain timeline.
  - Its "dementia" class includes vascular and mixed dementia unless `ad` codes are filtered.
  - Eyes-closed segments must be extracted from routine recordings.
  - Only 200 Hz (enough for ≤45 Hz features).
  - Patient overlap between recordings, so use the no-overlap annotations or group by patient.

**Optional low-effort sensitivity analyses (not external validation).**
- ds006036, same subjects, eyes open with photic stimulation: a within-cohort condition-shift test, always grouped by participant_id.
- P-ADIC, open, Nihon Kohden, 500 Hz, 19 channels: an "impairment vs clinical control" test, only if AD vs MCI labels can be separated.
- Avoid ADFSU, ADSZ and APAVA as headline validation. They are 8-s or epoch-only, have short durations and a ≤30 Hz band (ADFSU), and ADFSU/ADSZ probably share an origin.

**Practical protocol suggestion for the paper.**
- Nested, subject-grouped CV on ds004504, matching the AHEPA review's C1–C7 criteria.
- Freeze the full pipeline: preprocessing, feature extraction, scaler, feature selection, the classical model and the quantum model or kernel.
- Apply it unchanged to BrainLat's harmonised 19 channels and report subject-level metrics with bootstrap CIs.
- Report the drop from internal to external performance separately for classical and quantum models.
- Cite ds004504 v1.0.9 with the note that the data are identical across versions.

### Gaps
- Whether the classical and quantum pipelines survive the Biosemi→10-20 projection is an empirical question. Check a pilot on BrainLat HC spectra against ds004504 CN spectra before committing.
- The exact BrainLat EEG-subset demographics and MoCA need checking after Synapse login, to decide whether age matching or covariate adjustment is needed.
