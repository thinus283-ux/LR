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

## Source setup and validation sequence

### Source-transfer utility (not a validation test)

When original Drive source files need to be copied into the repository, run
`colab/A31_DRIVE_TO_GITHUB_SYNC_FRESH.ipynb`. It uses the committed
`colab/A31_DRIVE_TO_GITHUB_SYNC.py` utility to copy matching source material,
preserve original Drive files, record source paths and SHA-256 hashes, and push
the archive to GitHub. This transfer operation is setup/ingestion work; it is
not counted as one of the DQG scientific tests.

### Scientific validation notebooks

1. `colab/DQG13_A31_Bridge_Preflight.ipynb` — checks the fixed canonical density,
   six-state order, degeneracies, R26 common-scale masses and derived background
   quantities. It does not start MCMC.
2. **Test 3:** `colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb` —
   verifies the committed R3 source records and metadata.
3. **Test 4:** `colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb` —
   verifies the exact R27 transport files, 420-row table and matrix dimensions.
4. **Test 5:** `colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb` —
   reconstructs the R3 v2 moments and builds one fixed-density six-state source.
5. **Test 6:** `colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb` —
   checks common-scale background conservation and the linear kinetic operator.
   **Recorded result: 23 passed, 0 review items.**
6. **Test 7:** `colab/DQG13_A31_Test_7_Source_Selected_Einstein_Boltzmann_Closure.ipynb` —
   checks the physical amplitude source and the DQG Jordan-frame metric/hierarchy
   implementation. The supplied execution record has 3 passed checks and 3
   review items; full metric-coupled integration is not yet closed.

Complete the physical amplitude source handoff and the metric-coupled six-state
Einstein–Boltzmann hierarchy before advancing the production source manifest or
starting a new canonical-A31 inference. Previously accepted MCMC chains remain
untouched.
