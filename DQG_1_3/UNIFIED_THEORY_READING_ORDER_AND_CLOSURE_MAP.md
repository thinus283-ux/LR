# DQG 1.3.1 — Unified theory reading order and closure map

**Canonical theory:** Dark Quantum Gravity 1.3.1  
**Geometry:** four-dimensional General Relativity, one Jordan-frame metric  
**Matter content:** Standard Model plus one confined pure \(SU(2)_D\) dark-matter sector  
**Stable dark-matter identity:** \(D\equiv G_{0^{++}}\)  
**Global gravitational/dark-sector inputs:** \(M_\chi,\zeta,g_D(M_\chi),\Lambda_D\)  
**Calculated abundance:** \(\Omega_Dh^2=0.1149967320\)  
**Controlling release record:** [25 December 2026 current release closure](CURRENT_RELEASE_CLOSURE_2026-12-25.md)

This document gives the single start-to-finish route through the DQG equations and their completed numerical outputs. It is an index and connective derivation guide: the full mathematical chapters, notebooks, source archives, checksums and observational records remain in their original files. Nothing here replaces or shortens those records.

## 1. One parent theory and one geometric framework

DQG 1.3.1 is a single four-dimensional Jordan-frame theory. It uses one spacetime metric \(g_{\mu\nu}\), its Levi-Civita connection and the standard Einstein tensor \(G_{\mu\nu}\). The scalaron associated with \(R^2\), the Higgs-curvature operator, the Standard Model and the hidden \(SU(2)_D\) gauge sector all belong to the same parent action.

\[
S=\int d^4x\,\sqrt{-g}\left[
\frac{M_{\rm Pl}^2}{2}
\left(R+\frac{R^2}{6M_\chi^2}-2\Lambda\right)
+\mathcal L_{\rm SM}
+\zeta R X
-\frac14G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right],
\qquad X=H^\dagger H .
\]

Define

\[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,
\qquad
F(R)=1+\frac{R}{3M_\chi^2},
\]

\[
\mathcal U(R,X)=\frac{M_{\rm Pl}^2}{2}f(R)+\zeta RX,
\qquad
\mathcal F(R,X)=\frac{M_{\rm Pl}^2}{2}F(R)+\zeta X .
\]

The metric equation obtained from the same action is

\[
\mathcal F R_{\mu\nu}
-\frac12g_{\mu\nu}\mathcal U
+\left(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu\right)\mathcal F
=\frac12T_{\mu\nu}^{(0)} .
\]

Separating the Einstein–Hilbert and cosmological-constant pieces defines

\[
\mathcal F_D=\frac{M_{\rm Pl}^2R}{6M_\chi^2}+\zeta X,
\qquad
\mathcal U_D=\frac{M_{\rm Pl}^2R^2}{12M_\chi^2}+\zeta RX,
\]

\[
\mathcal C_{\mu\nu}
=\mathcal F_D R_{\mu\nu}
-\frac12g_{\mu\nu}\mathcal U_D
+\left(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu\right)\mathcal F_D .
\]

The same equation can therefore be written in standard Einstein-source form,

\[
\boxed{
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{1}{M_{\rm Pl}^2}
\left(T_{\mu\nu}^{(0)}-2\mathcal C_{\mu\nu}\right)
=\frac{T_{\mu\nu}^{\rm total}}{M_{\rm Pl}^2}.
}
\]

This is an exact rearrangement of the parent metric equation. The Einstein tensor is unchanged. The scalaron and \(\zeta RX\) terms remain in the complete action-derived source. The contracted Bianchi identity gives

\[
\nabla^\mu(G_{\mu\nu}+\Lambda g_{\mu\nu})=0
\quad\Longrightarrow\quad
\nabla^\mu T_{\mu\nu}^{\rm total}=0 .
\]

Energy-momentum can be exchanged between coupled sectors; the complete source is covariantly conserved. The GR-compatible vacuum branch is retained.

**Equation sources:** [canonical Meta-Theory](META_THEORY.md), [GR source-accounting derivation](GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md), [mathematical closure](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md).

## 2. Primordial state, scalaron inflation and Big-Bang gravitational waves

The theory begins on an early Cauchy hypersurface with a primordial quantum density operator. The \(R^2\) term supplies the scalaron degree of freedom and the inflationary/reheating branch. Its potential is

