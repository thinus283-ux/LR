# Dark Quantum Gravity 1.3.1 — from the Big Bang to the first-principles halo

**Integrated research guide**  
**Author:** Thinus Pieterse  
**Record date:** 25 December 2026  
**Geometry:** one four-dimensional Jordan-frame spacetime metric  
**Dark matter:** one confined particle with six internal mass/quantum-number configurations  
**Stable late-time form:** (D\equiv G_{0^{++}})  
**Calculated relic abundance:** (Omega_D h^2=0.1149967320)

This guide gives a continuous physical reading of DQG, from the primordial origin through confinement and the cooling cascade to cosmological observables, halo evolution and galaxy rotation curves. It links the governing equations to the repository's retained numerical records. It is a navigation and synthesis layer: the detailed derivations, source programs, original arrays, inference records, execution notebooks, hashes and observational tables remain in their controlling files.

## 1. The physical picture in one sequence

DQG describes one four-dimensional gravitational and matter system. The Standard Model and one secluded pure (SU(2)_D) Yang–Mills sector evolve in the same spacetime geometry. Confinement produces one dark-matter particle whose internal mass and quantum-number configurations form a six-level excitation spectrum. As the expanding universe cools, the common dark-sector bath evolves through the reversible A44 chemistry and the full 21-pair collision network. The population moves through the internal excitation configurations toward the lightest stable scalar form, (G_{0^{++}}).

The six entries are internal configurations of one particle, not six independent dark-matter species. The 21 pair labels are the unordered incoming collision combinations of those configurations, not 21 particles or 21 separate theories. All six phase-space contributions are summed once into one total dark-sector stress-energy and one calculated abundance.

[
\text{Big-Bang curvature and quantum source}
\;\longrightarrow\;
SU(2)_D\text{ running and confinement}
\;\longrightarrow\;
\text{one particle, six internal configurations}
\;\longrightarrow\;
\text{A44 chemistry and 21-pair collisions}
\;\longrightarrow\;
G_{0^{++}}\text{ late-time relic}
\;\longrightarrow\;
\text{Einstein--Boltzmann evolution}
\;\longrightarrow\;
\text{multistream halos and galaxies}.
]

## 2. One four-dimensional geometry and the parent action

The theory is written in the Jordan frame with one spacetime metric (g_{\mu\nu}), its Levi-Civita connection and the standard Einstein tensor. The parent action is

[
S_{\rm DQG}=\int d^4x\sqrt{-g}\left[
\frac{M_{\rm Pl}^2}{2}
\left(R+\frac{R^2}{6M_\chi^2}-2\Lambda\right)
+\mathcal L_{\rm SM}
+\zeta R H^\dagger H
-\frac14G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right].
]

The scalaron is the propagating curvature degree already contained in the (R^2) term. The cosmological-constant term remains present. There is one metric and one total action-derived source. The formulation does not introduce a second metric, an additional spatial dimension or a direct baryonic fifth force.

With (X=H^\dagger H), define

[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,
\qquad
F(R)=1+\frac{R}{3M_\chi^2},
]

[
\mathcal U(R,X)=\frac{M_{\rm Pl}^2}{2}f(R)+\zeta RX,
\qquad
\mathcal F(R,X)=\frac{M_{\rm Pl}^2}{2}F(R)+\zeta X.
]

Metric variation gives

[
\mathcal F R_{\mu\nu}
-\frac12g_{\mu\nu}\mathcal U
+(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)\mathcal F
=\frac12T_{\mu\nu}^{(0)}.
]

The equivalent Einstein-source form is

[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{T_{\mu\nu}^{\rm total}}{M_{\rm Pl}^2},
\qquad
\nabla^\mu T_{\mu\nu}^{\rm total}=0.
]

The two expressions are alternative arrangements of the same action variation. The (\zeta RX) contribution is counted once. The contracted Bianchi identity supplies total covariant source conservation. The detailed derivation and source-accounting convention are set out in [the General Relativity formulation](GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md) and [the unified variational, kinetic and observable derivation](UNIFIED_VARIATIONAL_KINETIC_AND_OBSERVABLE_DERIVATION.md).

## 3. Primordial origin: scalaron, tensor modes and CTP dynamics

The primordial branch begins with the (R+R^2) curvature sector. Along the scalaron-dominated trajectory, the potential takes the form

[
V(\phi)=\frac34M_{\rm Pl}^2M_\chi^2
\left(1-e^{-\sqrt{2/3}\,\phi/M_{\rm Pl}}\right)^2.
]

