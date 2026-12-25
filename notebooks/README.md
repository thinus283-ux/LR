# DQG 1.3 — research and validation notebooks

All notebooks in this directory are DQG 1.3 research records. They cover the A31 bridge, the excited glueball reaction channels used in the one dark-matter sector's early-time kinetic calculation, the 21-pair R27 collision basis, accepted inference or reproducibility audits. The maintained execution notebooks live under `A31_MCMC/colab/`.

| Notebook | Purpose | Role |
|---|---|---|
| DQG13_A31_Test_1_Bridge_Preflight_Result.ipynb | Supplied bridge-preflight code and recorded output. | Preserved validation record |
| ../A31_MCMC/colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb | R3 source programs, A31 internal-configuration registry, common-scale ledger and source-derived canonical abundance. | Test 3 |
| ../A31_MCMC/colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb | R27 21-pair, two-variant transport inputs, 420 rows and matrix metadata. | Test 4 |
| ../A31_MCMC/colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb | R3 v2 moments and aggregate A31 channel background source. | Test 5 |
| ../A31_MCMC/colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb | Common-scale conservation and structural collision/streaming checks. | Test 6; 23 passed |
| ../A31_MCMC/colab/DQG13_A31_Test_7.ipynb | The single one-click Test 7 runner for source checks, transport controls, lattice benchmark and guarded physical handoff. | FULL PASS — configured software/control suite; physical hierarchy gates reported separately |
| DQG_R3_Six_Species_Source_Audit.ipynb | Inspect the R3 v2 occupation array for the A31 reaction-channel data (historical filename retained), grids and positivity. | Read-only audit |
| DQG_1_3_R3_Source_Archive_Audit.ipynb | R3 v1/v2/v3 source scripts, Drive arrays, R27 source locations and canonical density. | Read-only audit |
| ../A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb | Canonical A31 order, degeneracies, common-scale masses and background. | Read-only audit |
| DQG_R27_A31_Transport_Results_Audit.ipynb | R27 transport table and collision matrix metadata. | Read-only audit |
| DQG_1_3_Accepted_Inference_Record.ipynb | Accepted convergence summaries. | Read-only audit |
| DQG13_R3_Original_Data_Integrity.ipynb | Original R3 numerical archive checks. | Read-only audit |

## Preserved validation records

- Test 3: A31_MCMC/source_archive/TEST_3_EXECUTION_RECORD_2026-12-19.md
- Test 4: A31_MCMC/source_archive/TEST_4_EXECUTION_RECORD_2026-12-19.md
- Test 5: A31_MCMC/source_archive/TEST_5_EXECUTION_RECORD_2026-12-19.md
- Test 6: A31_MCMC/source_archive/TEST_6_EXECUTION_RECORD_2026-12-19.md
- Test 7: A31_MCMC/source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md — one consolidated partial execution record.

Test 3 verifies committed source and metadata. Test 4 verifies the documented R27 inputs, 420-row coverage and matrix dimensions. Test 5 reconstructs R3 v2 moments and builds one aggregate background source. Test 6 applies the common R26 scale and checks background conservation and structural damping, invariant and streaming identities. Its structural operator result does not represent physical mode-time evolution.

The Test 7 kinetic-hierarchy specification remains in DQG_1_3/audits/2026-12-19_Test_7_Kinetic_Hierarchy_Closure.md. There is exactly one Test 7 notebook in the repository: A31_MCMC/colab/DQG13_A31_Test_7.ipynb. Its configured software and control suite is recorded as FULL PASS. The physical 21-pair collision and coupled metric-mode calculations keep their own explicit numerical-input and coverage gates. The solver implementation, specification, consolidated execution record and source inputs remain part of DQG 1.3.
