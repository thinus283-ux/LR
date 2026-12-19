# DQG 1.3 — Test 7 execution record

**Date:** 19 December 2026  
**Notebook:** `A31_MCMC/colab/DQG13_A31_Test_7_Source_Selected_Einstein_Boltzmann_Closure.ipynb`  
**Notebook commit reported by the supplied run:** `23ca1388190e68044d9c173eaf17cb9071319830`  
**Supplied Colab outcome:** `AWAITING_PHYSICAL_SOURCE_OR_SOLVER`

## Execution summary

```text
TEST 7 SUMMARY
Status: AWAITING_PHYSICAL_SOURCE_OR_SOLVER
Passed checks: 3
Review items: 3
Physical inputs ready: False
Metric/hierarchy solver sources ready: False
Full physical hierarchy executed: NO
Canonical Omega_D h^2: 0.1149967320
MCMC started: NO
Production source manifest changed: NO
```

## Passed checks

1. Test 6 handoff: `PASS_LINEAR_KINETIC_OPERATOR_PREFLIGHT`, 23 passed, zero review items, and the Test 6 output bundle SHA-256 matched the digest in its result JSON.
2. R3 v2 and R27 production-source identities: all four source files matched the recorded SHA-256 values:
   - R3 v2: `06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3`
   - R27 pair NPZ: `707919e8724a3cdcd943082f67c4dbff7cdc322a29c0fc6b92f3f31adf52416d`
   - R27 canonical collision NPZ: `749f30a8ad8d4f46a56558f00af06d11734f324518bb75485bc4fe4b122e9a93`
   - R27 pair CSV: `fd231baa5e84952fabbd209fa2d189e5c506a324f76ad42bd739a25f6e720c41`
3. Six-state R3 v2 phase-space schema: `a_grid`, `q_grid_GeV` and `f_grid` found; occupation shape `(459, 6, 2401)`, increasing grids and finite nonnegative values.

## Review items

1. **Separate physical elastic-amplitude archive not located.** The bounded Drive discovery inspected 35 DQG/A31/R27-named roots and found zero candidate NPZ files with the configured amplitude/elastic/matrix-element/differential filename tokens. This records the outcome of that discovery pass; it does not assert that no such file exists elsewhere in Drive under another folder or filename. Required handoff: the physical archive with an increasing Mandelstam-s grid, a cos(theta) grid, 21 canonical spin-averaged `|M_ij(s,cos(theta))|^2` blocks, and metadata declaring spin averaging and the identical-final-state convention.
2. **Jordan-frame metric perturbation source module not present** at `A31_MCMC/src/dqg_jordan_metric_perturbations.py`.
3. **Source-selected six-state Einstein–Boltzmann module not present** at `A31_MCMC/src/dqg_source_selected_einstein_boltzmann.py`.

The effective R27 420-row Yukawa transport table and the 72x72/120x120 moment matrices were verified in earlier tests. They are not relabelled as the separate physical differential-amplitude archive required by the momentum-dependent linear collision kernel.

## Test completion state

**Test 7 is executed as a source-readiness gate, but its closure conditions are not met.** No physical metric-coupled Einstein–Boltzmann mode integration was performed. The DQG Jordan-frame metric equations and the six-state Newtonian-gauge hierarchy remain the implementation target, including the q-dependent collision kernel and summed six-state stress-energy sourcing the common metric.

The required next steps are to locate and SHA-verify the distinct physical amplitude archive; implement the Jordan-frame metric perturbation source from the DQG field equations; implement the six-state q-dependent Newtonian-gauge hierarchy and collision kernel; then execute and verify the physical hierarchy.

The sole fixed abundance remains `Omega_D h^2 = 0.1149967320`. No source arrays, accepted MCMC chains or production manifest were modified. No MCMC was started.

## Overall sequence status

Test 1 and Tests 3–6 have recorded successful execution results. Test 2 is the Drive source archive stage; the 19 December Colab run is in progress in the supplied log and its final SYNC COMPLETE record is pending. Test 7 has the partial source-readiness result above and is not marked closed.
