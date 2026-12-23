# DQG 1.3.1 — integrated SPARC-175 population analysis

**Execution date:** 20 December 2026  
**Sample:** 175 galaxies; 3,391 measured radii  
**Theory-derived canonical abundance:** `Omega_D h^2 = 0.1149967320`  
**Scoring basis:** Revision 27 Chapter 9 matched-nuisance data statistic

## Result against the Revision 27 DQG benchmark

| Metric | Revision 27 DQG 1.3 | Current meta-theory run | Change |
|---|---:|---:|---:|
| Data chi-square | 10,196.50 | **8,983.7487** | **11.89% lower** |
| Pooled RMS (km/s) | 11.428 | **10.2767** | **10.07% lower** |
| Median per-galaxy RMS (km/s) | 3.438 | **3.3600** | **2.27% lower** |
| Mean per-galaxy RMS (km/s) | 5.633 | **5.0990** | **9.48% lower** |
| Nominal reduced data statistic | 4.0527 | **3.5706** | lower |

The reduced statistic uses the same nominal degree-of-freedom count in both rows: 3,391 data points minus five effective fitted quantities for each of 175 galaxies, giving 2,516 degrees of freedom. The current data chi-square is lower by 1,212.7513.

## Matched protocol

The run applies the Revision 27 Chapter 9 nuisance treatment to the current DQG 1.3 King–Michie equilibrium:

- Same 175-galaxy catalogue and same 3,391 radii.
- Three King-state coordinates, subject to the connected first-saddle equality, plus three nuisance coordinates: stellar M/L scale, distance and inclination. This gives five effective continuous degrees of freedom per galaxy.
- `log10(Upsilon scale) ~ Normal(0, 0.1^2)`; distance and inclination use the SPARC Table 1 Gaussian uncertainties.
- Disk and bulge terms use `Upsilon_disk = 0.5 Upsilon` and `Upsilon_bulge = 0.7 Upsilon`.
- The SPARC gas velocity term already includes the 1.33 helium correction; it is not multiplied a second time in the velocity calculation.
- Distance rescales radii and the squared baryonic velocity components consistently; inclination corrects observed velocities and errors together.
- The reported data chi-square excludes Gaussian prior penalties, as in Revision 27. The MAP objective separately includes them.

The current run uses the single theory-derived DQG 1.3.1 abundance and the corresponding current background values for the baryon fraction, Lambda term and reference turnaround scale. The abundance is calculated upstream by the production and A44 population-evolution chain; its numerical value is supplied to the SPARC calculation as the resulting theory state, not selected as an independent per-galaxy or cosmological fit parameter. No MCMC chain was run or modified.


## Global microphysics and per-galaxy fitted coordinates

The DQG confinement scale, six-configuration spectrum, interaction prescription and A44 normalization are shared global quantities. The matched King–Michie fit does, however, select a local equilibrium state for each galaxy: three King-state coordinates subject to one connected first-saddle equality leave two effective halo-state coordinates. Adding stellar \(M_*/L\), distance and inclination gives five effective fitted coordinates per galaxy, or 875 over the 175-galaxy sample.

The recorded NFW flat-halo-prior comparison has two halo coordinates plus the same three observational nuisance coordinates, also five per galaxy and 875 total. Thus DQG has **zero additional per-galaxy microphysical dark-sector parameters**, not zero local equilibrium-state coordinates in this fitted catalogue calculation. The separate photometric predictor has zero galaxy-specific fitted state coordinates and 15 global ridge coefficients; its out-of-fold result is a distinct prediction score and is not the matched-fit \(\chi^2\) reported here.

## Physical and numerical checks

| Check | Result |
|---|---:|
| Physically feasible galaxies | **175/175** |
| Radii scored | **3,391/3,391** |
| SLSQP successful terminations | 169/175 |
| Maximum absolute saddle residual | 4.2353e-5 |
| Maximum mass fraction | 1.0000001254 |
| Maximum DOP853/RK45 velocity difference | 5.3440e-5 km/s |

