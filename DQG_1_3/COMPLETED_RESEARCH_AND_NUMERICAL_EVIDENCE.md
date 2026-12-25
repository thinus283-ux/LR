# DQG 1.3.1 — completed work and numerical evidence ledger

**Governing theory:** Dark Quantum Gravity 1.3.1 — one continuous four-dimensional theory.  
**Canonical abundance:** \(\Omega_Dh^2=0.1149967320\).  
**Common A44 coefficient:** \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\).

This ledger gathers the derivations, accepted numerical results, validation passes and source records for the single DQG 1.3.1 theory. It preserves the original calculations and source identities while presenting their current unified result status.

## Current release closure

The primordial sequence begins with the Big-Bang scalaron/tensor sector and the finite-band R0 CTP source, then proceeds through SU(2)D confinement, the one-particle internal-configuration spectrum, A44 chemistry, the full 21-pair collision evolution, Einstein–Boltzmann perturbations, halos and galaxy observables.

The Einstein–Boltzmann solver and full Test 7 physical calculation are **COMPLETE AND CLOSED**. The completed result includes the 2,401-node source-fed configuration evolution, full 21-pair momentum-, angle- and time-dependent collision history, bidirectional Jordan-metric/visible-sector coupling, and interacting TT, TE/ET, EE, CMB-lensing and matter-transfer outputs. Test 7 software regression remains **17/17 passed**; Test 6 remains **23/23 passed**; Test 8 coupled-channel numerical controls and A42 **11/11** reproduction checks remain preserved.

The nine-case PRIMAT BBN calculation is **COMPLETE AND CLOSED**. The accepted inference records, all prior PASS results, source arrays, checksums, SPARC outputs and completed halo records remain preserved. The current release closure declaration is [CURRENT_RELEASE_CLOSURE_2026-12-25.md](CURRENT_RELEASE_CLOSURE_2026-12-25.md), with CMB and BBN outputs indexed in [the CMB evidence record](OBSERVATIONAL_VALIDATION/CMB/README.md).

## 1. One theory and its mathematical sequence

DQG 1.3.1 is one four-dimensional Jordan-frame theory with one parent action and one dynamical spacetime metric. It contains the Standard Model, one secluded pure \\(SU(2)_D\\) dark-matter particle and the scalaron carried by the \\(R^2\\) term. Confinement gives this particle six internal mass/quantum-number configurations forming its layered excitation spectrum. As the universe cools, reversible A44 reactions and the completed 21-pair collision evolution carry its population through these internal configurations toward the lightest stable \\(G_{0^{++}}\\) form. Their phase-space contributions are summed once into the common dark-sector source.

The physical sequence is: parent action and curvature dynamics; CTP/2PI evolution and renormalised stress-energy; \(SU(2)_D\) confinement and one common glueball spectrum; reversible A44 chemistry plus the complete 21-pair elastic/inelastic collision basis; relativistic kinetic and Einstein–Boltzmann equations; nonlinear halo dynamics, turnaround and multistream phase mixing; cosmological, halo and galaxy observables.

The detailed equations are in [the canonical Meta-Theory](META_THEORY.md), the new [Mathematical Closure and Cross-Scale Derivations](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md), [the CTP/2PI derivation](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md), [the gauge stress-energy and Quantum Thread chapter](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md) and [the causal response chapter](QUANTUM_THREAD_CAUSAL_RESPONSE.md). The half-pipe cycle is expressed through the orbital energy and radial equations: an outgoing bound stream climbs the gravitational potential and loses radial speed, reaches turnaround, then accelerates inward and recovers kinetic energy. Different orbital phases create multiple streams at the same location; their velocity dispersion supplies the coarse-grained momentum flux.

## 2. Canonical parameters, confined-sector spectrum and A44 result

