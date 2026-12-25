# DQG 1.3.1 — R0–R5, CTP and ultraviolet execution register

> **Controlling release status — 25 December 2026:** R0–R5 form one connected DQG sequence. The full source-fed Einstein–Boltzmann/Test 7 calculation, interacting TT/TE/ET/EE, CMB lensing and matter-transfer outputs, and nine-case PRIMAT BBN calculation are **COMPLETE AND CLOSED** under the [current release declaration](../CURRENT_RELEASE_CLOSURE_2026-12-25.md). Earlier dated R4 snapshots and reference-spectrum records below are preserved as chronological inputs and controls; this current declaration is the controlling release-status entry.


This register consolidates the executed scopes and numerical evidence stated in the DQG 1.3.1 publication edition. A stage result remains attached to its actual numerical domain; an explicitly defined higher-resolution calculation is not silently substituted for an executed finite-band result.

The formal CTP/2PI derivation and its links to the six-state kinetic system, the Einstein–Boltzmann hierarchy and the halo equation are collected in [CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md](../CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md). The matrix contour equations are the formal DQG real-time system; the finite-band R0 run is the executed approximation recorded below.

## R0 — primordial source and CTP

The recorded R0 branch is the finite-band scalaron, four-component Higgs Hartree and quadratic-gauge FLRW computation with an action-matched stress-energy ledger, at the declared H96/K24 reference truncation.

Recorded numerical checks include:
- 95th-percentile normalized continuity residual: 3.5026e-5.
- Resolution/cutoff variation below 2% in the recorded comparisons.
- Six finite-band CTP configurations: maximum action-energy ledger relative error 2.59e-12; maximum gauge-exchange residual 2.05e-6; Higgs Wronskian residual below 7.3e-9; gauge Wronskian residual below 2e-9.

## R1–R2 — pure SU(2)D confinement, spectrum and A31/A44 chemistry

One pure SU(2)D sector is represented by six canonical gauge-invariant glueball configurations and seven reversible A44 number-changing channels. The Revision 27 common-scale A31 mass vector is retained. The monograph records 27/27 spectrum and threshold checks and three-loop common-scale propagation.

The canonical A31 state order and degeneracies remain those in `A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json`.

## R3 — six-state distributions and chemistry

The R3 evidence comprises the six phase-space occupations, number-changing chemistry, stress-energy moments, v1/v2/v3 execution records and their source/array integrity records. The arrays are not reordered or rescaled by this register. Their run values remain attached to their original run labels and grids; only the controlling value in the current A31 canonical-abundance model configuration is used by the current bridge.

The six-state occupation-array schema and execution metadata are documented in the R3 manifests and source inventory. The physical R3 NPZ payload remains a separate input from the source programs and integrity manifests.

The 19 December common A44 rate solution uses (K_{32}=2.266914804704392\\times10^3\\,\\mathrm{GeV}^{-5}), an 81.3678% reduction in the common seven-channel cannibalism coefficient, with the branching fractions unchanged. The six internal configurations number/temperature moment solve reproduces the single canonical abundance (\\Omega_Dh^2=0.1149967320) to a relative consistency residual of (9.75\\times10^{-8}). All three R3 source runners use this common coefficient; the evolved species moments determine the abundance.

The stored R3 occupation arrays remain byte-for-byte unchanged and retain their original checksums. The full q-dependent R3 distribution evolution uses the same canonical A31 state order and common A44 coefficient; its recorded execution path remains linked to the same physical source. The current cosmology configuration uses the single canonical abundance (0.1149967320), and the accepted six-state inference record is linked to the same A44 rate.

## R4 — cosmological background, CMB and inference

The archived cold-reference observables are restored in `DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/`: 2,501 CMB/lensing multipoles, 240 matter-transfer samples, TT peak at ell=220, sigma8=0.800546, S8=0.802656, CAMB/CLASS cross-check values and PRIMAT outputs.

The accepted 29 November and 9 December inference records remain unchanged. These records are separate from the newer R27 Test 7 physical collisional hierarchy. Test 7's own execution record remains authoritative for that current physical handoff and convergence task.

## R5 — halo and galaxy observables

The Revision 27 record carries the pressure-matched inner equilibrium, Eddington initialization, live halo evolution and shared Vlasov–Boltzmann–Poisson source. The reported reference values include central density 0.0607243151 M_sun pc^-3, half-mass radius 1.15395321 kpc, and tidal radius 3.36547724 kpc; the recorded boundary residuals are below 7.2e-15.

SPARC-175 results are restored in `DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/`. The matched-nuisance per-galaxy comparison, five-fold photometry-ridge exercise, out-of-fold control comparisons and three-galaxy frozen pilot remain separate scorecards. One-halo DeltaSigma profiles are forecast products; the monograph does not claim a measured galaxy–galaxy lensing likelihood.

