# Dark Quantum Gravity 1.3.1 — unified four-dimensional meta-theory

**Governing framework:** Dark Quantum Gravity 1.3.1 publication edition — one continuous four-dimensional theory  
**Publication lineage:** DQG 1.3 Revision 27 is retained unchanged as the preceding publication. DQG 1.3.1 is the current publication edition of the same theory.  
**Purpose:** a single, readable map of the ontology, parent action, physical chain, numerical components, observables and evidence status.

## 1. The central idea

**Technical source-and-response chapter:** [Gauge-invariant stress-energy and the Quantum Thread](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md) — the renormalised SU(2) trace, A31 composite-state stress-energy, finite-momentum gravitational form factors, causal metric susceptibility and non-perturbative correlation-control structure.

DQG 1.3 is one four-dimensional theory with one parent action and one dynamical Jordan-frame metric. The Standard Model and one secluded pure \(SU(2)_D\) gauge sector participate in the same gravitational system. The curvature-squared term supplies the scalaron degree of freedom. The hidden gauge sector confines and produces six state-resolved glueball configurations. Their phase-space populations are tracked separately, but their stress-energy is summed once into one dark-sector source.

The DQG Quantum Thread describes the causal, reciprocal response of this same metric to the complete renormalised stress-energy. It is not an additional matter field, second metric or separate force.

The organising structure is:

**One parent action → one metric → one hidden gauge sector → six state-resolved populations → one summed dark-sector stress-energy → one cosmological and gravitational evolution.**

## 2. Parent action and gravitational sector

The Revision 27 parent action is written in the Jordan frame:

\[
S_{\rm DQG}=\int d^4x\,\sqrt{-g}\left\{
\frac{M_{\rm Pl}^2}{2}
\left[R+\frac{R^2}{6M_\chi^2}-2\Lambda\right]
+\mathcal L_{\rm SM}
+\zeta R X
-\frac14 G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right\},
\qquad X=H^\dagger H .
\]

Here \(M_\chi\) is the scalaron mass, \(\zeta\) is the Higgs-curvature coefficient, \(X\) is the Higgs bilinear, and \(G^a_{D\,\mu\nu}\) is the field strength of the secluded pure \(SU(2)_D\) sector. The cosmological constant \(\Lambda\) remains the dark-energy term. The construction uses four spacetime dimensions.

For the \(f(R)\) part,

\[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,
\qquad
F(R)=\frac{df}{dR}=1+\frac{R}{3M_\chi^2}.
\]

Metric variation gives the Jordan-frame \(f(R)\) operator together with the Higgs-curvature variation. The \(\zeta R X\) contribution is included exactly once: it can be written explicitly on the source side or incorporated into an effective gravitational tensor, but it is not counted in both places. The scalaron is the propagating degree of freedom already carried by the \(R^2\) term.

The FLRW background, scalar perturbations and weak-field limits are all obtained from this same action. The GR vacuum branch is retained where the DQG source terms vanish or become negligible.

## 3. One hidden sector and its six canonical configurations

The six A31 configurations are confined, gauge-invariant states of one pure \(SU(2)_D\) sector. They are state-resolved populations, not six independent gauge theories.

| Slot | Canonical configuration | Degeneracy | R26 common-scale mass (GeV) |
|---:|---|---:|---:|
| 1 | \(G_{0^{++}}\), ground | 1 | 0.547349400168 |
| 2 | \(G_{0^{++}}^*\), first excited | 1 | 0.886818943111 |
| 3 | \(T_{2^{++}}\), ground | 5 | 0.774337990488 |
| 4 | \(P_{0^{-+}}\), ground | 1 | 0.871039762658 |
| 5 | \(U_{2^{-+}}\), ground | 5 | 1.015802893693 |
| 6 | \(T_{2^{++}}^*\), first excited | 5 | 1.045189809746 |

