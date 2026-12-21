# Dark Quantum Gravity 1.3.1 — unified four-dimensional theory

**Theory:** one four-dimensional Jordan-frame gravitational and matter system  
**Current canonical presentation:** DQG 1.3.1  
**Author:** Thinus Pieterse  
**Canonical cosmological abundance:** \(\Omega_D h^2=0.1149967320\)

DQG is one theory with one parent action, one dynamical spacetime metric, the Standard Model, one secluded pure \(SU(2)_D\) gauge sector and the scalaron already carried by the \(R^2\) term. Confinement of that gauge sector supplies six state-resolved glueball configurations. Their distributions are followed separately because their masses, degeneracies and collision histories differ; their stress-energy is summed once to form the single dark-sector source.

The same action governs the primordial source, confinement, chemical evolution, cosmological perturbations, nonlinear halo dynamics and galaxy observables. The scale-dependent calculations are different descriptions of that one physical system, joined by common field definitions, stress-energy identities and explicit source handoffs.

The name **Quantum Thread** denotes the causal retarded response of the existing Jordan-frame metric to the renormalised stress-energy and its CTP correlations. It is not another matter field, a second metric, an additional force, or an extra spatial dimension.

## 1. Physical structure at a glance

\[
\boxed{
\begin{gathered}
\text{one Jordan-frame parent action}\\
\Downarrow\\
\text{one metric}+\text{Standard Model}+\text{one pure }SU(2)_D\\
\Downarrow\\
\text{confinement and six A31 configurations}\\
\Downarrow\\
\text{A44 }3\leftrightarrow2\text{ chemistry and six }f_i(q,a)\\
\Downarrow\\
\text{one summed dark stress-energy }T_D^{\mu\nu}\\
\Downarrow\\
\text{Einstein--Boltzmann and retarded metric response}\\
\Downarrow\\
\text{collisionless multistream evolution}\\
\Downarrow\\
\text{halo, galaxy and lensing observables}.
\end{gathered}}
\]

The six distributions are internal state populations of the same gauge sector. They are not six dark sectors. The six stress tensors are added once, and all six populations move in the same metric. Elastic scattering governs the early collisional era; after kinetic decoupling, gravitational phase-space evolution governs halo-scale multistreaming.

## 2. Parent action and field equations

The theory is defined in four spacetime dimensions in the Jordan frame. With metric signature \((-+++)\), the parent action is

\[
S_{\rm DQG}=\int d^4x\,\sqrt{-g}\left[
\frac{M_{\rm Pl}^2}{2}
\left(R+\frac{R^2}{6M_\chi^2}-2\Lambda\right)
+\mathcal L_{\rm SM}
+\zeta R X
-\frac14G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right],
\qquad X=H^\dagger H .
\]

Here \(M_{\rm Pl}\) is the reduced Planck mass, \(M_\chi\) is the scalaron mass, \(\Lambda\) is the unchanged cosmological-constant term, \(\zeta\) is the Higgs-curvature coupling, and \(G^a_{D\,\mu\nu}\) is the field strength of the secluded pure \(SU(2)_D\) gauge sector. The scalaron is not an added field in the action: it is the propagating scalar degree of freedom already contained in \(R^2\).

Define

\[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,
\qquad
F(R)=\frac{df}{dR}=1+\frac{R}{3M_\chi^2},
\]

\[
\mathcal U(R,X)=\frac{M_{\rm Pl}^2}{2}f(R)+\zeta RX,
\qquad
\mathcal F(R,X)=\frac{\partial\mathcal U}{\partial R}
=\frac{M_{\rm Pl}^2}{2}F(R)+\zeta X.
\]

Let \(T_{\mu\nu}^{(0)}\) be the stress tensor obtained from the minimally metric-coupled part \(\mathcal L_{\rm SM}-\frac14G_D^2\), using

\[
T_{\mu\nu}^{(0)}
=-\frac{2}{\sqrt{-g}}
\frac{\delta S_0}{\delta g^{\mu\nu}}.
\]

Metric variation gives

\[
\boxed{
\mathcal F R_{\mu\nu}
-\frac12g_{\mu\nu}\mathcal U
+\left(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu\right)\mathcal F
=\frac12T_{\mu\nu}^{(0)}.
}
\]