\[
V(\phi)=\frac34M_{\rm Pl}^2M_\chi^2
\left(1-e^{-\sqrt{2/3}\,\phi/M_{\rm Pl}}\right)^2 .
\]

Primordial tensor perturbations are generated as quantum tensor modes on the evolving four-dimensional background. Their normalisation and propagation use the common metric. Their universal coupling to the stress-energy of quantum fields produces the Bogoliubov response and the tensor energy-transfer structure carried into the real-time quantum calculation.

The gravitational-wave origin is therefore part of the Big-Bang starting point of DQG, not a separate late-time force or an extra geometric sector.

**Equation sources:** Revision 11 Sections 3–5; [scale-by-scale cosmological and gravitational benchmarks](SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md); [gauge stress-energy and Quantum Thread](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md).

## 3. CTP/2PI real-time dynamics and the quantum-to-kinetic bridge

The primordial quantum state evolves on the closed time contour. The contour generating functional produces the causal response and fluctuation kernels. The two-particle-irreducible effective action \(\Gamma_{\rm 2PI}\) gives the stationarity conditions for the dressed propagators; their real-time components form the Kadanoff–Baym equations.

The contour and 2PI hierarchy supplies the controlled route from initial quantum correlations to Wigner-space transport. The gradient and quasiparticle reductions produce the state-resolved kinetic equations and collision operators. Their four-momentum moments reproduce the source-exchange identities required by the metric equation.

The energy-momentum tensor used in the primordial calculation, the hidden-sector kinetic equations, the six configuration moments and the later metric hierarchy are therefore tied to the same parent action and the same total-source conservation law.

The finite-band R0 H96/K24 scalaron–Higgs Hartree/quadratic-gauge CTP execution has its own action-matched energy ledger and recorded Wronskian, Friedmann, exchange, cutoff and resolution checks. The formal CTP/2PI equations and the executed R0 calculation are both retained in their declared mathematical and numerical scopes.

**Equation sources:** [CTP/2PI derivation and R0–R5 closure](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md); [R0–R5 execution register](EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md); [causal response formulation](QUANTUM_THREAD_CAUSAL_RESPONSE.md).

## 4. Hidden \(SU(2)_D\) trace anomaly, running and confinement

The hidden gauge sector is one pure \(SU(2)_D\) Yang–Mills theory. Its renormalised trace anomaly supplies the gauge-sector scalar source. The running coupling obeys the asymptotically free beta function,

\[
\mu\frac{dg_D}{d\mu}=\beta_D(g_D),
\]

with the registered two-loop coefficients \(b_0=22/3\) and \(b_1=136/3\). Integrating the running from the ultraviolet boundary value defines the common dimensional-transmutation scale. The repository records the scheme/lattice conversion into \(\Lambda_D\) and the common A31 mass convention.

Confinement gives one gauge-invariant bound-state spectrum. The A31 six entries are the internal mass/quantum-number configurations of one confined dark-matter particle. They are not six independent relic species. The late-time stable form is the lightest scalar state \(G_{0^{++}}\); the heavier configurations participate as excited reaction and scattering channels during the early-universe evolution.

The common-scale spectrum records

\[
m_0/\Lambda_D=6.35
\]

and the canonical six-configuration mass/degeneracy registry. The 27/27 spectrum and threshold validation record remains preserved.

**Equation sources:** [Meta-Theory](META_THEORY.md), [R0–R5 execution register](EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md), [A31 common-scale ledger](../A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json).

## 5. One particle, seven reversible A44 branches and the 21-pair collision basis

The six A31 configurations form one particle's internal spectrum. Their populations evolve under the seven registered reversible \(3\leftrightarrow2\) A44 branches. With the canonical orientation \(3G_0\leftrightarrow G_i+G_j\), the registered product-pair list is

\[
(0,0),\ (0,1),\ (0,2),\ (2,2),\ (2,2),\ (2,2),\ (0,5).
\]

The exact stoichiometric matrix determines the population balances, conserved combinations and reaction affinities. The chemical entropy-production expression and common-temperature energy equation ensure the number-changing subsystem is consistent with the total kinetic source.

For six internal configurations, unordered incoming configuration pairs give

\[
N_{\rm pair}=\frac{6(6+1)}{2}=21
=6\text{ self-pairs}+15\text{ mixed pairs}.
\]

