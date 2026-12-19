# DQG 1.3 — Revision 27 repository release

## Integrated research record

- Unified four-dimensional Jordan-frame parent action and six-state SU(2)D matter sector.
- R27 A31 effective transport: 21 unordered pairs, two potential variants, ten relative-velocity nodes and 420 tabulated rows.
- Population-weighted collision matrices at 72×72 and 120×120.
- Ten collision invariants and 18/18 configured integration checks.
- Reported N=6/N=10 common-basis residual: 5.255505659069×10⁻¹⁷.

## Fixed cosmology configuration

- One fixed reference value: `Omega_D h^2 = 0.1149967320`.
- The value is stored in `A31_MCMC/config/dqg13_a31_fixed_density.yaml`.
- Original R3 occupation arrays and accepted inference records are preserved without modification.

## Reproducibility package

- R3 v1/v2/v3 execution source and replay records.
- A31 fixed-density configuration and six-state theory module.
- Read-only notebooks for R3 input arrays, R27 transport outputs, archive coverage and accepted inference records.
- Automated repository-integrity tests and GitHub Actions validation.

## Compatibility

The audit notebooks are read-only. The separate A31 execution workflow uses an explicit source-readiness gate and creates new output directories for any new run. No existing accepted chain is resumed or overwritten by the repository-integrity workflow.
