# Reproducibility and repository validation

This repository separates the fixed cosmology configuration, source execution code, read-only numerical audits and accepted inference records. Existing accepted chains are not modified by the audit notebooks.

## Canonical fixed density

The A31 cosmology configuration records one fixed source-fed value:

`Omega_D h^2 = 0.1149967320`

It is the single canonical DQG 1.3 abundance, not an MCMC-sampled parameter. R3 v1/v2/v3 moment sums remain A44 effective kinetic-equilibrium diagnostics; they are not averaged into the canonical value. The original occupation arrays are inspected as stored and are not rescaled.

## Environment

Python 3.10 or later, NumPy, SciPy, PyYAML, Jupyter/Google Colab. Cobaya and CAMB are required only for the separate cosmology-run workflow.

Install the lightweight static-check dependencies:

```bash
python -m pip install numpy scipy pyyaml requests
```

## Read-only research notebooks

1. `notebooks/DQG_R3_Six_Species_Source_Audit.ipynb` — checks the R3-v2 six-species phase-space archive.
2. `notebooks/DQG_1_3_R3_Source_Archive_Audit.ipynb` — checks R3 v1/v2/v3 execution sources, available Drive arrays, R27 input locations and the fixed-density setting.
3. `notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb` — checks 21-pair transport coverage, collision matrix dimensions and saved execution summaries.
4. `notebooks/DQG_1_3_Accepted_Inference_Record.ipynb` — displays the accepted convergence records without starting an inference chain.
5. `notebooks/DQG13_R3_Original_Data_Integrity.ipynb` — verifies the original R3 data package.

These audit notebooks do not rerun R3, Cobaya, CAMB or MCMC.

## Repository integrity

Run from the repository root:

```bash
python tests/test_repository_integrity.py
python -m compileall -q A31_MCMC
```

The integrity tests check the canonical fixed-density value, source-manifest structure, R3 source syntax, notebook JSON/code syntax and archive utility syntax. They do not execute the scientific solvers or launch MCMC.

## Full numerical-data verification

The companion archive is named:

`DQG13_R3_A31_Original_Data_Archive_2026-12-19.zip`

Expected size: `174561679` bytes.  
SHA-256: `fa415da2cb2050971a32c5a5c03a927d056646a67dc12ecefe116f680cf3d8b9`.

The archive contains:
- R3 v1/v2/v3 six-species occupation arrays.
- The R3 production notebook and source programs.
- A44 registry and channel records.
- The separate Apex 6.89 elastic Galerkin matrix reference.
- Archive SHA-256 manifest and audit summaries.

To publish the archive as a GitHub Release asset, open `notebooks/DQG13_R3_Publish_GitHub_Release.ipynb` in Google Colab. Place the ZIP in the root of Google Drive as shown in the notebook, and store a fine-grained repository token in Colab Secrets under `GITHUB_TOKEN` with Contents: Read and write for this repository. Never place the token in a notebook cell, repository file or chat.

The publisher verifies byte size, SHA-256 and ZIP CRC before creating tag `v1.3.27-r3-data` on `main` and uploading the ZIP. It will not overwrite an existing release asset.

When the release is published, GitHub Actions downloads the asset and runs the full numerical archive verifier. The verifier checks each R3 file's SHA-256, array dimensions, finiteness, non-negativity, increasing grids, and independently recomputed number, energy and pressure moments. It also checks the SHA-256, dimensions and symmetry of the separate Apex 6.89 elastic reference matrices.

## A31 Colab execution order

1. Run `A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb`. It checks the fixed canonical density, six-state order, degeneracies, R26 common-scale masses, equation of state, radiation contribution and free-streaming summary. It does not start MCMC.
2. Run `A31_MCMC/colab/DQG13_A31_Test_2_Drive_Source_Sync.ipynb` to transfer the specifically relevant Drive source and numerical inputs to GitHub, verify hashes and preserve the canonical source manifest.
3. Run Test 3, `A31_MCMC/colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb`, and Test 4, `A31_MCMC/colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb`. These verify the committed R3 source records and the seven exact R27 source paths.
4. Run Test 5, `A31_MCMC/colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb`, to reconstruct the selected R3 v2 moments and build one homogeneous six-state stress-energy source at the fixed canonical abundance.
5. Run Test 6, `A31_MCMC/colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb`, to apply the common R26 scale to both masses and dimensionful comoving momentum, check background conservation, and test the R27 linear collision/streaming operator at N=6 and N=10. The supplied execution record reports 23 passes and zero review items.
6. Run Test 7, `A31_MCMC/colab/DQG13_A31_Test_7_Source_Selected_Einstein_Boltzmann_Closure.ipynb`, to verify the source-selected handoff. The final physical run must implement the DQG Jordan-frame metric perturbation equations and the six-state Newtonian-gauge hierarchy, using the physical 21-block spin-averaged elastic-amplitude archive to construct the q-dependent linear collision kernel. The 420-row effective Yukawa transport table is not a substitute for that amplitude archive. Do not set `production_integration_complete` until the physical source arrays, collision kernel, summed stress-energy and metric perturbation interfaces are connected and the full numerical hierarchy checks pass.
7. Only after Test 7 has completed successfully, run `A31_MCMC/colab/DQG13_A31_MCMC.ipynb` if a new canonical-A31 likelihood posterior is required. It performs a one-point Cobaya likelihood preflight before a new four-chain run. Existing accepted chains are preserved.

## A31 cosmology workflow

The fixed-density YAML is at `A31_MCMC/config/dqg13_a31_fixed_density.yaml`. The Colab runner performs a one-point likelihood preflight and writes a new timestamped run directory. It does not resume or overwrite earlier chain files.

The A31 runner requires the production source manifest to explicitly indicate that its required source inputs have been connected. A static repository check does not change that readiness state and does not start a sampler.

## Preserved numerical records

The R3 execution inventory, archive coverage audit, original-source checksums and accepted inference summary are stored under `A31_MCMC/source_archive/` and `notebooks/`. A metadata entry is not a replacement for the underlying binary numerical file; the full source archive is distributed as a versioned Release asset.
