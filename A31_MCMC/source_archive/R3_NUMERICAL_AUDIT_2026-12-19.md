# DQG 1.3 R3 numerical data audit

**Fixed A31 cosmology value:** `Omega_D h^2 = 0.1149967320`

The three supplied R3 occupation grids have been checked directly. Each original NPZ is preserved byte-for-byte and retains its own calculated present-day density result.

| Dataset | Grid shape (a, species, q) | Omega_D h² from saved f | Max number moment residual | Max energy moment residual | Max pressure moment residual |
|---|---:|---:|---:|---:|---:|
| R3 v1 | (419, 6, 2400) | 0.10796111354043984 | 0 | 4.28e-16 | 0 |
| R3 v2 | (459, 6, 2401) | 0.10934552155672378 | 4.75e-6 | 1.68e-6 | 2.56e-5 |
| R3 v3 | (2099, 6, 1201) | 0.10934904014629283 | 1.31e-8 | 1.85e-8 | 2.34e-7 |

For all three files, the scale-factor and momentum grids are strictly increasing, and all occupation values are finite and nonnegative. Number, energy and pressure moments were recomputed independently from the saved (f_i(q,a)) arrays.

The fixed A31 cosmology abundance is stored in the YAML configuration. The R3 branch totals above remain exactly as stored in their respective numerical data files; this archive applies no abundance rescaling.

## Separate collision-matrix reference

The uploaded `collision_matrices688.npz` is recorded under its Apex 6.89 source identity. It contains 72×72 and 120×120 matrix sets and is documented as a post-chemistry classical dilute elastic Galerkin calculation using an isotropic common event cross section. It remains a separate reference result and is not renamed as the R27 canonical A31 collision-matrix product.

Exact file hashes and sizes are in `R3_EXECUTION_ARCHIVE_MANIFEST.json`. A companion package contains the three NPZ files, the R3 production notebook and source programs, A44 registry records and the separately scoped Apex 6.89 reference inputs.
