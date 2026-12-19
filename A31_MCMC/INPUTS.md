# DQG 1.3 A31 - production input register

## Canonical density

The configuration fixes one dark-sector density for the full run:

`Omega_D h^2 = 0.1149967320`

It is supplied to the recovered Cobaya theory bridge as `omega_D_kin` with a YAML `value`, not a prior. It is therefore not an MCMC sampling dimension and is identical in all four chains.

## Recovered theory bridge

`src/dqg_six_species.py` contains the `SixSpeciesGlueballSolver` and `DQGGlueballSixSpecies` components recovered from the user's `MCMC_convergence_test_.ipynb` / `MCMC_convergence_test_.py` source. Its interface exposes `omch2`, `nnu`, `wD_rec`, `delta_Neff_D`, and `log10_k_fs` to Cobaya/CAMB.

## Likelihood set

- Planck 2018 low-l TT
- Planck 2018 low-l EE
- Planck 2018 high-l Plik TTTEEE lite native
- Planck 2018 lensing native
- DESI DR2 BAO
- Pantheon+

## Six-species R3 phase-space data provenance

The read-only production audit identified these six-species arrays on the user's Google Drive:

- `DQG13_R3_Boltzmann_Production/DQG13_R3_A31_six_species_f_q_a.npz`
- `DQG13_R3_IndependentEntropy_v2/DQG13_R3_v2_six_species_f_q_a.npz`
- `DQG13_R3_MomentumProjected_v3/DQG13_R3_v3_moment_projected_f_q_a.npz`

The recovered Cobaya bridge is the same theory implementation used by the source MCMC notebook: it computes its effective six-state moments internally and does not open these NPZ files. They are registered here for A31 source provenance, but this particular likelihood bridge does not interpolate those arrays inside CAMB. No NPZ array is rescaled or modified by this repository package.

## Execution isolation

The Colab runner writes to a new time-stamped directory under `MyDrive/DQG13_A31_MCMC_RUNS/`. It does not reuse or overwrite `DQG_R4/chains` or any accepted MCMC chain. It runs a fixed-density likelihood preflight before starting the four-chain MCMC.
