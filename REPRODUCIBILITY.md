# Reproducibility and repository validation

This repository separates the fixed cosmology configuration, source execution code, read-only numerical audits and accepted inference records. Existing accepted chains are not modified by the audit notebooks.

## Canonical fixed density

The A31 cosmology configuration records one fixed value:

`Omega_D h^2 = 0.1149967320`

It is a fixed configuration value, not an MCMC sampled parameter. The original R3 occupation arrays are inspected as stored; the repository audit does not rescale their entries.

## Environment

- Python 3.10 or later
- NumPy
- SciPy
- PyYAML
- Jupyter / Google Colab for notebook execution
- Cobaya and CAMB only for the separate cosmology-run workflow

Install the lightweight static-check dependencies:

```bash
python -m pip install numpy scipy pyyaml
```

## Read-only research notebooks

Open these notebooks from the repository in Google Colab or Jupyter:

1. `notebooks/DQG_R3_Six_Species_Source_Audit.ipynb` — checks the R3-v2 six-species phase-space archive.
2. `notebooks/DQG_1_3_R3_Source_Archive_Audit.ipynb` — checks R3 v1/v2/v3 execution source, available Drive arrays, R27 input locations and the fixed-density setting.
3. `notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb` — checks 21-pair transport coverage, collision matrix dimensions and saved execution summaries.
4. `notebooks/DQG_1_3_Accepted_Inference_Record.ipynb` — displays the two accepted convergence records without starting an inference chain.

The R3 and R27 audit notebooks expect the corresponding source-data folders to be available in the user's Google Drive at the paths recorded in the notebook cells.

## Static validation

Run from the repository root:

```bash
python tests/test_repository_integrity.py
python -m compileall -q A31_MCMC
```

The integrity test checks the canonical fixed-density value, JSON/Notebook structure, and Python syntax for the archived R3 execution source. It does not execute the scientific solvers or launch MCMC.

## A31 cosmology workflow

The fixed-density YAML is at `A31_MCMC/config/dqg13_a31_fixed_density.yaml`. The Colab runner performs a one-point likelihood preflight and writes a new timestamped run directory. It does not resume or overwrite earlier chain files.

The A31 runner requires the production source manifest to explicitly indicate that its required source inputs have been connected. A static repository check does not change that readiness state and does not start a sampler.

## Preserved numerical records

The R3 execution inventory, archive coverage audit, original-source checksums and accepted inference summary are stored under `A31_MCMC/source_archive/` and `notebooks/`. The archive audit reports file identity and schema; a metadata entry is not a replacement for the underlying binary numerical file.
