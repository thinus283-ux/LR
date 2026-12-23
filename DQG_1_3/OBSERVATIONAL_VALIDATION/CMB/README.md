# DQG 1.3.1 — CMB, lensing and matter-transfer reference

This record presents the cosmological reference outputs used by DQG 1.3.1, as reported in the Revision 27 publication and retained in the current repository.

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

These CAMB/CLASS spectra, lensing-potential samples, matter-transfer outputs and PRIMAT values form the cosmological reference layer in the same DQG theory. The A31 six-state model uses the single canonical abundance \(\Omega_D h^2=0.1149967320\), and the accepted six-state Cobaya/CAMB inference record is linked to the common A44 reaction coefficient.

The accepted six-state inference record is:

- \(R-1=0.019160\)
- 4,012 accepted samples
- 9,333 recorded steps
- 28.8% acceptance
- one canonical abundance \(\Omega_D h^2=0.1149967320\)

The accepted twelve-parameter cold-reference chain remains preserved with its convergence metadata. The DQG 1.3.1 cosmological model, A31 six-state registry and A44 rate connection all use the single canonical abundance above.

The Test 7 execution record provides the implemented physical collisional Einstein–Boltzmann hierarchy and metric-source interface, connecting the six-state kinetics to CMB and matter-transfer observables. The solver core has its 17/17 software regression record; the full physical 21-pair source-amplitude-fed mode-time history and its interacting TT/TE/EE, lensing and matter spectra remain separately gated in the Test 7 physical execution ledger.

## Machine-readable output layout

The reference output set contains:

- `CMB.csv`: 2,501 rows, ell=0..2500, total TT/EE/BB/TE and unlensed scalar spectra.
- `lensing.csv`: 2,501 rows, L=0..2500, C_phi_phi.
- `matter.csv`: 240 matter-transfer samples with redshift and species-sum columns.

The exact output files are recorded in `dqg_inspect/colab_evidence/`. The published summary values are retained in `RESULTS/REV27_CMB_REFERENCE_METRICS.json`.

## Reproduction and interpretation

Compare the multipole axes before computing any residual. For each spectrum X, use the same ell grid and convention on both solvers. The reported cross-check values are relative RMS differences against the matched reference spectrum. The first TT peak is the maximum of the tabulated total TT column, at ell=220. Matter-transfer comparisons use the 240 samples and their recorded k grid.