This complete pair basis supplies the symmetry- and threshold-resolved two-body collision structure. It is distinct from the seven A44 number-changing branches. Together, the A44 chemistry and the full 21-pair collision evolution govern chemical population transfer and momentum/phase-space redistribution through the cooling history.

The common active A44 coefficient is

\[
K_{32}=2.266914804704392\times10^3\ {\rm GeV}^{-5}.
\]

**Equation sources:** [mathematical closure](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md), [covariant kinetic and gravity closure](COVARIANT_KINETIC_AND_GRAVITY_CLOSURE.md), [interacting kinetic gravity and multistream dynamics](INTERACTING_KINETIC_GRAVITY_AND_MULTISTREAM_DYNAMICS.md), [A31 solver guide](../A31_MCMC/README.md).

## 6. The source-derived relic abundance

The single abundance follows from the integrated mass-weighted comoving configuration populations:

\[
\boxed{
\Omega_Dh^2
=\frac{\sum_{i=0}^{5}m_i n_i(a)a^3}
{\rho_{\rm crit,0}/h^2}
=0.1149967320 .
}
\]

The recorded abundance-consistency residual is

\[
\epsilon_\Omega=-9.7528456375\times10^{-8}.
\]

This abundance is the calculated result of DQG's primordial source, production and A44 population evolution. It is not a fifth independently selected global input. Its downstream use in the Einstein–Boltzmann calculation is a source-to-solver handoff of the calculated theory result.

The accepted inference record, original R3 v1/v2/v3 occupation arrays, branch weights, native mass conventions, checksums and run metadata remain retained under their original identities. The active A44 rate solve and source arrays retain their separate provenance.

**Numerical sources:** [25 December closure declaration](CURRENT_RELEASE_CLOSURE_2026-12-25.md), [completed research and numerical evidence](COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md), [A31 solver guide](../A31_MCMC/README.md), [accepted inference and K32 record](MCMC_ACCEPTANCE_AND_K32_COMPATIBILITY.md).

## 7. R4: Einstein–Boltzmann, CLASS and cosmological observables

The state-resolved six-configuration source is passed into the linear cosmological perturbation system. The Einstein–Boltzmann hierarchy evolves each momentum-dependent distribution together with the metric and the visible-sector perturbations. The collision terms use the 21-pair source and its momentum-, angle- and time-dependent history. The Jordan-metric constraints and visible-sector response are coupled bidirectionally.

The maintained solver connects the physical mode-time evolution to the CLASS bridge and the cosmological observable extraction. The current release records the complete 2,401-node physical history and the interacting outputs:

- temperature auto-spectrum \(TT\);
- temperature-polarisation cross-spectrum \(TE=ET\);
- E-mode polarisation auto-spectrum \(EE\);
- CMB lensing potential;
- matter-transfer output.

The Test 6 structural handoff remains 23/23 passed and the Test 7 physical-kinetics software regression remains 17/17 passed. The full source-fed Test 7 physical calculation and its observable outputs are declared **COMPLETE AND CLOSED** in the 25 December release.

The CAMB/CLASS reference arrays and parity diagnostics are retained with their own reference conventions, separately from the interacting DQG physical output bundle.

**Equation and execution sources:** Revision 11 Section 10; [solver implementation record](EINSTEIN_BOLTZMANN_SOLVER_IMPLEMENTATION_AND_EXECUTION_BOUNDARY_2026-12-22.md); [CMB and BBN output index](OBSERVATIONAL_VALIDATION/CMB/README.md); [current release closure](CURRENT_RELEASE_CLOSURE_2026-12-25.md).

## 8. Big-Bang nucleosynthesis

The PRIMAT nuclear network is evaluated through the registered nine-case BBN calculation. The current release records the calculation and its diagnostics as **COMPLETE AND CLOSED**, with the preserved reference quantities

\[
D/H=2.46550\times10^{-5},\qquad
Y_p=0.246933,\qquad
N_{\rm eff}=3.0439773.
\]

The original PRIMAT outputs and nuclear-network execution records remain preserved. This stage is part of the same R4 cosmological history that uses the source-derived DQG abundance and the common background evolution.

**Numerical sources:** [current release closure](CURRENT_RELEASE_CLOSURE_2026-12-25.md), [CMB/BBN index](OBSERVATIONAL_VALIDATION/CMB/README.md), [completed research ledger](COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md).