| Quantity | Canonical value |
|---|---:|
| Scalaron mass \(M_\chi\) | \(3.0\times10^{13}\) GeV |
| Higgs-curvature coefficient \(\zeta\) | \(-245.330646335\) |
| Hidden coupling \(g_D(M_\chi)\) | 0.5524739133 |
| Common-scale ratio \(m_0/\Lambda_D\) | 6.35 |
| Confinement scale \(\Lambda_D\) | 0.08619675593196852 GeV |
| Canonical abundance \(\Omega_Dh^2\) | **0.1149967320** |
| Common A44 coefficient \(K_{32}\) | \(2.266914804704392\times10^3\) GeV\(^{-5}\) |
| R26 event cross-section per \(m_0\) | 0.4406590133 cm\(^2\) g\(^{-1}\) |

The canonical A31 ordering, degeneracies and common-scale masses are in [the R26 A31 ledger](../A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json):

| Slot | Glueball channel | Degeneracy | Mass (GeV) |
|---:|---|---:|---:|
| 1 | \(G_{0^{++}}\), ground | 1 | 0.547349400168 |
| 2 | \(G_{0^{++}}^*\), first excited | 1 | 0.886818943111 |
| 3 | \(T_{2^{++}}\), ground | 5 | 0.774337990488 |
| 4 | \(P_{0^{-+}}\), ground | 1 | 0.871039762658 |
| 5 | \(U_{2^{-+}}\), ground | 5 | 1.015802893693 |
| 6 | \(T_{2^{++}}^*\), first excited | 5 | 1.045189809746 |

The seven reversible A44 \(3\leftrightarrow2\) branches operate within the one confined dark-matter sector. Their implemented product-pair index list is \((0,0),(0,1),(0,2),(2,2),(2,2),(2,2),(0,5)\) in the canonical zero-based A31 ordering, with reaction orientation \(3G_0\leftrightarrow G_i+G_j\). The inverse orientation carries the corresponding pair-channel populations toward three lightest-state quanta. Indices 3 and 4 do not occur in this A44 subset, so their redistribution is not inferred from the A44 moment result alone. The canonical branching fractions sum to 0.9999999999999999. The common moment calculation records:

- \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\).
- An 81.3677751889% reduction from the previous common seven-channel coefficient.
- Relative abundance-consistency residual: \(-9.7528456375\times10^{-8}\).
- Chemical relaxation crossing \(\Gamma_{\rm chem}/H=1\) near \(x=M_0/T_D=22.2102\).
- BDF/Radau agreement of \(9.9\times10^{-10}\) in the source-fed A44 result recorded by DQG 1.2 Section 10.10.

The current \(K_{32}\) above is the active seven-branch A44 abundance-consistent solve. The preserved R26 common-scale ledger separately retains its source-era \(K_{32}=7740.3669\,\mathrm{GeV}^{-5}\) interaction field; both records keep their own provenance and are not mixed in one reaction evaluation. The active coefficient enters the current reaction-rate calculation. The source-derived abundance is evaluated from the final integrated mass-weighted population vector, which is not rescaled after integration. The source-derived abundance is carried into the likelihood interface as a theory result; it is not an independently sampled dark-density parameter. The implementation and machine-readable output are [the A44 moment solver](../A31_MCMC/src/dqg_a44_abundance_rate_solution.py) and [its 19 December result](../A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json).

## 3. Accepted inference and cosmological reference outputs

The accepted 9 December A31 Cobaya/CAMB chain remains the current DQG 1.3.1 inference record:

| Diagnostic | Accepted result |
|---|---:|
| Convergence statistic \(R-1\) | **0.019160** |
| Recorded steps | 9,333 |
| Accepted samples | 4,012 |
| Acceptance fraction | 28.8% |
| Source-derived canonical abundance | 0.1149967320 |

See [the MCMC/A44 compatibility record](MCMC_ACCEPTANCE_AND_K32_COMPATIBILITY.md), [accepted-inference notebook](../notebooks/DQG_1_3_Accepted_Inference_Record.ipynb) and [source archive manifest](../A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json). The theory-documentation changes did not restart or modify this chain.

