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
2. Run `colab/DQG13_A31_Test_2_Drive_Source_Sync.ipynb` to transfer the specifically relevant original Drive sources and numerical inputs with SHA-256 verification.
3. Run `colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb` and `colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb` for the committed R3 source records and exact R27 transport files.
4. Run `colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb` to reconstruct the R3 v2 phase-space moments and build the one fixed-density six-state background source.
5. Run `colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb` for common-scale background conservation and the R27 linear kinetic-operator structure. **Recorded result: 23 passed, 0 review items.**
6. Run `colab/DQG13_A31_Test_7_Source_Selected_Einstein_Boltzmann_Closure.ipynb`. It verifies the Test 6 handoff, exact R3/R27 source identities, the separate 21-block physical elastic-amplitude archive, and the DQG Jordan-frame metric-perturbation and six-state hierarchy implementation. Test 7 must progress from source readiness to an executed, numerically checked metric-coupled hierarchy before production integration can be marked complete.
7. Run `colab/DQG13_A31_MCMC.ipynb` for the Cobaya/CAMB one-point likelihood preflight and any new four-chain inference only after Test 7 has completed successfully. Earlier accepted chains remain untouched.

Tests 5 and 6 are source/background and kinetic-operator preflights. Test 7 is the final A31 physical source-to-metric Einstein–Boltzmann closure gate; it must not report completion unless the physical differential-amplitude input and full hierarchy are actually executed.
