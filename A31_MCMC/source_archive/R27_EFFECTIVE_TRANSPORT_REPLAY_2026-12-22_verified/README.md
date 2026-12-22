# R27 effective transport — verified replay

This is the canonical repository replay for the R27 21-pair effective central-Yukawa transport table.

Run from the repository root:

```bash
python A31_MCMC/source_archive/R27_EFFECTIVE_TRANSPORT_REPLAY_2026-12-22_verified/DQG_R27_21PAIR_EFFECTIVE_YUKAWA_REPLAY.py
```

The run writes its NPZ, complete 420-row CSV and JSON summary into the generated/ subdirectory. The workflow .github/workflows/r27-effective-transport-replay.yml reruns the calculation, checks all 21 unordered pairs, both potential variants and ten velocity nodes, validates the scalar reference and radial-refinement checks, records SHA-256 values, and commits only the new generated files.

The NPZ is tracked using Git LFS. The measured object is 11,784 bytes; the exact SHA-256 is recorded in generated/R27_EFFECTIVE_TRANSPORT_VALIDATION_MANIFEST.json.

Scope: effective, spin-independent central Yukawa transport. It is a validated numerical transport input for its stated role, not a first-principles spin-resolved SU(2) differential-amplitude extraction.
