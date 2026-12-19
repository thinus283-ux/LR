# DQG 1.3 — Test 5 execution and source-identity reconciliation

**Date:** 19 December 2026  
**Notebook:** `A31_MCMC/colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb`  
**Branch:** `main`

## Supplied Colab execution

The user-supplied run completed the background and collision-operator calculations:

- R3 v2 `f_grid` loaded with shape `(459, 6, 2401)`; all occupation values finite and nonnegative.
- Saved R3 number, energy and pressure moments reconstructed with relative residuals exactly zero.
- One six-state aggregate stress-energy source constructed using the sole fixed `Omega_D h^2 = 0.1149967320`.
- Background equation-of-state range: (2.473011\times10^{-24}\) to (7.190222\times10^{-2}).
- Present-day (w_D=2.47301118\times10^{-24}).
- Late-time `rho*a^3` relative span: (1.30497828\times10^{-16}\).
- N=6 and N=10 collision matrices symmetric, with ten invariant directions, negative-semidefinite spectra to numerical precision, and exactly antisymmetric streaming matrices.
- R27 input hashes matched the Test 4 hashes.

Raw Colab summary: **19 PASS, 1 REVIEW**. The review was the R3 v2 identity assertion comparing the selected Drive file to a distinct v2 copy recorded in `R3_EXECUTION_ARCHIVE_MANIFEST.json`.

## Exact source identity reconciliation

The selected Drive file is the canonical duplicate path in the R3 source inventory:

- Selected path: `DQG13_R3_IndependentEntropy_v2/DQG13_R3_v2_six_species_f_q_a.npz`
- Actual bytes: `44,160,425`
- Actual SHA-256: `06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3`

These values match the `R3 independent-entropy v2` entry in `R3_NPZ_SOURCE_INVENTORY_2026-12-19.json` exactly.

A separate archive record retains another R3 v2 payload identity:

- Bytes: `44,163,006`
- SHA-256: `943bdf0524f57fc9ba242043dcbfbf84868daa899684e82609fab1a164e01b96`

Both records are preserved under their own exact identities. Neither file is overwritten, merged, or silently substituted. The Test 5 notebook has been updated to compare the selected Drive path to the matching source-inventory record and to report the alternate archive copy separately.

## Result

**Test 5 background-source preflight: PASS after source-identity reconciliation.**

The execution's 19 passing calculations remain unchanged. The identity review is resolved by the exact inventory match. No R3 or transport solver, CAMB, Cobaya, perturbation hierarchy or MCMC run was started. Original occupation and R27 arrays were not modified. The source manifest remains `production_integration_complete: false`.
