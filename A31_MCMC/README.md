# DQG 1.3 - A31 fixed-density Cobaya/CAMB run

The production configuration fixes one source-fed dark-sector abundance:

`Omega_D h^2 = 0.1149967320`

The three lower R3 v1/v2/v3 moment sums are preserved as A44 kinetic-equilibrium diagnostics; no average of those diagnostics replaces the canonical value.

Files:

- `config/dqg13_a31_fixed_density.yaml` - fixed-density cosmological likelihood configuration.
- `src/dqg_six_species.py` - six-state Cobaya bridge aligned to the canonical A31 state order, degeneracies and R26 common-scale mass vector.
- `colab/DQG13_A31_MCMC_Run.py` - Colab runner: installs dependencies and likelihoods, performs a one-point preflight, then launches four MPI chains into a fresh Drive directory.
- `requirements.txt` - Python package versions.
- `INPUTS.md` - source lineage and precise model scope.

Start from a fresh Google Colab runtime, open `colab/DQG13_A31_MCMC_Run.py`, and run it as a cell or download it into the runtime and execute it with Python. The runner preserves existing accepted chains and uses a new timestamped output folder.

The recovered six-state Cobaya component remains an aggregate moment-shape bridge. It does not load the separate R3 occupation-grid NPZ or the complete 21-pair physical amplitude/transport inputs. The production runner stays fail-closed until those physical inputs and the source-fed cosmology implementation are connected. See `INPUTS.md` for exact scope.

## Colab execution order

1. Run `colab/DQG13_A31_Bridge_Preflight.ipynb`.
2. Run `colab/DQG13_A31_Test_2_Drive_Source_Sync.ipynb` to archive the original Drive source files and numerical inputs with SHA-256 verification.
3. Run `../notebooks/DQG_1_3_R3_Source_Archive_Audit.ipynb` and `../notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb` to verify the saved inputs and transport outputs.
4. Complete the physical source-fed Einstein-Boltzmann connection and update the source manifest only after all input hashes and interfaces are verified.
5. Run `colab/DQG13_A31_MCMC.ipynb` for the Cobaya/CAMB one-point likelihood preflight and four-chain inference. The notebook remains held until step 4 is complete.