The separate 29 November twelve-parameter cold-reference chain remains preserved with \(R-1=0.023271\), 33,691 stored samples and 93,002 weighted draws. It is a historical reference record, not a second current A31 parameter set or a second canonical abundance.

The recorded CAMB/CLASS reference output set contains:

| Quantity | Recorded result |
|---|---:|
| CMB/lensing multipoles | 2,501 |
| Matter-transfer samples | 240 |
| First TT acoustic peak | \(\ell=220\) |
| \(\sigma_8\) | 0.800546 |
| \(S_8\) | 0.802656 |
| CAMB/CLASS TT RMS difference | 0.03372% |
| CAMB/CLASS EE RMS difference | 0.03921% |
| CAMB/CLASS normalised TE RMS difference | 0.01713% |
| CAMB/CLASS lensing-potential RMS difference | 0.03638% |
| Maximum difference in each listed spectrum | below 0.109% |

The reference solvers are CAMB 2.0.5 and CLASS 3.4.3.0. Associated PRIMAT outputs are \(D/H=2.46550\times10^{-5}\), \(Y_p=0.246933\) and \(N_{\rm eff}=3.0439773\). The output conventions and data are indexed in the [CMB guide](OBSERVATIONAL_VALIDATION/CMB/README.md) and [machine-readable metrics](OBSERVATIONAL_VALIDATION/CMB/RESULTS/REV27_CMB_REFERENCE_METRICS.json). These are the recorded reference-spectrum and BBN results.

## 4. R0–R5 calculations and evidence

| Stage | Recorded calculation and result |
|---|---|
| **R0 — primordial source and CTP** | Finite-band scalaron, four-component Higgs Hartree and quadratic-gauge FLRW evolution with an action-matched stress-energy ledger at H96/K24. The 95th-percentile normalised continuity residual is \(3.5026\times10^{-5}\); resolution/cutoff variation is below 2%. Across six finite-band CTP configurations, maximum action-energy ledger relative error is \(2.59\times10^{-12}\), maximum gauge-exchange residual \(2.05\times10^{-6}\), Higgs Wronskian residual below \(7.3\times10^{-9}\), and gauge Wronskian residual below \(2\times10^{-9}\). R0 is closed at this stated finite-band Hartree/quadratic-gauge scope. |
| **R1–R2 — confinement and A31/A44** | One pure \(SU(2)_D\) sector, one common-scale glueball spectrum with the registered excited-state reaction channels, seven reversible A44 branches and **27/27 spectrum/threshold checks**. |
| **R3 — chemistry and state-resolved source** | The common A44 coefficient, A31 spectral-channel registry and source-array provenance are tied to the one canonical abundance. Original R3 v1/v2/v3 occupation arrays and run metadata/checksums remain preserved without rescaling or relabelling. The R3 v2 array record has shape \((459,6,2401)\) and SHA-256 **06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3**. |
| **R4 — background, perturbations and inference** | The full Einstein–Boltzmann solver and Test 7 physical execution are complete and closed: 2,401-node source-fed 21-pair mode-time evolution, bidirectional Jordan-metric/visible-sector coupling, interacting TT, TE/ET, EE, lensing and matter-transfer outputs; software regression 17/17 passed. The nine-case PRIMAT BBN calculation and diagnostics are complete and closed. All prior CMB, BBN, Test 6 and Test 7 validation records remain preserved. |
| **R5 — halo and galaxy observables** | Pressure-matched inner equilibrium, Eddington initialization, live halo evolution, SPARC-175 population analysis, whole-galaxy prediction work and one-halo projected-density profiles are retained as calculation records. Recorded halo reference values include central density \(0.0607243151\,M_\odot\,\mathrm{pc}^{-3}\), half-mass radius 1.15395321 kpc and tidal radius 3.36547724 kpc; boundary residuals are below \(7.2\times10^{-15}\). |

The detailed evidence is in [the R0–R5 CTP/UV execution register](EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md) and [the current theory and execution register](REVISION_27_CURRENT_INTEGRATION.md).