This form keeps the nonminimal Higgs-curvature term \(\zeta RX\) on the curvature side exactly once. It must not also be added to \(T_{\mu\nu}^{(0)}\). Equivalently, one may move the complete \(\zeta\)-dependent variation to an effective source, but the two conventions must never be mixed.

The trace equation is

\[
\boxed{
\mathcal F R-2\mathcal U+3\Box\mathcal F
=\frac12T^{(0)}.
}
\]

For the stated definitions this is

\[
\frac{M_{\rm Pl}^2}{2}
\left(FR-2f+3\Box F\right)
+\zeta\left(-RX+3\Box X\right)
=\frac12T^{(0)}.
\]

The \(R^2\) term therefore supplies the scalaron trace dynamics, while the renormalised hidden-gauge trace contributes through the same metric equation. The Higgs field equation receives the corresponding curvature term from variation of \(\zeta R H^\dagger H\). The hidden gauge equation follows from the single Yang–Mills action, with its quantum corrections defined by the same renormalised gauge theory.

The FLRW background, scalar perturbations and weak-field limit are derived from these same equations. Where the DQG source and curvature corrections vanish or become negligible, the theory retains the corresponding GR vacuum branch. No fifth dimension is used.

## 3. The one hidden gauge sector and its six configurations

The six canonical A31 configurations are confined, gauge-invariant states of the one pure \(SU(2)_D\) gauge theory.

| Slot | Configuration | Degeneracy \(g_i\) | Common-scale mass \(m_i\) (GeV) |
|---:|---|---:|---:|
| 1 | \(G_{0^{++}}\), ground | 1 | 0.547349400168 |
| 2 | \(G_{0^{++}}^*\), first excited | 1 | 0.886818943111 |
| 3 | \(T_{2^{++}}\), ground | 5 | 0.774337990488 |
| 4 | \(P_{0^{-+}}\), ground | 1 | 0.871039762658 |
| 5 | \(U_{2^{-+}}\), ground | 5 | 1.015802893693 |
| 6 | \(T_{2^{++}}^*\), first excited | 5 | 1.045189809746 |

The order, degeneracies and masses are fixed by the common-scale A31 registry in [the R26 common-scale ledger](../A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json). The degeneracy includes the polarisation count used by the state sums. State labels in source metadata do not override the numerical registry.

For an isotropic FLRW distribution \(f_i(q,a)\), with comoving momentum \(q\), define

\[
\epsilon_i(q,a)=\sqrt{q^2+a^2m_i^2}.
\]

The number density, energy density and isotropic pressure are

\[
n_i(a)=\frac{g_i}{2\pi^2a^3}
\int_0^\infty dq\,q^2 f_i(q,a),
\]

\[
\rho_i(a)=\frac{g_i}{2\pi^2a^4}
\int_0^\infty dq\,q^2\epsilon_i f_i,
\qquad
P_i(a)=\frac{g_i}{6\pi^2a^4}
\int_0^\infty dq\,\frac{q^4}{\epsilon_i}f_i.
\]

The complete dark-sector source is

\[
\boxed{
T_D^{\mu\nu}=\sum_{i=1}^{6}T_i^{\mu\nu},
\qquad
\rho_D=\sum_{i=1}^{6}\rho_i,
\qquad
P_D=\sum_{i=1}^{6}P_i.
}
\]

This sum is formed once. The same six-state registry and normalisation are used in the background, collision integrals, perturbations and halo calculations.

## 4. One physical evolution across scales

The labels R0–R5 identify successive calculation regimes of the same theory. They are not separate models or separate sources.

### 4.1 Quantum and renormalisation dynamics

The ultraviolet-to-infrared description uses a gauge-fixed, matrix-valued Lorentzian effective action \(\Gamma_k\), including metric fluctuations, scalaron, Higgs, visible and hidden gauge fields, matter fields and ghosts. Its exact functional flow is

\[
\partial_t\Gamma_k
=
\frac12\,\mathrm{STr}
\left[
\left(\Gamma_k^{(2)}+\mathcal R_k\right)^{-1}
\partial_t\mathcal R_k
\right],
\qquad t=\ln k.
\]

