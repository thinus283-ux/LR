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

## A31 source setup and scientific validation sequence

### Source-transfer utility (not a test)

When raw Drive source material needs to be copied into GitHub, run
`A31_MCMC/colab/A31_DRIVE_TO_GITHUB_SYNC_FRESH.ipynb`. This setup utility
invokes `A31_MCMC/colab/A31_DRIVE_TO_GITHUB_SYNC.py`, transfers selected source
files, preserves the Drive originals, and records paths and SHA-256 hashes.
It is source ingestion, not a scientific validation test, and is excluded from
the test count.

### Scientific validation sequence

1. Run `A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` to verify the fixed
   canonical density, six-state registry, common-scale masses and background
   quantities. It does not start MCMC.
2. Run **Test 3**, `A31_MCMC/colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb`,
   and **Test 4**, `A31_MCMC/colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb`,
   to verify the committed R3 records and exact R27 transport source files.
3. Run **Test 5**, `A31_MCMC/colab/DQG13_A31_Test_5_EB_Background_Source_Preflight.ipynb`,
   to reconstruct the selected R3 v2 moments and build one aggregate six-state
   background source at the fixed canonical abundance.
4. Run **Test 6**, `A31_MCMC/colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb`,
   to apply the common R26 scale, check background conservation and test the
   R27 linear collision/streaming operators at N=6 and N=10. The supplied
   execution record reports 23 passes and zero review items.
5. Run **Test 7**, `A31_MCMC/colab/DQG13_A31_Test_7_Source_Selected_Einstein_Boltzmann_Closure.ipynb`.
   The supplied run verified the Test 6 handoff, R3/R27 hashes and R3 v2 schema
   (3 passed checks), while reporting 3 review items: the separate physical
   differential-amplitude archive and the metric/hierarchy solver modules were
   not located. Full physical hierarchy execution is still required.
6. Only after the physical amplitude input, DQG Jordan-frame metric perturbation
   source, q-dependent six-state hierarchy and numerical closure checks are
   complete may the production manifest be advanced. A new canonical-A31
   Cobaya/CAMB inference is a subsequent, separate run. Existing accepted
   chains remain unchanged.
