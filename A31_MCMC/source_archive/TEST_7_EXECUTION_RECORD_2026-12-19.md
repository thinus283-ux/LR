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

Tests 1 and 3–6 have recorded successful execution results. Test 7 has the partial source-readiness result above and is not marked closed.


## Full Einstein–Boltzmann solver implementation

The source-readiness run above remains as the historical record of that execution. The full Test 7 solver has since been added to the repository:

- `A31_MCMC/src/dqg_a31_sources.py`
- `A31_MCMC/src/dqg_jordan_metric_perturbations.py`
- `A31_MCMC/src/dqg_collision_kernel.py`
- `A31_MCMC/src/dqg_class_eb.py`
- `A31_MCMC/colab/DQG13_A31_Test_7_Run.py`

The Colab notebook now executes the physical calculation rather than stopping at file-presence checks. It validates the 21 differential-amplitude blocks, calculates the q-resolved collision rate and the super-horizon kinetic boundary, and evolves six independent full-momentum NCDM species with the CLASS Einstein–Boltzmann system. The Jordan-frame trace is evaluated from the six state-resolved density/pressure moments and the baryon trace; the scalaron and Higgs-curvature corrections are bounded on the regular cosmological branch.

The primary CLASS run uses 1,200 momentum nodes and `l_max_ncdm=25`. Separate comparison runs use 800 momentum nodes and `l_max_ncdm=17`. The notebook records 13 closure checks covering source integrity, physical collision coverage, kinetic-boundary convergence, Jordan-frame constraints, canonical density, CMB/lensing spectra and linear matter power.

The repository's local numerical-contract test is `tests/test_dqg_einstein_boltzmann.py`. Its synthetic input test checks source immutability, canonical density, amplitude schema, pair transport, kinetic-boundary outputs, CLASS PSD generation and Jordan-frame source response. A local unit-test pass is not counted as the physical CLASS execution.

**Physical execution status:** awaiting the user's Colab run with the actual R3 v2 occupation NPZ and physical 21-pair amplitude archive. The production manifest remains fail-closed until the resulting output reports `PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE` with all 13 checks passed. No accepted MCMC chain is changed and no new MCMC is started.

## Source-index resolution and automated solver verification

The Test 7 runner now reads the JSON and text members of the production shortlist, extracts referenced NPZ/ZIP paths, resolves those paths against the mounted A31 source locations, and inspects named nested archives. The A31 inventory is bounded to A31/R3/R27 source directories. A candidate is accepted only after its actual arrays and metadata pass the physical 21-pair differential-amplitude schema; the 420-row R27 transport table and moment matrices are not accepted as differential amplitudes.

The Test 7 notebook refreshes the current repository checkout before execution, so the latest source resolver and solver files are used on a rerun.

**Repository verification:** GitHub Actions run 123 (`50501900604`) completed successfully. All 14 repository-integrity checks passed, including the Einstein–Boltzmann synthetic numerical-contract tests and the JSON/TXT shortlist-index path-resolution test. Python compilation of the A31 source tree also passed.

This is code and source-resolution verification. It is not the physical six-state hierarchy run. The supplied production-shortlist ZIP contained only `A31_PRODUCTION_SHORTLIST.json` and `A31_PRODUCTION_SHORTLIST.txt`; no differential-amplitude NPZ was a direct archive member. The updated runner follows any exact archive paths recorded in those index files on the next Colab execution.

**Physical execution remains pending** until the resolver identifies exactly one actual 21-pair spin-averaged differential-amplitude archive and the resulting CLASS hierarchy completes its 13 physical closure checks. No abundance or accepted MCMC chain was changed.


## Corrected Test 7 input and kinetic-rate path

The first Test 7 runner required an s,cos(theta)-resolved 21-block differential-amplitude file. The supplied production archive contains the R3 occupation candidates, the two R27 transport packages, and unrelated NPZ candidates, but does not contain that specific differential-amplitude schema. Treating every indexed NPZ path as an amplitude candidate caused the occupation arrays and other data products to be rejected in turn.

The runner has therefore been changed to use the already-recorded R27 input at DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA/DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.npz. It validates all 21 unordered pairs, both potential variants, ten relative-velocity nodes, sigma_T/m, sigma_V/m, the canonical six-state degeneracies and mass convention, and the archive closure record. The collision kernel uses sigma_V for identical-state pairs and sigma_T for mixed pairs, converts the stored cross-section-per-mass values to natural units using the pair mean rest mass, and evaluates the relativistic invariant relative speed against the stored velocity grid.

Both potential variants are evaluated separately. The later valid decoupling boundary is used as the common start for the collisionless CLASS hierarchy; the combined gate also checks velocity-grid coverage for both variants. The R3 v2 source array, canonical abundance, and accepted MCMC records remain unchanged.

Automated verification: GitHub Actions run 136 (50503666217) passed all 14 repository-integrity checks. The R27 transport reader, two-variant six-species rate calculation, exact source paths, CLASS PSD writer, and Jordan-frame numerical contracts passed the synthetic unit suite. This does not yet represent a physical Colab CLASS result.

Physical run status: pending the next Colab execution with the corrected R27 transport input. This execution will report the numerical decoupling boundary and velocity-grid coverage before starting the three CLASS hierarchy comparisons. The R27 effective transport table is the kinetic input used here; this record does not relabel it as a differential-amplitude calculation.