# DQG 1.3 reproducibility notebooks

| Notebook | Purpose | Execution |
|---|---|---|
| `DQG13_A31_Test_1_Bridge_Preflight_Result.ipynb` | Preserve the completed A31 six-state bridge preflight code and the supplied successful Colab output. | Executed record |
| `../A31_MCMC/colab/DQG13_A31_Test_2_Drive_Source_Sync.ipynb` | Transfer explicitly relevant DQG/A31/R3/R27 source files from Drive to GitHub `main`, verify source hashes and confirm the manifest. | Awaiting completed Colab run |
| `../A31_MCMC/colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb` | Check the committed R3 source programs, six-state registry, common-scale ledger, fixed abundance and saved numerical metadata. | **Executed: 5 passed, 0 failed** |
| `../A31_MCMC/colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb` | Verify the seven specifically named R27 transport files, 420-row table, matrix dimensions and stored summaries. | **Executed: 9 passed, 0 review items** |
| `../A31_MCMC/colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb` | Reconstruct the saved R3 v2 phase-space moments, build one aggregate six-state background source at the fixed canonical density, and check R27 collision-operator structure. | Ready to execute |
| `DQG_R3_Six_Species_Source_Audit.ipynb` | Inspect the R3-v2 six-species occupation array, shape, grid order and occupation positivity. | Read-only |
| `DQG_1_3_R3_Source_Archive_Audit.ipynb` | Check R3 v1/v2/v3 source scripts, available Drive arrays, R27 binary input locations and the one canonical density. | Read-only |
| `../A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` | Verify the canonical A31 species order, degeneracies, common-scale masses, equation of state, derived radiation and free-streaming values. | Read-only |
| `DQG_R27_A31_Transport_Results_Audit.ipynb` | Check the 420-row A31 transport table, collision matrix orders and saved execution summaries. | Read-only |
| `DQG_1_3_Accepted_Inference_Record.ipynb` | Display the accepted convergence records. | Read-only |

Execution records:
- Test 3: `A31_MCMC/source_archive/TEST_3_EXECUTION_RECORD_2026-12-19.md`
- Test 4: `A31_MCMC/source_archive/TEST_4_EXECUTION_RECORD_2026-12-19.md`

Test 3 verified committed source and metadata; it did not re-read the original NPZ binary payloads. Test 4 checked the seven exact R27 Drive paths, recorded their SHA-256 hashes, and verified 420-row coverage and matrix dimensions. The original R27 summary reports the configured 18/18 integration checks; Test 4 read that summary but did not rerun those calculations.

Test 5 is a read-only input preflight plus a separately saved derived background bundle. It reconstructs the stored R3 moments with the source mass vector and evaluates the unchanged occupation shapes using the R26 common-scale masses. The fixed-density YAML is the sole abundance authority. It does not modify original arrays, run the R3/transport solvers, or execute the full perturbation hierarchy.

The audit notebooks do not start MCMC unless explicitly identified as the production inference notebook. See the repository-root `REPRODUCIBILITY.md` for setup and execution details.
