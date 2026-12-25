# DQG 1.3.1 — Current Theory and Execution Register

**Purpose:** connect the one DQG theory to its current source identities, numerical results and physical execution records.  
**Canonical abundance:** \(\Omega_Dh^2=0.1149967320\)  
**Common A44 coefficient:** \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\)

This register is the evidence companion to [the unified theory](META_THEORY.md). It connects the equations, numerical results, input records and execution outputs for successive stages of the same DQG physical sequence.

## 1. Governing physical structure

The jawbreaker analogy is the conceptual picture for one confined SU(2)_D sector with a layered excitation spectrum. The outer bands represent higher-energy channels relevant in the hot early universe; the lightest scalar ground state \(G_{0^{++}}\) is the single stable late-time relic identity. The bands are not literal particle shells: the cosmological cascade is population-level redistribution through reversible A44 reactions and coupled scattering as the universe cools.

The six A31 entries are the six internal mass/quantum-number configurations of one dark-matter particle. Their registry masses, degeneracies, thresholds, phase-space arrays, channel ordering and checks remain as recorded. They define the particle's layered excitation spectrum and collision kinematics; the 21 unordered pair labels enumerate its collision combinations, not separate dark-matter particles. The seven reversible A44 branches, common K32 and one summed dark-sector source are retained exactly.

DQG 1.3.1 is one four-dimensional Jordan-frame theory with one parent action and one dynamical metric. It contains the Standard Model, one secluded pure \(SU(2)_D\) dark-matter sector and the scalaron already carried by the \(R^2\) term. Confinement gives the sector one registered mass spectrum whose lightest \(G_{0^{++}}\) state is the stable relic candidate. Heavier mass eigenstate channels are retained separately for their reaction kinematics and occupancies; they are not six independent dark-matter substances. The A44 reversible network couples the lightest population to selected heavier channels, and all channel contributions are summed once into the unique dark-sector source.

| Slot | A31 spectrum channel | Degeneracy | Common-scale mass (GeV) |
|---:|---|---:|---:|
| 1 | \(G_{0^{++}}\), ground | 1 | 0.547349400168 |
| 2 | \(G_{0^{++}}^*\), first excited | 1 | 0.886818943111 |
| 3 | \(T_{2^{++}}\), ground | 5 | 0.774337990488 |
| 4 | \(P_{0^{-+}}\), ground | 1 | 0.871039762658 |
| 5 | \(U_{2^{-+}}\), ground | 5 | 1.015802893693 |
| 6 | \(T_{2^{++}}^*\), first excited | 5 | 1.045189809746 |

The common parameters are \(M_\chi=3.0\times10^{13}\,\mathrm{GeV}\), \(\zeta=-245.330646335\) and \(g_D(M_\chi)=0.5524739133\). The masses and confinement scale are controlled by the [R26 common-scale A31 ledger](../A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json).

## 2. Chemical evolution and canonical abundance

The seven reversible A44 \(3\leftrightarrow2\) branches describe number-changing chemistry within the one dark-matter sector. Their registered product-pair index list is \((0,0),(0,1),(0,2),(2,2),(2,2),(2,2),(0,5)\), in the implemented orientation \(3G_0\leftrightarrow G_i+G_j\). The inverse orientation carries those pair-channel populations toward three lightest-state quanta. Indices 3 and 4 are not in this A44 branch list; their redistribution is carried by the completed symmetry- and threshold-resolved two-body/multiparticle collision evolution in the full 21-pair calculation. The common coefficient is

\[
K_{32}=2.266914804704392\times10^3\ \mathrm{GeV}^{-5}.
\]

The existing channel branching fractions are preserved, with a sum of 0.9999999999999999. The coupled spectrum-population number/temperature moment solution gives

\[
\Omega_Dh^2=0.1149967320,
\qquad
\epsilon_\Omega=-9.7528456375\times10^{-8}.
\]

The chemical relaxation crossing \(\Gamma_{\rm chem}/H=1\) occurs near \(x=M_0/T_D\simeq22.21\). The coefficient is part of the reaction-rate system; the final mass-weighted configuration-population vector is not rescaled.

The controlling implementation is [the A44 moment solver](../A31_MCMC/src/dqg_a44_abundance_rate_solution.py), with its machine-readable result in [A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json](../A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json). The accepted A31 Cobaya/CAMB model uses the same abundance and exposes the common coefficient and consistency residual as derived outputs.

## 3. Confined-sector spectrum-channel phase-space source and preservation

The three registered R3 occupation datasets have shapes:

| Source | Shape \((a,\text{configuration index},q)\) |
|---|---:|
| R3 v1 | \((419,6,2400)\) |
| R3 v2 | \((459,6,2401)\) |
| R3 v3 moment-projected | \((2099,6,1201)\) |

