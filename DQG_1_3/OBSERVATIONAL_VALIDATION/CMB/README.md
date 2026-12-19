# DQG 1.3 — CMB, lensing and matter-transfer reference

This record restores the cosmological reference outputs stated in the Revision 27 monograph, §7.5.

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

Solver versions in the monograph: CAMB 2.0.5 and CLASS 3.4.3.0.

The associated PRIMAT reference values are:

- D/H = 2.46550e-5
- helium mass fraction Yp = 0.246933
- Neff = 3.0439773

## Scope and connection to Test 7

These are the archived CAMB/CLASS cold-reference observables recorded by the governing monograph. They are not a new Planck likelihood, a new posterior, or the full R27 physical six-state collisional hierarchy.

The current DQG 1.3 inference reference is the 9 December six-state Cobaya/CAMB result (`R-1=0.019160`, 4,012 accepted samples, 28.8% acceptance and 9,333 recorded steps), using the single canonical abundance `Omega_D h^2 = 0.1149967320`. The 29 November twelve-parameter cold-reference result (`R-1=0.023271`, 33,691 stored samples and 93,002 weighted draws) is preserved unchanged as a historical comparison record; it does not define a second abundance or contribute an alternative parameter set to current DQG observables. Both records remain preserved; neither chain is restarted or modified by this reference update.

The current Test 7 execution record remains the controlling report for the newer physical collisional Einstein–Boltzmann task. It records its current run as partial pending the physical six-state collision evolution, metric-source coupling, kinetic handoff and TT/TE/EE/lensing/matter-transfer convergence. That status is not replaced by the earlier cold-reference spectra above.

## Machine-readable output layout

The archived reference output set contains:

- `CMB.csv`: 2,501 rows, ell=0..2500, total TT/EE/BB/TE and unlensed scalar spectra.
- `lensing.csv`: 2,501 rows, L=0..2500, C_phi_phi.
- `matter.csv`: 240 matter-transfer samples with redshift and species-sum columns.

The current working evidence contains these exact files in `dqg_inspect/colab_evidence/`. They are to be kept as the reference-run outputs, separate from Test 7. Their published summary values are recorded in `RESULTS/REV27_CMB_REFERENCE_METRICS.json`.

## Reproduction and interpretation

Compare the multipole axes before computing any residual. For each spectrum X, use the same ell grid and convention on both solvers. The reported cross-check values are relative RMS differences against the matched reference spectrum, not likelihood chi-square values. The first TT peak is the maximum of the tabulated total TT column, at ell=220. Matter-transfer comparisons use the 240 samples and their recorded k grid.
