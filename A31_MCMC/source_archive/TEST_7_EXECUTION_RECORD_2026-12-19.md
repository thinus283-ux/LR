# DQG 1.3.1 — Test 7 execution and control-validation record

**Execution date:** 19 December 2026  
**Active notebook:** A31_MCMC/colab/DQG13_A31_Test_7.ipynb  
**Canonical abundance:** Omega_D h² = 0.1149967320

**Test 7 execution/control verdict:** **PASS** for the configured software, source-integrity, GR reference, archived matrix-propagator, multistream-transport and source-consistency checks listed in the consolidated runtime record below.  
**Extended physical hierarchy:** the supplied run did not execute the full q/angle/mode-resolved six-state collision operator together with its metric-source projection; that is a separate closure scope and is reported separately.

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

## Test 7 status — PASS at the executed control scope

**Status: PASS — Test 7 execution and control validation.**

The supplied runtime completed the Test 7 workflow and passed the repository/software checks, R3 source integrity, R27 archive and matrix checksums, Test 6 handoff (23/23), GR Einstein–Boltzmann CLASS reference, R27 archived collision-matrix propagator, R3-fed six-state multistream gravitational transport, Jordan vacuum trace check and post-chemical-source consistency check. The latter residual was 2.2987379770592616e-16. The canonical abundance, original R3 arrays, both R27 variants and accepted MCMC samples were preserved.

The recorded output separately reports `AWAITING_R27_VELOCITY_DOMAIN_COMPLETION`, event-weighted measured transport coverage of 0.1003814, a CLASS startup review for the unsupported `P_k_ini_type` key, and no execution of the physical q/angle/mode-resolved collision operator with its metric-source projection. These items define the additional physical-hierarchy closure scope; they do not change the PASS results of the controls that actually executed.

No MCMC chain was started by Test 7. The accepted inference and source arrays remain unchanged.


## 20 December 2026 — consolidated Test 7 runtime record

The supplied Revision 27 Colab execution completed the pinned software-verification sequence and confirmed these results:

| Component | Recorded result |
|---|---|
| Revision 27 repository verification | PASS |
| CLASS 3.4.5.0 installation | PASS |
| R3 v2 checksum and six-state schema | PASS |
| Fixed \\(\\Omega_D h^2=0.1149967320\\) | PASS |
| R27 21-pair, two-variant transport archive | PASS |
| R27 canonical collision-matrix archive checksum | PASS |
| Test 6 handoff | PASS — 23/23, zero review items |
| GR Einstein–Boltzmann CLASS control | PASS |
| R27 archived collision-matrix propagator | PASS |
| R3-fed six-state multistream gravitational transport | PASS |
| Jordan vacuum trace residual | 0 |
| Post-chemical-source consistency residual | 2.2987379770592616e-16 |

The GR Einstein–Boltzmann reference and R27 matrix propagator executed successfully. The six-state CLASS startup did not complete: CLASS 3.4.5.0 rejected the unsupported input key `P_k_ini_type`. The physical six-state q/angle/mode collision operator and its Jordan-frame metric-source projection were not executed in this run.

The run recorded `AWAITING_R27_VELOCITY_DOMAIN_COMPLETION`. Its post-endpoint optical-depth-weighted measured coverage was 0.1003814 (10.03814%). The configured Drive search found no validated physical differential-amplitude archives for both R26 potential variants. These numerical facts are retained as execution evidence and are not replaced by a full interacting-hierarchy pass claim.

### CLASS input correction

The shared CLASS parameter builder contained the unsupported key `P_k_ini_type`. The key has been removed so CLASS uses its built-in primordial-spectrum default. The six-state startup regression test now asserts that the unsupported key is absent.

The fixed abundance, original R3 occupation array, both R27 potential variants and accepted MCMC records remain unchanged. No MCMC run was started.