The order is controlled by the R26 common-scale A31 ledger. For the selected R3 v2 input, the numerical mass vector and degeneracy vector establish the six occupation-array slots in this order. Descriptive labels stored in R3 metadata are retained as source labels; they do not reorder the six distributions. Structured metadata records are checked against the numerical mass and degeneracy ledger whenever those fields are present.

The dark-sector stress-energy is formed by summing the six contributions once:

\[
T_D^{\mu\nu}=\sum_{i=1}^{6}T_i^{\mu\nu},
\qquad
\rho_D=\sum_{i=1}^{6}\rho_i,
\qquad
P_D=\sum_{i=1}^{6}P_i .
\]

This is the single dark-sector source for the common metric.

## 4. The physical calculation chain

Each stage supplies the quantities used by the next stage. The framework remains one coupled calculation.

### 4.1 Quantum and renormalisation layer

The ultraviolet gravity–matter description uses the matrix-valued Lorentzian functional-renormalisation-group (FRG) and BRST structure. The BRST identities track gauge consistency; the matrix-valued flow tracks coupled gravitational and matter sectors. Non-Abelian propagators and vertices provide the interface to the secluded gauge sector.

The real-time sector uses the closed-time-path (CTP) / two-particle-irreducible (2PI) formulation. Its Kadanoff–Baym equations carry causal, time- and frequency-dependent correlation functions. Self-energies and collision terms are derived from the same vertices and amplitudes used by the scattering calculation. The contour construction, unitarity identities, Keldysh response/noise kernels, 2PI stationarity equations, matrix statistical/spectral equations, initial-state terms and stress-energy Ward identity are derived in [the CTP/2PI and R0–R5 mathematical closure chapter](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md). The executed R0 result is the finite-band H96/K24 Hartree/quadratic-gauge CTP calculation; the full frequency-dependent non-Abelian matrix kernel remains a separate higher-resolution execution.

### 4.1.1 CTP derivation and execution scope

The CTP functional is defined by the common initial density operator and the forward/backward metric histories. The 2PI stationarity equations generate the self-consistent propagators, while metric variation of the same on-shell functional generates the renormalised stress-energy. The retarded kernel and statistical noise kernel are therefore fixed by the same state and action. The complete derivation, including the KB memory integrals and the conservation identities passed to the kinetic theory, is given in the [CTP/2PI mathematical chapter](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md).

R0 is closed at its executed finite-band Hartree/quadratic-gauge truncation and action-matched ledger. That numerical result is not renamed as the full matrix-valued non-Abelian CTP/2PI evolution. The latter requires the physical initial-state correlations, frequency-dependent gauge/ghost/scalaron self-energies, vertex functions, modified gauge identities and the corresponding executed memory-kernel solution.

### 4.2 Confinement, amplitudes, scattering and lattice matching

The pure \(SU(2)_D\) gauge dynamics generate the confined spectrum. The six A31 configurations are represented with state-specific masses, degeneracies and phase-space populations. Pairwise scattering is organised over all 21 unordered pairs.

The amplitude and scattering layer includes channel amplitudes, partial waves, spin averages, propagator and vertex factors, screening prescriptions and transport integrals. The effective Yukawa transport moments are a distinct numerical product: they encode integrated transport information and are not angle-resolved amplitudes. Lattice evidence supplies nonperturbative matching data and uncertainties; it is not replaced by a hand-chosen fit.

### 4.3 Number-changing chemistry and elastic transport

The A44 network describes the number-changing \(3\leftrightarrow2\) chemistry that establishes the species populations and the stored R3 source. The R3 v1/v2/v3 execution records, source programs, occupation arrays and associated validation records remain part of the DQG research evidence under their recorded meanings.