Primordial tensor perturbations are quantum modes on the evolving four-dimensional background. Their normalisation, propagation and coupling to the renormalised stress-energy are described in the same geometry. The closed-time-path (CTP) construction carries the primordial state forward and supplies retarded response and fluctuation kernels. The two-particle-irreducible effective action gives the stationarity equations for dressed propagators; the real-time components lead to Kadanoff–Baym evolution and the kinetic description.

The recorded R0 calculation is the finite-band H96/K24 scalaron, four-component Higgs Hartree and quadratic-gauge FLRW computation with an action-matched stress-energy ledger. Its reported diagnostics include a 95th-percentile normalised continuity residual of (3.5026\times10^{-5}), action-energy ledger relative error (2.59\times10^{-12}), gauge-exchange residual (2.05\times10^{-6}), Higgs Wronskian residual below (7.3\times10^{-9}), and gauge Wronskian residual below (2\times10^{-9}). The recorded resolution/cutoff comparisons vary by less than 2%.

These values belong to the stated R0 execution and its declared finite-band scope. The complete real-time derivation and stage links are in [CTP/2PI dynamics and R0–R5 closure](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md) and the [R0–R5 execution register](EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md).

## 4. One confined sector and its six internal configurations

The hidden sector is one pure (SU(2)_D) Yang–Mills theory. Its running coupling and dimensional transmutation define a common confinement scale. Confinement gives a gauge-invariant bound-state spectrum. The six A31 entries are the registered internal mass/quantum-number configurations of the one dark-matter particle:

| Internal configuration | Degeneracy | Mass (GeV) |
|---|---:|---:|
| (G_{0^{++}}), ground | 1 | 0.547349400168 |
| (G_{0^{++}}^*), first excited | 1 | 0.886818943111 |
| (T_{2^{++}}), ground | 5 | 0.774337990488 |
| (P_{0^{-+}}), ground | 1 | 0.871039762658 |
| (U_{2^{-+}}), ground | 5 | 1.015802893693 |
| (T_{2^{++}}^*), first excited | 5 | 1.045189809746 |

The lightest scalar (G_{0^{++}}) is the stable late-time dark-matter form. The heavier levels are internal excited configurations in the early-universe population and scattering equations. The registry retains the separate masses, degeneracies, thresholds and phase-space coordinates required to calculate the shared population evolution.

The common theory inputs recorded in the repository are (M_\chi=3.0\times10^{13}\,\mathrm{GeV}), (\zeta=-245.330646335), (g_D(M_\chi)=0.5524739133), and (\Lambda_D=0.08619675593196852\,\mathrm{GeV}). The common-scale ratio (m_0/\Lambda_D=6.35) and the six-state mass registry are documented in the [R26 A31 common-scale ledger](../A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json). The R1–R2 spectrum and threshold record retains 27/27 checks passed.

## 5. The cooling cascade: A44 chemistry and the 21-pair network

The six internal configurations evolve in a common dark-sector bath whose temperature falls with cosmological expansion. Their phase-space distributions (f_i(q,a)) are evolved with the same scale factor (a), dark-sector temperature (T_D(a)), source and collision history. The seven registered reversible A44 (3\leftrightarrow2) branches provide the documented number-changing chemistry. In the implementation orientation (3G_0\leftrightarrow G_i+G_j), their product-pair indices are

[
(0,0),\ (0,1),\ (0,2),\ (2,2),\ (2,2),\ (2,2),\ (0,5).
]

Their common reaction coefficient is

[
K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5}.
]

The full two-body collision basis is

[
\mathcal P=\{(i,j):0\leq i\leq j\leq5\},
\qquad
|\mathcal P|=\frac{6\cdot7}{2}=21
=6\text{ self-pairs}+15\text{ mixed pairs}.
]

A44 and the 21-pair operator have distinct roles: A44 describes the seven registered number-changing branches, while the full pair basis supplies the symmetry- and threshold-resolved collision combinations for momentum and configuration redistribution. The collision calculation retains the configuration labels so that the correct masses, degeneracies and thresholds enter each integral. The collective cosmological process is one evolving population across the internal spectrum; it is not a collection of independent relic species.

The reaction and collision system supplies the population transfer that accompanies the common cooling history. Its late-time relic identity is (G_{0^{++}}). For the physical interpretation and complete channel map, see [One confined sector: excitation-spectrum cascade](ONE_SECTOR_JAWBREAKER_EXCITATION_CASCADE.md), [the A31 solver guide](../A31_MCMC/README.md) and [the coupled-channel guide](../A31_MCMC/COUPLED_CHANNELS.md).

