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

## Scientific validation notebooks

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
   executes the full six-state CLASS Einstein–Boltzmann hierarchy, the physical
   21-pair transport boundary and the DQG Jordan-frame regular-branch checks.

### Test 7 solver implementation

The implementation is committed in:

- `src/dqg_a31_sources.py` — canonical R3 v2 source, R26 common-scale mapping,
  one fixed-density normalization and physical amplitude archive validation.
- `src/dqg_collision_kernel.py` — all 21 physical amplitude blocks, relativistic
  Møller rates, populated-momentum decoupling and super-horizon boundary.
- `src/dqg_jordan_metric_perturbations.py` — DQG field-equation trace, scalaron
  response, effective Planck coefficient and Newtonian-gauge constraints.
- `src/dqg_class_eb.py` — six separate full-momentum CLASS NCDM hierarchies,
  visible-sector perturbations, CMB/lensing and linear matter-transfer output.
- `colab/DQG13_A31_Test_7_Run.py` — source-selected execution, canonical R27 21-pair transport loading, both potential-variant rate calculations and convergence record writer. The
  source index can be inspected independently without mounting Drive.

The notebook pins CLASS 3.4.5.0. Its primary hierarchy uses 1,200 momentum
nodes and `l_max_ncdm=25`, with independent 800-node and 17-multipole comparison
runs. It requires 13 execution checks to pass before writing
`PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE`. The original R3 arrays, the sole
`Omega_D h^2 = 0.1149967320` and accepted MCMC chains remain preserved. The
production inference manifest stays closed until the full physical run has
returned and its outputs have been reviewed.