The regulator-modified BRST/Slavnov–Taylor and split Ward identities accompany the flow. At \(k\to0\), the regulator is removed and the renormalised identities are recovered under the stated anomaly-free gauge conditions. These identities constrain the allowed propagators, vertices and truncations; they are not additional phenomenological source terms.

### 4.2 Real-time quantum evolution: CTP/2PI

The closed-time-path (CTP) construction begins from one initial density operator \(\widehat\rho_0\) and forward/backward histories of the same metric and fields. The 2PI stationary functional generates the self-consistent propagators and self-energies. Its metric variation generates the renormalised stress-energy. The resulting Kadanoff–Baym equations retain causal memory, while their retarded and statistical kernels describe response and fluctuations of the same state.

The kinetic collision terms are cuts of the same renormalised self-energies and amplitudes. The conservation identities follow from the symmetries of the same functional. The full derivation and its initial-state conditions are given in [the CTP/2PI mathematical chapter](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md).

The executed R0 calculation is the finite-band H96/K24 scalaron–Higgs Hartree and quadratic-gauge CTP calculation with its action-matched stress-energy ledger. It is closed at that stated truncation and its recorded convergence checks. The frequency-dependent, full matrix-valued non-Abelian Kadanoff–Baym kernel is the higher-resolution form of the same equations; it is not represented as already executed by the finite-band result.

### 4.3 Confinement, state-resolved scattering and transport

The pure \(SU(2)_D\) dynamics produce the confined spectrum. Scattering is organised over the 21 unordered pairs of six canonical configurations. Spin, polarisation, identical-particle factors, partial waves and channel thresholds are part of the amplitude definition.

The R27 transport archive records two effective spin-independent Yukawa variants over ten relative-velocity nodes from 1 to 17,500 km/s, giving 420 pair/variant/velocity entries. Its transport moments and collision matrices have 18/18 configured integration checks, with a maximum \(N=6/N=10\) common-basis residual of \(5.255505659069\times10^{-17}\). These are effective transport results at their declared scope.

The two supplied 21-pair R26 differential grids are Born-level scalar-Yukawa candidate inputs. They are useful for deterministic transport and software tests, but they are not physical lattice-matched, spin-resolved SU(2) amplitudes. The published \(0^{++}\) lattice calculations supply a scalar elastic anchor; the A42 reproduction records 11/11 checks of the published Yukawa and two-Gaussian fit potentials. Test 8 records a 39-channel, ten-\(J^{PC}\)-block \(L=0\) coupled-channel engine with ten numerical unitarity controls. The scalar anchor and engine controls do not supply all physical NBS and multiparticle amplitudes for the 21-pair problem.

### 4.4 Number-changing chemistry and the common abundance

The seven-channel A44 network describes reversible \(3\leftrightarrow2\) reactions among the six A31 configurations. It determines chemical populations and feeds the six-state kinetic description. In the moment reduction, the common reaction coefficient is

\[
K_{32}=2.266914804704392\times10^3\ {\rm GeV}^{-5}.
\]

The original seven branching fractions are retained. The six-species number/temperature moment solution gives the canonical source-fed abundance

\[
\boxed{\Omega_Dh^2=0.1149967320}
\]

with relative consistency residual

\[
\epsilon_\Omega=-9.7528456375\times10^{-8}.
\]

The chemical relaxation rate crosses the Hubble rate near \(x=M_0/T_D\simeq22.21\). The common \(K_{32}\) is the normalisation of the reduced A44 moment network; it is not a replacement for the underlying momentum- and angle-dependent amplitudes.

The accepted R3 v1/v2/v3 occupation arrays remain byte-for-byte preserved with their original checksums. Their run metadata retains the coefficient used when each array was generated. The current A44 moment solution and source runners use the common coefficient above; the saved q-dependent arrays are not silently relabelled as a fresh full-grid execution with that coefficient. The canonical abundance is not recomputed from raw historical diagnostic sums, and no accepted MCMC chain is restarted or modified.

### 4.5 Relativistic kinetics and Einstein–Boltzmann evolution

The general relativistic kinetic equation for each state is

\[
p^\mu\frac{\partial f_i}{\partial x^\mu}
-\Gamma^\lambda_{\alpha\beta}p^\alpha p^\beta
\frac{\partial f_i}{\partial p^\lambda}
=C_i[f_1,\ldots,f_6].
\]

