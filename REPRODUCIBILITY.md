# DQG 1.3 — reproducibility and solver operation

This repository preserves the governing theory, source programs, validation notebooks, accepted inference records and current solver implementation as one DQG 1.3 research record.

## Canonical abundance and A44 inference link

The A31 cosmology configuration records the one canonical source-fed abundance:

`Omega_D h² = 0.1149967320`

R3 v1/v2/v3 moment outputs retain their documented A44 diagnostic roles. They are not averaged into the canonical value. The original occupation arrays are inspected as stored and are not rescaled.

## Environment

Python 3.11 is the repository CI runtime. The verification target uses the exact direct and transitive package versions recorded in `requirements-ci.txt`; this lock was captured from the successful Revision 27 CI environment. Jupyter/Google Colab is used for the Drive-backed Test 7 workflow. Cobaya and CAMB are required for the separate cosmological-inference workflow. Test 7 pins CLASS 3.4.5.0 and the exact Revision 27 source commit `3e518fbb67c83b9f6b0c88fc706ba168b2058a15`.

Install the lightweight static-check dependencies:

```bash
make install-check-deps
make verify
```

`make install-check-deps` installs the complete version-pinned CI environment from `requirements-ci.txt`. `make verify` is the same verification entry point used by GitHub Actions. It runs repository-integrity assertions, compiles the A31 Python source, executes the Einstein–Boltzmann numerical regressions, and runs the A31 transport, collisional-kinetics, Test 7 control and A44 rate-solution tests.

The active Test 7 notebook checks out an exact Revision 27 source commit in detached mode and verifies the resulting Git identity before importing solver modules. This ensures the Colab entry point uses the same source snapshot as the repository record. The shared CLASS parameter builder omits `P_k_ini_type`; CLASS uses its built-in primordial-spectrum default. A regression assertion protects this supported parameter set.

## Read-only research notebooks

- notebooks/DQG_R3_Six_Species_Source_Audit.ipynb — R3 v2 occupation-array checks.
- notebooks/DQG_1_3_R3_Source_Archive_Audit.ipynb — R3 scripts, numerical metadata and Drive source inventory.
- notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb — R27 transport rows and matrix structure.
- notebooks/DQG_1_3_Accepted_Inference_Record.ipynb — accepted inference summaries without starting a chain.
- notebooks/DQG13_R3_Original_Data_Integrity.ipynb — original R3 numerical archive integrity.

These audits inspect and verify the preserved R3, Cobaya, CAMB and MCMC records without altering their source data.

## Repository checks

```bash
make verify
```

These checks cover repository integrity, source syntax, and the tested transport, collisional-moment and CLASS-control contracts. They do not replace the Drive-backed physical Test 7 run.

The common A44 seven-channel coefficient is reproduced independently by:

```bash
PYTHONPATH=A31_MCMC/src python A31_MCMC/src/dqg_a44_abundance_rate_solution.py
```

This evaluates the six-state number/temperature moment system, solves the shared reaction coefficient against the canonical `Omega_D h² = 0.1149967320`, and writes `A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json`. The solved coefficient is used by the A31 Cobaya theory bridge and the returned abundance residual is carried into the derived inference outputs.

The same current rate is checked against all three R3 source runners, the canonical-abundance configuration and the machine-readable solution record by the repository-integrity suite. The source archive manifest also records current Git blob hashes and byte sizes separately from the preserved pre-update script identities.

## Scientific validation sequence

1. Run A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb for the canonical abundance, A31 registry, common-scale masses and background.
2. Run Test 3 and Test 4 for R3 source and R27 transport integrity.
3. Run Test 5 for the aggregate six-state background source.
4. Run Test 6 for common-scale conservation and structural collision/streaming operator checks. The supplied record is 23 passed, zero review items; it is a structural preflight, not physical mode-time evolution.
5. Run **the single active Test 7 notebook**: A31_MCMC/colab/DQG13_A31_Test_7.ipynb. It checks the original R3 v2 source, both R27 effective Yukawa variants and the Test 6 handoff, then executes the kinetic and CLASS controls. A full pass requires physical six-state collision evolution, metric-source coupling, conservation checks and TT/TE/EE, lensing and linear matter-transfer convergence.

The integrated theory guide is DQG_1_3/META_THEORY.md. The detailed kinetic equation and handoff conditions are in DQG_1_3/audits/2026-12-19_Test_7_Kinetic_Hierarchy_Closure.md. There is one partial Test 7 execution record: A31_MCMC/source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md.

## Numerical source archive

The companion R3 archive is named DQG13_R3_A31_Original_Data_Archive_2026-12-19.zip. Its SHA-256, source inventories and numerical audit are recorded under A31_MCMC/source_archive/. The original R3 scripts, arrays, A44 records and separate Apex 6.89 matrix reference remain preserved with their own source identities.

## Inference preservation

The accepted six-state MCMC record is linked to the current A44 K32 coefficient and its canonical-abundance consistency result. The accepted samples and recorded convergence summaries remain preserved.
