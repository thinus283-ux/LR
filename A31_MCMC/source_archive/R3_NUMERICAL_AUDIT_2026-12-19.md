# DQG 1.3 R3 numerical data audit

**Governing abundance:** `Omega_D h^2 = 0.1149967320`

This is the single canonical source-fed dark-sector abundance carried from the accepted DQG 1.2 branch into DQG 1.3. It is fixed in `A31_MCMC/config/dqg13_a31_fixed_density.yaml`; it is not an MCMC-sampled parameter.

## Preserved R3 diagnostic outputs

The three supplied R3 occupation grids were checked directly. Each NPZ remains byte-for-byte unchanged. The values below are direct present-day moment sums from those saved branch arrays and are retained as **A44 effective kinetic-equilibrium diagnostics**, not as the physical source-fed spectrum and not as competing canonical abundances.

| Dataset | Grid shape (a, species, q) | A44 diagnostic Omega_D h² | Max number moment residual | Max energy moment residual | Max pressure moment residual |
|---|---:|---:|---:|---:|---:|
| R3 v1 | (419, 6, 2400) | 0.10796111354043984 | 0 | 4.28e-16 | 0 |
| R3 v2 | (459, 6, 2401) | 0.10934552155672378 | 4.75e-6 | 1.68e-6 | 2.56e-5 |
| R3 v3 | (2099, 6, 1201) | 0.10934904014629283 | 1.31e-8 | 1.85e-8 | 2.34e-7 |

All three files have strictly increasing scale-factor and momentum grids, and all occupation values are finite and nonnegative. Number, energy and pressure moments were independently recomputed from each saved `f_i(q,a)` array.

The three diagnostic outputs are **not averaged** to define the cosmological density. No abundance rescaling is applied to any saved occupation array. The canonical source-fed abundance remains 0.1149967320 throughout the DQG 1.3 cosmology record.

## Interpretation and execution boundary

- R3 v1 is the original A31/A44 chemical kinetic-equilibrium calculation.
- R3 v2 adds independent visible-sector entropy evolution to the A44 kinetic-equilibrium calculation.
- R3 v3 is the A44 moment-projected effective momentum reconstruction.

These are useful, separately preserved numerical diagnostics with their original checks and source metadata. They are not relabelled as a momentum-resolved nonthermal CTP source-fed spectrum.

The archived Cobaya bridge is a distinct aggregate moment-shape implementation. It does not load or interpolate the R3 occupation NPZ files or the complete 21-pair physical amplitude set. The A31 production runner therefore remains fail-closed until those inputs and the physical cosmology implementation are connected. No new MCMC chain is claimed by this audit.

## Preserved data and inference

- Original R3 NPZ files: unchanged.
- R3 v1/v2/v3 source scripts and replay logs: unchanged.
- Accepted six-state MCMC record: unchanged (`R-1 = 0.019160`).
- Accepted twelve-parameter MCMC record: unchanged (`R-1 = 0.023271`).
- R27 21-pair effective Yukawa transport record: unchanged (420 rows; 18/18 configured checks).

## Separate collision-matrix reference

The uploaded `collision_matrices688.npz` remains under its Apex 6.89 source identity. It contains 72x72 and 120x120 matrix sets and is documented as a post-chemistry classical dilute elastic Galerkin calculation using an isotropic common event cross section. It is not renamed as the R27 canonical A31 collision-matrix product.

Exact file hashes and sizes are recorded in `R3_EXECUTION_ARCHIVE_MANIFEST.json`. The companion data archive has a separate checksum and is published only after the Colab publisher verifies its exact byte size, SHA-256 and ZIP CRC.
