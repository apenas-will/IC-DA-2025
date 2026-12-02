# Candidate EEG datasets for AD / FTD vs controls

Condensed from the research notes behind [literature_review.md](literature_review.md)
(full records, sources and BibTeX:
[`research_notes/…/public_eeg_dementia_datasets.md`](../research_notes/Revisão%20EEG%20demência%20clássico%20vs%20quântico/public_eeg_dementia_datasets.md)).
Searched on 2026-12-01. Facts marked "?" or UNVERIFIED were not confirmed on a primary page.

## Verified locally on the downloaded ds004504 v1.0.9 (2026-12-01)

| item | value |
|---|---|
| recordings (derivatives) | 88 `.set` files, 19 channels, 500 Hz; sha256 manifest in `data/raw/ds004504/MANIFEST.sha256` |
| groups (participants.tsv) | AD 36, FTD 23, CN 29 |
| sex (F/M) | AD 24/12, CN 11/18, FTD 9/14 (AD vs CN χ² ≈ 5.3, p ≈ 0.02) |
| age (mean ± sd) | AD 66.39 ± 7.89, CN 67.90 ± 5.40, FTD 63.65 ± 8.22 |
| MMSE (mean ± sd, range) | AD 17.75 ± 4.50 (4–23), CN 30.00 ± 0 (all 30), FTD 22.17 ± 2.64 (18–27). The README's FTD MMSE sd of 8.22 is the FTD *age* sd copied into the wrong field |
| duration (min) | mean AD 13.5, CN 13.9, FTD 12.0; minimum 5.1 (sub-003, AD) |
| ASR `boundary` events per recording | median 2.5–4 by group, max 56 |

Consequences for the pipeline: MMSE identifies CN perfectly and is never a feature; sex and age are
handled as confounds; the per-subject epoch pool is capped by the shortest recording
(≤ 76 non-overlapping 4-s epochs before boundary handling and rejection).

## Verified locally on the downloaded BrainLat EEG (2026-12-02)

| item | value |
|---|---|
| source | Synapse `syn53972960` ("EEG data"), groups 1_AD, 2_bvFTD, 5_HC; 142 file versions pinned in `conf/manifests/brainlat-2026-12-02.synapse.tsv`, bytes in `brainlat-2026-12-02.sha256` (9.3 GB) |
| folders | AD 35 (AR 16, CL 19), bvFTD 19 (AR 13, CL 6), HC 46 (AR 19, CL 27) |
| usable recordings | **86**: 14 HC (CL) are `.set` headers whose `.fdt` data file is missing from the release → HC 32 (AR 19, CL 13) |
| signal | Biosemi 128 channels (A1..D32), 512 Hz, already preprocessed (`s6_*` files), average reference, no boundary events, effective low-pass ~45 Hz; noise floor above 50 Hz ~15–60 dB above ds004504's |
| duration (min) | median AD 7.1 (2.4–11.3), HC 7.4 (4.5–11.0), bvFTD 7.0 (1.2–10.1); not the ~10 min of the descriptor |
| file layout | AD and bvFTD: `s6_sub-*_rs-HEP_eeg.set` (data embedded); HC: `s6_sub-*_rs_eeg.set` + `.fdt` |
| **amplitude** | median channel SD after harmonization: patients 4.4–5.3 µV, HC 1.3 µV in **both** sites (aligned with file layout, hence with group); ds004504 AD 7.4 vs CN 7.4 µV. Relative spectra are plausible (HC alpha 37 % vs ds004504 CN 45 %) → a gain difference introduced by processing; the frozen pipeline uses scale-free features only |
| age (mean ± sd) | AD 76.5 ± 7.6, bvFTD 69.9 ± 10.6, HC 69.8 ± 7.7 |
| sex (F/M) | AD 22/13, bvFTD 5/13 (+1 missing), HC 20/12 |
| education (y) | AD 9.3, bvFTD 14.2, HC 15.6 |
| MoCA (mean ± sd, n) | AD 17.0 ± 3.4 (29), bvFTD 21.9 ± 5.1 (14), HC 25.6 ± 3.2 (23); never a feature |
| metadata errors | bvFTD CSV lists sub-20009 twice (AR row kept, by the PIB/PSL = AR/CL markers of BrainLat's records) and omits sub-20011 (demographics missing); the bvFTD cognition CSV has `id` instead of `path` |
| epochs after preprocessing | valid epochs median 98–107 per group, minimum 16 (bvFTD); 14 subjects have fewer than the pool of 68; rejection 2–4.5 % (no group difference, p = 0.63) |

Consequences: the AD-vs-HC contrast is confounded with age (+6.7 y) and education (−6.3 y),
and with a processing-dependent amplitude scale. The external analysis therefore uses
scale-free features, reports an age-matched subset and per-site results, and requires at
least 15 valid epochs per subject (`docs/protocol.md` §12).

## Comparison of candidate datasets

### Takeaway
ds004504 is still the best primary cohort. It is the only fully open, CC0, BIDS dataset with AD, FTD and CN recorded under one protocol: 19-channel 10-20 montage, eyes closed, about 13 minutes per subject. It is also the de facto benchmark, with 445 citations of its descriptor and 46 ML papers in a 2026 scoping review. None of its version bumps (1.0.0 to 1.0.9) changed the EEG data. Among external cohorts, BrainLat is open after a free Synapse login: AD 35, bvFTD 19 and HC 46 subjects with EEG, resting eyes-closed, but on a Biosemi 128-channel cap. CAUEEG is much larger (1,379 recordings, 1,155 patients) but needs a request plus ethics approval, and it has no clean FTD class.

### Comparison table (each row is sourced in the per-dataset records of the notes; "?" = not verified)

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


## Which datasets can serve as an independent external test set (19-ch 10-20, resting eyes-closed)?

### Takeaway
- **BrainLat** is the only openly downloadable cohort that is independent of AHEPA (different continent, device and team), records resting eyes-closed, and contains AD, FTD and CN. It supports external tests for all three tasks: AD vs CN (35 vs 46), FTD vs CN (19 vs 46) and AD vs FTD (35 vs 19). The price is projecting the Biosemi 128-channel cap onto the 19 standard 10-20 positions.
- **CAUEEG** is the best second external cohort for AD/dementia vs CN. It has a native 19-channel 10-20 montage and large n, and eyes-closed segments can be pulled out with its event files. But access is by request with ethics approval, and its "dementia" class mixes AD and vascular dementia.
- Everything else is either not independent (ds006036), not resting (ds005048), too short or band-limited (ADFSU, ADSZ, APAVA), MCI-only (Isfahan), or private or only available on request (CNBPM, Lazarou full set).


## Practical access requirements and timelines (request-based / login datasets)

### Takeaway
BrainLat EEG can be downloaded the same day after a free Synapse login: no DUA or access requirement is attached to the EEG folder, and the licence is CC0. CAUEEG needs a Google-form request **plus proof of local ethics-committee approval**. In practice the timeline is set by the requester's own IRB (for a Brazilian group, CEP/CONEP), and the providers publish no turnaround time. TDBRAIN needs an ORCID login and a DUA. The Lazarou full set and CNBPM are available only by e-mail to the authors.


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
