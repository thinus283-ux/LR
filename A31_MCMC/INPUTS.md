# DQG 1.3 A31 MCMC - input and model scope

## Current fixed abundance

The configuration fixes the single canonical source-fed DQG dark-sector abundance at:

`Omega_D h^2 = 0.1149967320`

It is fixed, not sampled. The value is defined in `config/dqg13_a31_fixed_density.yaml`; the runner verifies it before constructing the runtime YAML, and the Cobaya preflight verifies that derived CAMB `omch2` equals the same value. The lower R3 v1/v2/v3 moment sums remain A44 effective kinetic-equilibrium diagnostics; they are not averaged or substituted for this value. Its confinement scale and six masses use the R26 common-scale A31 ledger.

The two accepted MCMC results are linked separately in `../notebooks/DQG_1_3_Accepted_Inference_Record.ipynb`: the better six-state Cobaya/CAMB result (`R-1 = 0.019160`) is linked to the current `0.1149967320` abundance; the twelve-parameter cold-reference result (`R-1 = 0.023271`) remains linked to the earlier `0.1088852251` abundance. Both convergence records are preserved unchanged.

## Recovered source

The theory component is the `DQGGlueballSixSpecies` implementation recovered from the `MCMC_convergence_test_` Colab notebook source. The current DQG 1.3 configuration in `config/dqg13_a31_fixed_density.yaml` is the controlling MCMC input. The earlier `DQG_R4/chains` checkpoint is historical provenance and does not override the fixed abundance in the current YAML.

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

`colab/DQG13_A31_MCMC.ipynb` checks the fixed YAML value, confirms that the abundance is not sampled, verifies the derived CAMB `omch2`, and checks the physical source-integration manifest. `colab/run_a31_mcmc.py` creates a new four-chain run in an abundance-labelled directory. Each new run receives a `run_manifest.json` containing the exact abundance, configuration hashes, CAMB input convention, chain count and execution status. It does not resume, overwrite, or modify either accepted MCMC chain.
