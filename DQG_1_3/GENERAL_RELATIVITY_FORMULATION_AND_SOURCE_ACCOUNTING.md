# DQG 1.3.1 — General Relativity formulation and source accounting

**Classification:** four-dimensional General Relativity with the DQG dynamical source sector  
**Metric:** one Jordan-frame spacetime metric \(g_{\mu\nu}\)  
**Geometric field operator:** the standard Einstein tensor \(G_{\mu\nu}\)  
**Status:** formulation note; no accepted numerical result or execution record is changed

## 1. Physical classification

DQG 1.3.1 is formulated within four-dimensional General Relativity. The spacetime geometry is described by one metric, its Levi-Civita connection and the standard Einstein tensor. The DQG construction supplies the primordial scalaron dynamics, the secluded \(SU(2)_D\) quantum sector, the associated state-resolved stress-energy and their coupled evolution on that geometry.

The defining physical statement is:

> **DQG retains General Relativity as its gravitational framework. Its additional dynamics are represented through the total source in the Einstein equations, not by replacing the Einstein tensor with an alternative geometric field equation.**

There is no second metric, no fifth dimension, no independent late-time gravitational force, and no direct baryonic fifth-force term. The common Jordan-frame metric governs the visible and dark sectors. The GR vacuum branch is retained in the regime in which the DQG source contributions vanish or reduce to their GR-compatible vacuum values.

This is the repository's classification convention for DQG. Descriptions of the project should therefore say **“four-dimensional General Relativity with the DQG source sector”** or **“a GR-based cosmological and dark-sector framework”**, rather than characterising DQG as a replacement theory of gravity.

## 2. Einstein-source form of the parent equations

The parent action used by the theory is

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

The existing Jordan-frame variation is written using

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

Its metric equation is

\[
\mathcal F R_{\mu\nu}
-\frac12g_{\mu\nu}\mathcal U
+\left(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu\right)\mathcal F
=\frac12T_{\mu\nu}^{(0)} .
\]

To display the GR structure directly, separate the Einstein–Hilbert and cosmological-constant pieces:

\[
\mathcal F=\frac{M_{\rm Pl}^2}{2}+\mathcal F_D,
\qquad
\mathcal F_D=\frac{M_{\rm Pl}^2R}{6M_\chi^2}+\zeta X ,
\]

\[
\mathcal U=\frac{M_{\rm Pl}^2}{2}(R-2\Lambda)+\mathcal U_D,
\qquad
\mathcal U_D=\frac{M_{\rm Pl}^2R^2}{12M_\chi^2}+\zeta RX .
\]

Define the complete DQG source-side contribution

\[
\mathcal C_{\mu\nu}
=
\mathcal F_D R_{\mu\nu}
-\frac12g_{\mu\nu}\mathcal U_D
+\left(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu\right)\mathcal F_D .
\]

Substitution into the metric equation gives the identity

\[
\frac{M_{\rm Pl}^2}{2}
\left(G_{\mu\nu}+\Lambda g_{\mu\nu}\right)
+\mathcal C_{\mu\nu}
=\frac12T_{\mu\nu}^{(0)} .
\]

Equivalently,

\[
\boxed{
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{1}{M_{\rm Pl}^2}
\left(T_{\mu\nu}^{(0)}-2\mathcal C_{\mu\nu}\right)
\equiv
\frac{T_{\mu\nu}^{\rm total}}{M_{\rm Pl}^2}.
}
\]

This is the standard Einstein equation with the full action-derived source written on its right-hand side. The \(R^2\) scalaron contribution and the \(\zeta RX\) contribution are retained exactly through \(\mathcal C_{\mu\nu}\); neither is discarded, counted twice, nor treated as a separate geometric metric. The hidden \(SU(2)_D\) stress-energy is included in \(T_{\mu\nu}^{(0)}\) under the convention defined by the parent action.

The equation above is an algebraic rearrangement of the existing parent-action field equation. It does not introduce a new approximation, change a parameter, or replace any source array or numerical result.

## 3. Covariant conservation and the common metric

The contracted Bianchi identity is

\[
\nabla^\mu\left(G_{\mu\nu}+\Lambda g_{\mu\nu}\right)=0 .
\]

Consequently, on the coupled equations of motion,

\[
\nabla^\mu T_{\mu\nu}^{\rm total}=0 .
\]

This is the source-conservation identity linking the primordial CTP calculation, the hidden-sector kinetic equations, the A31 state populations, the Einstein–Boltzmann hierarchy and the late-time halo evolution. Energy-momentum exchange between coupled sectors is accounted for within the total source; the sum remains covariantly conserved.

All six A31 configurations belong to one confined dark-matter particle and contribute once to the common dark-sector stress-energy,

\[
T_D^{\mu\nu}=\sum_{i=1}^{6}T_i^{\mu\nu}.
\]

The same metric and conservation identity govern the cosmological and galactic stages. The transition from the early-universe kinetic description to late-time collisionless evolution changes the applicable matter description, not the underlying GR geometry.

## 4. The role of the scalaron

The scalaron is the dynamical scalar degree of freedom associated with the \(R^2\) term already present in the parent action. Its primordial evolution supplies the inflationary and reheating dynamics recorded by DQG. In the Einstein-source presentation above, its contribution is carried by the action-derived source tensor.

The scalaron is not a second spacetime metric, an extra spatial dimension, or a new late-time force acting directly on baryons. Its energy and interactions enter the common covariant source and evolve according to the same four-dimensional field system.

## 5. GR-compatible limits and physical interpretation

The formulation retains the standard GR geometric operator and the GR vacuum branch. In the GR-compatible regime, when the DQG source-side contributions take their corresponding vacuum values, the field equations reduce to the usual Einstein equations with the unchanged cosmological-constant term.

The physical role of DQG is to calculate the origin, abundance, stress-energy, interaction history and phase-space evolution of its dark sector, and to propagate those sources through the Einstein equations. The reported CMB, BBN, lensing, matter-transfer and SPARC quantities are outputs of that common GR-based evolution.

## 6. Documentation convention

For consistency across the README, manuscripts, release notes and peer-review material:

- Identify DQG as **four-dimensional General Relativity with the DQG source sector**.
- Refer to the Einstein-source equation above when explaining how the scalaron and hidden-sector dynamics enter the metric evolution.
- Preserve the original parent action and its exact variation.
- Do not describe DQG as replacing GR or changing the Einstein geometric operator.
- Keep the existing numerical statuses, accepted MCMC records, source arrays, checksums, SPARC scorecards and PASS results unchanged.

## 7. Canonical references

- [Unified DQG theory and parent action](META_THEORY.md)
- [Mathematical closure and cross-scale derivations](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md)
- [CTP/2PI derivation and R0–R5 closure](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md)
- [Current release closure declaration](CURRENT_RELEASE_CLOSURE_2026-12-25.md)
- [Scale-by-scale cosmological and gravitational benchmarks](SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md)

This note is additive. It clarifies the GR classification and source-side accounting of the existing DQG equations; it does not supersede the parent action, alter a completed calculation, or reopen a closed result.
