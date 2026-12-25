# DQG 1.3.1 — integrated observational validation

This directory contains the observational evidence used by the unified DQG 1.3.1 theory: SPARC-175 galaxy dynamics, CMB and matter-transfer references, halo predictions and the kinetic-to-cosmological source interface. The DQG 1.3 Revision 27 publication remains preserved as the preceding edition of the same theory.

## Integrated evidence map

- [Scale-by-scale cosmological and gravitational benchmarks](../SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md) — primordial tensor origin, PDG 2025 BBN pulls, CMB/BAO likelihood definitions, matter growth, CMB and galaxy lensing, SPARC performance and the physical execution boundary.
- [Machine-readable scale-by-scale evidence](SCALE_BY_SCALE_EVIDENCE_2026-12-23.json) — exact stored values, abundance source checks, BBN observational pulls and provenance for the current cross-scale scorecard.

- [SPARC-175 population analysis](SPARC175/README.md) — 175 galaxies and 3,391 measured radii, matched-nuisance catalogue fits, whole-galaxy prediction, paired population analysis and the frozen pilot.
- [CMB and matter-transfer reference](CMB/README.md) — CAMB/CLASS spectra, lensing-potential spectrum, matter-transfer samples and PRIMAT outputs.
- [R0–R5 and CTP/UV execution register](../EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md) — the physical sequence and its numerical execution records.
- [Test 7 execution record](../../A31_MCMC/source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md) — the six-configuration collisional Einstein–Boltzmann hierarchy and metric-source interface.

## Common observational conventions

- The SPARC-175 sample includes all 3,391 measured radii.
- Matched-nuisance fits, whole-galaxy out-of-fold transfer and the frozen pilot are components of one galaxy-phenomenology chapter, with each protocol retaining its own scoring definition.
- Whole galaxies, rather than individual radii, define the folds for the five-fold prediction.
- CMB TT, EE, TE and lensing spectra are reported with their recorded solver versions and multipole conventions.
- The galaxy-scale one-halo \(\Delta\Sigma\) profiles are prediction profiles derived from the same halo density and stress-energy used by the galaxy calculations.
- The current A31 cosmology configuration and A44 rate record use the one canonical abundance \(\Omega_D h^2=0.1149967320\).