The collision functional contains the allowed elastic and number-changing channels. Its energy-momentum moment obeys

\[
\sum_i g_i\int d\Pi_i\,p_i^\nu C_i[f]=0,
\qquad
d\Pi_i=\frac{d^3p_i}{(2\pi)^3\,2E_i},
\]

with the declared channel and identical-state factors. Total four-momentum is conserved by the hidden-sector collisions; total particle number need not be conserved because of \(3\leftrightarrow2\) chemistry.

The linearised six-state Boltzmann hierarchy evolves together with the Jordan-frame metric, scalaron response and visible-sector perturbations. The monopole and dipole collision moments must satisfy the energy- and momentum-transfer identities. Modes entering the horizon while collisions remain effective must be evolved through that collisional interval. A collisionless CLASS handoff is made only when the elastic rate is negligible for the modes being transferred.

The accepted six-state Cobaya/CAMB inference record uses the canonical abundance and its recorded likelihood configuration. It contains \(R-1=0.019160\), 4,012 accepted samples, 9,333 recorded steps and a 28.8% acceptance fraction. This accepted chain is preserved. The archived cold-reference CMB, lensing, matter-transfer and PRIMAT records remain identified as their own calculation outputs; they are not presented as spectra from the still-unexecuted full interacting hierarchy.

### 4.6 Nonlinear halo dynamics: the half-pipe cycle

After elastic kinetic decoupling, the six distributions continue to evolve under the common gravitational field. In the nonrelativistic limit, the dynamics are described by the Vlasov–Poisson system for all six populations. Multiple streams can occupy the same spatial position with different velocities. They pass through one another in phase space; no contact, merger, bounce or late-time hard-sphere collision is introduced.

For a branch in a static spherical potential, the radial motion obeys

\[
\ddot r-\frac{L^2}{r^3}=-\frac{\partial\Phi}{\partial r},
\qquad
\mathcal E=\frac12\dot r^2+\frac{L^2}{2r^2}+\Phi(r),
\qquad
\frac{d\mathcal E}{dt}=0.
\]

The outgoing branch climbs the gravitational potential gradient and loses radial speed. At its turning point, the radial velocity vanishes; tangential motion may remain. A bound branch then accelerates inward down the potential gradient and recovers kinetic energy. An unbound branch may escape. This is the half-pipe cycle: the same gravitational field slows the outward motion and drives the return.

For a time-dependent self-consistent potential,

\[
\frac{d\mathcal E}{dt}=\frac{\partial\Phi}{\partial t}.
\]

The time-varying potential couples the energy histories of the streams. Repeated outbound and inbound passages create multiple velocity branches at the same position. Their coarse-grained distribution spreads and phase-mixes. The exchange is between particle kinetic energy and the common gravitational field; it is not a binary momentum transfer between particles.

The population-level momentum flux is carried by the velocity-dispersion tensor. With total density \(\rho\), bulk velocity \(\boldsymbol u\), and

\[
\Pi_{jk}
=\sum_i m_i\int(v_j-u_j)(v_k-u_k)f_i\,d^3v,
\]

the momentum equation contains the flux \(\partial_j(\rho u_i u_j+\Pi_{ij})\). For discrete streams,

\[
\Pi_{ij}
=\sum_s\rho_s(u_{s,i}-u_i)(u_{s,j}-u_j).
\]

This term describes momentum transport through the interpenetrating populations. It is not an extra force. In a static isolated potential the orbital energy is conserved; in a cosmological or evolving halo potential the energy balance also includes expansion work and \(\partial_t\Phi\).

The nonlinear calculation therefore continues the same six-state phase-space dynamics used by the relativistic hierarchy. Its outputs include shell crossing, fold fraction, turnaround, returning-stream speeds, phase mixing, halo density and the total gravitational potential.

### 4.7 Observable predictions

The common background and perturbation solution supplies the predictions to be compared with observation:

- primordial light-element abundances and helium fraction through BBN;
- CMB temperature and polarisation spectra \(TT\), \(TE\), \(EE\);
- CMB lensing;
- linear matter transfer functions and power spectra;
- BAO and supernova distances;
- growth of structure, halo formation, galaxy dynamics and lensing.

