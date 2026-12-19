# DQG 1.3 — A31 MCMC production archive

This directory is the permanent home for the DQG 1.3 A31 fixed-density Cobaya/CAMB inference implementation.

## Required production records

The following files are to be committed here from the exact, selected production inputs:

- `config/dqg13_a31_fixed_density.yaml` — the complete Cobaya configuration used for the A31 test.
- `src/dqg13_a31_theory.py` — the exact executable six-species theory component imported by that YAML.
- `requirements.txt` — the Python package versions needed to reproduce the run.
- `colab/DQG13_A31_MCMC_Run.ipynb` — the launch, preflight, execution and post-run summary cells.
- `INPUTS.md` — exact source paths, SHA-256 checksums, species registry, mass and degeneracy vectors, and abundance calculation provenance.
- `RESULTS.md` — run identifier, sampler settings, convergence statistics and output locations.

## Current status — 19 December 2026

The read-only Drive discovery audit completed and generated:

`DQG13_A31_Production_Input_Audit_2026-12-19.pdf`

The audit reported three six-species NPZ candidates, six YAML candidates and 34 Python module candidates. Those counts identify the candidate set; they do not by themselves establish which files form the production combination.

The final production YAML and theory module are intentionally not fabricated or replaced with placeholders. They will be committed here after the detailed audit and exact source files have been inspected.

## Abundance and preservation rules

- The requested common target for the new A31 test is \(\Omega_D h^2 = 0.1149967320\).
- Preserve the selected physical six-species distributions as supplied; do not silently scale their occupation arrays.
- Record the mass vector and degeneracies used when computing the density from the distributions.
- Keep the accepted DQG 1.3 inference records and existing MCMC chains unchanged.
- Use a new, uniquely named output directory for the A31 run.
- Record sampler settings, including the four-chain setup and the requested \(R-1\) stopping threshold, in the saved configuration and run manifest.

## Reproducibility

The committed YAML, theory source, dependency record and Colab notebook must describe the same run. The notebook must load the committed configuration and source module rather than reconstructing them from notebook-only snippets.

No credentials, API tokens or private keys are to be committed to this repository.