The common seven-channel A44 moment-network coefficient used by the six-state R3 source runners is \\(K_{32}=2.2669148047\\times10^3\\,\\mathrm{GeV}^{-5}\\), with the existing channel branching fractions preserved. The number/temperature moment solution agrees with the one canonical source-fed abundance \\(0.1149967320\\) to a relative consistency residual of \\(9.8\\times10^{-8}\\). The chemical relaxation eigenvalue crosses \\(\\Gamma_{\\rm chem}/H=1\\) near \\(x=M_0/T_D=22.21\\). The calculation changes the shared reaction coefficient; it does not rescale the final species densities or change the cosmological abundance. Its reproducible implementation and numerical record are \\`A31_MCMC/src/dqg_a44_abundance_rate_solution.py\\` and \\`A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json\\`. The preserved R3 occupation arrays and their hash manifests remain available in the source archive; the common coefficient and canonical state registry are used by the R3 source runners.

The R27 A31 transport record contains 21 unordered pairs, two effective Yukawa potential variants, ten relative-velocity nodes from 1 to 17,500 km/s, and 420 pair/variant/velocity entries. The transport archive stores momentum-transfer and viscosity moments and its closure record. The collision matrices and invariants remain attached to their own R27 source identity.

Chemical freeze-out and elastic kinetic decoupling are distinct physical events. The R3 \(x=M_0/T_D=150\) marker is the A44 chemical-network endpoint. It is not automatically the elastic kinetic-decoupling time. The R27 elastic rate determines that boundary.

The R27 21-pair amplitudes describe the microscopic interaction history in the early kinetic era and determine when the elastic collision term becomes negligible. They are not applied as hard-sphere impacts in the late nonlinear halo stream cycle. After kinetic decoupling, the six phase-space distributions evolve collisionlessly under the common gravitational field. Halo-scale multistreaming then arises from gravitational sheet folding, turnaround and phase mixing: streams cross in position space while retaining their distinct velocities, and no binary momentum-transfer or bounce term is introduced into that late-time transport.

### 4.4 Background and perturbation evolution

The six stored distributions \(f_i(q,a)\) determine the state-resolved background moments. One common normalisation connects their summed density to the DQG 1.2-derived abundance. The occupation arrays themselves are not rescaled or reordered.

For perturbations, the six momentum-dependent Boltzmann equations are coupled to the metric and visible-sector perturbations. During the collisional era, the linearised collision operator evolves with the monopole, dipole and higher angular moments. Its energy and momentum exchange sums must conserve the total dark-sector quantities, and its dissipative part must have the correct sign in the distribution-weighted inner product.

During nonlinear structure formation, multistreaming means that several momentum populations occupy the same spatial region with different bulk velocities. Their trajectories interpenetrate without physical contact, merger or a bounce. All six species source one common gravitational potential, and every stream responds to that field. Multistreaming does not weaken gravity; it removes the single-velocity description of the local population.

An incoming branch carries coherent momentum and kinetic energy. Its orbit is analogous to a skateboarder travelling up a half-pipe. As the branch moves outward against the gravitational restoring acceleration, its radial speed decreases while its gravitational potential energy rises. At apocentre or turnaround, its radial velocity reaches zero; it then accelerates inward down the potential gradient and recovers kinetic energy. For a local static potential, the specific orbital energy is

\\[
\\mathcal E=\\frac12|\\boldsymbol u|^2+\\Phi,
\\qquad
\\frac{d\\mathcal E}{dt}=0.
\\]

At the turning point only the radial velocity is zero; tangential motion can remain. The orbit returns only when it is bound, so the calculation allows unbound branches to escape. In the self-consistent case the potential changes as the six-species density evolves, and

\\[
\\frac{d\\mathcal E}{dt}=\\frac{\\partial\\Phi}{\\partial t}.
\\]

This time-dependent common potential couples the energy histories of different orbital populations. Repeated outbound and inbound passages, with different orbital energies and phases, create multiple velocity branches at the same position. Their coarse-grained distribution spreads and phase-mixes without any particle contact, merger or bounce. The kinetic and gravitational energy exchange is collective; it is not a microscopic transfer from one particle to another.

