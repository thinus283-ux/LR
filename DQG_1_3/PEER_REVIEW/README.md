# Dark Quantum Gravity 1.3 — Revision 27
## External peer-review and reproducibility guide

This directory gives independent reviewers a single entry point into the Revision 27 research record. It is an evidence index and reproduction guide; it does not alter the theory, parameter values, saved arrays, accepted inference records or prior numerical results.

## Governing release identity

- Theory: **Dark Quantum Gravity 1.3 — Final Integrated Edition, Revision 27**
- Repository: `thinus283-ux/LR`
- Canonical branch: `main`
- Canonical fixed abundance: `\Omega_D h^2 = 0.1149967320`
- Canonical A31 degeneracies: `(1, 1, 5, 1, 5, 5)`
- A31 common-scale masses: `A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json`

There is one canonical abundance. The R3 v1/v2/v3 stored moment sums remain their separately identified A44 diagnostics; they are not averaged, rescaled or substituted for the fixed cosmological value.

## Reviewer entry points

| Review area | Primary repository record |
|---|---|
| Theory architecture and parent action | `DQG_1_3/META_THEORY.md` |
| Gauge-to-geometry source and response | `DQG_1_3/GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md` — trace anomaly, A31 composite stress-energy, retarded susceptibility and non-perturbative correlation estimates |
| Real-time CTP/2PI derivation and stage closure | `DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md` — contour action, matrix KB equations, conservation identities and R0–R5 execution boundaries |
| Observational validation evidence | `DQG_1_3/OBSERVATIONAL_VALIDATION/README.md` |
| Revision 27 numerical claims | Root `README.md` and `DQG_1_3/audits/2026-12-19_execution_audit.md` |
| R3 source programs and inventories | `A31_MCMC/source_archive/R3_execution/` and `R3_NPZ_SOURCE_INVENTORY_2026-12-19.json` |
| R27 transport and archive availability | `A31_MCMC/source_archive/ARCHIVE_COVERAGE_AUDIT_2026-12-19.md` |
| A31 source and numerical interfaces | `A31_MCMC/src/` |
| Six-state Einstein–Boltzmann path | `A31_MCMC/src/dqg_class_eb.py` and the single active `A31_MCMC/colab/DQG13_A31_Test_7.ipynb` |
| Accepted inference preservation | `notebooks/DQG_1_3_Accepted_Inference_Record.ipynb` |
| Current execution and reproducibility instructions | `REPRODUCIBILITY.md` and `A31_MCMC/README.md` |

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

The public GitHub Actions history contains successful main-branch runs:

- Run [#229](https://github.com/thinus283-ux/LR/actions/runs/50526713629)
- Run [#230](https://github.com/thinus283-ux/LR/actions/runs/50526746561)

Both runs completed the repository integrity checks, source compilation, Einstein–Boltzmann regressions and A31 transport/collisional-moment tests successfully. In both runs, the step that downloads and verifies a published R3 release asset was skipped because that release asset has not yet been published. These CI checks establish the behavior of the checked code and test contracts; they do not substitute for a Drive-backed physical Test 7 execution or an independent scientific replication.

## Evidence register and publication boundary

| Item | Current repository evidence | Publication status |
|---|---|---|
| R3 v1/v2/v3 execution programs | Source programs, execution summaries, inventories and hashes are tracked | Source records present |
| Original R3 occupation NPZ bytes | Hashes, sizes and array dimensions are recorded; original binary payloads are not in the current Git tree | Requires original binary archive upload |
| R27 21-pair effective transport | Revision 27 values and source filenames are documented; the archive coverage audit records the original payload files as not located in the inspected archives | Requires exact production payload transfer for a self-contained release |
| Full physical 21-pair differential amplitudes | A hash-verifying reader and cross-section/transport integration implementation are present in source | The full physical amplitude payload is not connected to the current production bridge |
| Full physical six-state mode-time hierarchy | CLASS solver, kinetic controls and hierarchy specification are present | The physical collisional mode-time evolution and metric-source coupling must be evidenced by the full Drive-backed Test 7 result |
| FRG/BRST and CTP/2PI/Kadanoff–Baym | Described in the integrated theory guide and related research records | The current execution audit still contains scoped-extension wording for the full matrix-valued FRG/BRST and non-Abelian Kadanoff–Baym calculations; reviewers should consult the authoritative closure records and the wording should be reconciled before claiming that those complete calculations are reproduced by this repository |
| External replication | Reproducibility commands and reviewer map are provided | Independent third-party execution and review must be performed by an external researcher |

The raw-data inventory is deliberately not represented as the raw numerical data itself. A checksum record proves the identity of a file when that file is supplied; it does not make the original bytes available.

## Preservation statement

This peer-review guide adds navigation and evidence-status information only. It does not start MCMC, modify accepted chains, rewrite R3 occupation arrays, change the canonical abundance, alter the SPARC results, . The existing calculations remain identified by their original source records and numerical scope.

## What constitutes an independent replication

A useful third-party replication should record:

1. The exact commit SHA and software environment.
2. The SHA-256 of every original numerical input used.
3. The exact command or notebook execution path.
4. The unedited machine-readable outputs and logs.
5. The numerical comparison against the corresponding Revision 27 result, including units, conventions and tolerances.
6. Any deviation, failed check or untested branch.

The companion `INDEPENDENT_REPLICATION_CHECKLIST.md` supplies a run record template. Reviewers should report reproduction of a specific calculation separately from an overall assessment of the theory.
