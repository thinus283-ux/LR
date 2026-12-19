# DQG 1.3 — A31 cosmology and solver

The A31 cosmology uses one fixed source-fed dark-sector abundance:

\`Omega_D h² = 0.1149967320\`

The six A31 configurations belong to one pure SU(2)D sector and contribute to one summed dark-sector stress-energy source. The canonical order, degeneracies and R26 common-scale masses are specified by source_archive/R26_COMMON_SCALE_A31_LEDGER.json.

## Common A44 reaction-rate reference

The three R3 execution programs now share the same A44 seven-channel coefficient:

`K32 = 2.2669148047e3 GeV^-5`

The branching fractions and channel endpoints remain unchanged. A reproducible six-species moment-network solution yields `Omega_D h² = 0.1149967208`, within (9.8\times10^{-8}) relative of the single fixed cosmological value above. The calculation uses the A44 reaction network, original masses/degeneracies, entropy ratio, visible-sector thermodynamic table and Friedmann background; it changes the common reaction coefficient and does not rescale the final species densities.

- Solver: `src/dqg_a44_abundance_rate_solution.py`
- Numerical record: `source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json`
- The R3 v1/v2/v3 source runners carry the common coefficient.
- The previously saved R3 occupation arrays and their hashes are unchanged. The updated full q-dependent R3 v3 projection should be run against the original Drive baseline before replacing any of its saved distribution outputs.
- No MCMC chain was started, resumed or modified.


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

## MCMC abundance links and preservation

The current DQG 1.3 inference reference is the six-state Cobaya/CAMB result at the single fixed abundance:

| Current inference record | Convergence | Canonical abundance |
|---|---:|---:|
| Six-state Cobaya/CAMB | (R-1 = 0.019160) | (Omega_D h^2 = 0.1149967320) |

This result retains its recorded 4,012 accepted samples, 9,333 steps and 28.8% acceptance. The twelve-parameter cold-reference result remains preserved as a historical comparison record, with 33,691 stored samples and 93,002 weighted draws. It does not define another abundance or an alternative current DQG parameter set. Both chains remain preserved; no chain is restarted or altered by this documentation update.

The current fixed-density YAML and new-run runner use (0.1149967320). New runs are written to abundance-labelled directories and receive a `run_manifest.json` containing the fixed value and configuration hashes. The production run remains gated until the physical source-fed cosmology implementation and required inputs are connected and verified.