## 9. R5: kinetic decoupling, Vlasov–Poisson and half-pipe multistream evolution

After elastic kinetic decoupling, the same populated configuration distributions continue under the common gravitational field. In the nonrelativistic collisionless limit they obey the Vlasov equation coupled to Poisson's equation. The phase-space description retains all velocity branches and their common source; it does not collapse intersecting streams into one local bulk velocity.

For a branch moving in a static potential, its specific orbital energy is

\[
E=\frac12\dot r^2+\Phi(r)+\frac{L^2}{2r^2}.
\]

An outgoing bound branch loses radial speed while climbing the potential, reaches a radial turning point, and then accelerates inward. Different orbital phases can occupy the same spatial location with different velocities; their phase-space superposition generates the coarse-grained momentum flux. This is the half-pipe cycle. No artificial bounce, contact interaction or late-time hard-sphere collision is added.

The expansion-aware live-baryon implementation advances the dark-sector phase-space populations and baryonic sheets in one common gravitational field. The theory's metric remains the same four-dimensional GR metric used at earlier stages.

**Equation sources:** [interacting kinetic gravity and multistream dynamics](INTERACTING_KINETIC_GRAVITY_AND_MULTISTREAM_DYNAMICS.md), [covariant kinetic and gravity closure](COVARIANT_KINETIC_AND_GRAVITY_CLOSURE.md), [CTP/2PI derivation](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md).

## 10. King–Michie closure and the SPARC-175 population

The halo distribution follows from the collisionless phase-space continuation and the stated anisotropic lowered King–Michie construction. Its density and potential are connected by the dimensionless mass–potential equations. The same physical source and common gravitational potential are carried into the galaxy calculation.

The matched-nuisance SPARC analysis contains 175 galaxies and 3,391 radii. The current DQG results are:

| Quantity | DQG 1.3.1 |
|---|---:|
| Data \(\chi^2\) | 8,983.7487 |
| Nominal reduced data statistic | 3.5706474 |
| Pooled RMS | 10.2767 km/s |
| Pooled MAE | 4.8303 km/s |
| Median galaxy RMS | 3.3600 km/s |
| Mean galaxy RMS | 5.0990 km/s |

In the recorded matched-nuisance comparison, DQG has the lower data \(\chi^2\) and lower galaxy-equal median and mean RMS than both NFW and simple MOND. NFW retains the lower point-weighted pooled RMS. The pooled statistic weights all 3,391 radii, whereas the median and mean galaxy RMS give each of the 175 galaxies equal weight.

The parameter-economy argument belongs beside the comparison: DQG has four shared global gravitational/dark-sector inputs and does not introduce independent per-galaxy dark-matter halo-shape parameters. A conventional flat six-parameter \(\Lambda\)CDM baseline has six global cosmological parameters, while the conventional NFW halo construction adds two local halo parameters per galaxy, approximately 350 halo parameters over 175 objects. The recorded matched-nuisance SPARC protocol also reports its effective fitted-coordinate count and common nuisance treatment; that operational count is stated separately from the independent physical halo-parameter budget.

This distinction preserves the central comparison: DQG carries a single global dark-sector construction into all galaxies, whereas the standard NFW halo family allows independent galaxy-by-galaxy halo parameters. The point-weighted pooled statistic and galaxy-equal statistics remain displayed together so that the aggregation method is explicit.

**Numerical sources:** [SPARC-175 report and scorecard](OBSERVATIONAL_VALIDATION/SPARC175/README.md), [parameter economy and pooled scorecard](PARAMETER_ECONOMY_AND_POOLED_SCORECARD.md), [machine-readable matched-nuisance results](OBSERVATIONAL_VALIDATION/SPARC175/RESULTS/META_THEORY_MATCHED_NUISANCE_2026-12-20.json).

## 11. The Quantum Thread and the Yang–Mills contribution

The Quantum Thread denotes the retarded causal response of the existing Jordan-frame metric to the renormalised stress-energy and its CTP correlations. It is expressed through the parent metric operator, the retarded stress response and the metric susceptibility. It does not add a second metric, a new material field, an extra spatial dimension or a separate force.

