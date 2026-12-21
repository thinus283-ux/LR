# DQG 1.3.1 — Causal gravitational-field response and the Quantum Thread

**Framework:** one four-dimensional Jordan-frame metric and one DQG parent action.  
**Scope:** the shared GR foundation, the DQG response proposal, its covariance requirements and its current numerical implementation.

## 1. Shared foundation: the gravitational field in general relativity

The spacetime metric (g_{\mu\nu}) is a dynamical physical field. It determines proper intervals, clock rates, causal cones and the geodesics followed by freely falling matter and light. Matter and radiation couple locally to this field through the action and contribute their stress-energy to the gravitational field equations.

For a conserved source,

[
\nabla^\mu T_{\mu\nu}=0,
]

with the corresponding covariant identity maintained by diffeomorphism invariance. Positive-energy matter can produce attractive geodesic focusing. No mechanical cords or additional spatial dimension are required. The metric has propagating degrees of freedom; gravitational waves carry energy and momentum and produce detector responses.

When a source moves, disperses or radiates energy outward, the local metric solution evolves. The field does not simply disappear: residual curvature, changed boundary conditions and outgoing gravitational radiation may remain.

## 2. DQG parent operator

The DQG parent action is

[
S_{\rm DQG}=\int d^4x\sqrt{-g}
\left\{
\frac{M_{\rm Pl}^2}{2}
\left[R+\frac{R^2}{6M_\chi^2}-2\Lambda\right]
+\mathcal L_{\rm SM}
+\zeta R X
-\frac14 G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right\},
\qquad X=H^\dagger H .
]

The scalaron is the propagating scalar degree of freedom carried by the (R^2) term. The Higgs-curvature contribution is included once. There is one Jordan-frame metric and one secluded pure (SU(2)_D) sector.

Let (ar g_{\mu\nu}) be a background solution and write

[
g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu}.
]

The parent inverse-response operator (\mathcal K^R_{\rm parent}) is the retarded, gauge-fixed and constraint-reduced second variation of the DQG effective action about that background. It includes the (R+R^2) terms and the nonminimal Higgs-curvature contribution under one declared sign and field-normalisation convention.

## 3. Matter response and dressed metric response

Two retarded objects must be kept distinct.

The CTP matter-response kernel describes how renormalised stress-energy responds to a metric perturbation:

[
\Pi^R_{\mu\nu}{}^{\alpha\beta}(x,y)
=
\left.
\frac{\delta\langle T_{\mu\nu}(x)\rangle}
{\delta g_{\alpha\beta}(y)}
\right|_{\rm ret}.
]

Its definition includes the contact terms from metric variation of the renormalised stress tensor. Index symmetrisation and overall sign follow the declared CTP and metric-variation convention.

Using the inverse-operator convention in which the induced stress response is moved to the left-hand side, define the dressed retarded gravitational susceptibility:

[
\boxed{
\chi^R_{\rm DQG}
=
\left[
\mathcal K^R_{\rm parent}
-
\Pi^R_{\rm CTP}
\right]^{-1}_{\rm ret}.
}
]

The response contribution (\Pi^R_{\rm CTP}) is the renormalised visible- and hidden-sector response sum, computed without double counting. The six A31 contributions enter through their state-resolved stress-energy, with

[
T_D^{\mu\nu}=\sum_{i=1}^{6}T_i^{\mu\nu},
\qquad
\rho_D=\sum_i\rho_i,
\qquad
P_D=\sum_iP_i.
]

The renormalised (SU(2)_D) trace anomaly is part of the same gauge-sector stress-energy and scalaron response. It must not be added again on top of a stress correlator that already contains it.

For an independent conserved perturbing source (J_{\alpha\beta}), the linear metric response is

[
\boxed{
h_{\mu\nu}(x)
=
\int d^4y\sqrt{-\bar g(y)}
\,
\chi^R_{{\rm DQG}\,\mu\nu}{}^{\alpha\beta}(x,y)
J_{\alpha\beta}(y).
}
]

Thus (\Pi^R) maps a metric perturbation into an induced stress response, while (\chi^R_{\rm DQG}) maps a conserved source into a metric perturbation. They are not interchangeable correlators.

## 4. Gauge, constraints and conservation

The integral equation is defined only after a gauge condition and constraint prescription have been stated, or after projection onto gauge-invariant variables. The retarded operator must respect the linearised diffeomorphism Ward identity. The relevant source condition is the variation of covariant conservation,

[
\delta\!\left(\nabla^\mu T_{\mu\nu}\right)=0,
]

including the metric-variation terms in the covariant derivative. Contracted-Bianchi constraints must be propagated consistently by the response operator. An unconstrained component-wise inverse is not sufficient.

The retarded boundary condition requires

[
\chi^R(x,y)=0
\quad\text{unless }x\in J^+(y),
]

where (J^+(y)) is the causal future of (y) on the chosen background.

## 5. Light-cone propagation and interior-cone memory

Causal delay and genuine memory are distinct effects.

For the physical massless wave sector on four-dimensional flat spacetime, the retarded Green function of the ordinary wave operator has support on the past light cone (the strong Huygens property). This is a finite propagation delay, not arbitrary smearing over the whole past.

On curved backgrounds, standard GR wave operators can acquire interior-light-cone tails. Quantum and CTP corrections can also produce nonlocal damping and memory. These effects are not automatically new DQG predictions. A DQG-specific claim requires calculating (\chi^R_{\rm DQG}), comparing it with the ordinary curved-background GR response under the same conventions, and demonstrating an additional response feature.

The falsifiable question is whether the calculated DQG kernel contains response structure beyond the standard GR curved-background result with the same ordinary matter content.

## 6. Linear response and nonlinear evolution

The equation for (h_{\mu\nu}) is a linear response about (\bar g_{\mu\nu}). It applies to weak fields, linear cosmological perturbations and propagating perturbations within the domain of the background expansion.

It does not by itself solve strong-field mergers, horizon formation or fully nonlinear halo evolution. Those regimes require the nonlinear parent field equations and a self-consistent evolution of the metric and matter state. A sequence of response operators about updated backgrounds can be used where controlled; the nonlinear solution remains the governing calculation.

## 7. Numerical implementation and scope

The execution interfaces are:

1. parent-action second variation and gauge/constraint reduction;
2. renormalised CTP/2PI stress-response and noise kernels;
3. six-state A31 stress-energy and the gauge-trace contribution;
4. dressed retarded inverse and its causal support;
5. linear metric-source projection into the six-species Einstein–Boltzmann hierarchy;
6. nonlinear metric and phase-space evolution used for halo formation.

The current Jordan-frame module evaluates a regular-branch scalaron response and Newtonian-gauge constraints in its declared quasistatic scope. It is not a numerical construction of the complete frequency-dependent (\Pi^R_{\rm CTP}) or (\chi^R_{\rm DQG}). The finite-band CTP/2PI calculations remain valid at their recorded truncation; the full non-Abelian frequency-dependent response is a distinct execution calculation.

## 8. Shared foundation and DQG proposal

**Shared GR foundation:** mass-energy couples to the dynamical metric field, and that geometry governs the motion of matter and light through geodesic motion and focusing.

**DQG proposal:** the retarded metric response is determined by the DQG parent operator dressed by the renormalised CTP/2PI response of the visible and six-state hidden sectors, with the (SU(2)_D) trace contribution counted once; it reduces to the appropriate GR response in the declared limit and has separately calculable differences elsewhere.