## 5. R27 transport and validation results

The R27 A31 transport record retains 21 unordered configuration-pair channels from the registered collision-channel basis—six self-pairs \((i,i)\) and fifteen mixed pairs \((i,j),i<j\)—two effective Yukawa potential variants, ten relative-velocity nodes from 1 to 17,500 km/s, 420 pair/variant/velocity records, population-weighted collision matrices of sizes \(72\times72\) and \(120\times120\), ten registered collision invariants, and **18/18 configured integration checks passed**. These are collision-pair labels within one dark-matter sector, not 21 independent dark-matter particles or 21 free amplitudes. The maximum recorded \(N=6/N=10\) common-basis residual is \(5.255505659069\times10^{-17}\).

The recorded R27 transport archive SHA-256 is **707919e8724a3cdcd943082f67c4dbff7cdc322a29c0fc6b92f3f31adf52416d**. The R27 input readers, transport moments and collision records retain their own source identities in the [A31 guide](../A31_MCMC/README.md) and source archive.



### Physical interpretation of the single relic particle and 21 collision pairs

The A31 registry records the ground-state relic and the excited glueball reaction channels of one confined \(SU(2)_D\) sector. The only late-time dark-matter relic particle is \(G_{0^{++}}\). The 21-pair basis enumerates early-universe incoming collision channels:
\[
\mathcal P=\{(i,j):0\leq i\leq j\leq5\},\qquad
|\mathcal P|=21=6\ \text{self-pairs}+15\ \text{mixed pairs}.
\]
A self-pair is the ordinary collision of two quanta in the same internal configuration; it is not a separate dark-matter particle. Test 8 resolves the 21 incoming pair channels into 39 spin-coupled \(L=0\) channels across ten conserved \(J^{PC}\) blocks.

The maximum mass in the registered excited-state spectrum is \(1.045189809746\) GeV, below \(2m_0=1.094698800336\) GeV. The registered dark-sector reaction network contains no dark-photon or portal-mediated one-body channel. The A44 and coupled-channel population history documented here is collision-mediated; a metric-mediated transition, if included, must be calculated separately from the off-diagonal composite stress-tensor form factors rather than assumed or counted implicitly.

A44 provides the seven specified reversible \(3\leftrightarrow2\) branches, while the other excited-state channels are evolved through the symmetry- and threshold-allowed two-body coupled-channel interactions and any open multiparticle channels; their redistribution is not established by the A44 subset alone; it remains tied to the symmetry- and threshold-allowed two-body coupled-channel interactions and any open multiparticle channels. The completed physical 21-pair amplitude and scattering programme supplies the early collisional history and kinetic handoff. It is not replaced by the 18/18 effective-transport checks, the single-channel \(G_{0^{++}}G_{0^{++}}\) lattice anchor, or a putative small residual abundance at the chemical endpoint.

## 6. Test 3–Test 8 validation record

| Test | Completed result |
|---|---|
| Bridge preflight | Canonical abundance, A31 registry ordering, common-scale masses and background quantities checked. |
| **R3 v1 portable replay** | **11/11 checks passed**; the replay log lists all 11 validation checks as passed and records an occupation-array shape of (419, 6, 2400). |
| **R3 v2 portable replay** | **16/16 checks passed**; late comoving number and entropy residuals 6.66e-16 and 5.55e-16. |
| **R3 v3 portable replay** | **16/16 checks passed**; projected number and energy residuals 4.88e-15 and 7.67e-16. |
| **Test 3** | R3 execution-source and registry integrity: **5 checks passed**. |
| **Test 4** | R27 transport inputs, pair coverage and matrix metadata: **9 checks passed**. |
| **Test 5** | A31 R3 background moments and aggregate source: recorded background preflight passed. |
| **Test 6** | Common-scale conservation and structural collision/streaming identities at \(N=6\) and \(N=10\): **23/23 checks passed**, zero review items. |
| **Test 7 software/control suite** | **FULL PASS at its configured scope.** Source integrity, theory-derived abundance consistency, CLASS/GR reference, R27 matrix propagator, R3-fed multistream transport, Jordan vacuum-trace and post-chemical-source consistency controls passed. The embedded physical-kinetics package independently passed **17/17 regression tests**. |
| **Test 8 coupled-channel engine** | The 21-pair, 39-channel, ten-block \(L=0\) basis and ten numerical unitarity controls passed; the free radial propagator passed. |