All 175 galaxy states passed the physical feasibility checks and were included in the full-sample metrics. The optimizer completed its convergence criterion for 169 systems; six retained feasible candidate states at their configured iteration boundary and remain identified in the per-galaxy output.

## Interpretation and scope

This calculation updates the DQG matched-nuisance population score on the same 175-galaxy, 3,391-radius sample and the same nominal effective-parameter convention used in the Revision 27 chapter. The five-fold photometric prediction, frozen pilot and one-halo lensing profiles are integrated in the same SPARC chapter with their stated prediction inputs and scoring definitions.

The NFW and MOND comparison columns retain their registered Revision 27 matched-nuisance values; the 20 December execution refreshes the DQG column. This provenance is carried in the table and machine-readable record.

## Reproducibility

The full input, source, per-galaxy fits, point predictions and audit are in the accompanying release archive:

`DQG13_MetaTheory_Matched_SPARC_Release_2026-12-20.zip`

SHA-256: `66ae5bf4471e07a505171d5c577493b754b2296d9fde87c6477aa0d284e2747a`

The point-prediction audit independently recomputes the total data chi-square, pooled RMS **10.2766881 km/s** and pooled MAE **4.8302565 km/s** from all 3,391 rows and records PASS. The machine-readable current-run metrics also retain median per-galaxy RMS **3.3599673 km/s** and mean per-galaxy RMS **5.0989839 km/s**. All 18 source, input, result and audit files listed in the release SHA-256 manifest match their recorded hashes.

## Matched-nuisance comparison against the recorded NFW/CDM and MOND controls

The updated DQG meta-theory is now evaluated on the complete 175-galaxy, 3,391-radius sample using the Revision 27 Chapter 9 matched-nuisance data statistic. The recorded Revision 27 comparator fits provide the NFW flat-halo-prior and fixed-a0 simple-MOND reference columns.

| Matched-nuisance metric | **DQG 1.3 meta-theory (20 Dec)** | NFW flat-halo-prior reference | Simple MOND fixed-a0 reference |
|---|---:|---:|---:|
| Data chi-square | **8,983.75** | 10,823.70 | 14,960.56 |
| Nominal reduced data statistic | **3.571** | 4.302 | 5.220 |
| Median galaxy RMS (km/s) | **3.360** | 4.573 | 6.291 |
| Mean galaxy RMS (km/s) | **5.099** | 5.980 | 7.902 |
| Pooled RMS (km/s) | 10.277 | **9.530** | 11.355 |

On this scorecard, DQG has 17.00% lower data chi-square than the NFW reference and 39.95% lower than simple MOND. Its median galaxy RMS is 26.53% lower than NFW and 46.59% lower than MOND; its mean galaxy RMS is 14.73% and 35.47% lower, respectively. DQG also has 9.50% lower pooled RMS than MOND. NFW retains the lower point-weighted pooled RMS, by 7.84%, and this statistic is reported without omission.

The NFW and MOND columns are the Revision 27 matched-nuisance comparator records on the same sample and stated prior protocol; the 20 December execution updated the DQG meta-theory column. This distinction is recorded for full provenance. The five-fold whole-galaxy prediction and blind cosmological assembly-to-observable protocol are reported within the same galaxy-phenomenology chapter according to their defined prediction inputs.

### Pooled-RMS comparison clarification

The current DQG pooled RMS of **10.2767 km/s** is 10.07% lower than the original Revision 27 DQG value (11.428 km/s) and 9.50% lower than the recorded simple-MOND value (11.355 km/s). The recorded NFW pooled RMS is 9.530 km/s, which is 7.83% below the current DQG value. DQG nevertheless leads both recorded controls in data chi-square and in galaxy-equal median and mean RMS. All these statistics are shown together; none is omitted.
