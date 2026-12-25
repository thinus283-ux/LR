# DQG 1.3 Revision 27 — research artifact register

This register identifies the source code, configurations, numerical evidence and reproducibility entry points for the Revision 27 repository.

| Artifact | Repository location | Role |
|---|---|---|
| DQG 1.3 integrated meta-theory | `DQG_1_3/META_THEORY.md` | Unified physical architecture, equations, research chain, validation and operating guide |
| Canonical Test 7 notebook | `A31_MCMC/colab/DQG13_A31_Test_7.ipynb` | Sole one-click Test 7 Colab entry point; configured software/control suite FULL PASS |
| A31 canonical cosmology and A44 rate | `A31_MCMC/config/dqg13_a31_current_abundance.yaml` | A31 Cobaya/CAMB model connected to the current common K32 and canonical abundance |
| R26 common-scale A31 ledger | `A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json` | Canonical A31 channel order, degeneracies, common-scale masses and confinement scale |
| A31 Cobaya component | `A31_MCMC/src/dqg_six_species.py` | Cosmology bridge source |
| R3 v1/v2/v3 execution programs | `A31_MCMC/source_archive/R3_execution/` | Archived execution programs |
| R3 execution evidence | `A31_MCMC/source_archive/R3_execution/` | Machine-readable execution summary and replay records |
| R3 array inventory | `A31_MCMC/source_archive/R3_NPZ_SOURCE_INVENTORY_2026-12-19.json` | Source identity and array dimensions |
| R3 numerical manifest | `A31_MCMC/source_archive/R3_NUMERICAL_DATA_MANIFEST_2026-12-19.json` | Per-file hashes, dimensions, moment residuals and matrix reference |
| R3 numerical audit | `A31_MCMC/source_archive/R3_NUMERICAL_AUDIT_2026-12-19.md` | Human-readable numerical data summary |
| Full data verifier | `A31_MCMC/source_archive/verify_dqg13_r3_archive.py` | Hash, dimensions, finite values, grids and moment checks |
| Original R3 archive | GitHub Release asset, tag `v1.3.27-r3-data` | Original occupation arrays, R3 production notebook/source and A44 records |
| Accepted inference record | `notebooks/DQG_1_3_Accepted_Inference_Record.ipynb` | Read-only accepted inference summaries |
| R27 transport audit | `notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb` | Read-only saved R27 transport audit |
| Gauge-to-geometry derivation | `DQG_1_3/GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md` | Trace anomaly, A31 composite stress-energy, causal metric response and gauge-correlation structure |
| CTP/2PI and R0–R5 mathematical closure | `DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md` | Closed-time-path, 2PI/Kadanoff–Baym derivation, stress-energy conservation and stage-by-stage execution scope |

## Original R3 occupation arrays

| Dataset | Dimensions `(a, species, q)` | SHA-256 |
|---|---:|---|
| R3 v1 | `(419, 6, 2400)` | `fd7939bc979bc06b2ceb220196cd7fc49eb8a7f441648405263e4fef8f440cba` |
| R3 v2 | `(459, 6, 2401)` | `943bdf0524f57fc9ba242043dcbfbf84868daa899684e82609fab1a164e01b96` |
| R3 v3 | `(2099, 6, 1201)` | `bb641dd8f160d2288bcd143e5eea04ad055a6a77501e9acde89e1e04e1e6f9a8` |

The three saved R3 datasets retain their own direct moment-sum outputs as A44 effective kinetic-equilibrium diagnostics. Those diagnostics are not the physical source-fed spectrum, are not averaged, and do not define additional canonical densities. The single source-fed cosmology value is 0.1149967320. Repository tooling does not rescale the stored phase-space arrays.

## Separate elastic matrix reference

The supplied `collision_matrices688.npz` is identified as an Apex 6.89 post-chemistry classical dilute elastic Galerkin result with an isotropic common event cross section. It is retained under that calculation's own source identity and is not identified as the R27 canonical A31 collision-matrix dataset.


## A31 coupled-channel scattering

| Artifact | Repository location | Role |
|---|---|---|
| Coupled-channel engine | `A31_MCMC/src/dqg_coupled_channels.py` | 39 spin-coupled (L=0) channels, ten (J^{PC}) blocks, HAL-QCD LO extraction and unitary scattering solver |
| Coupled-channel guide | `A31_MCMC/COUPLED_CHANNELS.md` | NBS input contract, method, scope and physical closure sequence |
| Test 8 Colab | `A31_MCMC/colab/DQG13_A31_Test_8_Coupled_Channel_Preflight.ipynb` | Basis, unitarity and radial controls; processes available lattice/NBS archives |


## Integrated origin-to-halo guide — 25 December 2026

| Artifact | Repository location | Role |
|---|---|---|
| Origin-to-halo integrated guide | `DQG_1_3/ORIGIN_TO_HALO_INTEGRATED_GUIDE_2026-12-25.md` | Continuous reading route from the primordial origin through the one-particle six-configuration cascade, calculated abundance, completed cosmological and BBN records, and halo/SPARC results |
| Controlling current release closure | `DQG_1_3/CURRENT_RELEASE_CLOSURE_2026-12-25.md` | Current status index for completed and closed Einstein–Boltzmann/Test 7, CMB observable outputs and nine-case PRIMAT BBN |
| Completed numerical evidence | `DQG_1_3/COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md` | Detailed pass inventory, numerical results, preserved source identities and validation records |

The integrated guide supplements the technical chapters and original execution records. It does not replace the source files or alter any archived numerical result.


## 25 December 2026 — integrated quantum-gravity chapter

| Artifact | Repository location | Role |
|---|---|---|
| GR–quantum unification and asymptotic-safety closure | DQG_1_3/GR_QUANTUM_UNIFICATION_AND_ASYMPTOTIC_SAFETY_CLOSURE_2026-12-25.md | First-principles Einstein-source, FRG, fixed-point, scalaron–Higgs geometry, stress-vertex, optical-theorem and GR-limit derivations |