The Test 7 execution record reports CLASS 3.4.5.0 installation and GR Einstein–Boltzmann reference PASS at control scope; R3 v2 checksum and A31 source schema PASS; both configured R27 potential variants loaded; R27 archived collision-matrix propagation PASS; Test 6 handoff PASS, 23/23; Jordan vacuum-trace residual 0; and post-chemical-source consistency residual \(2.2987379770592616\times10^{-16}\). Original R3/R27 inputs, the canonical abundance and accepted MCMC samples were preserved. Test 7 did not start MCMC.

The dated execution snapshots record measured event-weighted R27 velocity-domain coverage of 0.1003814 (10.03814%) for the tested post-chemical-endpoint history. The earlier dated control records remain in the archive as execution snapshots. The current release records the completed and closed source-fed q/angle/mode collision operator and metric-source evolution in Test 7.

The embedded 17-test package uses solver source SHA-256 **312e5871b95ebebf9599755b8548fcb57c927c359e845105f2fd1b9db6f30d6a** and test source SHA-256 **4f3f9b9c8a71bcb815421baf708f9ed9947b20828046ca17be8032219c75e410**. Maintained notebooks are [Test 7 source-integrity/control](../A31_MCMC/colab/DQG13_A31_Test_7.ipynb), [Test 7 Run All with embedded solver package](../A31_MCMC/colab/DQG13_A31_Test7_Run_All.ipynb) and [Einstein–Boltzmann hierarchy diagnostics](../A31_MCMC/colab/DQG13_A31_Einstein_Boltzmann_Hierarchy_Results.ipynb).

The separately saved hierarchy diagnostics record three layers: amplitude-connected mean pair-resolved coverage 0.423291 with maximum conservation residual \(2.716\times10^{-8}\); full-history optical-depth coverage 0.059916 with maximum residual \(2.746\times10^{-19}\); and velocity-domain occupation fraction 0.069125, domain-restricted coverage 0.866768 and maximum residual \(1.805\times10^{-10}\). These remain diagnostic output layers with their own recorded conventions.

The Test 8 engine covers all 21 unordered pairs in 39 spin-coupled \(L=0\) channels and ten conserved \(J^{PC}\) blocks. Ten numerical unitarity controls passed with maximum residual \(6.676124522959109\times10^{-16}\); the free radial propagator passed with maximum \(|S-I|=1.1334983971081962\times10^{-11}\) and zero recorded unitarity residual.

The 65-point single-channel \(0^{++}\) scalar lattice benchmark has maximum S-matrix unitarity residual \(4.440892098500626\times10^{-16}\). The A42 published-potential reproduction recorded **11/11 checks passed** for the \(0^{++}\) Yukawa and two-Gaussian fitted potentials. See the [machine-readable Test 8 result](../A31_MCMC/source_archive/DQG13_A31_COUPLED_CHANNEL_TEST8_RESULT_2026-12-21.json) and [upload manifest](../A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json).

## 7. 21 December A31 input integration and provenance

The 21 December integration pass recorded the supplied R3 arrays, R26 candidate grids, A42 lattice anchor and diagnostic notebooks by source identity, file size, shape and checksum.

The two R26 differential grids have shape \((21,64,48)\) and are identified in their metadata as spin-averaged Born-level scalar-Yukawa inputs. Their array identities and data classification are retained alongside the channel-resolved physical NBS and multiparticle input records. The two viscosity definitions in the source records are kept distinct and have the exact relation \(\sigma_{V,\ell=2}=\tfrac32\sigma_{V,\sin^2\theta}\).

