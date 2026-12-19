# Dark Quantum Gravity 1.3 — Final Integrated Edition, Revision 27

**Integrated theory guide:** [DQG 1.3 Meta-Theory](DQG_1_3/META_THEORY.md) — one parent action, one Jordan-frame metric, one SU(2)D sector, six state-resolved configurations, one summed dark-sector source and the causal Quantum Thread response.

**Technical source-and-response chapter:** [Gauge-invariant stress-energy and the Quantum Thread](DQG_1_3/GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md) — the trace anomaly, composite A31 stress-energy, finite-momentum form factors, causal metric susceptibility and non-perturbative correlation structure in one derivation chain.

**Author:** Thinus Pieterse  
**Edition:** 12 December 2026  
**Framework:** Unified four-dimensional Jordan-frame theory

Dark Quantum Gravity 1.3 is a four-dimensional Jordan-frame construction with one parent action, one dynamical metric, the Standard Model, a nonminimal Higgs-curvature interaction and one secluded pure SU(2)D gauge sector. The curvature-squared term carries the scalaron degree of freedom.

The physical sequence connects ultraviolet gravity–matter flow and primordial curved-spacetime quantum evolution to SU(2)D confinement, six-state chemistry and relativistic Boltzmann kinetics, cosmological inference, nonlinear halo evolution and galaxy observables. The six A31 configurations retain their state-specific phase-space populations; their stress tensors contribute to one dark-sector source for the common metric.

The gauge-to-geometry connection is action-derived: the renormalised SU(2)D trace is part of the same hidden-sector stress tensor; each A31 composite state contributes its correctly normalised stress-energy; the six contributions are summed once; and the retarded Quantum Thread susceptibility maps the complete source into the response of the same metric. CTP/2PI evolution supplies the causal source history. No additional matter field, metric or independent force is introduced.

## Current controlling DQG 1.3 record — 19 December 2026

The current single source-fed abundance is **$\\Omega_D h^2=0.1149967320$**. This is the result of the 19 December common A44 cannibalism-rate solution: the seven-channel coefficient is now `K32 = 2.266914804704392e3 GeV^-5`, an 81.3678% reduction from the prior coefficient, with the branching fractions unchanged. The six-species moment solver reproduces the fixed value to a relative residual of approximately `9.75e-8`. The updated coefficient is shared by all three R3 source runners; the preserved R3 occupation arrays were not rescaled or overwritten.

This repository record supersedes the older abundance entry in the 12 December manuscript PDF. The current integration status, stage-by-stage evidence boundaries, pending physical input handoffs, and exact reproduction links are in [DQG 1.3 Revision 27 — current integrated record](DQG_1_3/REVISION_27_CURRENT_INTEGRATION.md).

The accepted six-state and twelve-parameter MCMC records remain unchanged. The new rate calculation did not start or modify an MCMC chain.

## Publication order

1. **Dark Quantum Gravity 1.3 — Final Integrated Edition, Revision 27.** This is the governing physical theory and numerical research record.
2. **SIEP Theory Index 1.4.0.** This is the separate, theory-independent evidence-evaluation software that follows DQG in the repository publication order. Its supplied source archive, award PDF, software version, tests, licence and metadata remain unchanged. SIEP follows DQG in the repository's publication sequence.

The DQG update does not modify SIEP source code or its release contents.

## Revision 27 research record

- 21 unordered A31 pairs: six self-pairs and fifteen mixed pairs.
- Two effective spin-independent central Yukawa variants.
- Ten relative-velocity nodes from 1 to 17,500 km s−1.
- 420 pair/variant/velocity transport rows.
- Population-weighted collision matrices at 72×72 and 120×120.
- Ten collision invariants.
- 18/18 configured integration checks passed.
- Maximum N=6/N=10 common-basis residual: 5.255505659069×10⁻¹⁷.

Appendix J records the moment-based integration of effective Yukawa transport moments and distinguishes it from the higher-resolution microscopic differential-amplitude calculation.

## Controlling parameter record

| Quantity | Revision 27 value |
|---|---:|
| Mχ | 3.0 × 10¹³ GeV |
| ζ | −245.330646335 |
| gD(Mχ) | 0.5524739133 |
| Fixed ΩD h² | **0.1149967320** |
| R26 σevent/m₀ | 0.4406590133 cm² g⁻¹ |
| Common A44 K₃₂ | 2.2669148047 × 10³ GeV⁻⁵ |

The canonical A31 degeneracies are (1, 1, 5, 1, 5, 5). The single canonical source-fed abundance is `0.1149967320`. The three lower R3 v1/v2/v3 moment sums remain preserved as A44 effective kinetic-equilibrium diagnostics; they are not the physical source-fed spectrum, are not averaged, and do not define a second cosmological abundance. No original R3 occupation array is rescaled, and accepted MCMC records remain unchanged. The R26 common-scale state masses are recorded in `A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json`.

## Repository map

- `A31_MCMC/config/` — fixed-density Cobaya/CAMB configuration.
- `A31_MCMC/src/` — six-state cosmology component.
- `A31_MCMC/colab/` — six-state bridge preflight, fixed-density Cobaya/CAMB preflight and production runner.
- `A31_MCMC/source_archive/` — R3 source scripts, execution records, inventories, numerical audits and archive verification.
- `notebooks/` — read-only R3, R27 transport and accepted-inference audit notebooks.
- `tests/` — automated repository-integrity checks.
- `.github/workflows/` — continuous integration and release-data verification.

## R3 numerical source archive

The R3 v1/v2/v3 occupation arrays, R3 production notebook and source programs, A44 registry/channel records, and separate Apex 6.89 elastic reference data are described by one checksummed archive. Its GitHub Release asset is published only after the supplied original archive is uploaded and verified.

- [Numerical data manifest](A31_MCMC/source_archive/R3_NUMERICAL_DATA_MANIFEST_2026-12-19.json)
- [Numerical audit](A31_MCMC/source_archive/R3_NUMERICAL_AUDIT_2026-12-19.md)
- [R26 common-scale A31 ledger](A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json)
- [Production source manifest](A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json)
- [Archive verifier](A31_MCMC/source_archive/verify_dqg13_r3_archive.py)

## Observational compatibility

Quantitative predictions are admitted only when their derivation is traceable and their values agree with established observational data within the published uncertainty and statistical comparison. Results that conflict with established observations are not presented as successful predictions. See [PREDICTION_POLICY.md](PREDICTION_POLICY.md).

## Independent peer review

The [DQG 1.3 peer-review guide](DQG_1_3/PEER_REVIEW/README.md) provides a single evidence map, reproducibility commands and a transparent publication-status register. The [independent replication checklist](DQG_1_3/PEER_REVIEW/INDEPENDENT_REPLICATION_CHECKLIST.md) gives external reviewers a consistent way to record exact commit identities, input hashes, commands, outputs and numerical differences.

The repository About description's spelling correction is recorded in [repository metadata](DQG_1_3/PEER_REVIEW/REPOSITORY_METADATA.md); the live About field remains a GitHub repository setting.

## Reproducibility

Start with [REPRODUCIBILITY.md](REPRODUCIBILITY.md). It identifies the read-only audit path, fixed-density configuration, software requirements, static repository checks and full numerical-data verification path.

The audit notebooks inspect saved numerical outputs. They do not start new R3 runs, Cobaya/CAMB chains or MCMC sampling. The separate A31 runner has an explicit source-readiness gate and writes any permitted run into a new directory.

## Citation

Pieterse, Thinus (2026). *Dark Quantum Gravity 1.3: Final Integrated Edition, Revision 27*. 12 December 2026.
