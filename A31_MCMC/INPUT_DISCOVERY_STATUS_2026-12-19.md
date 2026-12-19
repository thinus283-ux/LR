# DQG 1.3 A31 production package status — 19 December 2026

## Canonical abundance

The A31 configuration fixes the single DQG density at:

`Omega_D h^2 = 0.1149967320`

The YAML supplies this value as a fixed input. It is not sampled by MCMC, and all four chains use the same value.

## Source recovery completed

The exact project MCMC notebook source was recovered from the user's Drive audit package. The six-state theory component is:

- `SixSpeciesGlueballSolver`
- `DQGGlueballSixSpecies`

The recovered implementation and the fixed-density configuration are now committed to the `dqg-1.3-revision-27` branch.

## Committed production files

- `A31_MCMC/src/dqg_six_species.py` — Cobaya theory module.
- `A31_MCMC/config/dqg13_a31_fixed_density.yaml` — Planck 2018 TT/EE/Plik, Planck lensing, DESI DR2 BAO and Pantheon+ configuration; density is fixed at 0.1149967320.
- `A31_MCMC/requirements.txt` — Python dependencies.
- `A31_MCMC/colab/run_a31_mcmc.py` — preflight and four-chain runner.
- `A31_MCMC/colab/DQG13_A31_MCMC.ipynb` — executable Colab workflow.
- `A31_MCMC/INPUTS.md` — input provenance and execution scope.
- `A31_MCMC/README.md` — run instructions.

## Six-species R3 array provenance

The source audit identified the following six-species data products:

| File | f-grid shape |
|---|---:|
| `DQG13_R3_Boltzmann_Production/DQG13_R3_A31_six_species_f_q_a.npz` | `(419, 6, 2400)` |
| `DQG13_R3_IndependentEntropy_v2/DQG13_R3_v2_six_species_f_q_a.npz` | `(459, 6, 2401)` |
| `DQG13_R3_MomentumProjected_v3/DQG13_R3_v3_moment_projected_f_q_a.npz` | `(2099, 6, 1201)` |

The recovered Cobaya bridge is the implementation from the production MCMC notebook: it computes its effective six-state moments internally. It does not load or interpolate the above NPZ files inside CAMB. These files remain registered as A31 input provenance; the current inference package does not modify or rescale their arrays.

## Checks completed locally

- YAML parsed successfully.
- The canonical density is exactly 0.1149967320.
- The density has no prior and is absent from the sampled-parameter list by configuration.
- The convergence threshold is R-1 = 0.03.
- The six-state solver's numerical smoke checks returned finite results.
- Python source compiled successfully.
- The Colab notebook JSON parsed and contains the complete setup, likelihood installation, preflight and four-chain launch sequence.

The full Cobaya/CAMB likelihood preflight and MCMC are run by the uploaded Colab notebook after it installs the external likelihood packages.

## Chain preservation

The new Colab runner uses a fresh timestamped output directory under `MyDrive/DQG13_A31_MCMC_RUNS/`. It does not write to `DQG_R4/chains` and does not overwrite accepted chains.