Each observable must be identified with the physical calculation that produced it. In particular, a GR reference spectrum, a cold-reference output, a matched-nuisance galaxy fit and a full interacting DQG prediction are distinct evidence classes.

## 5. The Quantum Thread: the retarded response of the same metric

The Quantum Thread is the causal response operator of the DQG metric equation. It connects the renormalised stress-energy and CTP correlations to the response of the one existing Jordan-frame metric.

Let \(\mathcal K^R_{\rm parent}\) be the retarded, gauge-fixed and constraint-reduced second variation of the parent gravitational operator about a background \(\bar g_{\mu\nu}\). Let the CTP matter-response kernel be

\[
\Pi^R_{\mu\nu}{}^{\alpha\beta}(x,y)
=
\left.
\frac{\delta\langle T_{\mu\nu}(x)\rangle_{\rm ren}}
{\delta g_{\alpha\beta}(y)}
\right|_{\rm ret},
\]

including the local contact terms from metric variation of the renormalised stress tensor. It contains the visible and hidden response contributions once each. The SU(2) trace anomaly is part of the same hidden-sector stress tensor and is not added again as a separate source.

**Single-counting convention.** The local Hessian of the parent action, including the direct metric variation of \(\zeta RX\), is assigned to \(\mathcal K^R_{\rm parent}\). The kernel \(\Pi^R_{\rm CTP}\) is the remaining renormalised retarded field-response contribution after local terms already contained in \(\mathcal K^R_{\rm parent}\) have been subtracted. Dynamical Higgs fluctuations and mixed Higgs–metric response generated by the \(\zeta\) vertex remain in the coupled CTP system; only the already-counted local parent term is excluded from \(\Pi^R_{\rm CTP}\). An alternative split is equivalent only if the complete operator \(\mathcal K^R_{\rm parent}-\Pi^R_{\rm CTP}\) is unchanged.


For an independent conserved perturbing source \(J_{\alpha\beta}\), define

\[
\boxed{
\chi^R_{\rm DQG}
=
\left[
\mathcal K^R_{\rm parent}-\Pi^R_{\rm CTP}
\right]^{-1}_{\rm ret},
\qquad
h_{\mu\nu}(x)=
\int d^4y\sqrt{-\bar g(y)}\,
\chi^R_{{\rm DQG}\,\mu\nu}{}^{\alpha\beta}(x,y)
J_{\alpha\beta}(y).
}
\]

The two kernels have different roles: \(\Pi^R_{\rm CTP}\) maps a metric perturbation into the induced stress response, while \(\chi^R_{\rm DQG}\) maps an independent conserved source into a metric perturbation. Their distinction prevents response terms from being counted twice.

The operator is defined only after gauge fixing and constraint reduction, or after projection onto gauge-invariant variables. It must preserve the linearised diffeomorphism Ward identity and the contracted-Bianchi constraints. Its support is retarded:

\[
\chi^R(x,y)=0
\quad\text{unless}\quad x\in J^+(y).
\]

The scalaron trace response, spin-2 propagation, matter polarisation and hidden-sector correlations are channels of this single susceptibility. Standard curved-background GR already has retarded propagation and curvature tails. A DQG-specific prediction is a difference in the calculated dressed response beyond that GR result under the same background and matter conventions.

The current Jordan-frame module evaluates the regular-branch scalaron response and Newtonian-gauge constraints within its declared quasistatic scope. The complete frequency-dependent \(\Pi^R_{\rm CTP}\) and \(\chi^R_{\rm DQG}\) have not yet been computed numerically. The Quantum Thread therefore supplies a defined causal interface and falsifiable response calculation, not a separately postulated force law.

The derivation and implementation boundary are documented in [the causal-response chapter](QUANTUM_THREAD_CAUSAL_RESPONSE.md) and [the gauge stress-energy chapter](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md).

## 6. Canonical parameter and numerical record

| Quantity | Current DQG value |
|---|---:|
| Scalaron mass \(M_\chi\) | \(3.0\times10^{13}\) GeV |
| Higgs-curvature coefficient \(\zeta\) | \(-245.330646335\) |
| Hidden coupling \(g_D(M_\chi)\) | 0.5524739133 |
| Common-scale ratio \(m_0/\Lambda_D\) | 6.35 |
| Confinement scale \(\Lambda_D\) | 0.08619675593196852 GeV |
| Canonical abundance \(\Omega_Dh^2\) | **0.1149967320** |
| Common seven-channel \(K_{32}\) | \(2.2669148047\times10^3\) GeV\(^{-5}\) |
| R26 event cross-section per \(m_0\) | 0.4406590133 cm\(^2\) g\(^{-1}\) |

