# DQG 1.3 — Observational validation evidence

This directory restores the Revision 27 galaxy-population, CMB, lensing and matter-transfer evidence into the repository so reviewers can reach the results from the current theory release without relying on conversation history.

## Evidence map

- [SPARC-175 population record](SPARC175/README.md) — 175 galaxies, 3,391 velocity measurements; matched-nuisance catalogue comparison; whole-galaxy five-fold prediction; paired population bootstrap; frozen three-galaxy pilot.
- [CMB and matter-transfer reference](CMB/README.md) — the recorded CAMB/CLASS cold-reference spectra, lensing-potential spectrum, matter transfer samples and PRIMAT reference outputs.
- [R0–R5 and CTP/UV execution register](../EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md) — stage-by-stage executed evidence and declared numerical scope.
- Current six-state collisional Einstein–Boltzmann status remains in [the Test 7 execution record](../../A31_MCMC/source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md). That newer physical Test 7 status is not substituted for the earlier, separately recorded cold-reference CAMB/CLASS spectra.

## Governing conventions

- The 175-galaxy SPARC sample is reported with all 3,391 radii.
- Matched-nuisance per-galaxy fits, whole-galaxy out-of-fold transfer and the frozen three-galaxy pilot are separate exercises; their scores are not merged.
- Whole galaxies, not individual radii, are the folds for the five-fold prediction.
- CMB TT, EE, TE and lensing spectra are reference observables from their recorded solver run. Solver cross-checks are not a Planck likelihood or a new posterior.
- The galaxy-scale one-halo weak-lensing profiles are forecasts. No galaxy–galaxy lensing data likelihood is claimed in the Revision 27 record.
- The current canonical-abundance A31 configuration and A44 K32 record remain the controlling model inputs for the single canonical DQG abundance. Existing MCMC chains and the newer Test 7 execution record are retained unchanged.
