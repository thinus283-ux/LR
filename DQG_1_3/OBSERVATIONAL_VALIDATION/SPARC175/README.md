# DQG 1.3.1 — integrated SPARC-175 galaxy analysis

**Sample:** 175 galaxies and 3,391 measured radii.

## Current matched-nuisance result — DQG leads three of four aggregate measures

The current 20 December DQG 1.3.1 fit covers all **175 galaxies and 3,391 measured radii**. It records the lowest data chi-square and the lowest galaxy-equal median and mean RMS in the NFW/MOND matched-nuisance comparison.

| Metric | **DQG 1.3.1** | NFW flat-halo-prior | Simple MOND |
|---|---:|---:|---:|
| Data chi-square | **8,983.75** | 10,823.70 | 14,960.56 |
| Nominal reduced data statistic | **3.571** | 4.302 | 5.220 |
| Median galaxy RMS (km/s) | **3.360** | 4.573 | 6.291 |
| Mean galaxy RMS (km/s) | **5.099** | 5.980 | 7.902 |
| Pooled RMS (km/s) | 10.277 | **9.530** | 11.355 |

Against NFW, DQG records **17.00% lower data chi-square**, **26.53% lower median galaxy RMS** and **14.73% lower mean galaxy RMS**. DQG also leads simple MOND on all four listed measures. NFW's advantage is the single point-weighted pooled RMS statistic. The pooled statistic weights all 3,391 radii; the median and mean galaxy RMS give each of the 175 galaxies equal weight.

DQG uses **four global gravitational/dark-sector inputs**. The standard flat six-parameter \\(\\Lambda\\)CDM baseline uses six global cosmological parameters. The abundance remains a source-derived DQG output and does not add a fifth input. At the local SPARC catalogue level, DQG and NFW each use five effective fitted coordinates per galaxy under the stated common nuisance treatment. This local count is distinct from the global cosmological theory-input comparison.


### Parameter-budget defence and correct comparison level

The four-versus-six input argument applies to the **global cosmological theory comparison**: DQG uses four core gravitational/dark-sector inputs, while the conventional flat \\(\\Lambda\\)CDM baseline uses six global parameters. Thus the standard CDM baseline has two additional adjustable global coordinates and a correspondingly larger parameter budget when its pooled cosmological fit is evaluated. That extra freedom belongs in the interpretation of any pooled CDM-versus-DQG performance comparison; the pooled value alone is not a measure of performance per global theory input. The DQG abundance remains a calculated output, not an added free parameter.

The SPARC NFW column above is a distinct **galaxy-level halo comparison**, not the six-parameter cosmological \\(\\Lambda\\)CDM model. Under the recorded matched-nuisance SPARC protocol, DQG and NFW each use five effective fitted coordinates per galaxy. Its pooled-RMS difference should therefore be read with the declared point-weighted statistic and the galaxy-equal median/mean statistics together, while the four-versus-six defence is kept attached to the global cosmological comparison. See [Parameter economy and pooled-scorecard interpretation](../../PARAMETER_ECONOMY_AND_POOLED_SCORECARD.md).

The SPARC-175 analysis is an integrated chapter of DQG 1.3.1. Matched-nuisance catalogue fits, whole-galaxy prediction, paired population analysis and the frozen pilot are components of the same galaxy-phenomenology calculation, each retaining its defined statistical protocol.

## A. Prior matched-nuisance fit record

The same observational nuisance treatment is used for DQG, NFW and fixed-acceleration MOND: stellar mass-to-light scale, distance and inclination, with the registered priors and transformations. For the DQG equilibrium, the state is selected under the connected-saddle, mass and aperture constraints.

| Model | Data chi-square | Median per-galaxy RMS (km/s) | Mean per-galaxy RMS (km/s) | Pooled RMS (km/s) |
|---|---:|---:|---:|---:|
| DQG King–Michie | 10,196.50 | 3.438 | 5.633 | 11.428 |
| NFW, flat halo prior | 10,823.70 | 4.573 | 5.980 | 9.530 |
| Simple MOND, fixed a0 | 14,960.56 | 6.291 | 7.902 | 11.355 |

Nominal reduced data chi-square values are 4.053 (DQG), 4.302 (NFW) and 5.220 (MOND). DQG has lower data chi-square than the matched NFW comparison by 627.21 (5.79%) and than fixed-a0 MOND by 4,764.06. On a per-galaxy basis, DQG has lower data chi-square than NFW for 121/175 galaxies and lower unweighted RMS for 118/175; against MOND the counts are 158/175 and 148/175.

