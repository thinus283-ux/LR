# DQG 1.3.1 — unified theory reproducibility and solver operation

This repository preserves the DQG 1.3.1 theory, source programs, numerical inputs, validation notebooks, accepted inference records and solver implementation as one integrated four-dimensional construction. The DQG 1.3 Revision 27 publication is retained unchanged as the preceding edition of the same theory.

## Single canonical abundance and A44 connection

The A31 cosmology configuration, A44 rate solution, six-state inference interface and publication all use one canonical source-fed abundance:

`Omega_D h² = 0.1149967320`

The common A44 seven-channel coefficient is `K32 = 2.266914804704392e3 GeV^-5`. The coefficient was reduced by 81.3678% while the channel branching fractions were retained. The six-species number/temperature moment system reproduces the one canonical abundance with relative consistency residual `9.75e-8`. The result is recorded in `A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json`.

The accepted six-state MCMC record is preserved with its convergence diagnostics. The A31/CAMB interface reads the common A44 coefficient and canonical abundance relationship; the existing accepted samples remain unchanged.

## Environment and repository checks

Python 3.11 is the repository CI runtime. The verification target uses the exact direct and transitive package versions recorded in `requirements-ci.txt`.

Install the verification environment and run the same checks used by GitHub Actions:

```bash
make install-check-deps
make verify
```

The verification sequence checks repository integrity, source syntax, Einstein–Boltzmann numerical contracts, A31 transport, collisional-kinetics controls and the common A44 rate relationship.

## Numerical source and inference commands

The common A44 seven-channel coefficient and six-state moment solution are reproduced by:

```bash
PYTHONPATH=A31_MCMC/src python A31_MCMC/src/dqg_a44_abundance_rate_solution.py
```

This evaluates the six-species number/temperature moment system, solves the shared reaction coefficient against the one canonical abundance and writes the machine-readable A44 execution record. It does not start or modify an MCMC chain.

The current A31 configuration is `A31_MCMC/config/dqg13_a31_current_abundance.yaml`. The six-state theory component is `A31_MCMC/src/dqg_six_species.py`. The three R3 source runners use the same A44 coefficient and canonical A31 state registry.

## Integrated validation sequence

1. Run `A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` for the canonical abundance, A31 registry, common-scale masses and cosmological background.
2. Run Test 3 and Test 4 for the R3 source and R27 transport data structures.
3. Run Test 5 for the aggregate six-state background source.
4. Run Test 6 for common-scale conservation and structural collision/streaming operator checks.
5. Run the maintained physical workflow: `A31_MCMC/colab/DQG13_A31_Test7_Run_All.ipynb` with **Runtime → Run all**. It embeds the solver package, verifies the R3/R27/Test 6 inputs, builds the coupled-channel NBS input specification, applies the physical differential-amplitude admission gate, and runs the kinetic and CLASS handoffs only when their conditions pass. The source-integrity, software regression, independent controls and physical-production gates are recorded separately.

The accepted inference archive is not modified by these read-only audits. The integrated theory guide is `DQG_1_3/META_THEORY.md`; the real-time derivation and execution map is `DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md`; the stage register is `DQG_1_3/EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md`.

## Test 7 Run All — 23 December 2026

The latest supplied Colab execution is preserved in [the dated Test 7 Run All record](A31_MCMC/source_archive/DQG13_A31_TEST7_RUN_ALL_EXECUTION_2026-12-23.md), with a [machine-readable JSON companion](A31_MCMC/source_archive/DQG13_A31_TEST7_RUN_ALL_EXECUTION_2026-12-23.json). That run records 14 regression tests passed, 3 skipped and 0 failed; Test 6 passed 23/23 and the R27 matrix propagator control passed. Both differential-amplitude candidates were located but not admitted because their metadata did not explicitly declare spin averaging. Consequently, the physical collision and CLASS stages did not start and no TT/TE/EE, CMB-lensing or matter-power spectra are attributed to that execution. The earlier archived 17/17 regression result remains a separate, preserved run.

## Numerical source archive

The R3 source archive is indexed under `A31_MCMC/source_archive/`. Its source inventory, input identities, SHA-256 records and numerical audits preserve the source lineage for the six-state occupation data, A44 chemistry and A31 registry. The R27 transport archive records the effective interaction tables, collision matrices and invariant checks.

## Reproduction record

For each reproduced calculation, record the exact repository commit, software environment, input SHA-256 values, command or notebook, solver configuration, unedited outputs and numerical comparison. The companion `DQG_1_3/PEER_REVIEW/INDEPENDENT_REPLICATION_CHECKLIST.md` supplies the run record template.

The publication PDF links directly to `https://github.com/thinus283-ux/LR`, which is the source repository for the equations, numerical tables and reproduction instructions.


## Test 8 — coupled-channel lattice inputs

Run `A31_MCMC/colab/DQG13_A31_Test_8_Coupled_Channel_Preflight.ipynb` with **Runtime → Run all**. It verifies the complete (L=0) symmetry basis and scattering engine, then writes the ten-block HAL-QCD NBS input specification to Google Drive. Correctly formatted residue-normalised NBS block archives are processed automatically. The generated manifest separates numerical-control passes from physical lattice-input completion. See `A31_MCMC/COUPLED_CHANNELS.md` for the exact input arrays and metadata requirements.


The coupled-channel solver applies a conservative inelastic ceiling at (3m_{0^{++}}=1.642048200504) GeV. The threshold audit identifies 14 of 21 pair thresholds at or above this value; full unitary coverage for these pairs requires explicit (2\leftrightarrow3) channels. These inputs are a distinct physical closure requirement and are not populated by the archived ten-node (2\to2) transport moments.
