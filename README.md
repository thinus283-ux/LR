# Dark Quantum Gravity 1.3 — Final Integrated Edition, Revision 27

**Author:** Thinus Pieterse  
**Edition:** 12 December 2026  
**Framework:** Unified four-dimensional Jordan-frame theory

Dark Quantum Gravity 1.3 is a four-dimensional Jordan-frame construction with one parent action, one dynamical metric, the Standard Model, a nonminimal Higgs-curvature interaction and one secluded pure SU(2)D gauge sector. The curvature-squared term carries the scalaron degree of freedom.

The physical sequence connects ultraviolet gravity–matter flow and primordial curved-spacetime quantum evolution to SU(2)D confinement, six-state chemistry and relativistic Boltzmann kinetics, cosmological inference, nonlinear halo evolution and galaxy observables. The six A31 configurations retain their state-specific phase-space populations; their stress tensors contribute to one dark-sector source for the common metric.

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

The canonical A31 degeneracies are (1, 1, 5, 1, 5, 5). The six-state order, common-scale masses, R3 source arrays and accepted inference records are specified in the Revision 27 publication. The fixed cosmology parameter is recorded in `A31_MCMC/config/dqg13_a31_fixed_density.yaml`. Original R3 occupation arrays and accepted MCMC records remain unchanged.

## Repository map

- `A31_MCMC/config/` — fixed-density Cobaya/CAMB configuration.
- `A31_MCMC/src/` — six-state cosmology component.
- `A31_MCMC/colab/` — Colab setup, source-archive transfer and execution entry points.
- `A31_MCMC/source_archive/` — R3 source scripts, execution records, inventories and archive manifests.
- `notebooks/` — read-only R3, R27 transport and accepted-inference audit notebooks.
- `tests/` — automated repository-integrity checks.
- `.github/workflows/` — continuous integration for source/configuration/notebook integrity.

## R3 numerical source records

- [R3 numerical-data manifest](A31_MCMC/source_archive/R3_NUMERICAL_DATA_MANIFEST_2026-12-19.json)
- [R3 moment and data audit](A31_MCMC/source_archive/R3_NUMERICAL_AUDIT_2026-12-19.md)
- [R3 archive verifier](A31_MCMC/source_archive/verify_dqg13_r3_archive.py)

A companion archive contains the original v1/v2/v3 NPZ arrays, the R3 production notebook and Python programs, A44 registry records, and the separately scoped Apex 6.89 matrix reference. The checksums are recorded in the manifest.

## Reproducibility

Start with [REPRODUCIBILITY.md](REPRODUCIBILITY.md). It identifies the read-only audit path, the fixed-density configuration, software requirements and the exact commands used for static repository checks.

The audit notebooks inspect saved numerical outputs. They do not start new R3 runs, Cobaya/CAMB chains or MCMC sampling. The separate A31 runner has an explicit source-readiness gate and writes any permitted run into a new directory.

## Citation

Pieterse, Thinus (2026). *Dark Quantum Gravity 1.3: Final Integrated Edition, Revision 27*. 12 December 2026.