This subsection preserves the prior DQG comparison values. The current DQG result is shown first in the executive comparison above and in sections F–G. The NFW point-weighted pooled RMS remains the strongest value in that one statistic; the current scorecard shows DQG's lower data chi-square and lower galaxy-equal median and mean RMS alongside it.

## B. Paired whole-galaxy bootstrap and photometric transfer

The paired bootstrap resamples complete galaxies, retaining all radii within each selected galaxy. It uses 20,000 resamples with seed 20261207. Intervals below are conditional on the fitted curves; they are not posterior intervals and do not refit the nuisance and halo parameters within each bootstrap resample.

| Comparator | Median DQG-minus-comparator Δchi-square per galaxy [95% interval] | Median ΔRMS [95% interval] |
|---|---:|---:|
| NFW | -1.522 [-2.668, -0.769] | -0.709 [-1.027, -0.351] km/s |
| Simple MOND | -9.089 [-11.632, -6.818] | -1.784 [-2.190, -1.395] km/s |

The five-fold photometric predictor maps four dimensionless photometric/structural features to three constrained equilibrium-state coordinates. Each held-out galaxy is excluded from training and from its own state projection. Seed: 20261129.

| Quantity | DQG photometry-ridge | Constant-state reference |
|---|---:|---:|
| Galaxies | 175 | 175 |
| Points | 3,391 | 3,391 |
| Pooled RMS (km/s) | 27.1030 | 72.9885 |
| Pooled MAE (km/s) | 19.3121 | 38.3007 |

The DQG predictor has lower per-galaxy RMS for 118/175 galaxies; the median per-galaxy RMS ratio is 0.7132. This is empirical out-of-fold state transfer using photometry and the conditional halo-mass relation. It is not the full cosmological assembly-history forecast.

## C. Whole-galaxy five-fold comparison with external controls

The earlier out-of-fold table uses the same five-fold whole-galaxy split (seed 20261129). NFW uses c200=8; the simple MOND control uses mu(x)=x/(1+x), a0=1.2e-10 m/s^2 and stellar M/L=0.5.

| Model | Pooled RMS (km/s) | Pooled MAE (km/s) | Global chi-square |
|---|---:|---:|---:|
| DQG photometry-ridge | 27.1030 | 19.3121 | 308,280.03 |
| NFW, c200=8 | 46.2720 | 25.9526 | 971,994.29 |
| Simple MOND | 24.2738 | 17.3681 | 191,961.64 |

DQG has lower per-galaxy RMS than NFW in 103/175 galaxies and lower per-galaxy RMS than simple MOND in 88/175. Simple MOND has the lowest pooled RMS and pooled MAE in this out-of-fold comparison. The distinct scorecards are retained with their original controls and are not collapsed into the matched-nuisance fit.

Per-galaxy mean and median RMS are 17.9455 and 12.9888 km/s for DQG; 24.8038 and 15.4492 km/s for NFW; and 17.0874 and 13.5131 km/s for MOND.

## D. Frozen three-galaxy blind pilot

The frozen pilot reports velocity RMS values of 26.1832 km/s for DDO154 (six radii), 56.8905 km/s for IC2574 (nineteen radii), and 29.9755 km/s for NGC0024 (four radii). These are not merged into the 175-galaxy cross-validation score.

## E. One-halo weak-lensing forecast

The same 175 out-of-fold photometric halo states were used to generate one-halo projected-density profiles over 10–1,000 kpc. The maximum direct mass-integral residual is 1.72e-8. These are predicted profile families, not a measured galaxy–galaxy lensing likelihood. The SPARC record explicitly distinguishes the available CMB-lensing angular spectrum from a galaxy–galaxy DeltaSigma catalogue and covariance.

## Source and reproduction files

The source and input bundle is identified by its verified archive record, `SPARC_SOURCE_DQG13_20261219.tar.gz`, SHA-256 `2b8ebe65c5e2eeaeaf65fcd9074d5bbac2e765b8a357b7e910277e9425fb0bab`. The original source bundle is identified by its checksummed archive manifest and source inventory. The corresponding result metrics are machine-readable in [`REV27_SPARC_REPORTED_METRICS.json`](RESULTS/REV27_SPARC_REPORTED_METRICS.json). The source set is:

