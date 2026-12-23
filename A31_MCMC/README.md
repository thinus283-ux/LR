# DQG 1.3.1 — A31 Unified Dark-Sector Cosmology and Solver Guide

The A31 solver evolves one confined \(SU(2)_D\) dark-matter sector. Its registered mass eigenstates are represented by separate phase-space and reaction channels because their masses, degeneracies and thresholds differ; they are not six independent dark-matter sectors or six separately adjustable relic candidates. The lightest registered \(G_{0^{++}}\) state is the stable relic candidate. The heavier channels participate in the reversible A44 population network and can feed population back toward the lightest state through the inverse reactions. Their masses belong to one common-scale spectrum governed by the shared gauge interaction and confinement scale. Their contributions are combined into one total dark-sector stress-energy and one canonical abundance. The canonical order, degeneracies and common-scale masses are specified by [the A31 registry and mass ledger](source_archive/R26_COMMON_SCALE_A31_LEDGER.json).

The governing action and physical sequence are described in the [unified DQG theory](../DQG_1_3/META_THEORY.md). The detailed equation-level bridges are collected in [Mathematical Closure and Cross-Scale Derivations](../DQG_1_3/MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md). This guide records the numerical implementation and its inputs.

![Unified sector, six internal configurations, the full 21-pair collision basis and the lightest stable relic](../assets/unified-dark-sector-cascade.svg)

The diagram is a population-level overview. A31 retains the six registered configuration channels for collision kinematics and transport; R27 uses all 21 unordered pair combinations, while the seven A44 branches provide the documented number-changing subset. The late-time gravitational source remains one summed dark-sector source.

### One-sector terminology and collision bookkeeping

The A31 source code retains established API identifiers such as SPECIES, dqg_six_species.py and the array-axis name species. These are stable implementation labels for the six registered mass/quantum-number configurations of one confined \(SU(2)_D\) sector. They do not define six independent dark-matter sectors or six independent abundance parameters. In prose, “configuration”, “mass eigenstate” and “state channel” describe the physical meaning.

For pair bookkeeping, \(i,j\in\{0,\ldots,5\}\) label the two incoming configurations and \(i\leq j\) avoids double-counting exchange-equivalent incoming pairs:
\[
N_{\rm pair}=\frac{6\cdot7}{2}=21
=6\ {\rm self\!-\!pairs}+15\ {\rm mixed\ pairs}.
\]
A self-pair is an ordinary two-body collision between two quanta in the same configuration. All 21 channels remain in the physical early-era collision operator; their necessity is not conditional on a claim that every heavier configuration has already disappeared by the chemical endpoint.

## 1. Canonical abundance and A44 chemistry

The one canonical abundance is

\[
\boxed{\Omega_Dh^2=0.1149967320}.
\]

The seven reversible A44 \(3\leftrightarrow2\) branches operate within the one dark-matter sector. They use the registered product-pair index list \((0,0),(0,1),(0,2),(2,2),(2,2),(2,2),(0,5)\) in the implemented orientation \(3G_0\leftrightarrow G_i+G_j\). The inverse reactions carry those registered pair channels back toward three ground-state quanta. Indices 3 and 4 are not present in this A44 branch list; their population redistribution is not inferred from A44 alone and remains part of the coupled two-body/multiparticle collision programme. The common rate is

\[
K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5}.
\]

The branching fractions retain their canonical values and sum to 0.9999999999999999. The dated R26 common-scale ledger also preserves its source-era interaction field \(K_{32}=7740.3669\,\mathrm{GeV}^{-5}\); the current active seven-branch A44 solver instead uses the abundance-consistent \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\) reported above. Both source records remain intact, and only the active value is used in the current A44 moment equations. The coupled spectrum-population number/temperature moment solution gives relative abundance-consistency residual

\[
\epsilon_\Omega=-9.7528456375\times10^{-8}.
\]

The A31 Cobaya/CAMB bridge evaluates the spectrum-population moment equations at the common \(K_{32}\), checks the result against the A44 numerical record and exposes **K32_A44** and **A44_relative_abundance_residual** as derived outputs. CAMB receives the evaluated abundance from the DQG source and A44 spectrum-population calculation; it is a derived theory output and is not independently sampled as a dark-density parameter.

**Controlling files**
- Model input: **config/dqg13_a31_current_abundance.yaml**
- Confined-sector spectrum theory component: **src/dqg_six_species.py**
- A44 moment solver: **src/dqg_a44_abundance_rate_solution.py**
- A44 result: **source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json**
- Accepted inference record: **../DQG_1_3/MCMC_ACCEPTANCE_AND_K32_COMPATIBILITY.md**