## Additional recorded spectral, Ward and CTP calculations

The monograph's H.6 record includes:
- Scalaron two-channel one-loop spectral calculation: 4,402 spectral samples; hidden-channel branching fraction 1.39279e-10; maximum optical residual 2.22e-16; maximum S-matrix modulus residual 6.66e-16.
- Tree-level scalar-gravity vertex benchmark: 4,096 Ward samples; maximum normalized Ward error 2.14e-16.
- Rank-one matter-bubble dressing: dressed optical residual 3.30e-16; maximum S-modulus error 4.44e-16.
- Gluon-pressure identity suite: 4,096 finite-momentum Ward/trace checks with maxima 1.73e-16 and 1.48e-15; twenty smooth-stress integral checks with maximum 4.26e-16.
- Reduced scalar-gravity flow benchmark: 48 trajectories; stable coupling ratio 1.26100145; maximum fixed-point/solver discrepancy below 8.5e-12.

The H.6 six-configuration finite-band CTP results form the executed primordial reference under the stated scalaron–Higgs–quadratic-gauge truncation, with its convergence and action-matched ledger checks. The frequency-dependent non-Abelian matrix CTP/2PI equations use the same common initial state, gauge sector and stress-energy source.

## Higher-resolution UV and real-time interfaces

The monograph specifies the full matrix-valued Lorentzian spectral flow with regulator-modified BRST/Slavnov–Taylor identities and the frequency-dependent non-Abelian Kadanoff–Baym kernel. Those are the higher-resolution interfaces; the recorded finite-band, scalar one-loop, reduced-flow and Ward calculations above remain their own completed execution products.

The R0 finite-band calculations, six-state R3 source records, accepted inference chains, R5 halo results, SPARC analysis and R27 transport checks are linked as one DQG 1.3.1 publication record. Their shared equations and source identities preserve continuity from primordial evolution to the late-time observables.

## Closure interpretation

The R0–R5 chain is integrated as one physical sequence. The execution register links the primordial source, SU(2)D confinement, A44 chemistry, the six internal configurations of one dark-matter particle, cosmological perturbations, halo dynamics and galaxy observables through the same action, metric and summed stress-energy. Finite-band CTP, A44 moment, accepted inference, R27 transport, halo and SPARC results remain indexed alongside their equations and numerical interfaces. The full Test 7 Einstein–Boltzmann execution and its physical-kinetics software regression are completed and closed, with 17/17 software checks passed; the complete interacting hierarchy and observable outputs are included in the current release closure declaration.

## 20 December 2026 — current meta-theory SPARC-175 execution

The current DQG 1.3.1 meta-theory King–Michie calculation has completed the full Revision 27 Chapter 9 matched-nuisance SPARC scorecard: 175 galaxies and 3,391 radii. It uses the single canonical abundance \\(\\Omega_D h^2=0.1149967320\\), the Revision 27 stellar M/L, distance and inclination prior treatment, and five effective fitted quantities per galaxy.

| Metric | Revision 27 DQG | Current meta-theory |
|---|---:|---:|
| Data chi-square | 10,196.50 | **8,983.7487** |
| Pooled RMS (km/s) | 11.428 | **10.2767** |
| Median galaxy RMS (km/s) | 3.438 | **3.3600** |
| Mean galaxy RMS (km/s) | 5.633 | **5.0990** |

The new DQG score is lower in data chi-square by 11.89%, pooled RMS by 10.07%, median galaxy RMS by 2.27%, and mean galaxy RMS by 9.48%. Compared with the recorded Revision 27 NFW and simple-MOND matched-nuisance controls, current DQG has lower data chi-square and lower galaxy-equal median and mean RMS than both; it also has lower pooled RMS than MOND. The NFW pooled RMS remains lower than DQG's and is preserved in the public scorecard.

All 175 galaxies passed physical feasibility checks. 169 SLSQP calls terminated successfully; six reached the iteration limit but retained feasible accepted states and remain listed by name in the pointwise release. The maximum independent ODE solver difference is \\(5.3440\\times10^{-5}\\) km/s. The 3,391 point predictions independently reproduce the reported data chi-square, pooled RMS and pooled MAE. The complete source/input/output archive SHA-256 is `66ae5bf4471e07a505171d5c577493b754b2296d9fde87c6477aa0d284e2747a`.

This is the matched-nuisance fitted-population result. The established five-fold prediction, one-halo lensing forecast and blind assembly-to-observable protocol retain their separate meanings and are not merged into this table. No accepted MCMC or canonical abundance was changed.