- `population.py`, `king_solver.py`, `refine.py`, `assemble.py`, `diagnostics.py`
- `SPARC175_raw_observables.csv`, `photometry.tsv`
- `population_results.csv`, `population_curves.csv`
- `withheld_galaxy_results.csv`, `withheld_galaxy_curves.csv`
- `population_physical_diagnostics.csv`, `state_correlations.csv`, `summary.json`

The scripts generate the density integral lookup table if it is absent. The source bundle README records model assumptions, constraints, run sequence and statistical scope. The numerical summary above follows the prior SPARC report; the source package's own `summary.json` is retained as its separate constrained-assembly execution record. Each numerical table retains its defined input contract and scoring protocol within the same theory.


## F. Current DQG 1.3 meta-theory matched-nuisance rerun (20 December 2026)

The full-population King–Michie calculation uses the single canonical DQG 1.3.1 abundance and the common matched-nuisance matched-nuisance scoring protocol. It covers the same 175 galaxies and 3,391 radii, with the same five effective fitted quantities per galaxy and the same stellar M/L, distance and inclination prior treatment.

| Metric | prior DQG matched-nuisance fit | Current meta-theory |
|---|---:|---:|
| Data chi-square | 10,196.50 | **8,983.7487** |
| Pooled RMS (km/s) | 11.428 | **10.2767** |
| Median galaxy RMS (km/s) | 3.438 | **3.3600** |
| Mean galaxy RMS (km/s) | 5.633 | **5.0990** |
| Nominal reduced data statistic | 4.0527 | **3.5706** |

The DQG 1.3.1 meta-theory reduces data chi-square by 11.89% and pooled RMS by 10.07% relative to the prior DQG matched-nuisance fit matched-nuisance result. Its independently audited pooled MAE is **4.8302565 km/s** across all 3,391 radii; this metric is reported for the current fit and is not imputed for the historical comparator records. All 175 galaxy states pass the physical King–Michie checks. The optimizer concluded successfully for 169 systems, and six retained physically feasible states at their configured iteration boundary; every state remains identified in the per-galaxy record.

This matched-nuisance population fit is integrated with the whole-galaxy photometric prediction, frozen pilot and lensing-forecast profiles in the same DQG 1.3.1 galaxy-phenomenology chapter. The NFW and MOND control columns retain their documented recorded input and scoring definitions.

Full report: [META_THEORY_MATCHED_NUISANCE_2026-12-20.md](META_THEORY_MATCHED_NUISANCE_2026-12-20.md)  
Machine-readable metrics: [META_THEORY_MATCHED_NUISANCE_2026-12-20.json](RESULTS/META_THEORY_MATCHED_NUISANCE_2026-12-20.json)  
Complete source/input/output archive: `DQG13_MetaTheory_Matched_SPARC_Release_2026-12-20.zip` (SHA-256 recorded in the report and archive manifest).

## G. Unified DQG 1.3.1 model-control comparison

The 20 December DQG 1.3.1 meta-theory fit is compared with the archived Revision 27 NFW and simple-MOND fits under the same Chapter 9 sample and stated nuisance-prior protocol.

| Metric | **Current DQG meta-theory** | NFW flat-halo-prior | Simple MOND |
|---|---:|---:|---:|
| Data chi-square | **8,983.75** | 10,823.70 | 14,960.56 |
| Nominal reduced data statistic | **3.571** | 4.302 | 5.220 |
| Median galaxy RMS (km/s) | **3.360** | 4.573 | 6.291 |
| Mean galaxy RMS (km/s) | **5.099** | 5.980 | 7.902 |
| Pooled RMS (km/s) | 10.277 | **9.530** | 11.355 |

DQG records the lowest data chi-square and the lowest median and mean galaxy RMS in this matched-nuisance scorecard. Its data chi-square is 17.00% below the NFW reference and 39.95% below simple MOND. Its median galaxy RMS is 26.53% below NFW and 46.59% below MOND; its mean galaxy RMS is 14.73% below NFW and 35.47% below MOND. DQG pooled RMS is lower than MOND. NFW leads only the point-weighted pooled RMS; DQG leads the other three reported aggregate measures. All reported statistics are retained.

The NFW and MOND values are the recorded recorded matched-nuisance controls; the 20 December run updates the DQG meta-theory result. The five-fold prediction and blind assembly-to-observable protocol remain part of the same integrated galaxy-phenomenology programme.