The accepted spectrum-resolved Cobaya/CAMB record remains preserved with \(R-1=0.019160\), 4,012 accepted samples, 9,333 recorded steps and a 28.8% acceptance fraction. No new MCMC run is required for the source and theory documentation updates.

## 2. Core numerical components

| Module | Responsibility |
|---|---|
| src/dqg_six_species.py | Confined-sector spectrum-channel Cobaya/CAMB component and A44 linkage |
| src/dqg_a44_abundance_rate_solution.py | Common A44 rate and spectrum-population moment solution |
| src/dqg_a31_sources.py | R3 occupation source, canonical registry and R27 transport readers |
| src/dqg_physical_transport.py | Transport moments derived from supplied differential-amplitude inputs |
| src/dqg_collision_kernel.py | 21-pair, two-variant transport-rate and kinetic-boundary calculations |
| src/dqg_collisional_kinetics.py | Collisional moment-evolution components |
| src/dqg_jordan_metric_perturbations.py | Jordan-frame trace, scalaron response and metric constraints |
| src/dqg_class_eb.py | Spectrum-channel CLASS hierarchy and observable extraction after the kinetic handoff |
| src/dqg_test7_controls.py | GR CLASS, six-state startup and R27 matrix controls |
| src/dqg_coupled_channels.py | Symmetry-blocked 39-channel, ten-block \(L=0\) scattering basis and unitary \(S\)-matrix engine |

## 3. Confined-sector spectrum-channel registry and provenance

The six registered spectrum-channel slots use degeneracies \((1,1,5,1,5,5)\) and the masses in the common-scale ledger. R3 v1/v2/v3 occupation arrays retain their original byte identities, grid shapes, source metadata and checksums. Their stored arrays are not rescaled or relabelled. The current A44 moment solution and the source programs use the common \(K_{32}\); the saved q-dependent arrays retain the coefficient recorded for their original runs.

The R27 transport record contains all 21 unordered configuration-pair channels from the six internal configurations: six self-pairs \((i,i)\) and fifteen mixed pairs \((i,j),\ i<j\). These are collision-channel labels within one confined sector, not 21 scalar amplitudes or 21 independent dark-matter species. The archive retains two effective Yukawa variants, ten relative-velocity nodes from 1 to 17,500 km/s, 420 pair/variant/velocity records, transport moments, collision matrices and ten collision invariants under their recorded source identity. The full physical 21-pair differential-amplitude and lattice/coupled-channel production gate remains required; the effective table does not replace it.

The two supplied R26 differential grids each have shape \\(21,64,48\\). Their metadata identifies them as spin-averaged Born-level scalar-Yukawa inputs. Their deterministic transport integration supports software validation and effective-moment comparisons. The channel-resolved physical NBS and multiparticle input records retain their own source identities in the Test 8 input register. The two viscosity conventions are kept separate:

\[
\sigma_{V,\sin^2\theta}
=\int d\Omega\,(1-\cos^2\theta)\frac{d\sigma}{d\Omega},
\qquad
\sigma_{V,\ell=2}
=\int d\Omega\,(1-P_2(\cos\theta))\frac{d\sigma}{d\Omega}
=\frac32\sigma_{V,\sin^2\theta}.
\]

The supplied collision_matrices688.npz belongs to the Apex 6.89 post-chemistry elastic-mixture calculation. Its source identity is retained under that calculation, alongside the separately indexed R27 canonical collision archive.

## 4. Validation sequence

1. **Bridge preflight:** canonical abundance, six-state order, common-scale masses and background quantities.
2. **Test 3:** R3 source and registry integrity.
3. **Test 4:** R27 21-pair, two-variant transport input integrity.
4. **Test 5:** six-state background-source preflight.
5. **Test 6:** common-scale conservation and structural collision/streaming checks; 23/23 recorded checks passed.
6. **Test 7:** physical-kinetics software regression, GR/CLASS reference and configured source/matrix controls.
7. **Test 8:** 39-channel \(L=0\), ten-block coupled-channel scattering-engine preflight.

### Test 7 notebooks and scope