The kinetic and gravitational potential energies exchange through the common time-dependent field. In a static isolated system their sum is conserved; in the cosmological case the corresponding energy balance includes expansion work. The total six-state stress-energy, including the resulting velocity dispersion and anisotropic stress, feeds back into the same metric.

The population-level momentum transport is carried by the multistream velocity-dispersion tensor, not by a collision force. With total density \(\\rho=\\sum_i m_i\\int f_i d^3v\), bulk velocity \(\\rho\\boldsymbol u=\\sum_i m_i\\int\\boldsymbol v f_i d^3v\), and

\\[
\\Pi_{jk}=\\sum_i m_i\\int(v_j-u_j)(v_k-u_k)f_i\\,d^3v,
\\]

the coarse-grained momentum equation contains \(\\partial_j(\\rho u_i u_j+\\Pi_{ij})\), while the gravitational work term is \(-\\rho\\boldsymbol u\\cdot\\nabla\\Phi\). For several cold streams at one position, \(\\Pi_{ij}=\\sum_s\\rho_s(u_{s,i}-u_i)(u_{s,j}-u_j)\). This stress carries momentum flux between regions as the streams fold and phase-mix; it does not require particle contact or binary momentum exchange.

The linear Einstein-Boltzmann description evolves the species momentum distributions and metric perturbations while perturbations remain in the linear regime. As structure becomes nonlinear and multiple velocity branches form at the same position, the description must retain the full phase-space flow rather than collapsing the population to a single bulk velocity or a local fluid closure. The collisionless CLASS handoff and the nonlinear multistream calculation must therefore be connected through their common six-state stress-energy and phase-space moments. In the plane-symmetric phase-space-sheet calculation, the Lagrangian coordinate is retained for every stream so that shell crossing is identified when the Eulerian ordering of neighbouring sheet elements reverses. The resulting fold fraction, outbound kinetic-energy history, turnaround fraction and returning-stream speed provide direct diagnostics of the half-pipe cycle.
### 4.5 Metric response and the Quantum Thread

Let \(K^R\) be the gauge- and constraint-reduced retarded linear metric operator. On the physical subspace where the retarded inverse exists, the Quantum Thread susceptibility is

\[
\chi^R=(K^R)^{-1},
\qquad
h_{\mu\nu}(x)=
\int d^4y\,\sqrt{-g(y)}\,
\chi^R_{\mu\nu}{}^{\alpha\beta}(x,y)\,
\delta\langle T_{\alpha\beta}(y)\rangle_{\rm ret}.
\]

The complete renormalised stress-energy is the source. CTP/2PI dynamics supplies its causal history; the action-derived stress tensor feeds it back into the same metric. Spin-2 response, scalaron trace response, matrix mixing and matter polarisation are channels of this one response structure.

### 4.6 Gauge trace, composite-state stress-energy and correlation control

The trace anomaly is the renormalised trace of the same pure \(SU(2)_D\) stress tensor obtained from the parent action:

\[
T^\mu{}_{\mu,D}
=
\frac{\beta_D(g_D)}{2g_D}
\left[G_D^{a\rho\sigma}G^a_{D\rho\sigma}\right]_R.
\]

It supplies the gauge-invariant quantum trace channel of the existing scalaron equation. It is not a second fluid or an independently added source.

The A31 configurations are composite gauge-invariant states. Their finite-momentum stress-tensor matrix elements are described by the form factors appropriate to their spin. For a spin-zero configuration,

\[
\langle p'|T_D^{\mu\nu}|p\rangle
=
2P^\mu P^\nu A_0(q^2)
+
\frac12(q^\mu q^\nu-\eta^{\mu\nu}q^2)D_0(q^2),
\qquad A_0(0)=1.
\]

