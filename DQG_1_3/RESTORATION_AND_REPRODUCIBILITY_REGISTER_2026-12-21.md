# DQG 1.3.1 — integrated restoration and execution register

**Record date:** 21 December 2026  
**Canonical theory:** one continuous four-dimensional DQG 1.3.1 theory  
**Canonical abundance:** `Omega_D h^2 = 0.1149967320`  
**Common A44 coefficient:** `K32 = 2.266914804704392e3 GeV^-5`  
**Repository baseline audited:** `472b418dc5f6043ab64fa09be6a58f5c342be845`

This register brings the public evidence, source paths and next physical execution handoffs into one place. It is additive: it does not replace existing theory chapters, modify accepted inference samples, alter SPARC values, or change original R3/R27 source identities.

## 1. Completed results retained in the public record

| Component | Preserved result | Controlling record |
|---|---|---|
| Canonical six-state abundance | `Omega_D h^2 = 0.1149967320` | `DQG_1_3/COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md` |
| A44 common reaction coefficient | `K32 = 2.266914804704392e3 GeV^-5`; relative abundance residual `-9.7528456375e-8` | `A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json` |
| Accepted six-state inference | `R-1 = 0.019160`; 4,012 accepted samples; 9,333 recorded steps; 28.8% acceptance | `DQG_1_3/MCMC_ACCEPTANCE_AND_K32_COMPATIBILITY.md` |
| R0 finite-band CTP scope | Action-matched stress-energy, continuity and convergence records retained | `DQG_1_3/EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md` |
| R1–R2 spectrum and thresholds | 27/27 checks passed | `DQG_1_3/COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md` |
| R3 portable replay | v1: 11/11; v2: 16/16; v3: 16/16 | Same evidence ledger and R3 manifests |
| R27 effective transport | 21 pairs, two variants, ten velocity nodes, 420 records; 18/18 configured integration checks | `A31_MCMC/README.md` and source archive manifests |
| Test 6 | 23/23 checks passed, zero review items | `DQG_1_3/COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md` |
| Test 7 software package | 17/17 regression tests passed | `A31_MCMC/source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md` |
| Test 8 scattering engine | 39 channels, ten conserved blocks; ten numerical unitarity controls passed | `A31_MCMC/README.md` |
| A42 scalar lattice-potential reproduction | 11/11 checks passed at the published single-channel 0++ scope | `A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json` |
| Main-branch integrity | Latest audited main-branch workflow run #515 succeeded | https://github.com/thinus283-ux/LR/actions/runs/50883616432 |

The accepted chain, canonical abundance, and original R3/R27 source identities remain separate preserved records. No new MCMC execution is part of this register.

## 2. Half-pipe and multistream dynamics

The public repository already contains the numerical multistream component and its regression suite:

- Solver: `A31_MCMC/src/dqg_multistream_gravity.py`
- Tests: `tests/test_dqg_multistream_gravity.py`
- Test registration: `tests/test_dqg_multistream_gravity.py` is included in `Makefile` variable `TEST_MODULES`, run by `make verify`.

The solver constructs six species from an R3 occupation-source interface, tracks Lagrangian sheet coordinates, solves one common periodic self-gravity field, and records shell-crossing folds, turnaround, outgoing and returning stream speeds, species-resolved moments, mass, momentum and energy diagnostics. Its unit tests include stream interpenetration, common-source stress-energy identities, fold and turnaround diagnostics, and an R3-source builder test.

The next integration is the full cosmological-seed execution using the production six-state post-kinetic-decoupling distributions and the metric/visible-sector history. The current controlled periodic plane-symmetric run and synthetic-source tests are preserved as their own verified numerical component; they are not described as a completed cosmological halo run.

## 3. Physical A31 and Einstein–Boltzmann execution sequence

The following handoffs are the next physical execution sequence recorded by the repository. They require the source data listed in the right column; a software test or effective transport moment is not substituted for those physical records.

| Handoff | Present repository component | Physical input / execution required |
|---|---|---|
| Ten A31 coupled-channel input sets | Test 8 channel basis, source coverage index and scalar 0++ anchor | Five two-body-window NBS block archives and five multiparticle-first correlator/transition-data sets |
| Physical SU(2) differential amplitudes | Candidate R26 Yukawa grids, source hashes, reconstruction builder and production admission gate | Traceable lattice-matched amplitudes for the full 21-pair physical system, with their source and validation records |
| Updated R3 q-dependent production | A44 solver and R3 source runners using the current K32 | Re-execution of the production q-dependent six-state arrays from the physical source using the current common K32; retain original array identities alongside the new outputs |
| Canonical R27 collision archive | Effective R27 transport tables and archived collision-matrix reference | Generation and source registration of the production collision archive from the admitted physical amplitudes |
| Full spin-resolved collision operator | Physical-kinetics module, conservation projections and Jordan-frame mode interface | Complete q-, angle- and mode-resolved operator populated by the admitted physical amplitudes |
| Source-selected transfer functions | CLASS/Einstein–Boltzmann reference interfaces and GR control | Six-state source-selected transfer arrays through the coupled metric hierarchy |
| Interacting CMB/BAO likelihood | CAMB/CLASS and observational reference records | Same-branch DQG metric and six-state source likelihood, with the corresponding covariance and likelihood configuration |
| Cosmological halo evolution | Multistream solver, halo modules and baryonic source interfaces | Transfer-seeded cosmological initial conditions and live baryonic evolution using the same physical branch |
| Full observable spectra | CMB, lensing, matter-transfer and PRIMAT reference records | Spectra extracted from the completed interacting system, including the coupled dark-sector, Jordan-metric and visible-sector evolution |

