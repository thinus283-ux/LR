# DQG 1.3 A31 — repository status, 19 December 2026

## Canonical abundance

The A31 cosmology configuration retains the single canonical source-fed density:

`Omega_D h^2 = 0.1149967320`

## What is in GitHub now

- The recovered six-state Cobaya moment bridge.
- A fixed-density YAML with CAMB, the PArthENoPE BBN predictor setting, Planck low-l TT and EE, Planck high-l TTTEEE, Planck lensing, DESI DR2 BAO and Pantheon+.
- The Colab setup and source-sync workflow.
- A four-chain runner with a readiness guard.
- A source register and reproducibility instructions.

The current YAML routes the derived dark-sector density and effective radiation quantity to CAMB. The CMB TT/TE/EE spectra and CMB lensing likelihoods are included through the listed Planck likelihoods.

## What is not yet in the production implementation

The currently committed six-state bridge contains the six species labels, degeneracy factors, mass ratios and a common effective moment-shape calculation. It does not contain the physical six-species amplitude tables or species-resolved collision/scattering amplitudes.

The three R3 NPZ products identified by the earlier input audit are preserved as A44 effective kinetic-equilibrium diagnostic arrays, not the physical source-fed spectrum. The current bridge does not load or interpolate those arrays. Their direct moment sums are not averaged into the canonical abundance.

The current YAML does not request a matter-power spectrum output or add a dedicated matter-power likelihood. It does not contain a PPN/solar-system calculation. Acoustic peak constraints enter through the CMB spectra likelihoods; a separate peak-extraction/test module is not currently committed.

The extraction report contains a later R27 A31 Colab workflow that identifies the R27 species mass vector, tests the unmodified six-species distribution against the common density, and preserves files associated with amplitudes, elastic scattering, collision data, Yukawa interactions, transport, kernels, vertices and scattering. Those underlying Drive assets were not embedded in the PDF as full binary files.

## Permanent source archive path

The one-time Drive-to-GitHub sync is now committed:

- `colab/A31_DRIVE_TO_GITHUB_SYNC.ipynb`
- `colab/A31_DRIVE_TO_GITHUB_SYNC.py`

Run that notebook once from Colab. It copies the actual matching source and numerical input files from Google Drive into `A31_MCMC/source_archive/drive_material/`, records original paths and SHA-256 hashes, and pushes them to this branch. It excludes chain-output files and does not modify Drive originals.

The source archive manifest is committed with `production_integration_complete: false`. The A31 MCMC notebook and runner will refuse to launch until the physical inputs and cosmology implementation have been connected and the manifest is deliberately updated after review.

## Current execution status

No new A31 MCMC chain has been launched. Existing accepted chains remain untouched.
