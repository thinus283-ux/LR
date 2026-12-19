# DQG 1.3 A31 MCMC - input and model scope

## Fixed abundance

The configuration fixes the single DQG dark-sector abundance at:

`Omega_D h^2 = 0.1149967320`

It is not a sampled MCMC parameter. The Cobaya theory bridge checks the supplied value before computing the derived CAMB inputs.

## Recovered source

The theory component is the `DQGGlueballSixSpecies` implementation recovered from the `MCMC_convergence_test_` Colab notebook source. The MCMC likelihood combination and cosmological parameter definitions are based on the saved six-species checkpoint YAML in `DQG_R4/chains`.

## What this MCMC bundle evaluates

The recovered component evaluates the six-state aggregate phase-space shape, its background equation of state, the associated `Delta N_eff` contribution, and its free-streaming summary quantity. It routes `omch2` and `nnu` to CAMB. The A31 fixed-density run therefore tests this recovered six-state Cobaya/CAMB cosmology implementation with the canonical density fixed.

The R3 `f_grid(a, species, q)` NPZ files and the A31 21-pair transport tables are not read by the recovered `DQGGlueballSixSpecies` class. They remain separate numerical inputs and are not claimed to have been inserted into CAMB by this bundle. This keeps the run's scope tied to the actual source recovered from the notebook rather than silently substituting a different implementation.

## Likelihoods

- Planck 2018 low-ell TT and EE
- Planck 2018 high-ell Plik TTTEEE lite native
- Planck 2018 lensing native
- DESI DR2 BAO
- Pantheon+

## Reproducibility

`colab/DQG13_A31_MCMC_Run.py` clones the pinned branch, installs the recorded versions and likeliihood packages, performs a one-point preflight, checks that `omega_D_kin` is not sampled and verifies that CAMB receives the canonical `omch2`. It then starts four MRI chains in a new timestamped Google Drive directory. It does not resume, overwrite, or modify earlier chain files.
