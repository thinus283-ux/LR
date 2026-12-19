# DQG 1.3 A31 - fixed-density Cobaya/CAMB run

This directory contains the executable theory module, production YAML, Colab launcher, package requirements, and source/input register for the DQG 1.3 A31 fixed-density MCMC setup.

## One canonical density

Omega_D h^2 = 0.1149967320 is fixed in config/dqg13_a31_fixed_density.yaml. It is not sampled. All four chains use the same value.

## Run in Google Colab

1. Open colab/DQG13_A31_MCMC.ipynb from this repository on branch dqg-1.3-revision-27.
2. Run the notebook cells from top to bottom.
3. The notebook installs dependencies and likelihood packages, mounts Drive, runs a one-point likelihood preflight, and then starts four independent MPI chains in a new timestamped run directory.

The saved R4 checkpoint and accepted chains are not used as output destinations and are not modified.

## Contents

- src/dqg_six_species.py - recovered Cobaya six-species theory bridge.
- config/dqg13_a31_fixed_density.yaml - fixed-density Planck + DESI DR2 + Pantheon+ configuration.
- colab/DQG13_A31_MCMC.ipynb - executable Colab workflow.
- colab/run_a31_mcmc.py - reusable runner/preflight implementation.
- requirements.txt - Python dependencies.
- INPUTS.md - source provenance and execution scope.
