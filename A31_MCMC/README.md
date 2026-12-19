# DQG 1.3 A31 — source archive and MCMC preparation

This directory is the permanent GitHub home for DQG 1.3 A31 source material, numerical inputs, the Cobaya/CAMB implementation, and reproducible Colab execution.

## One-time source sync

Run [A31_DRIVE_TO_GITHUB_SYNC.ipynb](colab/A31_DRIVE_TO_GITHUB_SYNC.ipynb) first. It copies the actual DQG/A31/R27 Drive source, six-species phase-space arrays, physical amplitude/matrix-element files, elastic/Yukawa/scattering inputs, collision kernels, transport tables, theory code, and relevant YAML/notebook sources into source_archive. Original Drive files and existing chains are not modified.

The sync requires a GitHub fine-grained token with Contents read/write permission for this repository. Store it in Colab Secrets as GITHUB_TOKEN or enter it at the hidden prompt. Never share it in chat.

## A31 MCMC launch state

The current Cobaya bridge and fixed-density YAML are recorded in src/ and config/. The bridge recovered from the older MCMC notebook contains a six-state integrated moment model; it does not by itself load the complete R27 species-resolved amplitudes and phase-space tables. The A31 runner therefore stops until the actual source archive has been committed and the physical inputs have been connected to the production theory.

The single canonical density requested for DQG 1.3 is Omega_D h^2 = 0.1149967320. The intended cosmology likelihood set includes Planck 2018 TT/EE/TE, Planck lensing, DESI DR2 BAO and Pantheon+.

## Verification still required before MCMC

- Confirm all six species' physical amplitude and collision/transport data are present in source_archive.
- Connect the selected six-species phase-space arrays and R27 mass/degeneracy registry to the Cobaya/CAMB theory.
- Confirm BBN, CMB TT/TE/EE, acoustic spectra, CMB lensing and matter-power outputs in the integrated implementation.
- Add and execute the PPN/solar-system test suite.
- Run deterministic source and likelihood preflight, then launch the four-chain A31 MCMC in a new output directory.

Existing accepted chains remain untouched.
