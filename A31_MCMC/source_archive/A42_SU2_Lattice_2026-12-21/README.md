# A42 — reproducible published SU(2) lattice benchmark

Run from the repository root:

```bash
python A31_MCMC/source_archive/A42_SU2_Lattice_2026-12-21/A42_SU2_Lattice_Reproduction.py --output-dir /tmp/a42-results
```

The run writes a full machine-readable validation JSON, an 11-check test register and a CSV benchmark. The corresponding repository regression is `tests/test_a42_su2_lattice_reproduction.py`.

The benchmark independently reproduces the published scalar 0++ Yukawa and two-Gaussian HAL-QCD fitted potentials. It is a single-channel elastic fit reproduction, not a coupled 21-pair NBS extraction or a new gauge-configuration run.

The source archive's SHA-256 is retained in `A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json`; the reproducible script and generated output tests are maintained directly in this repository.
