# DQG 1.3 reproducibility notebooks

| Notebook | Purpose | Execution |
|---|---|---|
| `DQG13_A31_Test_1_Bridge_Preflight_Result.ipynb` | Preserve the completed A31 six-state bridge preflight code and the supplied successful Colab output. | Executed record |
| `../A31_MCMC/colab/DQG13_A31_Test_2_Drive_Source_Sync.ipynb` | Transfer the DQG/A31/R3/R27 source files from Drive to GitHub `main`, verify source hashes and confirm the manifest. | Colab execution |
| `DQG_R3_Six_Species_Source_Audit.ipynb` | Inspect the R3-v2 six-species occupation grid, species abundances, finiteness and grid order. | Read-only |
| `DQG_1_3_R3_Source_Archive_Audit.ipynb` | Check the R3 v1/v2/v3 source scripts, available Drive arrays, R27 binary input locations and the one canonical density. | Read-only |
| `../A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` | Verify the canonical A31 species order, degeneracies, common-scale masses, equation of state, derived radiation and free-streaming values. | Read-only |
| `DQG_R27_A31_Transport_Results_Audit.ipynb` | Check the 420-row A31 transport table, collision matrix orders and saved summary records. | Read-only |
| `DQG_1_3_Accepted_Inference_Record.ipynb` | Display the accepted convergence records. | Read-only |

The audit notebooks do not rerun R3, invoke Cobaya/CAMB or start an MCMC sampler. The separate `A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` is the read-only physics-bridge preflight and is listed in `A31_MCMC/README.md`. See the repository-root `REPRODUCIBILITY.md` for setup and execution details.

5. `DQG13_R3_Original_Data_Integrity.ipynb` — verify the supplied R3 data archive, original array hashes and moment values. Read-only.
