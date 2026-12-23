# DQG 1.3 R3 numerical data audit

**Single canonical source-fed abundance:** `Omega_D h^2 = 0.1149967320`

This is the sole governing cosmological abundance in DQG 1.3. It is defined in `A31_MCMC/config/dqg13_a31_current_abundance.yaml` and is the single abundance used by the A31 Cobaya/CAMB model.

## R3 execution records

The three R3 occupation grids are preserved as A44 effective kinetic-equilibrium diagnostic records. They are not represented as the physical source-fed spectrum and do not define additional cosmological abundances. Their original branch-specific values remain in the raw execution records; the publication-facing record reports only the single canonical abundance above.

| Dataset | Grid shape (a, species, q) | Maximum number moment residual | Maximum energy moment residual | Maximum pressure moment residual |
|---|---:|---:|---:|---:|
| R3 v1 | (419, 6, 2400) | 0 | 4.28e-16 | 0 |
| R3 v2 | (459, 6, 2401) | 4.75e-6 | 1.68e-6 | 2.56e-5 |
| R3 v3 | (2099, 6, 1201) | 1.31e-8 | 1.85e-8 | 2.34e-7 |

For all three files, the scale-factor and momentum grids are strictly increasing, and all occupation values are finite and nonnegative. Number, energy and pressure moments were independently recomputed from the saved `f_i(q,a)` arrays.

## Data-preservation rule

- Original R3 arrays are retained byte-for-byte.
- Original R3 execution scripts and replay logs are retained in the source archive.
- No occupation array is rescaled to force a match.
- Diagnostic branch outputs are not averaged into the canonical abundance.
- The single canonical abundance is the theory-derived source output 0.1149967320; the R3 direct-moment replay and its doubled-grid check are recorded separately.

## A31 registry and scale

The A31 state order, degeneracies and Revision 27 common-scale masses are recorded in `R3_execution/DQG_1_3_A31_Canonical_Registry_2026-12-11.json` and `R26_COMMON_SCALE_A31_LEDGER.json`. All six configurations belong to one SU(2)D sector and contribute to one summed dark-sector stress-energy source.

## Production boundary

The current Cobaya bridge is an aggregate moment-shape implementation. It does not yet load the original R3 occupation NPZ files or the complete 21-pair physical differential-amplitude inputs. Accordingly, `SOURCE_ARCHIVE_MANIFEST.json` remains fail-closed and the production runner does not launch a new chain until the full source-fed Einstein-Boltzmann connection is present and verified.

This does not alter the accepted inference records: the six-state and twelve-parameter convergence records are preserved unchanged. The R27 effective Yukawa transport record also remains as published with its 420 rows and 18/18 configured integration checks.

## Separate collision-matrix reference

The uploaded `collision_matrices688.npz` remains under its Apex 6.89 source identity. It is a post-chemistry classical dilute elastic Galerkin calculation using an isotropic common event cross section. It is not renamed as the R27 canonical A31 collision-matrix product.

Exact file hashes and sizes are recorded in `R3_EXECUTION_ARCHIVE_MANIFEST.json`. The original arrays remain separately identifiable by their checksums and grid dimensions.
