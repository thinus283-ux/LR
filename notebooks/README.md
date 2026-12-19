# DQG 1.3 reproducibility notebooks

| Notebook | Purpose | Execution |
|---|---|---|
| `DQG13_A31_Test_1_Bridge_Preflight_Result.ipynb` | Preserve the completed A31 six-state bridge preflight code and the supplied successful Colab output. | Executed record |
| `../A31_MCMC/colab/DQG13_A31_Test_2_Drive_Source_Sync.ipynb` | Transfer explicitly relevant DQG/A31/R3/R27 source files from Drive to GitHub `main`, verify source hashes and confirm the manifest. | Awaiting completed Colab run |
| `../A31_MCMC/colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb` | Check the committed R3 source programs, six-state registry, common-scale ledger, fixed abundance and saved numerical metadata. | **Executed: 5 passed, 0 failed** |
| `../A31_MCMC/colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb` | Verify the seven specifically named R27 transport files, 420-row table, matrix dimensions and stored summaries using exact Drive paths only. | Ready to execute |
| `DQG_R3_Six_Species_Source_Audit.ipynb` | Inspect the R3-v2 six-species occupation array, shape, grid order and occupation positivity. | Read-only |
| `DQG_1_3_R3_Source_Archive_Audit.ipynb` | Check R3 v1/v2/v3 source scripts, available Drive arrays, R27 binary input locations and the one canonical density. | Read-only |
| `../A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` | Verify the canonical A31 species order, degeneracies, common-scale masses, equation of state, derived radiation and free-streaming values. | Read-only |
| `DQG_R27_A31_Transport_Results_Audit.ipynb` | Check the 420-row A31 transport table, collision matrix orders and saved execution summaries. | Read-only |
| `DQG_1_3_Accepted_Inference_Record.ipynb` | Display the accepted convergence records. | Read-only |

Test 3's result is recorded in `A31_MCMC/source_archive/TEST_3_EXECUTION_RECORD_2026-12-19.md`. It verified committed source and metadata; it did not re-read the original NPZ binary payloads.

Test 4 checks the original R27 production files by their documented filenames in two known Drive folders. It does not perform a Drive-wide scan or extract ZIP archives. It does not rerun the transport calculation, R3, Cobaya, CAMB or MCMC.

The audit notebooks do not rerun R3, invoke Cobaya/CAMB or start an MCMC sampler. See the repository-root `REPRODUCIBILITY.md` for setup and execution details.