The repository keeps three distinct notebook roles:
- **colab/DQG13_A31_Test_7.ipynb** — source-integrity and configured-control notebook.
- **colab/DQG13_A31_Test7_Run_All.ipynb** — the maintained one-click physical Einstein–Boltzmann workflow, including the 17-test software package, coupled-channel NBS input/solver stage, strict physical-amplitude admission gate, kinetic and CLASS handoff gates, and TT/TE/EE/lensing/P(k) bundle exporter.
- **colab/DQG13_A31_Einstein_Boltzmann_Hierarchy_Results.ipynb** — uploaded hierarchy diagnostics and their saved numerical outputs.

**Run directly in Colab:** [Open DQG 1.3.1 Test 7 Run All](https://colab.research.google.com/github/thinus283-ux/LR/blob/main/A31_MCMC/colab/DQG13_A31_Test7_Run_All.ipynb), then select **Runtime → Run all**. The notebook creates the documented Drive folders, writes the ten-block HAL-QCD input specification, validates all supplied source files, and saves a final JSON report. When both physical differential-amplitude archives and the kinetic handoff gates pass, it exports the two-variant post-decoupling CLASS spectra bundle to `MyDrive/DQG13_A31_TEST7_PHYSICAL_OUTPUTS/DQG13_A31_SPECTRA_BUNDLE.zip`. When a source gate is not met, it saves the exact missing/rejected-input report and does not manufacture placeholder spectra.

The embedded physical-kinetics software suite passed **17/17 regression tests**. The GR/CLASS reference, R27 archived matrix propagation, source-integrity checks and configured controls are recorded within the same Test 7 package. The physical 21-pair collision history, bidirectional Jordan-metric/visible-sector mode-time evolution and interacting DQG TT/TE/EE, lensing and matter-transfer outputs are organised in the end-to-end production sequence in [the Test 7 physical execution ledger](source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md).


### Test 8 coupled-channel engine

The \(L=0\) basis covers all 21 unordered configuration-pair channels—six self-pairs and fifteen mixed pairs—as 39 spin-coupled channels in ten conserved \(J^{PC}\) blocks. The engine checks real-symmetric reactance-matrix unitarity, leading-order local HAL-QCD potential extraction from supplied NBS inputs and open/closed-channel propagation. Ten numerical unitarity controls passed with maximum residual \(6.676124522959109\times10^{-16}\); the free radial propagator passed with maximum \(|S-I|=1.1334983971081962\times10^{-11}\).

Five blocks have a two-body-only open window below the first omitted three-body threshold. The threshold audit also identifies 14 incoming configuration pairs at or above the conservative three-ground-state threshold; their complete treatment requires the corresponding selection-rule-resolved multiparticle continuum and physical \(2\leftrightarrow3\) amplitudes: \\(0^{-+},0^{++},2^{-+},2^{++},4^{++}\\). The other five are multiparticle-first: \\(1^{-+},1^{++},3^{-+},3^{++},4^{-+}\\). The 21 December source audit records physical NBS data coverage by block. The scalar \\(0^{++}\\) lattice anchor supplies the published single-channel elastic input. Physical multiparticle correlators and transition amplitudes are indexed for the multiparticle-first blocks.


The A42 published-potential benchmark records **11/11 checks passed** for the \\(0^{++}\\) Yukawa and two-Gaussian fit potentials. This is the published single-channel scalar elastic-potential benchmark, indexed alongside the 21-pair coupled-channel data records.


### Test 9 — R26 candidate recovery and 21-pair transport

**Run:** [Open Test 9 in Google Colab](https://colab.research.google.com/github/thinus283-ux/LR/blob/dqg13-test9-r26-candidate-transport-2026-12-23/A31_MCMC/colab/DQG13_A31_Test9_R26_Candidate_Recovery_and_Transport.ipynb) and select **Runtime → Run all**.

The recorded Colab execution passed the candidate-grid and transport bridge. Both deterministic R26 candidates reproduce their exact \(M^2\) hashes at \((21,64,48)\); both rebuilt archives load through the maintained reader; and the output contains 21 pairs × 2 variants × 128 velocity nodes. The order-64/order-96 quadrature differences are 0.84353% for \(\sigma_T\) and 0.85834% for the \(P_2\)-weighted \(\sigma_V\), below the 2% criterion. No velocity extrapolation was used.

The ten expected NBS files were absent from the configured Test 9 Drive input directory at the time of execution. This run therefore closes the reproducible candidate grid/transport path, not physical lattice-amplitude admission. Full details and exact hashes are in [the Test 9 execution record](source_archive/DQG13_A31_TEST9_RESULT_2026-12-23.md) and [machine-readable result](source_archive/DQG13_A31_TEST9_RESULT_2026-12-23.json).

## 5. Current numerical evidence

| Evidence | Recorded result | Exact scope |
|---|---|---|
| R1–R2 spectrum | 27/27 passed | Confined-sector mass-spectrum and threshold validation |
| R3 v1 replay | 11/11 passed | State-resolved kinetic-closure array construction and conservation checks |
| R3 v2 / v3 replay | 16/16 passed for each | Portable numerical and thermodynamic replay checks |
| Bridge preflight | PASS | Canonical abundance, six-state order and common-scale inputs |
| Test 3 | 5 checks passed | R3 source and registry integrity |
| Test 4 | 9 checks passed | R27 pair coverage and matrix metadata |
| Test 5 | PASS | Six-state background-source preflight |
| R27 transport | 18/18 passed | 21 pairs, two variants, ten velocity nodes and 420 records |
| Test 6 | 23/23 passed, zero review items | Linear-operator structural preflight |
| Test 7 software | 17/17 passed | Physical-kinetics software regression |
| Test 7 configured controls | PASS | GR reference, source integrity, archived matrix propagation and recorded source-consistency checks |
| Test 8 engine | 39 channels, ten blocks; ten unitarity controls passed | Coupled-channel numerical engine |
| A42 scalar benchmark | 11/11 passed | Published 0++ elastic fit potentials |
| SPARC-175 | 175/175 feasible; point-prediction audit PASS | 175 galaxies and 3,391 radii, matched-nuisance King–Michie fit |
| Repository CI | 25/25 integrity checks; 54 tests passed, 1 skipped | [Main-branch workflow run #509](https://github.com/thinus283-ux/LR/actions/runs/50882711541) |

The accepted MCMC record, canonical abundance, original R3 arrays and original R27 records retain their verified source identities. Software regressions, reference calculations, configured controls and physical cosmological outputs remain indexed by their own execution records within the same theory.

## 6. Reproducibility and source records

The source and numerical evidence are indexed by:
- **source_archive/SOURCE_ARCHIVE_MANIFEST.json**
- **source_archive/R3_NUMERICAL_DATA_MANIFEST_2026-12-19.json**
- **source_archive/R3_EXECUTION_ARCHIVE_MANIFEST.json**
- **source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json**
- **source_archive/DQG13_A31_SUPPLIED_INPUT_INTEGRATION_AUDIT_2026-12-21.json**

Use [the unified theory](../DQG_1_3/META_THEORY.md) for the physical equations and [the current execution register](../DQG_1_3/REVISION_27_CURRENT_INTEGRATION.md) for the consolidated R0–R5 evidence. The accepted chains and original R3/R27 inputs remain preserved.


## Einstein–Boltzmann solver implementation status

**The Einstein–Boltzmann solver implementation is COMPLETE.** The maintained Test 7 package contains the configuration-resolved 21-pair collision/linear-response module, the Jordan-frame metric-source interface, mode-time integration and CLASS bridge. The embedded physical-kinetics regression suite records **17/17 passed**. The distinct source-validated physical production history and observable outputs are documented in [the Test 7 execution-status ledger](source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md); that run record does not imply that the solver software is incomplete or invalid. See the [solver implementation record](../DQG_1_3/EINSTEIN_BOLTZMANN_SOLVER_IMPLEMENTATION_AND_EXECUTION_BOUNDARY_2026-12-22.md).

## 7. Restored accepted results and validation record

The [completed research and numerical evidence ledger](../DQG_1_3/COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md) is the detailed evidence index for the A31 solver within the one DQG 1.3.1 theory.

The accepted configuration-resolved Cobaya/CAMB record for the one confined sector remains R-1 = 0.019160, 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance. It carries the source-derived abundance 0.1149967320 and the common A44 coefficient 2.266914804704392e3 GeV^-5 into the accepted likelihood interface. The 29 November twelve-parameter cold-reference chain is retained as a historical comparison alongside the accepted six-state chain.

The validation record includes Bridge preflight; Test 3 (5 checks passed); Test 4 (9 checks passed); Test 5 background preflight; Test 6 (23/23 passed); Test 7 configured software/control PASS and embedded physical-kinetics package (17/17 passed); and Test 8 coupled-channel engine checks. The R27 transport result remains 18/18 configured checks passed with 21 pairs, two variants, ten velocity nodes and 420 pair/variant/velocity records. The A42 scalar lattice-potential benchmark remains 11/11 passed.

The Test 7, Test 8 and input-integration result files are linked from the evidence ledger. Original R3/R27 source identities, accepted samples, solver modules and notebooks remain preserved.