### Current Test 7 scope

The Test 7 software regression is **17/17 PASS**. The uploaded preflight record separately states `PHYSICAL_CLOSURE_INPUTS_NOT_CONNECTED`. The flat-GR CLASS run is a successful reference control. The 65-point 0++ scalar lattice anchor and its unitarity result are single-channel evidence. The diagnostic coverage layers retain their own recorded conventions. These successful results remain valid at their stated scopes and are not re-labelled as the full physical hierarchy.

The controlling execution description is `A31_MCMC/source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md`; the source and byte-level identities are indexed in `A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json`.

## 4. Cosmological observables

The repository retains reference CAMB/CLASS TT, EE, TE and lensing-potential outputs, 2,501 multipoles, 240 matter-transfer samples, and the recorded PRIMAT values. The accepted inference record is preserved as listed above.

The reference outputs and the DQG-interacting outputs have distinct meanings. The full six-state, collision-coupled Jordan-frame hierarchy, its source-selected transfer arrays and same-branch CMB/BAO likelihood belong to the physical execution sequence in Section 3. The successful reference spectra remain part of the evidence record while that coupled execution is completed.

Controlling reference index: `DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/README.md`.

## 5. SPARC-175 — both scorecards retained

The SPARC chapter preserves the Revision 27 results, the 20 December 2026 meta-theory run and the five-fold prediction results as separate scorecards.

### 20 December meta-theory matched-nuisance result

| Metric | Result |
|---|---:|
| Galaxies / radii | **175 / 3,391** |
| Data chi-square | **8,983.748747672114** |
| Nominal reduced data statistic | **3.5706473559905065** |
| Pooled RMS | **10.276688071462267 km/s** |
| Pooled MAE | **4.8302565244120546 km/s** |
| Median galaxy RMS | **3.359967313792024 km/s** |
| Mean galaxy RMS | **5.09898385490587 km/s** |
| Physically feasible galaxy states | **175/175** |
| Successful SLSQP terminations | 169/175; the remaining six retained feasible states at their configured iteration boundary |

The run retained the single canonical abundance `0.1149967320`; it did not start or modify an MCMC chain.

### Revision 27 matched-nuisance result and controls

| Model | Data chi-square | Median galaxy RMS (km/s) | Mean galaxy RMS (km/s) | Pooled RMS (km/s) |
|---|---:|---:|---:|---:|
| DQG Revision 27 | 10,196.50 | 3.438 | 5.633 | 11.428 |
| NFW flat-halo-prior reference | 10,823.70 | 4.573 | 5.980 | 9.530 |
| Simple MOND fixed-a0 reference | 14,960.56 | 6.291 | 7.902 | 11.355 |

The five-fold photometric out-of-fold score remains separate: DQG pooled RMS 27.1030 km/s and MAE 19.3121 km/s; constant-state reference pooled RMS 72.9885 km/s and MAE 38.3007 km/s. In the separate three-model out-of-fold control table, simple MOND has pooled RMS 24.2738 km/s and NFW 46.2720 km/s. These are retained with their original prediction protocols rather than blended into the fitted-population scorecard.

Controlling records:

- `DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/README.md`
- `DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/META_THEORY_MATCHED_NUISANCE_2026-12-20.md`
- `DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/RESULTS/META_THEORY_MATCHED_NUISANCE_2026-12-20.json`
- `DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/RESULTS/REV27_SPARC_REPORTED_METRICS.json`

The full 20 December source/input/output ZIP supplied with this restoration is identified by SHA-256 `66ae5bf4471e07a505171d5c577493b754b2296d9fde87c6477aa0d284e2747a`. Its 18 manifest-listed files pass their checksums and its audit script returns PASS. A maintainer archive-integrity replay is recorded in `DQG_1_3/PEER_REVIEW/MAINTAINER_REPRODUCIBILITY_RECORD_2026-12-21.md`. The ZIP bytes are supplied alongside this record; the existing public SPARC directory retains its metrics, reports and prior scorecards.

## 6. Peer review and reproduction records

The independent reviewer checklist remains a blank reviewer-completion template. It is not filled with a simulated external review. The maintainer's archive-integrity replay is documented separately and records the exact package hash, commands, environment and outputs.

The current public tree includes the peer-review guide, checklist and repository metadata note. No external peer-reviewed publication is represented by this register. No release tag is created by this additive evidence update.

## 7. Preservation statement

This register does not change:

- `Omega_D h^2 = 0.1149967320`;
- `K32 = 2.266914804704392e3 GeV^-5`;
- accepted MCMC samples or their stored diagnostics;
- original R3 occupation arrays or R27 source records;
- any SPARC result table or successful validation record;
- the one unified DQG 1.3.1 theory description.

The physical execution sequence is organised around the existing equations, solver modules and preserved evidence so the next production run can append source-verified outputs to the same theory record.