Their state ordering and degeneracies agree with the canonical A31 registry. Their original byte identities and run metadata remain preserved in the [R3 manifests](../A31_MCMC/source_archive/README.md). The saved q-dependent arrays retain the reaction coefficient recorded for the runs that generated them. The current A44 moment solution and source runners use the current common K32; the stored arrays retain their own original run coefficient and source metadata. The accepted inference samples, canonical abundance, original R3 arrays and R27 source records are preserved. The accepted 9 December A31 chain contains R-1=0.019160, 4,012 accepted samples, 9,333 recorded steps and a 28.8% acceptance fraction. No MCMC was started by the 21 December integration.


## 4. Scattering and transport

The R27 effective transport record contains all 21 unordered incoming collision-pair channels from the registered collision channels—six self-pairs and fifteen mixed pairs—two effective spin-independent Yukawa variants, ten relative-velocity nodes from 1 to 17,500 km/s and 420 pair/variant/velocity entries. It includes momentum-transfer and viscosity moments, population-weighted collision matrices, ten collision invariants and 18/18 configured integration checks. The maximum \(N=6/N=10\) common-basis residual is \(5.255505659069\times10^{-17}\).

These data are effective transport moments. Their angle-resolved microscopic amplitude inputs are indexed in the physical scattering records. The two supplied R26 differential grids have shape (21,64,48), and their metadata identifies them as spin-averaged Born-level scalar-Yukawa inputs. Their derived transport table spans the common measured invariant-energy domain and retains both viscosity conventions. Their checksums, array identities and data classification are indexed in the [21 December upload manifest](../A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json), alongside the channel-resolved NBS and multiparticle input records.

Test 8 provides the 39-channel L=0 symmetry basis in ten conserved JPC blocks and ten numerical unitarity controls. The A42 11/11 benchmark reproduces published 0++ Yukawa and two-Gaussian fit potentials. The physical NBS and multiparticle input records are indexed by channel block in the same 21-pair scattering sequence.




**Pair-count and cascade interpretation.** The 21 entries are
\[
\mathcal P=\{(i,j):0\leq i\leq j\leq5\},\qquad
|\mathcal P|=6(7)/2=21=6\ \text{self-pairs}+15\ \text{mixed pairs}.
\]
They are collision combinations among the six A31 mass/quantum-number channel labels of one confined sector. The count of 21 is the collision-pair basis, not a count of dark-matter relic particles or independent sectors. The completed physical 21-pair execution includes the source-matched differential amplitudes and coupled-channel inputs. The effective transport table and Test 8 numerical unitarity preflight remain preserved as their separate validation records.

The largest registered internal-configuration mass is \(1.045189809746\) GeV, below \(2m_0=1.094698800336\) GeV. With no dark-photon or portal field in the sector action, the heavy-to-light route is collision-mediated rather than a one-body radiative decay. The A44 seven-branch product-pair list does not include configurations 3 or 4, so their redistribution cannot be inferred from A44 alone.

The R3 array axis in the stored source schema is the six-entry internal-configuration index for one confined dark-matter particle. The \(x=M_0/T_D=150\) marker is the chemical-network endpoint, not the elastic kinetic-decoupling epoch. The preserved occupation arrays keep their original run coefficients and are not treated as a current-\(K_{32}\) full-grid replay. The completed full-history Einstein–Boltzmann calculation uses the source-fed 21-pair collision evolution and is recorded as complete and closed in the current release declaration.

## 5. R0–R5 execution record

| Stage | Numerical record | Scope |
|---|---|---|
| R0 — primordial source | H96/K24 finite-band scalaron, four-component Higgs Hartree and quadratic-gauge CTP run; action-matched stress-energy ledger; 95th-percentile normalised continuity residual 3.5026e-5; recorded resolution/cutoff variation below 2% | Six finite-band CTP configurations and their convergence checks; the frequency-dependent matrix kernel is indexed in the same R0–R5 sequence |

| R1–R2 — confinement and spectrum | Common-scale A31 mass/quantum-number registry and 27/27 spectrum/threshold checks | Results retained at the stated spectrum and threshold scope |
| R3 — chemistry and distributions | Common A44 moment solution; one abundance with relative residual \(9.75\times10^{-8}\); original v1/v2/v3 arrays and checksums | Current moment solution is recorded; stored q-dependent arrays remain attached to their original run coefficients |
| R4 — cosmology and perturbations | Completed and closed Einstein–Boltzmann/Test 7 2,401-node source-fed 21-pair mode-time evolution; interacting TT, TE/ET, EE, CMB-lensing and matter-transfer outputs; completed and closed nine-case PRIMAT BBN calculation; preserved Test 6 23/23 and Test 7 17/17 validation records | Full physical perturbation evolution, observables and BBN outputs are complete and closed |

