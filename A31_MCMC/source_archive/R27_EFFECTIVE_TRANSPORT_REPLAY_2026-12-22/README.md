# R27 effective transport handoff archive

This directory records the initial 21-pair effective transport handoff and its provenance note.

For the validated, source-regenerated transport data, use the sibling directory:

A31_MCMC/source_archive/R27_EFFECTIVE_TRANSPORT_REPLAY_2026-12-22_verified/generated/

The canonical files are:
- DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.npz
- DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.csv
- DQG_R27_A31_21PAIR_SUMMARY.json
- R27_EFFECTIVE_TRANSPORT_VALIDATION_MANIFEST.json

The verified source replay is DQG_R27_21PAIR_EFFECTIVE_YUKAWA_REPLAY.py, executed by .github/workflows/r27-effective-transport-replay.yml. The verified binary is stored through Git LFS; its SHA-256 and byte count are recorded in the manifest.

The effective central-Yukawa table is not a first-principles, spin-resolved SU(2) lattice differential-amplitude archive.