The Version 9.0/10.0 Yang–Mills companion develops the pure four-dimensional \(SU(2)\) spectral-gap research contribution on the complete gauge-invariant Yang–Mills Hilbert space. Its quantitative route includes the bounded-tilt stability estimate, explicit \(\eta_*\) threshold, finite-range posterior covariance decay, the Proposition 168 sufficient inequality, the fibre-force alternative, H2/multiscale composition and a conditional continuum spectral lower bound. Its continuum conclusion is stated with its uniform estimates and common-sequence matching hypotheses.

This pure-gauge spectral construction is connected to DQG after the Yang–Mills argument through the common renormalised stress tensor and the CTP metric response. It is a companion mathematical contribution within the same research programme, not an additional dark-matter particle or an alternative gravitational framework.

**Equation sources:** [Version 10 quantitative proof frontier](YANG_MILLS_QUANTUM_THREAD_V10_QUANTITATIVE_PROOF_FRONTIER.md), [gauge stress-energy and Quantum Thread](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md), [causal response formulation](QUANTUM_THREAD_CAUSAL_RESPONSE.md).

## 12. Completion and preservation register

The 25 December 2026 release declaration is the controlling record for the latest physical-execution status. Earlier dated notebooks, audit files and implementation snapshots remain preserved as chronological source records.

| Stage | Integrated content | Current recorded status |
|---|---|---|
| Parent action and GR | One Jordan-frame metric, Einstein-source form, Bianchi identity and GR-compatible branch | Canonical derivation retained |
| Primordial tensors | Scalaron inflation, Big-Bang tensor modes, Bogoliubov response and tensor energy accounting | Included in Revision 11 |
| R0 | Finite-band H96/K24 CTP evolution and action-matched source/conservation ledger | Closed at recorded numerical scope |
| R1–R2 | SU(2)D running, confinement, six-configuration spectrum, A44 registry | 27/27 spectrum/threshold checks preserved |
| R3 | A44 seven-branch chemistry, source-fed abundance and R3 arrays | Single abundance and accepted source/inference records preserved |
| R4 | Einstein–Boltzmann, full Test 7 physical history and interacting spectra/lensing/matter transfer | Complete and closed; Test 7 regression 17/17 |
| BBN | Nine-case PRIMAT nuclear network and diagnostics | Complete and closed |
| R5 | Vlasov–Poisson, half-pipe multistream, King–Michie halo and SPARC-175 | Completed halo and observational records preserved |
| Yang–Mills / Quantum Thread | Version 9/10 pure-SU(2) spectral-gap route and causal metric response | Quantitative conditional proof-frontier manuscript retained |

The preservation record includes the accepted inference samples, original R3 occupation arrays, branch weights, mass conventions, source archives, checksums, CMB/BBN output arrays, SPARC results, halo runs, notebook outputs and all recorded PASS results. No completed numerical result is replaced by a summary or by a newly generated value.

## 13. Canonical reading order

For the complete theory, read the documents in this order:

1. [META_THEORY.md](META_THEORY.md) — parent action and unified physical narrative.
2. [GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md](GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md) — Einstein-source form and Bianchi conservation.
3. [SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md](SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md) — primordial tensor generation, transfer, BBN, CMB and cross-scale observables.
4. [CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md) — quantum contour, 2PI stationarity, Kadanoff–Baym evolution and regime handoffs.
5. [MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md) — complete equation-level bridge through reactions, collisions, metric response, Einstein–Boltzmann and halo limits.
6. [COVARIANT_KINETIC_AND_GRAVITY_CLOSURE.md](COVARIANT_KINETIC_AND_GRAVITY_CLOSURE.md) — covariant collision equations and gravitational closure.
7. [INTERACTING_KINETIC_GRAVITY_AND_MULTISTREAM_DYNAMICS.md](INTERACTING_KINETIC_GRAVITY_AND_MULTISTREAM_DYNAMICS.md) — physical kinetic handoff and nonlinear multistream halo evolution.
8. [A31_MCMC/README.md](../A31_MCMC/README.md) — source registry, solver modules and archived executions.
9. [CURRENT_RELEASE_CLOSURE_2026-12-25.md](CURRENT_RELEASE_CLOSURE_2026-12-25.md) — latest closed physical outputs.
10. [COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md](COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md) — numerical evidence, accepted inference, source identities and PASS inventory.
11. [YANG_MILLS_QUANTUM_THREAD_V10_QUANTITATIVE_PROOF_FRONTIER.md](YANG_MILLS_QUANTUM_THREAD_V10_QUANTITATIVE_PROOF_FRONTIER.md) — quantitative Yang–Mills continuum proof frontier.

