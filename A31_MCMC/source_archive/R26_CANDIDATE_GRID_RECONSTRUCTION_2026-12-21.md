# R26 A31 differential-grid reconstruction — 21 December 2026

The supplied archive contains two pair-resolved arrays, one for each named R26 Yukawa potential variant. Both have canonical unordered-pair order for 6 states (21 pairs), 64 invariant-energy nodes and 48 angular nodes.

| Variant | NPZ size | NPZ SHA-256 | M2 shape | M2-array SHA-256 |
|---|---:|---|---|---|
| R26 2021 Yukawa | 452,335 bytes | `ebe273c54cd86e02f485d09c22279b6ab3c8f0e363d743125a1e8c50b63db375` | `(21,64,48)` | `1bb99ee6fe0e5d9a2b30f66b2c3ac5f0d8b73e35caba2fa40435ea6a3cd126f4` |
| R26 2024 Yukawa | 452,674 bytes | `0cc4bf548ebbc7b1f88a111a683e136ed9a3d49e6d9a05a5af6500c6fed7f3e2` | `(21,64,48)` | `e0c0a2a87d86abc486ca72b28d60b1c29576935973bf72e0d37dcaff3a026c7d` |

The common grids are (s=0.1ldots 50,\mathrm{GeV}^2) (64 points) and (cos\theta=-1ldots1) (48 points). The recorded inputs use spin averaging and declare that the identical-final-state factor is not included. Cells below a pair's physical threshold are finite because of the source notebook's small momentum-transfer floor; they are not physical on-shell samples and must not be used as such.

## Reproducibility

`A31_MCMC/tools/rebuild_r26_yukawa_candidates.py` regenerates the two numerical (M^2) arrays. Its metadata labels the results as Born-level scalar-Yukawa candidates and retains the physical-source boundary. The regression test compares the contiguous (M^2) array bytes against the exact SHA-256 digests above. The archive's source NPZ byte checksums remain separately recorded in the upload manifest.

## Source-audit correction

The `RECONSTRUCTION_AUDIT.json` inside the supplied ZIP has per-file byte counts and checksums that do not match the two NPZ payloads physically present in that same ZIP. The actual sizes and SHA-256 values above were calculated directly from the contained files. The (M^2)-array hashes provide an independent identity check for their numerical contents. The two original NPZ files have not been overwritten or relabelled.

## Physical admission

These arrays reproduce the uploaded scalar-Yukawa generation formula. They are not validated lattice-matched coupled-channel SU(2) amplitudes. The production loader correctly refuses them without a traceable physical-validation record. They remain useful as reproducible candidate grids and regression inputs, not as measured inputs for the full 21-pair physical collision hierarchy.
