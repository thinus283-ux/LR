# DQG 1.3.1 — Causal Gravitational Response and the Quantum Thread

**Theory:** one four-dimensional Jordan-frame parent action and one dynamical metric  
**Role:** define the retarded response of that metric to the renormalised stress-energy of the visible and hidden sectors.

The Quantum Thread is the name given to the causal, CTP-dressed response of the DQG metric equation. It is a response kernel of the existing metric, not an additional field, force, metric or spatial dimension.

## 1. Gravitational field and shared GR foundation

The metric \(g_{\mu\nu}\) determines proper intervals, clock rates, causal cones and the geodesic motion of matter and light. The Standard Model and the secluded \(SU(2)_D\) sector couple to that same metric through the parent action. Their stress-energy enters one gravitational field equation.

Diffeomorphism invariance gives the corresponding covariant conservation identity. Positive-energy matter can produce attractive geodesic focusing, while metric perturbations propagate causally and can carry gravitational-wave energy and momentum. These are the shared GR foundation of DQG.

## 2. Parent operator

The parent action is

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

The \(R^2\) term already carries the scalaron degree of freedom. The nonminimal Higgs-curvature term is included exactly once in the parent metric variation.

Let \(\bar g_{\mu\nu}\) be a background solution and write

\[
g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu}.
\]

The operator \(\mathcal K^R_{\rm parent}\) is the retarded, gauge-fixed and constraint-reduced second variation of the parent gravitational equation about \(\bar g_{\mu\nu}\). It includes the \(f(R)\) and nonminimal Higgs-curvature terms with one declared metric-variation convention.

## 3. Matter response and the dressed metric response

The retarded matter-response kernel is

\[
\Pi^R_{\mu\nu}{}^{\alpha\beta}(x,y)
=
\left.
\frac{\delta\langle T_{\mu\nu}(x)\rangle_{\rm ren}}
{\delta g_{\alpha\beta}(y)}
\right|_{\rm ret}.
\]

This derivative contains the retarded stress-tensor commutator and the local contact terms from metric variation of the same renormalised action. The visible and hidden sectors enter once. In particular, the SU(2) trace anomaly is part of the renormalised hidden-sector stress tensor and must not be added again as a separate source.

Moving the induced stress response to the left side of the linearised metric equation gives

\[
\int d^4y\,\sqrt{-\bar g(y)}
\left[
\mathcal K^R_{\rm parent}(x,y)
-
\Pi^R_{\rm CTP}(x,y)
\right]h(y)
=J(x),
\]

where \(J_{\mu\nu}\) is an independent conserved perturbing source. The dressed retarded susceptibility is

\[
\boxed{
\chi^R_{\rm DQG}
=
\left[
\mathcal K^R_{\rm parent}
-
\Pi^R_{\rm CTP}
\right]^{-1}_{\rm ret}.
}
\]

The metric response is therefore

\[
\boxed{
h_{\mu\nu}(x)
=
\int d^4y\,\sqrt{-\bar g(y)}\,
\chi^R_{{\rm DQG}\,\mu\nu}{}^{\alpha\beta}(x,y)
J_{\alpha\beta}(y).
}
\]

The two retarded objects have distinct meanings:

- \(\Pi^R_{\rm CTP}\) maps a metric perturbation into the induced stress-energy response.
- \(\chi^R_{\rm DQG}\) maps an independent conserved source into a metric perturbation.

The spin-2 response, scalaron trace response, matter polarisation and hidden-sector correlations are channels of this one metric susceptibility.

## 4. Gauge, constraints and conservation

The inverse is defined only after a gauge condition and constraint prescription have been imposed, or after projection onto gauge-invariant variables. An unconstrained component-by-component inverse is not the physical response operator.

The linearised source condition is the variation of covariant conservation,

\[
\delta\!\left(\nabla^\mu T_{\mu\nu}\right)=0,
\]

including the metric-variation terms in the covariant derivative. The contracted-Bianchi constraints must be propagated by the same response operator. The CTP stress response must include the contact terms required by this identity.

The retarded boundary condition is

\[
\chi^R(x,y)=0
\qquad\text{unless}\qquad
x\in J^+(y),
\]

where \(J^+(y)\) is the causal future of \(y\) on the chosen background.

## 5. Propagation delay and memory

Causal delay and nonlocal memory are different effects.

For the physical massless wave sector on four-dimensional flat spacetime, the ordinary retarded Green function has support on the light cone (the strong Huygens property). This is finite propagation delay, not unrestricted dependence on the entire past.

On curved backgrounds, ordinary GR wave operators can acquire interior-light-cone tails. Quantum and CTP corrections can also produce nonlocal damping and memory. Such effects are not automatically new DQG predictions. A DQG-specific prediction requires calculating \(\chi^R_{\rm DQG}\), comparing it with the ordinary curved-background GR response under the same background and matter conventions, and demonstrating an additional response feature.

The falsifiable question is whether the calculated dressed response contains structure beyond standard GR with the same ordinary matter content.

## 6. Linear response and nonlinear evolution

The equation for \(h_{\mu\nu}\) is a linear response about \(\bar g_{\mu\nu}\). It applies to weak fields, linear cosmological perturbations and propagating perturbations within the domain of the background expansion.

It does not by itself solve strong-field mergers, horizon formation or nonlinear halo evolution. Those regimes require the nonlinear parent field equations and self-consistent evolution of the metric and matter state. A sequence of response operators about updated backgrounds is useful only where that expansion remains controlled; the nonlinear parent equations remain the governing system.

## 7. Numerical implementation and evidence boundary

The response calculation connects six components:

1. parent-action second variation and gauge/constraint reduction;
2. renormalised CTP/2PI stress-response and statistical-noise kernels;
3. six-state A31 stress-energy and the hidden-gauge trace contribution;
4. the retarded inverse and causal support;
5. linear metric-source projection into the six-species Einstein–Boltzmann hierarchy;
6. nonlinear metric and phase-space evolution used for halo formation.

The current Jordan-frame module evaluates the regular-branch scalaron response and Newtonian-gauge constraints in its declared quasistatic scope. The finite-band H96/K24 CTP calculations are executed at their recorded truncation. The complete frequency-dependent \(\Pi^R_{\rm CTP}\), \(\chi^R_{\rm DQG}\) and bidirectional physical Einstein–Boltzmann response have not yet been executed as one full numerical calculation. The theory equations define these interfaces; the numerical scope is recorded in the [Test 7 physical execution ledger](../A31_MCMC/source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md).

## 8. Shared foundation and DQG response

**Shared GR foundation:** matter and radiation source the dynamical metric, and that geometry governs causal propagation and geodesic motion.

**DQG response:** the same parent metric operator is dressed by the renormalised CTP/2PI stress response of the visible and six-state hidden sectors. The scalaron trace channel and SU(2) trace anomaly are included once. The response reduces to the corresponding GR result in the declared limit and has separately calculable differences away from that limit.

This is one causal metric-response formulation within DQG 1.3.1; it introduces no additional force law or independent gravitational field.
