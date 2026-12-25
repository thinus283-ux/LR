# DQG 1.3 — Test 6 execution record

**Date:** 19 December 2026  
**Notebook:** `A31_MCMC/colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb`  
**Corrected notebook commit used in supplied run:** `37dde68e6432dc4cf00b2660761315dd3841f986`  
**Colab outcome supplied by the user:** `PASS_LINEAR_KINETIC_OPERATOR_PREFLIGHT`

## Execution summary

```text
TEST 6 SUMMARY
Status: PASS_LINEAR_KINETIC_OPERATOR_PREFLIGHT
Passed checks: 23
Review items: 0
Canonical Omega_D h^2: 0.1149967320
Common scale m_R26/m_R3: 1.0946663982107
One aggregate six-state source: YES
Original f_grid modified: NO
Original R27 arrays modified: NO
Full metric perturbation hierarchy connected: NO — kinetic-operator preflight only
CAMB/Cobaya/MCMC started: NO
production_integration_complete remains: False
```

## Exact source identity

- Selected R3 v2 file: `44,160,425` bytes.
- Selected R3 v2 SHA-256: `06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3`, matching the exact `R3 independent-entropy v2` source-inventory entry.
- R27 pair transport NPZ, canonical collision NPZ and pair CSV hashes matched the Test 4 recorded hashes.
- The corrected Test 6 code inspected the actual pair-archive schema: 13 arrays, with member keys, shapes and dtypes recorded at runtime. All numeric members were finite.

## Background and common-scale results

| Check | Supplied result |
|---|---:|
| Common mass/momentum scale | `1.0946663982107` |
| Maximum six-state mass-ratio spread | `4.874e-13` |
| Maximum q at R26 scale | `2.57402604e-11 GeV` |
| Number scale-covariance residual | `2.1719019811533147e-16` |
| Energy scale-covariance residual | `1.0892258101380854e-13` |
| Pressure scale-covariance residual | `1.088281691358103e-13` |
| Fixed canonical abundance | `0.1149967320` |
| Equation-of-state range | `[2.96339576e-24, 8.19661074e-02]` |
| Present-day equation of state | `2.96339576e-24` |
| Maximum relative continuity residual | `3.65751074e-04` (acceptance: `1e-3`) |
| Late-time `rho*a^3` relative span | `1.30497828e-16` |

The six internal configurations of one dark-matter particle contribute to one summed stress-energy source. Their normalized configuration fractions sum to one at every sampled scale factor. The original `f_grid` is unchanged.

## Linear kinetic-operator results

The supplied run checked both matrix resolutions, covering collision symmetry, ten conserved collision directions, collision damping sign, streaming antisymmetry and the equal-norm collision-plus-streaming operator.

| Metric | N=6 | N=10 |
|---|---:|---:|
| Collision symmetry residual | `0` | `0` |
| Invariant residual | `1.35496304418307e-17` | `4.777033344303047e-18` |
| Positive collision eigenvalue residual | `5.117505492532942e-16` | `3.8974125474677005e-16` |
| Conserved collision directions | `10` | `10` |
| Streaming antisymmetry residual | `0` | `0` |
| Maximum real eigenvalue of equal-norm operator | `0` | `0` |

All ten operator assertions passed at each resolution.

## Checks and output

**Recorded outcome: 23 passed, 0 review items.**

The notebook reports that it generated the following files in Google Drive:

- `DQG13_A31_EB_PERTURBATION_PREFLIGHT.npz`
- `DQG13_A31_TEST_6_RESULT.json`

Output directory: `MyDrive/DQG13_A31_TEST_6_OUTPUTS`.

The generated NPZ/JSON output files were not attached to the repository update request, so their byte sizes and SHA-256 hashes are not asserted in this record. The run summary and numerical values above are transcribed from the user-supplied Colab output.

## Scope and preservation

Test 6 closes the scale-consistent background and linear kinetic-operator preflight. It does **not** implement the metric-gravity perturbation source, execute physical mode-time evolution, or run a full Einstein–Boltzmann hierarchy. The production source manifest therefore correctly remains `production_integration_complete: false`.

No R3 or R27 source arrays, source-derived abundance value or accepted MCMC chains were modified. No new MCMC run was started.