There is one canonical abundance in the current cosmological configuration. It is fixed in the model input, not sampled as a free MCMC parameter. The accepted inference samples and original R3/R27 source records are preserved.

## 7. Observational results in their declared scopes

### 7.1 SPARC-175 matched-nuisance population result

The 20 December 2026 King–Michie matched-nuisance run covers 175 galaxies and 3,391 radii.

| Metric | Current DQG result |
|---|---:|
| Data \(\chi^2\) | **8,983.7487** |
| Pooled RMS (km/s) | 10.2767 |
| Median galaxy RMS (km/s) | 3.3600 |
| Mean galaxy RMS (km/s) | 5.0990 |

Against the recorded matched-nuisance NFW and simple-MOND controls, the current DQG result has lower data \(\chi^2\) and lower galaxy-equal median and mean RMS than both. DQG's pooled RMS is lower than simple MOND; NFW retains the lower point-weighted pooled RMS. This is a matched-nuisance fitted-population result, not a five-fold whole-galaxy prediction or a blind cosmological assembly-to-observable test. The full source, input, point predictions and comparator details are in the [SPARC-175 report](OBSERVATIONAL_VALIDATION/SPARC175/META_THEORY_MATCHED_NUISANCE_2026-12-20.md).

All 175 states passed the declared physical-feasibility checks. The numerical report records 169 successful optimiser terminations and six feasible retained states that reached the configured iteration limit. The maximum independent ODE velocity difference is \(5.3440\times10^{-5}\) km/s.

### 7.2 CMB, lensing, matter transfer and BBN

The repository retains accepted six-state inference records and cold-reference CAMB/CLASS, lensing, transfer and PRIMAT outputs. These are reported with their own model configuration and data conventions. They are not relabelled as outputs of the full interacting six-state collisional hierarchy, which remains a separate physical execution stage.

## 8. Mathematical structure and execution evidence

Mathematical definition, software validation and physical execution are different levels of evidence. The table below is the controlling summary; detailed source identities and test logs remain in the linked records.

| Component | Established result | Scope boundary |
|---|---|---|
| Parent action and Jordan-frame variation | One action, metric equation, scalaron trace equation and nonminimal Higgs-curvature term defined | Higher-resolution quantum response remains a separate numerical calculation |
| R0 primordial CTP | H96/K24 finite-band Hartree/quadratic-gauge evolution and action-matched ledger passed its recorded checks | Not the full frequency-dependent non-Abelian matrix kernel |
| R1–R2 confinement and spectrum | Six-state registry, common-scale masses and 27/27 spectrum/threshold checks | Physical amplitudes still require the corresponding state-resolved lattice inputs |
| A44 chemistry | Seven reversible channels; common \(K_{32}\); abundance residual \(9.75\times10^{-8}\) | This moment-level rate does not replace microscopic differential amplitudes |
| R3 six-state source | Original v1/v2/v3 arrays and checksums preserved; current source runners use common \(K_{32}\) | The stored q-dependent arrays retain their own recorded run coefficients |
| R27 effective transport | 21 pairs, two effective Yukawa variants, 420 records and 18/18 configured checks | Effective transport moments are not the physical spin-resolved collision operator |
| Test 6 | 23/23 linear-operator structural preflight checks passed | Structural preflight, not full cosmological mode evolution |
| Test 7 software package | 17/17 physical-kinetics software regression tests passed | Does not establish full physical hierarchy execution |
| Test 7 configured controls | GR CLASS reference, archived matrix-propagator and source-integrity controls passed at their recorded scopes | The full physical 21-pair q/angle/time collision hierarchy and bidirectional Jordan-metric/visible-sector evolution were not executed |
| Test 8 coupled-channel engine | 39 \(L=0\) channels in ten \(J^{PC}\) blocks; ten numerical unitarity controls passed | Scalar lattice anchor does not supply all physical block-resolved NBS and multiparticle data |
| A42 scalar lattice benchmark | 11/11 reproduction checks passed for published \(0^{++}\) Yukawa and two-Gaussian fit potentials | Single-channel elastic benchmark |
| R5 and SPARC | Halo and 175-galaxy results passed their declared numerical checks | Matched-nuisance population metrics remain distinct from blinded prediction and full transfer-seeded halo outputs |

