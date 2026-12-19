# DQG 1.3 - A31 fixed-density Cobaya/CAMB run

The production configuration uses one fixed dark-sector abundance:

`Omega_D h^2 = 0.1149967320`

Files:

- `config/dqg13_a31_fixed_density.yaml` - fixed-density cosmological likelihood configuration.
- `src/dqg_six_species.py` - recovered six-state Cobaya theory component with a canonical-density check.
- `colab/DQG13_A31_MCMC_Run.py` - Colab runner: installs dependencies and likelihoods, performs a one-point preflight, then launches four MPI chains into a fresh Drive directory.
- `requirements.txt` - Python package versions.
- `INPUTS.md` - source lineage and precise model scope.

Start from a fresh Google Colab runtime, open `colab/DQG13_A31_MCMC_Run.py`, and run it as a cell or download it into the runtime and execute it with Python. The runner preserves existing accepted chains and uses a new timestamped output folder.

The recovered six-state Cobaya component does not load the separate R3 occupation-grid NPZ or the 21-pair A31 transport table. See `INPUTS.md` for the exact scope of the MCMC result.