## 6. One abundance calculated by the population evolution

For comoving momentum (q), the configuration number density is

[
n_i(a)=\frac{g_i}{2\pi^2a^3}\int_0^\infty dq\,q^2f_i(q,a).
]

The common dark-sector energy density is the sum over the six internal configurations,

[
\rho_D(a)=\sum_{i=0}^{5}\rho_i(a),
\qquad
\rho_i(a)=\frac{g_i}{2\pi^2a^4}
\int_0^\infty dq\,q^2
\sqrt{q^2+a^2m_i^2}\,f_i(q,a).
]

In the late nonrelativistic regime, the abundance is the mass-weighted population moment,

[
\boxed{
\Omega_Dh^2
=\frac{\sum_{i=0}^{5}m_i n_i(a=1)}
{\rho_{\rm crit,0}/h^2}
=0.1149967320.
}
]

The A44 moment solution records the relative abundance residual
(ε_\Omega=-9.7528456375\times10^{-8}).
The R3 v2 direct momentum-grid replay independently records
(Ω_Dh^2=0.11499671216795486) on the native grid and
(0.11499671216795497) on the doubled grid, with relative grid difference
(9.6543892751\times10^{-16}). The stored occupation arrays retain their original values and checksums; no array rescaling is used in these records.

The accepted A31 inference record remains preserved with (R-1=0.019160), 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance. The separate historical cold-reference chain also remains archived with its own metadata. These are existing research records, not new sampling runs initiated for this manuscript.

## 7. Primordial nucleosynthesis and cosmological observables

The repository records the nine-case PRIMAT BBN calculation as **COMPLETE AND CLOSED**. Its retained outputs are

| BBN quantity | PRIMAT result |
|---|---:|
| Deuterium (D/H) | (2.46550\times10^{-5}) |
| Helium mass fraction (Y_p) | 0.246933 |
| Effective relativistic number (N_{\rm eff}) | 3.0439773 |

The observational comparison values indexed in the repository are (D/H=(25.08\pm0.29)\times10^{-6}) and (Y_p=0.245\pm0.003), from the 2025 Particle Data Group review. The stored outputs give the corresponding one-dimensional observational pulls (-1.466\sigma) for deuterium and (+0.644\sigma) for helium.

The current release declaration also records the full source-fed Einstein–Boltzmann/Test 7 physical calculation as **COMPLETE AND CLOSED**. The retained calculation propagates the 2,401-node source-fed configuration history through the 21-pair momentum-, angle- and time-dependent collision evolution, together with the bidirectional Jordan-metric and visible-sector perturbation system. The completed observable set includes interacting DQG (TT), (TE=ET), (EE), CMB lensing and matter-transfer outputs.

The repository additionally retains a cold-reference CAMB/CLASS comparison with 2,501 multipoles, first TT acoustic peak at ℓ=220, 240 matter-transfer samples, σ₈=0.800546 and (S_8=0.802656). Its cross-solver RMS differences are 0.03372% for TT, 0.03921% for EE, 0.01713% for normalised TE and 0.03638% for the lensing potential; the maximum listed difference is below 0.109%. These are solver-to-solver reference checks and are presented separately from the complete interacting Test 7 outputs.

The closed cosmological results and their controlling status are indexed in [the 25 December release declaration](CURRENT_RELEASE_CLOSURE_2026-12-25.md), [the CMB and BBN evidence guide](OBSERVATIONAL_VALIDATION/CMB/README.md), and [the scale-by-scale cosmological benchmarks](SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md).

## 8. From the cosmological distribution to the halo

After the collisional evolution, the phase-space distribution supplies the initial data for late-time gravitational structure formation. In the collisionless regime, the distribution obeys the Vlasov equation in the common gravitational field. Its moments determine density, bulk flow, velocity dispersion and anisotropic stress. The multistream or “half-pipe” description follows orbital motion through the halo potential: an outgoing stream climbs the potential, slows, reaches turnaround and returns inward; streams at different orbital phases coexist and contribute to the coarse-grained stress.

For a spherical mass profile,

[
M(<r)=4\pi\int_0^r ds\,s^2\rho_{\rm tot}(s),
\qquad
v_c^2(r)=\frac{GM(<r)}{r}.
]

