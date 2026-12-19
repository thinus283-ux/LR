# DQG 1.3 A31 source archive

This directory preserves the source code and machine-readable records needed to reproduce and inspect the R3/A31 work.

## R3 execution source

The original R3 v1, v2 and v3 execution scripts are archived in:

- `R3_execution/DQG13_R3_v1_execution.py`
- `R3_execution/DQG13_R3_v2_execution.py`
- `R3_execution/DQG13_R3_v3_execution.py`

The read-only audit notebook is `notebooks/DQG_1_3_R3_Source_Archive_Audit.ipynb`. It checks available Drive data, script presence, occupation-array structure and the fixed density setting. It does not run R3, Cobaya, CAMB or MCMC.

## Fixed abundance

The DQG 1.3 fixed density reference is:

`Omega_D h^2 = 0.1149967320`

The original R3 occupation arrays and their recorded numerical outputs are preserved as supplied. The fixed reference is recorded in the cosmology configuration; no occupation array is rewritten by this archive.

## Numerical inputs

The original R3 v1/v2/v3 occupation arrays have now been checked directly. Their exact sizes, SHA-256 hashes, grid shapes and moment-recomputation residuals are recorded in `R3_EXECUTION_ARCHIVE_MANIFEST.json` and `R3_NUMERICAL_AUDIT_2026-12-19.md`. The separate Apex 6.89 matrix reference is recorded with its own source scope.

Existing accepted inference records are retained unchanged. No new MCMC chain is launched by this archive.


A companion numerical package is named `DQG13_R3_A31_Original_Data_Archive_2026-12-19.zip`. It contains the supplied R3 arrays, production notebook/source programs, A44 registry material, and the separately scoped Apex 6.89 matrix reference.
