# DQG 1.3 Revision 27 — research artifact register

This register identifies the source code, configurations, numerical evidence and reproducibility entry points for the Revision 27 repository.

| Artifact | Repository location | Role |
|---|---|---|
| Fixed A31 cosmology | `A31_MCMC/config/dqg13_a31_fixed_density.yaml` | Fixed `Omega_D h² = 0.1149967320` configuration |
| Six-state Cobaya component | `A31_MCMC/src/dqg_six_species.py` | Cosmology bridge source |
| R3 v1/v2/v3 execution programs | `A31_MCMC/source_archive/R3_execution/` | Archived execution programs |
| R3 execution evidence | `A31_MCMC/source_archive/R3_execution/` | Machine-readable execution summary and replay records |
| R3 array inventory | `A31_MCMC/source_archive/R3_NPZ_SOURCE_INVENTORY_2026-12-19.json` | Source identity and array dimensions |
| R3 numerical manifest | `A31_MCMC/source_archive/R3_NUMERICAL_DATA_MANIFEST_2026-12-19.json` | Per-file hashes, dimensions, moment residuals and matrix reference |
| R3 numerical audit | `A31_MCMC/source_archive/R3_NUMERICAL_AUDIT_2026-12-19.md` | Human-readable numerical data summary |
| Full data verifier | `A31_MCMC/source_archive/verify_dqg13_r3_archive.py` | Hash, dimensions, finite values, grids and moment checks |
| Original R3 archive | GitHub Release asset, tag `v1.3.27-r3-data` | Original occupation arrays, R3 production notebook/source and A44 records |
| Accepted inference record | `notebooks/DQG_1_3_Accepted_Inference_Record.ipynb` | Read-only accepted inference summaries |
| R27 transport audit | `notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb` | Read-only saved R27 transport audit |
| Observational prediction standard | `PREDICTION_POLICY.md` | Admission rules for observationally compatible, reproducible predictions |

## Original R3 occupation arrays

| Dataset | Dimensions `(a, species, q)` | SHA-256 |
|---|---:|---|
| R3 v1 | `(419, 6, 2400)` | `fd7939bc979bc06b2ceb220196cd7fc49eb8a7f441648405263e4fef8f440cba` |
| R3 v2 | `(459, 6, 2401)` | `943bdf0524f57fc9ba242043dcbfbf84868daa899684e82609fab1a164e01b96` |
| R3 v3 | `(2099, 6, 1201)` | `bb641dd8f160d2288bcd143e5eea04ad055a6a77501e9acde89e1e04e1e6f9a8` |

The three saved R3 datasets retain their own calculated present-day abundance outputs. The common A31 cosmology value is recorded separately; repository tooling does not rescale the stored phase-space arrays.

## Separate elastic matrix reference

The supplied `collision_matrices688.npz` is identified as an Apex 6.89 post-chemistry classical dilute elastic Galerkin result with an isotropic common event cross section. It is retained under that calculation's own source identity and is not identified as the R27 canonical A31 collision-matrix dataset.
