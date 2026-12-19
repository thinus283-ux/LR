# DQG 1.3 — Test 7 partial execution record

**Execution date:** 19 December 2026  
**Active notebook:** A31_MCMC/colab/DQG13_A31_Test_7.ipynb  
**Canonical abundance:** Omega_D h² = 0.1149967320

## Supplied physical Colab result

The supplied Test 7 run verified the R3 v2 source and both R27 potential variants:

- R3 v2 SHA-256: 06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3.
- Occupation shape: (459, 6, 2401).
- Six degeneracies: (1, 1, 5, 1, 5, 5).
- Canonical abundance preserved: 0.1149967320.
- R27 archive SHA-256: 707919e8724a3cdcd943082f67c4dbff7cdc322a29c0fc6b92f3f31adf52416d.
- R27 table: 21 unordered pairs, two potential variants, ten velocity nodes.

The R3 metadata labels were retained as source descriptors. The canonical A31 identities are determined by the ordered R3 mass vector after the recorded R26 common scale, together with the ordered degeneracy vector. The six occupation arrays were not reordered.

## Verified controls

| Control | Result |
|---|---|
| CLASS 3.4.5.0 installation | PASS |
| R3 v2 checksum and source schema | PASS |
| Six-state degeneracy and canonical abundance | PASS |
| Both R27 potential variants loaded | PASS |
| GR Einstein–Boltzmann CLASS reference | PASS |
| R27 archived collision-matrix propagator | PASS |
| Jordan vacuum trace residual | 0 |
| Post-chemical-source consistency residual | 2.30e-16 |

## Six-state startup issue and software correction

The supplied CLASS run stopped because ncdm_quadrature_strategy contained one entry while N_ncdm=6. CLASS expects one quadrature setting per species. The maintained source now supplies six entries for ncdm_quadrature_strategy, ncdm_maximum_q and ncdm_N_momentum_bins. Regression tests check the six-element input vectors and the six-state metadata mapping.

The repository CI confirms the source and regression-test consistency. It is not a substitute for running CLASS against the mounted Drive inputs.

## Physical kinetic boundary

The supplied run reported event-weighted R27 velocity-domain coverage of 1.003814e-01 (about 10.04%) for the tested post-chemical-endpoint history. The original velocity table spans 1–17,500 km/s. Endpoint-held values are diagnostic only and do not count as measured coverage.

The R3 endpoint at a=2.105163e-11 is the A44 3-to-2 chemical freeze-out marker. It is not an independently measured elastic 2-to-2 kinetic-decoupling boundary. The reported later low-rate candidate is diagnostic; for k_max=10 Mpc^-1, the mode is already inside the horizon there.

The physical six-state momentum-, angle- and mode-resolved collision operator has not yet been evolved together with the metric-source projection. The archived R27 matrix propagator is a numerical control, not that cosmological perturbation evolution.

## Test 7 status

**Status: PARTIAL — full Einstein–Boltzmann closure is not yet recorded.**

The GR reference and R27 matrix propagation passed. The six-state CLASS startup was stopped by the per-species quadrature configuration, which has since been corrected in the maintained source and regression tests. The kinetic-boundary and physical collisional mode-evolution requirements remain to be demonstrated in the corrected Drive-backed run.

A full pass is reserved for an actual run that evolves the physical six-state collision operator through horizon entry and elastic kinetic decoupling, connects it to the metric and visible-sector hierarchy, verifies conservation, and completes the TT/TE/EE, lensing and linear matter-transfer convergence checks.

Accepted MCMC chains, original R3 arrays, both R27 variants and the single canonical abundance remain unchanged. No MCMC chain was started by this test.
