# DQG 1.3 reproducibility notebooks

| Notebook | Purpose | Execution |
|---|---|---|
| `DQG13_A31_Test_1_Bridge_Preflight_Result.ipynb` | Preserve the completed A31 six-state bridge preflight code and the supplied successful Colab output. | Executed record |
| `../A31_MCMC/colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb` | Check the committed R3 source programs, six-state registry, common-scale ledger, fixed abundance and saved numerical metadata. | **Executed: 5 passed, 0 failed** |
| `../A31_MCMC/colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb` | Verify the seven specifically named R27 transport files, 420-row table, matrix dimensions and stored summaries. | **Executed: 9 passed, 0 review items** |
| `../A31_MCMC/colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb` | Reconstruct the saved R3 v2 phase-space moments, build one aggregate six-state background source at the fixed canonical density, and check R27 collision-operator structure. | **Background preflight PASS after source-identity reconciliation** |
| `../A31_MCMC/colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb` | Apply the common R26 energy-scale mapping to both masses and comoving momentum, verify moment scale covariance and background energy conservation, then test the R27 linear streaming/collision operator at N=6 and N=10. | **Executed: 23 passed, 0 review items** |
| `../A31_MCMC/colab/DQG13_A31_Test_7_Source_Selected_Einstein_Boltzmann_Closure.ipynb` | Execute the full six-state CLASS momentum/Legendre hierarchy, R27 21-pair × two-variant velocity-dependent kinetic boundary, Jordan-frame checks, CMB/lensing and linear matter-transfer convergence. | Solver committed; full physical Colab execution pending |
| `DQG13_A31_Test_7_Kinetic_Closure.ipynb` | One-click Test 7 run with R27 endpoint diagnostics, post-endpoint collision-optical-depth coverage, and a CLASS handoff anchored to the R3 kinetic endpoint. Later low-rate crossings are diagnostic only. | Physical closure pending; reports source-tail and horizon blockers without starting an unsupported collisionless hierarchy |
| `DQG_R3_Six_Species_Source_Audit.ipynb` | Inspect the R3-v2 six-species occupation array, shape, grid order and occupation positivity. | Read-only |
| `DQG_1_3_R3_Source_Archive_Audit.ipynb` | Check R3 v1/v2/v3 source scripts, available Drive arrays, R27 binary input locations and the one canonical density. | Read-only |
| `../A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` | Verify the canonical A31 species order, degeneracies, common-scale masses, equation of state, derived radiation and free-streaming values. | Read-only |
| `DQG_R27_A31_Transport_Results_Audit.ipynb` | Check the 420-row A31 transport table, collision matrix orders and saved execution summaries. | Read-only |
| `DQG_1_3_Accepted_Inference_Record.ipynb` | Display the accepted convergence records. | Read-only |

Execution records:
- Test 3: `A31_MCMC/source_archive/TEST_3_EXECUTION_RECORD_2026-12-19.md`
- Test 4: `A31_MCMC/source_archive/TEST_4_EXECUTION_RECORD_2026-12-19.md`
- Test 5: `A31_MCMC/source_archive/TEST_5_EXECUTION_RECORD_2026-12-19.md`
- Test 6: `A31_MCMC/source_archive/TEST_6_EXECUTION_RECORD_2026-12-19.md`
- Test 7: `A31_MCMC/source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md`

Test 3 verified committed source and metadata; it did not re-read the original NPZ binary payloads. Test 4 checked the seven exact R27 Drive paths, recorded their SHA-256 hashes, and verified 420-row coverage and matrix dimensions. The original R27 summary reports the configured 18/18 integration checks; Test 4 inspected that summary but did not rerun those calculations.

Test 5 reconstructed the saved R3 v2 number, energy and pressure moments with zero relative residual in the supplied run and built one aggregate background source. The selected R3 v2 file matches the source inventory exactly. The separately preserved archive copy with a different hash and byte count remains a distinct record; see the Test 5 execution record.

Test 6 adds a common-scale transformation of the dimensionful comoving-momentum coordinate alongside the common R26 mass scale, leaving the occupation array unchanged. It checks the resulting background conservation, inspects the actual R27 pair-transport NPZ keys/shapes/dtypes, and tests the mathematical damping/invariant/streaming structure of the stored R27 linear kinetic operators. The dimensionless equal-norm operator is a structural preflight, not a physical mode-time evolution. Test 6 completed with 23 passed checks and zero review items. Its matrices were tested for structural properties; Test 6 explicitly did not execute physical mode-time evolution. Test 7 therefore must still connect a physically normalized, momentum-resolved collision operator to the metric perturbation hierarchy.

All tests preserve the single fixed `Omega_D h^2 = 0.1149967320`. No test in this sequence starts MCMC unless explicitly identified as the production inference notebook. See the repository-root `REPRODUCIBILITY.md` for setup and execution details.

Test 6 execution record: `A31_MCMC/source_archive/TEST_6_EXECUTION_RECORD_2026-12-19.md` (23 passed, zero review items). Test 7 notebook: `A31_MCMC/colab/DQG13_A31_Test_7_Source_Selected_Einstein_Boltzmann_Closure.ipynb`; no full hierarchy result is recorded until an executed solver output is supplied.

Test 7 execution record: `A31_MCMC/source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md`. The one-click notebook uses endpoint-held rates only for diagnostics, integrates R27 in-grid support over the post-endpoint collision-event depth, and keeps the CLASS handoff anchored to the R3 kinetic endpoint. It does not move the CLASS start to a later low-rate crossing while retaining the frozen R3 distribution.
