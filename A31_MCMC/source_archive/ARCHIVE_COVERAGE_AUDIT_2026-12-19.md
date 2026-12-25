# DQG 1.3 Revision 27 — archive coverage audit

**Date:** 19 December 2026  
**Purpose:** identify which A31 source records and numerical payloads are already available in the current ChatGPT archives, and distinguish those from the original Revision 27 production files recorded in Google Drive.

## 1. Drive connection status

The Google Drive connector is currently unavailable to this session. The connector search reports the Google Drive integration as disabled by the administrator and not available for installation. The supplied Drive folder URLs cannot be opened through the connected web reader either. No direct Drive file copy has been made in this audit.

## 2. Source records available in the current archive

The current conversation contains the following relevant records:

- `DQG13_A31_Exact_Source_Extraction.pdf` — generated 19 December 2026; records 28 research roots searched, 20,361 text/notebook files scanned, 25 ZIP archives inspected, 492 ZIP text members inspected, five six-configuration NPZ candidates and three distinct R3 NPZ payloads.
- `DQG13_A31_Production_Input_Audit.pdf` — read-only discovery record; identifies three distribution candidates and explicitly leaves final physical production-source selection open.
- `Dark_Quantum_Gravity_DQG_1_3_Final_Integrated_Revision_27.pdf` — documents the R27 21-pair, 420-row effective Yukawa transport table, the 72x72 and 120x120 population-weighted moment matrices, and the original Drive filenames and storage folders for the production outputs.

These reports provide source paths, dimensions, checksums and calculation descriptions. They are not the raw NPZ/CSV/JSON payloads.

## 3. R3 six-configuration NPZ source inventory

The extraction report records these three distinct files:

| Source file | Bytes | SHA-256 |
|---|---:|---|
| `DQG13_R3_A31_six_species_f_q_a.npz` | 41,521,600 | `10fb0f73d3758d59c1ce2542d5afb5d6a44c1075c49cd72f2d735a070169cbef` |
| `DQG13_R3_v2_six_species_f_q_a.npz` | 44,160,425 | `06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3` |
| `DQG13_R3_v3_moment_projected_f_q_a.npz` | 88,748,634 | `8095cea49bfeaeb3222a71b005accd9cef86babf797cd3990e041b2011b15309` |

The report describes the v2 occupation array as shape `(459, 6, 2401)` and the v3 occupation array as shape `(2099, 6, 1201)`. It preserves their recorded abundance vectors and does not rewrite or rescale them. These files are identified in the source report, but their original binary bytes are not present in the current archive ZIPs inspected for this audit.

## 4. Earlier archive material inspected

The following archives were inspected:

- `DQG_Apex_5_23_Six_Species_Full_Data_Reproducibility.zip`: contains earlier six-configuration factored distribution files and two explicitly labelled `NOT_PHYSICAL_R4` NPZ files. These are not the three R3 production NPZs above.
- `DQG_Apex_6_89_Reproducibility.zip`: contains `research/collision_matrices688.npz` with arrays `6_0` and `6_2` of shape 72x72 and `10_0` of shape 120x120. Its accompanying JSON defines the run as a post-chemistry classical dilute elastic mixture with an isotropic common event cross-section. It is an earlier calculation and is not the R27 population-weighted 21-pair collision-matrix payload.
- `Apex_6_45_Amplitude_Reproducibility.zip` and `Apex_6_46_Coupled_Channel_Reproducibility.zip`: contain earlier amplitude and coupled-channel research files. The latter's JSON describes a rank-one flux-normalized three-body continuum projection and states that it is not physical SU(2) matching across all species and partial waves.
- `Dark_Quantum_Gravity_Apex_R4_Evidence_Archive.zip`, `LR_Dark_Quantum_Continuum_V1_3_Supplement.zip`, and `DQG_1_3_FRG_BRST_CTP_Closure_Release.zip`: inspected for the requested raw R27 A31 payloads; they do not contain the original R3 NPZ files or the R27 420-row table and R27 collision-matrix NPZ.

The earlier matrices and amplitude packages are preserved as historical research material. They must not be substituted for the R27 production outputs.

## 5. R27 production files documented by the manuscript

The Revision 27 manuscript identifies the following production files and folders:

- `DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.csv`
- `DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.npz`
- `DQG_R27_A31_21PAIR_SUMMARY.json`

Drive folder: `DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA`.

It also identifies:

- `DQG_R27_A31_CANONICAL_21PAIR_INTEGRATION.csv`
- `DQG_R27_A31_POPULATION_WEIGHTED_TRANSPORT.csv`
- `DQG_R27_A31_CANONICAL_COLLISION_MATRICES.npz`
- `DQG_R27_A31_CANONICAL_TRANSPORT_SUMMARY.json`

Drive folder: `DQG_A31_R27_CANONICAL_TRANSPORT`.

The manuscript documents 420 rows across 21 unordered pairs and two effective Yukawa variants. It documents 72x72 and 120x120 matrices and 18 configured checks. These exact binary and tabular production files are documented by name, but they were not found in the current archive ZIPs inspected here.

## 6. Nine-category transfer status

| Category | Current archive finding |
|---|---|
| R3 six-configuration phase-space NPZ arrays | Source inventory and checksums present; original three binary payloads not found in inspected ZIPs |
| Configuration-resolved 21-pair physical amplitudes | Earlier amplitude research files present; complete R27 physical pair-amplitude payload not found |
| SU(2) multichannel 3-to-2 amplitudes and reaction data | Related research records exist; complete R27 machine-readable physical payload not located |
| Physical elastic-scattering inputs | Earlier elastic-mixture matrix package exists; R27 physical input payload not located |
| Physical Yukawa and scattering inputs | R27 manuscript and filenames documented; original transport table/NPZ not found |
| Collision kernels and vertex data | Related earlier research material exists; complete R27 source payload not located |
| R27 420-row transport table | Described and named in Revision 27 manuscript; raw CSV not found in inspected ZIPs |
| R27 72x72 and 120x120 collision matrices | Earlier matrices of these dimensions exist; exact R27 matrices not found |
| Transport summary JSON files | Named in Revision 27 manuscript; original R27 JSON files not found |

## 7. GitHub publication status

This audit is committed to `thinus283-ux/LR`, branch `dqg-1.3-revision-27`. Earlier commits on the same branch already contain the A31 runner/configuration source, the R3 NPZ source inventory and the mobile-friendly Drive transfer script.

**No statement in this audit claims that the nine physical payload groups have been fully uploaded.** The transfer can be completed once the original Drive files are available to the session or supplied as archive files. The existing MCMC records are not part of this copy operation and are not modified.

## 8. Abundance preservation

The current A31 canonical-abundance configuration records `Omega_D h^2 = 0.1149967320`. The source inventory and this audit do not rewrite the source NPZ arrays, alter accepted chains, or replace the canonical abundance with abundance values from other R3 records.