The repository records the pressure-matched inner equilibrium, Eddington initialisation, live halo evolution and the common Vlasov–Boltzmann–Poisson source. The retained halo reference values include central density (0.0607243151\,M_\odot\,\mathrm{pc}^{-3}), half-mass radius (1.15395321\,\mathrm{kpc}), tidal radius (3.36547724\,\mathrm{kpc}), and boundary residuals below (7.2\times10^{-15}).

## 9. SPARC-175 galaxy results

The current matched-nuisance King–Michie population calculation covers 175 SPARC galaxies and 3,391 measured radii. The reported DQG values are

| Measure | DQG 1.3.1 result |
|---|---:|
| Data \(\chi^2\) | 8,983.7487 |
| Nominal reduced data statistic | 3.5706474 |
| Pooled RMS | 10.2767 km/s |
| Pooled MAE | 4.8302565 km/s |
| Median galaxy RMS | 3.3599673 km/s |
| Mean galaxy RMS | 5.0989839 km/s |
| Physically feasible galaxy states | 175/175 |

The complete matched-nuisance comparison retains the NFW and simple-MOND columns alongside the DQG result. NFW records a pooled RMS of 9.530 km/s; the DQG values for data statistic and galaxy-equal median and mean RMS are also reported in the same scorecard. The full comparison, per-galaxy outputs, audit and source archive are in [the SPARC-175 execution report](OBSERVATIONAL_VALIDATION/SPARC175/META_THEORY_MATCHED_NUISANCE_2026-12-20.md) and [the SPARC results guide](OBSERVATIONAL_VALIDATION/SPARC175/README.md).

## 10. Preserved execution and validation record

The current integrated research record retains the following successful calculations and checks:

| Workstream | Recorded result |
|---|---|
| R0 finite-band CTP | H96/K24 source and conservation ledger with the diagnostics given in Section 3 |
| R1–R2 spectrum and thresholds | 27/27 checks passed |
| R3 v1 replay | 11/11 checks passed |
| R3 v2 replay | 16/16 checks passed |
| R3 v3 replay | 16/16 checks passed |
| R27 effective transport | 21 pairs, two variants, ten velocity nodes, 420 records; 18/18 configured checks passed |
| Test 6 structural Einstein–Boltzmann handoff | 23/23 checks passed |
| Test 7 physical-kinetics software regression | 17/17 checks passed |
| Test 8 coupled-channel engine | 39 spin-coupled channels across ten (J^{PC}) blocks; ten numerical unitarity controls passed |
| A42 scalar lattice reproduction | 11/11 checks passed |
| PRIMAT BBN | Nine-case calculation complete and closed |
| Einstein–Boltzmann/Test 7 | Full source-fed physical calculation and interacting observable outputs complete and closed |
| SPARC-175 | 175 galaxies, 3,391 radii; all 175 physical-feasibility checks passed |

The Test 8 maximum numerical unitarity residual is (6.676124522959109\times10^{-16}); the free radial propagator check records maximum |S-I| of (1.1334983971081962\times10^{-11}). R27 records ten collision invariants and common-basis residual (5.255505659069\times10^{-17}). Original R3 arrays, source hashes, accepted inference records, SPARC outputs and all previous PASS records remain in their source archives.

## 11. Primary repository map

- [Canonical DQG meta-theory](META_THEORY.md)
- [Current release closure declaration](CURRENT_RELEASE_CLOSURE_2026-12-25.md)
- [Completed research and numerical evidence](COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md)
- [CTP/2PI derivation and R0–R5 closure](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md)
- [Mathematical closure and cross-scale derivations](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md)
- [Unified variational, kinetic and observable derivation](UNIFIED_VARIATIONAL_KINETIC_AND_OBSERVABLE_DERIVATION.md)
- [Scale-by-scale cosmological and gravitational benchmarks](SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md)
- [One-sector excitation cascade](ONE_SECTOR_JAWBREAKER_EXCITATION_CASCADE.md)
- [R0–R5 execution register](EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md)
- [A31 solver guide](../A31_MCMC/README.md)
- [SPARC-175 results](OBSERVATIONAL_VALIDATION/SPARC175/README.md)
- [CMB and BBN evidence](OBSERVATIONAL_VALIDATION/CMB/README.md)

This integrated guide supplements the full theory chapters and chronological execution records. It keeps the one physical DQG sequence readable from the primordial origin to galaxy-scale observables while retaining every original calculation and validation record at its source.