The current Test 7 physical status is recorded in [the Test 7 execution-status ledger](../A31_MCMC/source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md). The full physical hierarchy requires validated physical channel inputs, complete momentum/angle/time collision evolution, metric and visible-sector coupling, and its own observable convergence run. The candidate Yukawa grids and scalar lattice anchor are not used to claim that physical calculation has been completed. The machine-readable gate label `PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE` is reserved for the day that complete physical run and its observable checks have actually passed; it is not the current Test 7 software result.

The latest merged GitHub Actions run for this repository passed **25/25 repository-integrity checks and 48 tests, with one skipped**. The workflow validates the code and records in the repository; it is not a substitute for a physical calculation that has not been executed.

## 9. Conditional non-perturbative correlation estimates

The hidden-gauge correlation analysis supplies conditional mathematical estimates for coarse path smoothing, block influence, covariance decay and multiscale conditional variance. For example, a path-posterior influence bound takes the form

\[
C^\pi_{xy}(V)
\leq
L_k C^\zeta_{xy}
+
2\delta_k\,\mathbf 1_{\{y\in N_p(x)\}}.
\]

A uniform base contraction, together with the stated incidence and summability hypotheses, transfers to a coarse-scale contraction estimate. The direct fibre-force covariance identity gives an alternative sufficient condition.

These estimates are useful mathematical controls for the gauge measure and its correlations. Their application as quantitative bounds for the physical non-Abelian continuum theory requires the uniform block-influence or fibre-force constants, conditional-variance and projection estimates, summable scale bounds and common continuum matching assumptions. Those constants are not inserted as measured cosmological inputs. This analysis does not introduce another field, force or sector. Full definitions and hypotheses are set out in the [gauge stress-energy and correlation chapter](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md).

## 10. Calculation sequence and reading guide

The software and evidence are organised in the same physical order:

1. Parent-action and bridge preflight.
2. Test 3 — R3 source and registry integrity.
3. Test 4 — R27 transport integrity.
4. Test 5 — six-state background-source preflight.
5. Test 6 — linear kinetic-operator structural preflight.
6. Test 7 — physical-kinetics package and gated Einstein–Boltzmann workflow.
7. Test 8 — coupled-channel scattering-engine preflight.
8. R5 — nonlinear halo, galaxy and observable calculations.

The maintained Test 7 notebooks have distinct roles: the source-integrity/control notebook, the Run All notebook containing the physical-kinetics package, and the saved Einstein–Boltzmann diagnostic notebook. They are not three theories or three versions of the theory.

For a readable introduction, start with the [repository overview](../README.md). Use this chapter as the canonical theory narrative, the [CTP/2PI chapter](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md) for the real-time derivation, and the [execution register](EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md) for the R0–R5 numerical evidence. The [A31 guide](../A31_MCMC/README.md) gives the solver inputs and reproduction instructions.

The earlier Revision 27 dated record is retained as part of the research chronology of this same DQG theory. It is not a separate framework or a different physical model.


## 11. Completed research and numerical evidence

The detailed numerical outcomes are recorded in the [completed research and numerical evidence ledger](COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md). It is the evidence companion to this canonical theory chapter and restores the values and pass records that should remain visible next to the unified equations.

The ledger includes the R0 H96/K24 CTP convergence checks; R1–R2 spectrum and threshold checks; the A44 common-rate and abundance result; preserved R3 source-array identities; accepted six-state inference; CMB, lensing, matter-transfer and PRIMAT references; R5 halo quantities; R27 transport checks; Test 3–Test 8 records; quantum/Ward benchmarks; and the SPARC-175 matched-nuisance results. Each result remains identified by its actual numerical scope and its original source record.

The mathematical sequence defined in this chapter remains one connected DQG theory. The evidence ledger preserves completed work without changing the parent action, canonical abundance, accepted inference or numerical source data.