The spin-two configurations require their own conserved-tensor decomposition. The state-resolved contributions are summed once, \(T_D^{\mu\nu}=\sum_{i=1}^{6}T_i^{\mu\nu}\), and the registry degeneracies and polarisation sums are counted consistently. The decomposition and normalisation are defined; numerical finite-momentum form factors remain inputs to be obtained from the corresponding gauge-invariant bound-state matrix elements.

The non-perturbative correlation layer links path-product smoothing to posterior block-influence control, finite-range covariance decay and multiscale conditional-variance estimates. Its central transfer estimate has the form

\[
C^\pi_{xy}(V)
\leq
L_k C^\zeta_{xy}
+
2\delta_k\,\mathbf 1_{\{y\in N_p(x)\}}.
\]

This yields uniform posterior contraction at sufficiently coarse scales when the base off-path block-contraction bound is uniform. A direct fibre-force covariance formulation provides an alternative route. The split and multiscale composition criteria are stated quantitatively in [the integrated source-and-response chapter](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md). These are conditional implications: their use as physical SU(2)D bounds requires the corresponding uniform non-Abelian estimates and continuum matching.

### 4.7 Observable predictions

The background and perturbation solution feeds the standard cosmological observables:

- primordial light-element abundances through the BBN calculation and helium fraction;
- CMB temperature and polarisation spectra \(TT\), \(TE\), \(EE\);
- CMB lensing;
- linear matter power and transfer functions;
- BAO and supernova distance observables;
- structure growth, halo formation, galaxy dynamics and lensing.

For galaxy-scale comparisons, the halo calculation and baryonic model must be connected to the same cosmological solution. A background calculation or an isolated halo run alone does not complete the whole prediction chain.

## 5. The canonical numerical record

| Quantity | Value |
|---|---:|
| Scalaron mass \(M_\chi\) | \(3.0\times10^{13}\) GeV |
| Higgs-curvature coefficient \(\zeta\) | \(-245.330646335\) |
| Hidden coupling \(g_D(M_\chi)\) | 0.5524739133 |
| \(m_0/\Lambda_D\) | 6.35 |
| \(\Lambda_D\) | 0.08619675593196852 GeV |
| DQG 1.2-derived abundance \(\Omega_Dh^2\) | **0.1149967320** |
| Common A44 seven-channel coefficient \\(K_{32}\\) | 2.2669148047 × 10³ GeV⁻⁵ |
| R26 event cross-section per \(m_0\) | 0.4406590133 cm²/g |

There is one canonical abundance throughout DQG 1.3. It is a fixed cosmological input, not a sampled MCMC parameter. The original occupation arrays and accepted inference chains remain unchanged.

## 6. What each validation stage establishes

| Stage | What it checks | Evidence status |
|---|---|---|
| Bridge preflight | DQG 1.2-derived abundance, six-state order, common-scale masses and background quantities | Recorded pass |
| Test 3 | R3 execution-source and registry integrity | Recorded 5 checks passed |
| Test 4 | R27 transport inputs, pair coverage and recorded matrix metadata | Recorded 9 checks passed |
| Test 5 | R3 background moments and one aggregate six-state background source | Recorded background preflight pass |
| Test 6 | Common-scale conservation and structural collision/streaming identities at \(N=6\) and \(N=10\) | Recorded 23 checks passed; structural operator preflight |
| Test 7 | GR Einstein–Boltzmann engine control, R27 matrix propagation and six-state physical hierarchy handoff | **GR/CLASS control and matrix propagation PASS; full interacting DQG hierarchy pending** |

The supplied Test 7 run established the GR/CLASS reference control and archived R27 matrix-propagation control. The six-species CLASS startup stopped on a per-species quadrature-list configuration error. The maintained source now supplies the quadrature entries for all six species, and repository regression tests check the input vectors. A new Drive-backed physical Test 7 run is still required to verify the corrected runtime path.