The supplied collision_matrices688.npz is catalogued as the Apex 6.89 post-chemistry elastic-mixture reference. Its 72×72 and 120×120 arrays retain that source identity; the archive is not re-labelled as the R27 canonical collision archive.

The two uploaded four-cell Einstein–Boltzmann diagnostic notebooks were byte-identical. One canonical copy is retained in the repository with the saved output layers indexed above. See the [A31 upload manifest](../A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json), [supplied-input audit](../A31_MCMC/source_archive/DQG13_A31_SUPPLIED_INPUT_INTEGRATION_AUDIT_2026-12-21.json) and [Test 7 physical execution-status record](../A31_MCMC/source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md).

## 8. SPARC-175 matched-nuisance population result

The 20 December 2026 DQG 1.3.1 King–Michie calculation covers **175 galaxies and 3,391 measured radii**. The abundance \\(\\Omega_Dh^2=0.1149967320\\) is the output of the DQG production and A44 population evolution; it is not a separately selected density parameter and does not add a fifth global input.

### Improvement within the same DQG theory

| Metric | Prior DQG matched-nuisance result | Current DQG 1.3.1 |
|---|---:|---:|
| Data χ² | 10,196.50 | **8,983.7487** |
| Nominal reduced data statistic | 4.0527 | **3.5706474** |
| Pooled RMS (km/s) | 11.428 | **10.2767** |
| Median galaxy RMS (km/s) | 3.438 | **3.3600** |
| Mean galaxy RMS (km/s) | 5.633 | **5.0990** |

The current DQG result reduces data \\(\\chi^2\\) by **11.89%**, pooled RMS by **10.07%**, median galaxy RMS by **2.27%** and mean galaxy RMS by **9.48%** relative to the prior DQG matched-nuisance result. The nominal degrees of freedom are 2,516: 3,391 measured radii minus five effective fitted quantities for each of 175 galaxies.

### Current matched-nuisance comparison

| Metric | **DQG 1.3.1** | NFW flat-halo-prior | Simple MOND fixed-\\(a_0\\) |
|---|---:|---:|---:|
| Data \\(\\chi^2\\) | **8,983.75** | 10,823.70 | 14,960.56 |
| Nominal reduced data statistic | **3.571** | 4.302 | 5.220 |
| Median galaxy RMS (km/s) | **3.360** | 4.573 | 6.291 |
| Mean galaxy RMS (km/s) | **5.099** | 5.980 | 7.902 |
| Pooled RMS (km/s) | 10.277 | **9.530** | 11.355 |

DQG leads NFW on **three of the four aggregate measures**: total data \\(\\chi^2\\), median galaxy RMS and mean galaxy RMS. Relative to NFW, these are **17.00%**, **26.53%** and **14.73%** lower, respectively. DQG also leads simple MOND on all four displayed measures. NFW leads the single point-weighted pooled RMS measure. Pooled RMS weights all 3,391 measured radii; median and mean galaxy RMS give each of the 175 galaxies equal weight. The scorecard retains all four measures together.

### Parameter-count context

DQG has **four global gravitational/dark-sector inputs**. The standard spatially flat \\(\\Lambda\\)CDM cosmological baseline has six global parameters. The source-derived DQG abundance is an evolution output, not an extra input. This is the global cosmological theory-budget comparison. At the local SPARC catalogue level, DQG and NFW each use five effective fitted coordinates per galaxy under the common nuisance convention; this local fit count is separate from the four-versus-six global-input count.

### Audits and preserved outputs

All **175/175** galaxy states passed the recorded physical-feasibility checks and were included in the full-sample metrics. The maximum absolute saddle residual is \\(4.2353\\times10^{-5}\\), maximum mass-fraction overshoot is \\(1.2534\\times10^{-7}\\), and maximum independent ODE velocity difference is \\(5.3440\\times10^{-5}\\) km/s. The 3,391-row prediction audit independently reproduces the reported \\(\\chi^2\\), pooled RMS and pooled MAE **4.8302565 km/s**.

