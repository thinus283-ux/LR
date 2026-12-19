# DQG 1.3 — A31 cosmology and solver

The A31 cosmology uses one fixed source-fed dark-sector abundance:

\`Omega_D h² = 0.1149967320\`

The six A31 configurations belong to one pure SU(2)D sector and contribute to one summed dark-sector stress-energy source. The canonical order, degeneracies and R26 common-scale masses are specified by source_archive/R26_COMMON_SCALE_A31_LEDGER.json.

## Core implementation

- config/dqg13_a31_fixed_density.yaml — fixed-density cosmological likelihood configuration.
- src/dqg_six_species.py — six-state Cobaya/CAMB cosmology component.
- src/dqg_a31_sources.py — R3 occupation source, canonical A31 registry and R27 transport archive readers.
- src/dqg_physical_transport.py — transport reconstruction from available differential-amplitude inputs.
- src/dqg_collision_kernel.py — two-variant, 21-pair transport-rate and kinetic-boundary calculations.
- src/dqg_collisional_kinetics.py — collisional moment-evolution components.
- src/dqg_jordan_metric_perturbations.py — Jordan-frame trace, scalaron response and metric constraints.
- src/dqg_class_eb.py — six-species CLASS hierarchy and observable extraction after an authorised kinetic handoff.
- src/dqg_test7_controls.py — GR CLASS, six-state startup and R27 matrix controls.
- colab/DQG13_A31_Test_7_Run.py — maintained Test 7 orchestration.
- colab/DQG13_A31_Test_7.ipynb — **the one active Test 7 notebook**.

## Scientific validation sequence

1. colab/DQG13_A31_Bridge_Preflight.ipynb — fixed abundance, six-state order, common-scale masses and background quantities.
2. Test 3 — colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb — R3 source and registry integrity.
3. Test 4 — colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb — R27 21-pair, two-variant transport input integrity.
4. Test 5 — colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb — six-state background construction.
5. Test 6 — colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb — common-scale conservation and structural collision/streaming checks. Recorded result: 23/23.
6. **Test 7 — colab/DQG13_A31_Test_7.ipynb only.** It checks the kinetic boundary, Jordan-frame source and CLASS handoff. Full closure is recorded only after physical mode evolution, metric coupling and observable convergence pass.

The detailed Test 7 kinetic equation and handoff conditions are in ../DQG_1_3/audits/2026-12-19_Test_7_Kinetic_Hierarchy_Closure.md. The single partial execution record is source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md.

## MCMC preservation

The production inference runner remains fail-closed until the source-fed cosmology implementation and required physical inputs are connected and verified. It does not overwrite or resume accepted chains. Test 7 does not start MCMC.
