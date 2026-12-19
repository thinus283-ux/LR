# DQG 1.3 — Final Integrated Edition, Revision 27

## Integrated research record

- Unified four-dimensional Jordan-frame parent action and six-state SU(2)D matter sector.
- R27 A31 effective transport: 21 unordered pairs, two potential variants, ten relative-velocity nodes and 420 tabulated rows.
- Population-weighted collision matrices at 72×72 and 120×120.
- Ten collision invariants and 18/18 configured integration checks.
- Reported N=6/N=10 common-basis residual: 5.255505659069×10⁻¹⁷.

## Fixed cosmology configuration

- One fixed reference value: `Omega_D h^2 = 0.1149967320`.
- The value is stored in `A31_MCMC/config/dqg13_a31_fixed_density.yaml`.
- Original R3 occupation arrays and accepted inference records are preserved without modification.

## Canonical abundance and R3 diagnostic interpretation

- The single fixed source-fed abundance is `Omega_D h^2 = 0.1149967320`.
- R3 v1, v2 and v3 outputs (`0.1079611135404`, `0.1093455215567`, `0.1093490401463`) remain A44 effective kinetic-equilibrium diagnostics.
- The three diagnostic outputs are not the physical source-fed spectrum, are not averaged, and are not substituted for the canonical value.
- Original occupation arrays and accepted MCMC records remain byte-for-byte / record-for-record preserved; no abundance rescaling or new MCMC chain is performed.

## R3 data archive

The companion R3 archive contains the original v1/v2/v3 occupation arrays, R3 production notebook and source programs, A44 registry/channel records, and the separately identified Apex 6.89 elastic matrix reference. Its SHA-256 and full contents inventory are recorded under `A31_MCMC/source_archive/`.

The Colab publisher notebook creates the versioned GitHub Release asset after validating the archive hash and ZIP integrity. A release-triggered GitHub Actions workflow then runs the complete numerical archive verifier.

## Reproducibility package

- R3 v1/v2/v3 execution source and replay records.
- A31 fixed-density configuration and six-state cosmology component.
- Read-only notebooks for R3 input arrays, R27 transport outputs, archive coverage and accepted inference records.
- Automated repository-integrity tests and GitHub Actions validation.
- Versioned numerical source archive publication path.

## Publication sequence

DQG 1.3 Revision 27 is the governing physical theory. SIEP Theory Index 1.4.0 follows it as the separate evaluation software. This DQG publication update does not modify SIEP source code, tests, licensing or release artifacts.


## 19 December 2026 — common A44 rate update

- Updated the common seven-channel A44 (3\leftrightarrow2) coefficient to `2.266914804704392e3 GeV^-5`, an 81.3678% reduction from its previous value.
- Preserved the original channel branching fractions and applied the coefficient consistently across the R3 v1/v2/v3 source runners.
- The six-species number/temperature moment solver reproduces the one fixed canonical abundance `Omega_D h² = 0.1149967320` with relative residual `9.75e-8`.
- No saved R3 occupation array was rescaled or overwritten; the full q-dependent projection with the new coefficient remains a separately identified run.
- Both accepted MCMC records are preserved unchanged; no new chain was started.
- Added a current integrated status and source-manifest checks for rate, abundance, script hashes and byte sizes.