The 20 December execution confirms that the GR Einstein–Boltzmann engine control and R27 archived-matrix propagator passed. The six-state CLASS run was stopped by the unsupported `P_k_ini_type` input, and the physical q/angle/mode collision operator plus Jordan-frame metric-source projection were not executed. The run therefore records the engine-control result separately from the full interacting DQG hierarchy. The machine-readable full-pass status is `PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE`. This status is reserved for an actual run that evolves the physical six-state collision operator through horizon entry and elastic kinetic decoupling, connects it to the metric and visible-sector hierarchy, verifies the conservation identities, and completes TT/TE/EE, lensing and linear matter-transfer convergence checks.

The supplied kinetic report found event-weighted R27 velocity-domain coverage of about 10.04% for the tested post-chemical-endpoint history. Endpoint-held values are diagnostic only and do not count as measured input. The physical collisional operator and its metric-source projection have not yet been demonstrated in mode-time evolution. These are the specific Test 7 closure tasks; they do not alter the accepted MCMC, R3, R27 or Test 6 records.

## 7. Unified hidden-sector correlations and geometric response

The hidden SU(2)D sector, its six A31 configurations and the common metric are connected through one renormalised stress-energy source. The gauge trace anomaly specifies the quantum trace channel; composite-state stress-tensor form factors specify the finite-momentum response of the confined states; and the retarded Quantum Thread susceptibility maps the complete source into the response of the same Jordan-frame metric.

The non-perturbative correlation analysis supplies explicit mathematical relations between path smoothing, posterior block influence, force-covariance decay and multiscale conditional-variance control. The posterior stability bound is derived under a uniform off-path block-contraction hypothesis. The direct fibre-force criterion is an alternative sufficient condition. The H2 split inequality and summable multiscale-loss criterion give quantitative composition rules.

The remaining physical inputs for this correlation route are the uniform non-Abelian block-influence or fibre-force bounds, uniform conditional-variance and projection estimates, summable scale constants, and matching of the same renormalised gauge operators and Wilson sequence. The derived implications and their assumptions are collected in [the integrated gauge stress-energy and Quantum Thread chapter](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md).

## 8. Current operating sequence

Use this sequence when running the software:

1. Bridge preflight.
2. Test 3 — R3 source and registry integrity.
3. Test 4 — R27 transport integrity.
4. Test 5 — six-state background source.
5. Test 6 — perturbation-operator structural preflight.
6. **Test 7 — the single active notebook** at A31_MCMC/colab/DQG13_A31_Test_7.ipynb.

Test 7 does not start MCMC. Accepted chains are maintained separately. The source archives, notebooks, validation records, scattering and transport calculations, lattice evidence, CMB/BBN interfaces and solver components remain part of the DQG 1.3 research record.

## 9. Reading guide

- Start with the repository README for the framework overview and publication structure.
- Read this document for the integrated physical chain and shared notation.
- Read A31_MCMC/README.md for the numerical solver and validation order.
- Read A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json for exact six-state identities.
- Read DQG_1_3/audits/2026-12-19_Test_7_Kinetic_Hierarchy_Closure.md for the linearised kinetic equation and handoff conditions.
- Read the Version 9.0 Quantum Thread manuscript for the detailed pure-gauge derivations and conditional spectral-gap proof programme.


## 8. Current meta-theory SPARC result

The 20 December 2026 full-population King–Michie matched-nuisance run evaluates the current DQG 1.3.1 meta-theory on 175 galaxies and 3,391 radii using the Revision 27 Chapter 9 data statistic, nuisance priors and five-effective-parameter budget per galaxy. It uses the single canonical abundance \\(\\Omega_D h^2=0.1149967320\\).

| Metric | Revision 27 DQG | Current meta-theory |
|---|---:|---:|
| Data chi-square | 10,196.50 | **8,983.75** |
| Pooled RMS (km/s) | 11.428 | **10.277** |
| Median galaxy RMS (km/s) | 3.438 | **3.360** |
| Mean galaxy RMS (km/s) | 5.633 | **5.099** |
| Nominal reduced data statistic | 4.053 | **3.571** |

