# DQG 1.3 A31 — repository status, 19 December 2026

## Canonical abundance

The A31 cosmology configuration retains the single canonical source-fed density:

`Omega_D h^2 = 0.1149967320`

## What is in GitHub now

- The recovered six-state Cobaya moment bridge.
- A canonical-abundance A31 YAML with CAMB, the PArthENoPE BBN predictor setting, Planck low-l TT and EE, Planck high-l TTTEEE, Planck lensing, DESI DR2 BAO and Pantheon+.
- A four-chain runner with a readiness guard.
- A source register and reproducibility instructions.

The current YAML routes the derived dark-sector density and effective radiation quantity to CAMB. The CMB TT/TE/EE spectra and CMB lensing likelihoods are included through the listed Planck likelihoods.

## What is not yet in the production implementation

The currently committed bridge contains the six A31 mass/quantum-number configuration labels, degeneracy factors, mass ratios and a common effective moment-shape calculation for one confined sector. It does not contain the full physical 21-pair configuration-amplitude tables or configuration-channel-resolved collision/scattering amplitudes.

The three R3 NPZ products identified by the earlier input audit are preserved as A44 effective kinetic-equilibrium diagnostic arrays, not the physical source-fed spectrum. The current bridge does not load or interpolate those arrays. Their direct moment sums are not averaged into the canonical abundance.

The current YAML does not request a matter-power spectrum output or add a dedicated matter-power likelihood. It does not contain a PPN/solar-system calculation. Acoustic peak constraints enter through the CMB spectra likelihoods; a separate peak-extraction/test module is not currently committed.

The extraction report contains a later R27 A31 Colab workflow that identifies the R27 configuration mass vector, tests the unmodified six-configuration distribution against the common density, and preserves files associated with amplitudes, elastic scattering, collision data, Yukawa interactions, transport, kernels, vertices and scattering. Those underlying Drive assets were not embedded in the PDF as full binary files.

## Permanent source archive path



Run that notebook once from Colab. It copies the actual matching source and numerical input files from Google Drive into `A31_MCMC/source_archive/drive_material/`, records original paths and SHA-256 hashes, and pushes them to this branch. It excludes chain-output files and does not modify Drive originals.

The source archive manifest is committed with `production_integration_complete: false`. The A31 Cobaya theory component reads the current A44 common K32 record and verifies its abundance-consistency result; the current model configuration and inference record use the same canonical abundance.

## Current execution status

The accepted six-state inference record remains preserved and is connected to the current A44 rate through the canonical abundance.
