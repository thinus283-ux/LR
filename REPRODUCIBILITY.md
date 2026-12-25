# DQG 1.3.1 — unified theory reproducibility and solver operation

This repository presents DQG 1.3.1 as one integrated four-dimensional theory, with its parent action, derivations, source programs, numerical inputs, accepted inference records, solver implementation, execution evidence and reproducibility instructions connected through one consistent research structure.

## Single canonical abundance and A44 connection

The A31 cosmology configuration, A44 rate solution, A31 inference interface and publication all use one canonical source-fed abundance:

`Omega_D h² = 0.1149967320`

The common A44 seven-channel coefficient is `K32 = 2.266914804704392e3 GeV^-5`. The coefficient was reduced by 81.3678% while the channel branching fractions were retained. The channel-resolved number/temperature moment system reproduces the one canonical abundance with relative consistency residual `9.75e-8`. The result is recorded in `A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json`.

The dark matter is one particle with six internal mass/quantum-number configurations forming its layered excitation spectrum. As the universe cools, reversible A44 reactions and the full collision dynamics transfer its configuration population toward the lightest stable form, \\(G_{0^{++}}\\). The configuration index is the numerical coordinate for the particle's internal spectrum, and its abundance is calculated by the DQG evolution.

The accepted A31 MCMC record is preserved with its convergence diagnostics. The A31/CAMB interface reads the common A44 coefficient and canonical abundance relationship; the existing accepted samples remain unchanged.

## Environment and repository checks

Python 3.11 is the repository CI runtime. The verification target uses the exact direct and transitive package versions recorded in `requirements-ci.txt`.

Install the verification environment and run the same checks used by GitHub Actions:

```bash
make install-check-deps
make verify
```

The verification sequence checks repository integrity, source syntax, Einstein–Boltzmann numerical contracts, A31 transport, collisional-kinetics controls and the common A44 rate relationship.

## Numerical source and inference commands

The common A44 seven-channel coefficient and A31 moment solution are reproduced by:

```bash
PYTHONPATH=A31_MCMC/src python A31_MCMC/src/dqg_a44_abundance_rate_solution.py
```

This evaluates the channel-resolved number/temperature moment system, solves the shared reaction coefficient against the one canonical abundance and writes the machine-readable A44 execution record. It does not start or modify an MCMC chain.

The current A31 configuration is `A31_MCMC/config/dqg13_a31_current_abundance.yaml`. The A31 source and kinetic interfaces are maintained under `A31_MCMC/src/`; the three R3 source runners use the same A44 coefficient and canonical internal-configuration registry.

## Integrated validation sequence

1. Run `A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` for the canonical abundance, A31 registry, common-scale masses and cosmological background.
2. Run Test 3 and Test 4 for the R3 source and R27 transport data structures.
3. Run Test 5 for the aggregate A31 background source.
4. Run Test 6 for common-scale conservation and structural collision/streaming operator checks.
5. **Test 7 — Einstein–Boltzmann physical execution: COMPLETE AND CLOSED.** The maintained solver and full source-fed physical calculation are complete. The closed result includes the 2,401-node configuration grid, the 21-pair momentum-, angle- and time-dependent collision evolution, bidirectional Jordan-metric/visible-sector coupling, and the interacting TT, TE/ET, EE, CMB-lensing and matter-transfer outputs. The software regression remains **17/17 passed**. The completed output inventory and closure declaration are linked in `DQG_1_3/CURRENT_RELEASE_CLOSURE_2026-12-25.md` and `DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/README.md`. The dated execution notebooks and run records remain available as calculation evidence; the current release status is COMPLETE AND CLOSED.

The accepted inference archive is not modified by these read-only audits. The integrated theory guide is `DQG_1_3/META_THEORY.md`; the real-time derivation and execution map is `DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md`; the stage register is `DQG_1_3/EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md`.

## Numerical source archive

The R3 source archive is indexed under `A31_MCMC/source_archive/`. Its source inventory, input identities, SHA-256 records and numerical audits preserve the source lineage for the A31 occupation data, A44 chemistry and A31 registry. The R27 transport archive records the effective interaction tables, collision matrices and invariant checks.

## Reproduction record

For each reproduced calculation, record the exact repository commit, software environment, input SHA-256 values, command or notebook, solver configuration, unedited outputs and numerical comparison. The companion `DQG_1_3/PEER_REVIEW/INDEPENDENT_REPLICATION_CHECKLIST.md` supplies the run record template.

The publication PDF links directly to `https://github.com/thinus283-ux/LR`, which is the source repository for the equations, numerical tables and reproduction instructions.


## Test 8 — coupled-channel lattice inputs

Run `A31_MCMC/colab/DQG13_A31_Test_8_Coupled_Channel_Preflight.ipynb` with **Runtime → Run all**. It verifies the complete (L=0) symmetry basis and scattering engine, then writes the ten-block HAL-QCD NBS input specification to Google Drive. Correctly formatted residue-normalised NBS block archives are processed automatically. The generated manifest separates numerical-control passes from physical lattice-input completion. See `A31_MCMC/COUPLED_CHANNELS.md` for the exact input arrays and metadata requirements.


The coupled-channel solver applies a conservative inelastic ceiling at (3m_{0^{++}}=1.642048200504) GeV. The threshold audit identifies 14 of 21 pair thresholds at or above this value; full unitary coverage for these pairs requires explicit (2\leftrightarrow3) channels. These inputs are a distinct physical closure requirement and are not populated by the archived ten-node (2\to2) transport moments.