Against the recorded Revision 27 matched-nuisance controls, current DQG has lower data chi-square and lower mean and median galaxy RMS than the NFW flat-halo-prior and simple-MOND fits. Its pooled RMS is lower than simple MOND; NFW has the lower point-weighted pooled RMS. The comparison and its precise scope are documented in [the SPARC execution report](OBSERVATIONAL_VALIDATION/SPARC175/META_THEORY_MATCHED_NUISANCE_2026-12-20.md) and machine-readable results.

All 175 galaxy states pass the declared physical checks. SLSQP terminated successfully for 169; six retained physically feasible solutions after reaching the configured iteration limit. The maximum saddle residual is \\(4.2353\\times10^{-5}\\), maximum mass-fraction overshoot is \\(1.2534\\times10^{-7}\\), and maximum independent ODE velocity difference is \\(5.3440\\times10^{-5}\\;\\mathrm{km/s}\\). The canonical abundance and accepted MCMC chains were not changed. The matched-nuisance fitted-population result remains distinct from the five-fold whole-galaxy prediction and the blind cosmological assembly-to-observable calculation.


## 21 December 2026 — integrated A31 and gravitational-response update

The causal gravitational-field and Quantum Thread formulation is now presented in the dedicated [Causal gravitational response chapter](QUANTUM_THREAD_CAUSAL_RESPONSE.md). It distinguishes the shared GR foundation from the DQG proposal: the dressed retarded susceptibility is formed from the gauge- and constraint-reduced parent operator and the renormalised CTP matter-response kernel. The metric-response susceptibility and the stress-energy response kernel are kept as distinct objects. Gauge fixing, the linearised Ward identity, retarded support, curvature tails, and the linear-response domain are stated explicitly.

The uploaded numerical inputs and their executable integration are recorded in the [21 December A31 input integration report](DQG_1_3_1_A31_INPUT_INTEGRATION_2026-12-21.md). The common R3-to-R26 mass-scale mapping and six-state degeneracies have been checked. The three supplied R3 occupation arrays are preserved as their own historical run outputs. Their recorded generation coefficient predates the current A44 common-rate solution; the current q-dependent production has not been re-executed with the current \(K_{32}\), and the old arrays are not silently presented as that new output.

The two supplied 21-pair differential amplitude files have been integrated into a 192-node transport table over their common measured domain. This result is identified as a spin-averaged Born-level scalar-Yukawa transport calculation, not physical lattice-matched SU(2) scattering. Both viscosity conventions are retained explicitly: the R27 Test 2 \(1-\cos^2\theta\) convention and the \(1-P_2(\cos\theta)\) convention used by the amplitude-reader implementation. The factor between them is recorded as \(3/2\).

The supplied collision matrix archive is identified as the Apex 6.89 elastic-mixture reference and is not substituted for the R27 canonical collision archive. Test 7's configured software/control PASS and Test 8's 39-channel/10-block scattering-engine PASS are carried forward at their actual scopes. The physical NBS and multiparticle amplitudes, full q/angle/mode collision-plus-metric hierarchy, source-selected transfer output and physical transfer-seeded live-baryon halo evolution remain separately identified numerical inputs/outputs; none is fabricated from the supplied Born-level tables.

The DQG 1.2-derived abundance remains \(\Omega_D h^2=0.1149967320\). The accepted inference record and all original R3 source arrays remain unchanged.


The controlling execution record for this update is the [Consolidated DQG 1.3.1 execution status](DQG_1_3_1_EXECUTION_STATUS_2026-12-21.md), with the external source review in [Public SU(2) lattice/NBS input coverage](PUBLIC_LATTICE_SOURCE_COVERAGE_2026-12-21.md).