The chapters are not separate frameworks. They are successive mathematical descriptions and numerical evaluations of one DQG 1.3.1 parent theory, joined by the same metric, stress-energy, state ordering, source conservation and calculated abundance.


## 14. Unified derivation, reproducibility and release tooling

The equation-level derivation that joins the variational, quantum, kinetic, cosmological and halo descriptions is [UNIFIED_VARIATIONAL_KINETIC_AND_OBSERVABLE_DERIVATION.md](UNIFIED_VARIATIONAL_KINETIC_AND_OBSERVABLE_DERIVATION.md). It gives the exact Einstein-source decomposition and Bianchi exchange identity, the full collision moment and entropy structure, the six-configuration perturbation hierarchy, the line-of-sight spectra, the matter-transfer projection and the covariance-likelihood equations.

For the pure-gauge mathematical contribution, continue from [YANG_MILLS_QUANTUM_THREAD_V10_QUANTITATIVE_PROOF_FRONTIER.md](YANG_MILLS_QUANTUM_THREAD_V10_QUANTITATIVE_PROOF_FRONTIER.md) to [YANG_MILLS_UNIFORM_ESTIMATES_AND_CONTINUUM_MATCHING.md](YANG_MILLS_UNIFORM_ESTIMATES_AND_CONTINUUM_MATCHING.md). The companion [uniform-gap certificate template](YANG_MILLS_UNIFORM_GAP_CERTIFICATE_TEMPLATE.json) and [certificate evaluator](../scripts/verify_yang_mills_gap_certificate.py) calculate the path, fibre-force, H2 and common-sequence inequalities from declared uniform inputs.

The complete research-release map and reproducibility commands are in [RELEASE_PACKAGE_GUIDE.md](RELEASE_PACKAGE_GUIDE.md). The read-only repository and archive audit is python scripts/dqg_release.py verify; explicit A44 reproduction is python scripts/dqg_release.py reproduce a44. The CMB reference/control figures and their source manifest are indexed in [the CMB output chapter](OBSERVATIONAL_VALIDATION/CMB/README.md). The separate source-fed Test 7 plotting and covariance-likelihood workflow is documented in [REPRODUCIBILITY.md](../REPRODUCIBILITY.md).

These are navigational and computational entry points into the same DQG 1.3.1 construction. The 25 December 2026 current-release declaration remains the controlling numerical-status record, while the original successful arrays, chains, notebook runs, SPARC outputs, checksums and PASS records remain preserved.


## 15. One physical chain at a glance

The theory follows one causal sequence. The primordial tensor sector begins with the Big-Bang gravitational-wave origin; the same parent action determines the curvature/scalaron dynamics and the hidden-sector source. The CTP/2PI response supplies the causal quantum evolution, the confined \(SU(2)_D\) sector evolves through its six internal configurations and 21 pair channels plus seven reversible A44 branches, and the resulting summed stress-energy sources the common Einstein–Boltzmann metric. The post-decoupling distribution then becomes the collisionless Vlasov source used in halo formation and the SPARC comparison.

~~~mermaid
flowchart TD
    A["Big-Bang initial state<br/>primordial scalar and tensor modes"] --> B["One Jordan-frame parent action<br/>one 4D Einstein metric"]
    B --> C["R0: CTP / 2PI causal quantum response"]
    C --> D["R1–R3: pure SU(2)D confinement<br/>one particle, six internal configurations"]
    D --> E["21 pair channels + seven reversible A44 branches"]
    E --> F["Action-derived total stress-energy<br/>Bianchi identity and exact source accounting"]
    F --> G["R4 / Test 7: interacting Einstein–Boltzmann evolution"]
    G --> H["TT, TE/ET, EE, lensing<br/>and matter-transfer observables"]
    G --> I["Kinetic decoupling and phase-space matching"]
    I --> J["R5: collisionless Vlasov / multistream halo"]
    J --> K["SPARC-175 rotation-curve comparison"]
~~~

Every arrow is part of the same four-dimensional theory and the same metric-source history; the diagram is a navigation map for the derivations and execution records linked above.