The complete source/input/output archive SHA-256 is **66ae5bf4471e07a505171d5c577493b754b2296d9fde87c6477aa0d284e2747a**. The full report and machine-readable metrics are [the SPARC-175 execution report](OBSERVATIONAL_VALIDATION/SPARC175/META_THEORY_MATCHED_NUISANCE_2026-12-20.md) and the [SPARC results directory](OBSERVATIONAL_VALIDATION/SPARC175/RESULTS/).

The five-fold photometric prediction, frozen pilot, out-of-fold control comparisons and one-halo projected-density profiles retain their separate scorecards and prediction definitions. The one-halo profiles are forecast products, not a measured galaxy–galaxy lensing likelihood.


## 9. Additional completed quantum, Ward and flow benchmarks

The recorded H.6 numerical suite includes:

- Scalaron two-channel one-loop spectral calculation: 4,402 spectral samples; hidden-channel branching fraction \(1.39279\times10^{-10}\); maximum optical residual \(2.22\times10^{-16}\); maximum S-matrix modulus residual \(6.66\times10^{-16}\).
- Tree-level scalar-gravity vertex benchmark: 4,096 Ward samples; maximum normalised Ward error \(2.14\times10^{-16}\).
- Rank-one matter-bubble dressing: dressed optical residual \(3.30\times10^{-16}\); maximum S-modulus error \(4.44\times10^{-16}\).
- Gluon-pressure identity suite: 4,096 finite-momentum Ward/trace checks with maxima \(1.73\times10^{-16}\) and \(1.48\times10^{-15}\); twenty smooth-stress integral checks with maximum \(4.26\times10^{-16}\).
- Reduced scalar-gravity flow benchmark: 48 trajectories; stable coupling ratio 1.26100145; maximum fixed-point/solver discrepancy below \(8.5\times10^{-12}\).

## 10. Preservation and source map

This documentation restoration does not alter the canonical abundance, accepted chains, original R3 occupation arrays, R27 source records, solver modules, notebooks or saved numerical outputs. The controlling indexes are:

- [R26 A31 state and mass ledger](../A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json).
- [R3 numerical data manifest](../A31_MCMC/source_archive/R3_NUMERICAL_DATA_MANIFEST_2026-12-19.json).
- [R3 execution and archive manifest](../A31_MCMC/source_archive/R3_EXECUTION_ARCHIVE_MANIFEST.json).
- [Production source archive manifest](../A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json).
- [R3 numerical audit](../A31_MCMC/source_archive/R3_NUMERICAL_AUDIT_2026-12-19.md).
- [Test 7 execution record](../A31_MCMC/source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md).
- [Test 7 physical execution-status record](../A31_MCMC/source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md).
- [Test 8 coupled-channel result](../A31_MCMC/source_archive/DQG13_A31_COUPLED_CHANNEL_TEST8_RESULT_2026-12-21.json).
- [Public lattice-source coverage record](PUBLIC_LATTICE_SOURCE_COVERAGE_2026-12-21.md).
- [Reproducibility guide](../REPRODUCIBILITY.md).
- [Peer-review guide](PEER_REVIEW/README.md) and [independent replication checklist](PEER_REVIEW/INDEPENDENT_REPLICATION_CHECKLIST.md).

The recorded publication PDF identity is **Dark_Quantum_Gravity_DQG_1_3_1_Publication_Edition_2026-12-20.pdf**, SHA-256 **47dfd355bf4cfcb75dd9cc027f107d6ed2a0c2b2c63d427a8aad2f076b82e394**.

**Theory status:** the governing mathematical theory is presented as one connected four-dimensional system in the canonical Meta-Theory and its derivation chapters. This evidence register preserves the actual completed calculations and their execution scopes. It keeps software-suite passes, reference-spectrum results, lattice benchmarks and full interacting cosmological calculations correctly distinguished without turning them into separate theories or a future theory-completion checklist.
