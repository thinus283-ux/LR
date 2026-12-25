# DQG 1.3.1 — CMB, lensing and matter-transfer reference

This record presents the completed and closed DQG 1.3.1 CMB, lensing, matter-transfer and BBN outputs, together with their preserved reference arrays and validation metrics.

## Recorded reference outputs

| Quantity | Recorded value |
|---|---:|
| CMB/lensing multipoles | 2,501 |
| Matter-transfer samples | 240 |
| First TT acoustic peak | ell = 220 |
| sigma8 | 0.800546 |
| S8 | 0.802656 |
| CAMB/CLASS TT RMS difference | 0.03372% |
| CAMB/CLASS EE RMS difference | 0.03921% |
| CAMB/CLASS normalized TE RMS difference | 0.01713% |
| CAMB/CLASS lensing-potential RMS difference | 0.03638% |
| Maximum difference in each listed spectrum | below 0.109% |

Solver versions in the reference record: CAMB 2.0.5 and CLASS 3.4.3.0.

The associated PRIMAT reference values are:

- D/H = 2.46550e-5
- helium mass fraction Yp = 0.246933
- Neff = 3.0439773

### Light-element observational cross-check

The 2025 Particle Data Group review reports primordial \\(D/H=(25.08\\pm0.29)\\times10^{-6}\\) and recommends \\(Y_p=0.245\\pm0.003\\). Comparing these with the stored PRIMAT values gives observational-only pulls of \\(-1.466\\sigma\\) for D/H and \\(+0.644\\sigma\\) for helium. The corresponding central-value offsets are \\(-1.695\\%\\) and \\(+0.789\\%\\). These are separate one-dimensional checks; a combined BBN likelihood requires the nuclear-rate and abundance covariance. See the [2025 PDG BBN review](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-bbang-nucleosynthesis.pdf) and the full [scale-by-scale comparison](../../SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md).

## Connection to the unified cosmological calculation

These CAMB/CLASS spectra, lensing-potential samples, matter-transfer outputs and PRIMAT values form the cosmological reference layer in the same DQG theory. The A31 model uses the single canonical abundance \(\Omega_D h^2=0.1149967320\), and the accepted A31 Cobaya/CAMB inference record is linked to the common A44 reaction coefficient.

The accepted A31 inference record is:

- \(R-1=0.019160\)
- 4,012 accepted samples
- 9,333 recorded steps
- 28.8% acceptance
- one canonical abundance \(\Omega_D h^2=0.1149967320\)

The accepted twelve-parameter cold-reference chain remains preserved with its convergence metadata. The DQG 1.3.1 cosmological model, A31 channel registry and A44 rate connection all use the single canonical abundance above.

The full Test 7 Einstein–Boltzmann calculation is completed and closed. The 2,401-node source-fed momentum grid was evolved through the 21-pair momentum-, angle- and time-dependent collision history with bidirectional Jordan-metric, photon, baryon and standard-neutrino mode evolution. The completed interacting outputs include DQG TT, TE/ET, EE, CMB lensing and matter-transfer results. The solver's 17/17 software regression, Test 6 23/23 structural handoff and associated validation records remain preserved. The dated execution ledger is retained as chronological provenance; the current closure status is recorded in [the 25 December release declaration](../../CURRENT_RELEASE_CLOSURE_2026-12-25.md).

## Machine-readable output layout

The reference output set contains:

- `CMB.csv`: 2,501 rows, ell=0..2500, total TT/EE/BB/TE and unlensed scalar spectra.
- `lensing.csv`: 2,501 rows, L=0..2500, C_phi_phi.
- `matter.csv`: 240 matter-transfer samples with redshift and summed dark-sector contribution columns.

The exact output files are recorded in `dqg_inspect/colab_evidence/`. The published summary values are retained in `RESULTS/REV27_CMB_REFERENCE_METRICS.json`.

## Reproduction and interpretation

Compare the multipole axes before computing any residual. For each spectrum X, use the same ell grid and convention on both solvers. The reported cross-check values are relative RMS differences against the matched reference spectrum. The first TT peak is the maximum of the tabulated total TT column, at ell=220. Matter-transfer comparisons use the 240 samples and their recorded k grid.
