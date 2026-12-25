# Dark Quantum Gravity 1.3.1 — independent review and reproducibility guide

This directory is the reviewer entry point for the unified DQG 1.3.1 theory and its public numerical record. The earlier DQG 1.3 Revision 27 publication is retained unchanged as the preceding edition of the same theory.

DQG's geometric framework is four-dimensional **General Relativity with the DQG source sector**. The standard Einstein tensor and common Jordan-frame metric remain the geometric framework; the scalaron and hidden-sector dynamics enter through the complete action-derived source. The equation-level GR presentation is available in [GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md](../GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md).

The parameter-economy defence is also stated explicitly: DQG has four global gravitational/dark-sector inputs, while the conventional flat six-parameter \\(\\Lambda\\)CDM baseline has six. The separate local SPARC NFW fit-coordinate convention is recorded independently. See [PARAMETER_ECONOMY_AND_POOLED_SCORECARD.md](../PARAMETER_ECONOMY_AND_POOLED_SCORECARD.md).

## Governing release identity

- Theory: **Dark Quantum Gravity 1.3.1 — Unified Four-Dimensional Meta-Theory**
- Repository: `thinus283-ux/LR`
- Canonical branch: `main`
- Single canonical abundance: \(\Omega_D h^2=0.1149967320\)
- Common A44 coefficient: \(K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5}\)
- Canonical A31 degeneracies: `(1, 1, 5, 1, 5, 5)`
- A31 common-scale masses: `A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json`

The parent action, metric, hidden gauge sector, A31 registry and summed dark-sector stress-energy are common throughout the publication. The same canonical abundance is used by the A31 cosmology configuration, A44 rate linkage, CAMB interface and publication PDF.

## Reviewer entry points

| Review area | Primary repository record |
|---|---|
| Unified theory architecture and parent action | `DQG_1_3/META_THEORY.md` |
| Gauge-to-geometry source and response | `DQG_1_3/GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md` |
| Real-time CTP/2PI and R0–R5 equations | `DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md` |
| Current numerical execution register | `DQG_1_3/EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md` |
| Observational validation | `DQG_1_3/OBSERVATIONAL_VALIDATION/README.md` |
| A31 cosmology and A44 chemistry | `A31_MCMC/README.md`, `A31_MCMC/INPUTS.md` |
| Accepted inference record | `DQG_1_3/MCMC_ACCEPTANCE_AND_K32_COMPATIBILITY.md` |
| Source archives and numerical provenance | `A31_MCMC/source_archive/` |
| Integrated SPARC-175 population analysis | `DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/README.md` |
| Reproduction commands | `REPRODUCIBILITY.md` |

## Reproduce the repository checks

Use Python 3.10 or newer. From the repository root:

```bash
python -m pip install numpy scipy pyyaml requests pytest
python tests/test_repository_integrity.py
python -m compileall -q A31_MCMC
PYTHONPATH=A31_MCMC/src python tests/test_dqg_einstein_boltzmann.py
PYTHONPATH=A31_MCMC/src python -m pytest -q \
  tests/test_dqg_physical_transport.py \
  tests/test_dqg_collisional_kinetics.py \
  tests/test_dqg_test7_controls.py
```

The same verification entry point is used by GitHub Actions:

```bash
make install-check-deps
make verify
```

The CI workflow verifies repository integrity, source syntax, Einstein–Boltzmann numerical contracts, A31 transport, collisional-kinetics controls and the registered A44 rate relationship. Release-data verification is part of the release-asset workflow.

## Integrated evidence register

| Component | Integrated evidence |
|---|---|
| Parent action and R0 | Jordan-frame field equations, finite-band CTP evolution, action-matched stress-energy ledger and recorded conservation checks |
| R1–R2 confinement and chemistry | One pure SU(2)D sector, canonical six-state A31 registry, seven reversible A44 channels and common-scale propagation |
| R3 six-state source | Common A44 coefficient, six-state moment evolution, preserved occupation-array provenance and one canonical abundance |
| R4 cosmology and inference | A31/CAMB interface, accepted inference records, CMB/BBN reference outputs and Test 7 hierarchy implementation |
| R5 halos and galaxies | Pressure-matched equilibrium, live halo records, SPARC-175 analysis, whole-galaxy prediction and lensing forecast profiles |
| R27 transport | 21 A31 pairs, 420 effective transport rows, collision matrices, invariants and 18/18 configured integration checks |
| Quantum gravity and real-time response | CTP/2PI derivation, Ward identities, Lorentzian FRG/BRST structure and non-Abelian Kadanoff–Baym equations |

The source archive manifests identify the six-state data inputs by their names, dimensions, source commits and checksums. The physical calculation handoffs are recorded in the same R0–R5 execution register so each numerical result can be reproduced in its stated computational domain.

## Independent replication

A useful third-party replication should record:

1. The exact commit SHA and software environment.
2. The SHA-256 of every numerical input used.
3. The exact command or notebook execution path.
4. The unedited machine-readable outputs and logs.
5. The numerical comparison, including units, conventions and tolerances.
6. The physical calculation stage and observable covered by the run.

The companion `INDEPENDENT_REPLICATION_CHECKLIST.md` supplies a run-record template. Reviewers can report replication of a specific calculation while assessing the complete theory as one unified construction.