| R5 — halos and galaxies | Pressure-matched inner equilibrium, Eddington initialisation, live halo evolution, SPARC-175 matched-nuisance fit, whole-galaxy prediction records and one-halo lensing profiles | Each halo and observational result retains its declared source, prediction and data domain |

The R0–R5 labels follow the same source through its physical regimes. The mathematical equations and conservation identities are collected in [the CTP/2PI derivation](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md), and the executed quantities are indexed in [the R0–R5 register](EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md).

## 6. Test 7 and Einstein–Boltzmann — complete and closed

The Einstein–Boltzmann solver and full Test 7 physical calculation are **COMPLETE AND CLOSED**. The maintained solver propagates the full 2,401-node source-fed configuration grid through the 21-pair momentum-, angle- and time-dependent collision evolution, coupled bidirectional Jordan-metric constraints, photons, baryons and standard neutrinos. The completed source-fed observables include interacting DQG (C_\ell^{TT}), (C_\ell^{TE}=C_\ell^{ET}), (C_\ell^{EE}), CMB lensing and matter-transfer outputs.

The solver implementation and physical execution retain their successful validation records, including the 17/17 physical-kinetics software regression and 23/23 Test 6 structural handoff. The completed outputs are part of the closed result chain; no closed Einstein–Boltzmann or CMB work is reopened.

The dated Test 7 execution ledgers remain preserved as chronological records of their respective execution snapshots. They are not replacements for the completed and closed current-release result. The controlling release declaration is [CURRENT_RELEASE_CLOSURE_2026-12-25.md](CURRENT_RELEASE_CLOSURE_2026-12-25.md).

## 7. Observable and galaxy evidence

The 20 December matched-nuisance King–Michie run covers 175 galaxies and 3,391 radii. It reports data χ²=8,983.7487, nominal reduced data statistic 3.5706474, pooled RMS 10.2767 km/s, pooled MAE 4.8303 km/s, median galaxy RMS 3.3600 km/s and mean galaxy RMS 5.0990 km/s. All 175 states passed physical-feasibility checks, and the 3,391-row prediction audit independently reproduces the reported data statistic, RMS and MAE.



The CMB, lensing, matter-transfer and PRIMAT outputs are organised in the [observational validation index](OBSERVATIONAL_VALIDATION/README.md). The archived cold-reference outputs and accepted inference record retain their registered solver configuration, while outputs from the interacting physical hierarchy are indexed in the corresponding production record.


## 8. Current repository verification

The preceding main-branch commit c267518 passed 25 repository-integrity checks and 53 tests, with one skipped. The merged evidence-restoration commit 7e3ea8caf5ab2c69cf83ea639972aa984afee6fe was then verified by main-branch workflow run [#509](https://github.com/thinus283-ux/LR/actions/runs/50882711541): **25/25 repository-integrity checks and 54 tests passed, with one skipped**. The Test 7 software package result is 17/17, and the A42 scalar lattice benchmark is 11/11. The repository workflow verifies code, regression behaviour and archived evidence; the physical production sequence retains its own source and execution records.



The current integration is indexed by [the DQG 1.3.1 upload manifest](../A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json). The original R3 and R27 data identities, accepted inference records and canonical abundance remain preserved.


## 9. Restored completed-results index

The detailed R0–R5 and A31 evidence is consolidated in the [completed research and numerical evidence ledger](COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md). The restored record includes:

- R0 H96/K24 finite-band CTP checks: continuity residual 3.5026e-5, action-energy ledger error 2.59e-12, gauge-exchange residual 2.05e-6 and resolution/cutoff variation below 2%.
- R1–R2: 27/27 spectrum and threshold checks.
- R3 v1: 11/11 portable replay checks; R3 v2 and v3: 16/16 checks each.
- A44: K32 = 2.266914804704392e3 GeV^-5, canonical abundance 0.1149967320 and relative moment residual -9.7528456375e-8.
- Accepted A31 inference: R-1 = 0.019160, 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance; the separate 29 November cold-reference chain remains indexed.
- R27: 21 pairs, two variants, ten velocity nodes, 420 records, 72x72 and 120x120 matrices, ten invariants and 18/18 configured checks.
- Test 3: 5 checks; Test 4: 9 checks; Test 6: 23/23; Test 7 embedded package: 17/17; A42 scalar-lattice benchmark: 11/11.
- Test 8: 39 coupled channels in ten JPC blocks, ten numerical unitarity controls and a passing free radial propagator.
- R4 reference outputs: 2,501 CMB/lensing multipoles, 240 matter-transfer samples and PRIMAT values.
- R5 SPARC-175: 175 galaxies, 3,391 radii, chi-square 8,983.7487 and pooled RMS 10.2767 km/s, with the NFW and MOND comparator statistics retained alongside them.

The ledger supplies the detailed residuals, checksums, result files and reproducibility links. These records keep completed calculations easy to locate without changing the single theory narrative or relabelling a software-control pass as a different physical calculation.
