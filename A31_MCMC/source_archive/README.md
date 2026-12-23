# DQG 1.3 A31 source archive

This directory preserves the source code and machine-readable records needed to reproduce and inspect the R3/A31 work.

## R3 execution source

The original R3 v1, v2 and v3 execution scripts are archived in:

- `R3_execution/DQG13_R3_v1_execution.py`
- `R3_execution/DQG13_R3_v2_execution.py`
- `R3_execution/DQG13_R3_v3_execution.py`

The read-only audit notebook is `notebooks/DQG_1_3_R3_Source_Archive_Audit.ipynb`. It checks available Drive data, script presence, occupation-array structure and the canonical source-density consistency value. It does not run R3, Cobaya, CAMB or MCMC.

## Source-derived canonical abundance

The DQG 1.3 canonical source-fed abundance is the evaluated output of the production and A44 population calculation:

`Omega_D h^2 = 0.1149967320`

The R3 v1/v2/v3 values computed from their saved occupation arrays remain A44 effective kinetic-equilibrium diagnostics. They are not a separate physical source-fed spectrum and are not competing canonical abundances. They are not averaged or rescaled. The original R3 occupation arrays, execution programs and diagnostic outputs are preserved unchanged.

## Numerical inputs

The original R3 v1/v2/v3 occupation arrays have now been checked directly. Their exact sizes, SHA-256 hashes, grid shapes and moment-recomputation residuals are recorded in `R3_EXECUTION_ARCHIVE_MANIFEST.json` and `R3_NUMERICAL_AUDIT_2026-12-19.md`. The separate Apex 6.89 matrix reference is recorded with its own source scope.

Existing accepted inference records are retained unchanged. No new MCMC chain is launched by this archive.


A companion numerical package is named `DQG13_R3_A31_Original_Data_Archive_2026-12-19.zip`. It contains the supplied R3 arrays, production notebook/source programs, A44 registry material, and the separately scoped Apex 6.89 matrix reference.


## Test 9 — R26 candidate-grid and 21-pair transport record

The 23 December 2026 Test 9 Colab run is indexed in:
- [Machine-readable result](DQG13_A31_TEST9_RESULT_2026-12-23.json)
- [Execution report](DQG13_A31_TEST9_RESULT_2026-12-23.md)
- [One-click Colab notebook](../colab/DQG13_A31_Test9_R26_Candidate_Recovery_and_Transport.ipynb)

The record contains both exact reconstructed M² hashes, archive and input hashes, the 21-pair × 2-variant × 128-node transport result, the order-64/order-96 quadrature comparison, and the ten-block configured NBS inventory. Candidate-level transport is preserved distinctly from lattice-matched physical-amplitude admission.
