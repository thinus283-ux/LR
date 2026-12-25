# DQG 1.3.1 — Gauge-Invariant Stress-Energy and Causal Geometric Response

**Governing theory:** Dark Quantum Gravity 1.3.1 — one four-dimensional Jordan-frame theory  
**Canonical cosmological abundance:** \(\Omega_D h^2=0.1149967320\)  
**Role in the theory:** action-derived connection between the secluded \(SU(2)_D\) quantum dynamics, the single \(G_{0^{++}}\) dark-matter relic and its excited-state reaction channels, the complete renormalised stress-energy and the response of the common Jordan-frame metric.

This chapter makes explicit how the hidden gauge sector sources the geometry already defined by the DQG parent action. It joins the trace anomaly, composite-state stress-energy, real-time correlation functions and the retarded Quantum Thread response into one calculation chain. It introduces no additional field, metric, matter sector, independent force or cosmological abundance.

## 1. One action-derived source

The hidden sector is the single pure \(SU(2)_D\) gauge theory in the DQG parent action. Its renormalised effective action is denoted by \(\Gamma_D[g]\). With the inverse-metric variation convention used by DQG, its stress-energy is

\[
T_{D\,\mu\nu}(x)
=
-\frac{2}{\sqrt{-g(x)}}
\frac{\delta \Gamma_D}{\delta g^{\mu\nu}(x)}.
\]

The complete source in the metric equation is obtained from the variation of the complete renormalised matter effective action, together with the gravitational and nonminimal-coupling terms fixed by the parent action. The \(\zeta R H^\dagger H\) contribution is included once, using the chosen source-side or effective-gravity convention. The same contribution is never counted on both sides.

 The A31 glueball spectrum contains the stable \(G_{0^{++}}\) relic and excited-state reaction channels. Their populations are resolved in the kinetic calculation, while their stress-energy contributes once to the common source:

\[
T_D^{\mu\nu}=\sum_{i=1}^{6}T_i^{\mu\nu},
\qquad
\rho_D=\sum_{i=1}^{6}\rho_i,
\qquad
P_D=\sum_{i=1}^{6}P_i.
\]

The canonical A31 degeneracies enter the state sums exactly once. The distributions, polarisation sums and stress-tensor matrix elements must use the same state normalisation and registry ordering. This construction preserves the one-relic interpretation and prevents duplicate counting of the hidden gauge energy.

## 2. The quantum trace anomaly as the scalar source channel

For a classically scale-invariant pure gauge theory in four spacetime dimensions, the classical gauge stress tensor is traceless. Renormalisation introduces a scale through the running coupling. In the canonical convention used here, the renormalised hidden-sector trace identity is

\[
T^\mu{}_{\mu,D}
=
\frac{\beta_D(g_D)}{2g_D}
\left[G^a_{D\,\rho\sigma}G_D^{a\,\rho\sigma}\right]_R,
\]

up to equation-of-motion operators, operator mixing and scheme-dependent contact terms.

For pure \(SU(2)_D\), the leading beta function is

\[
\beta_D(g_D)
=
-\frac{22}{3}\frac{g_D^3}{16\pi^2}
+O(g_D^5),
\]

so that, in the same operator convention,

\[
T^\mu{}_{\mu,D}
=
-\frac{11g_D^2}{48\pi^2}
\left[G_D^2\right]_R
+O(g_D^4[G_D^2]_R).
\]

The trace anomaly is not an extra fluid or an additional energy component. It is the renormalised trace of the same \(SU(2)_D\) stress-energy that appears in the parent-action variation. Its operator renormalisation, including identity mixing and contact terms, must be matched consistently with the stress tensor and the chosen renormalisation scheme.

The scalaron already present in the \(R^2\) term responds to the trace channel through the existing Jordan-frame trace equation. With

\[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,
\qquad
F(R)=\frac{df}{dR},
\]

the gravitational trace operator contains

\[
M_{\rm Pl}^2\left[3\Box F+FR-2f\right].
\]

The hidden-sector anomaly enters the complete renormalised source on the right-hand side under the DQG sign and variation convention. Thus the microscopic sequence is

\[
SU(2)_D\ \text{quantum dynamics}
\longrightarrow
T^\mu{}_{\mu,D}
\longrightarrow
\text{existing scalaron trace channel}
\longrightarrow
\text{common Jordan-frame metric}.
\]

No second scalar field or separately adjustable dark-energy component is introduced.

## 3. Composite A31 stress-energy at finite momentum

The A31 glueball spectrum is composed of gauge-invariant bound states. Their masses and populations determine the background contribution, while their stress-tensor matrix elements determine how the composite states respond to a spatially varying gravitational source.

For a stable spin-zero state, with \(P=(p'+p)/2\) and \(q=p'-p\), the conserved total stress-tensor matrix element has the decomposition

\[
\langle p'|T_D^{\mu\nu}(0)|p\rangle
=
2P^\mu P^\nu A_0(q^2)
+
\frac{1}{2}
\left(q^\mu q^\nu-\eta^{\mu\nu}q^2\right)D_0(q^2).
\]

Translation-generator normalisation fixes

\[
A_0(0)=1.
\]

The function \(A_0(q^2)\) describes the momentum-dependent energy-momentum distribution. The \(D_0(q^2)\) form factor describes the internal pressure and shear structure. The decomposition is for a spin-zero state; the spin-two A31 configurations require their own spin-two conserved-tensor decomposition and polarisation treatment. The scalar formula must not be reused for a spin-two state.

For each A31 configuration, the corresponding finite-momentum stress contribution is obtained from the correctly normalised, gauge-invariant matrix elements and the state-resolved phase-space distribution. The degeneracy and polarisation sums are included consistently with the canonical A31 registry. The unique hidden-sector source remains

\[
T_D^{\mu\nu}(q)=\sum_{i=1}^{6}T_i^{\mu\nu}(q).
\]

This gives the existing theory a precise route from the confined composite spectrum to momentum-dependent gravitational sourcing. The form-factor decomposition and its normalisation conditions are defined here; numerical \(A_i(q^2)\), \(D_i(q^2)\) and spin-two form factors must come from the corresponding bound-state matrix elements or matched nonperturbative data. No uncomputed form-factor curve is presented as an existing numerical result.

## 4. The Quantum Thread as the retarded response of the same metric

Let \(\mathcal K^R_{\rm parent}\) denote the retarded, gauge-fixed and constraint-reduced second variation of the parent gravitational operator about a background \(\bar g_{\mu\nu}\). It contains the \(f(R)\) and nonminimal Higgs-curvature terms already present in the action. Let \(h_{\mu\nu}=g_{\mu\nu}-\bar g_{\mu\nu}\).

The renormalised matter response is a different object:

\[
\Pi^R_{\mu\nu}{}^{\alpha\beta}(x,y)
=
\left.
\frac{\delta\langle T_{\mu\nu}(x)\rangle_{\rm ren}}
{\delta g_{\alpha\beta}(y)}
\right|_{\rm ret}.
\]

It contains the retarded stress-tensor commutator and the local contact terms generated by metric variation of the same renormalised matter action. The visible and hidden contributions, including the registered glueball channels and the SU(2) trace channel, enter once.

For an independent conserved perturbing source \(J_{\alpha\beta}\), the linear response equation is

\[
\int d^4z\,\sqrt{-\bar g(z)}
\left[
\mathcal K^R_{{\rm parent}\,AB}(x,z)
-
\Pi^R_{{\rm CTP}\,AB}(x,z)
\right]h^B(z)
=J_A(x).
\]

Where the retarded inverse exists on the gauge- and constraint-reduced physical subspace, define the Quantum Thread susceptibility by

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

The induced metric is

\[
h_{\mu\nu}(x)
=
\int d^4y\,\sqrt{-\bar g(y)}\,
\chi^R_{{\rm DQG}\,\mu\nu}{}^{\alpha\beta}(x,y)
J_{\alpha\beta}(y).
\]

Thus \(\Pi^R_{\rm CTP}\) maps a metric perturbation into an induced stress response, while \(\chi^R_{\rm DQG}\) maps an independent conserved source into a metric perturbation. They are not interchangeable kernels. The trace anomaly is already included in the hidden-sector stress tensor and response; it is not appended as a second source.

Retarded support means that the response at \(x\) depends only on source points \(y\) in the causal past of \(x\). The spin-2 response, scalaron trace response, matrix mixing and matter polarisation are channels of this one susceptibility.

The same matter effective action determines the matter equations and the matter-metric vertex. In particular,

\[
\frac{\delta\Gamma_m}{\delta g^{\mu\nu}(x)}
=
-\frac12\sqrt{-g(x)}\langle T_{\mu\nu}(x)\rangle
\]

and its mixed functional derivative with respect to a matter coordinate \(\Phi^A\) gives the reciprocal matter-metric response vertex. This is an action-derived identity, not an independently added interaction.

The CTP/2PI evolution supplies the causal time history of the renormalised correlations and self-energies. The action-derived stress-energy supplies the source that responds through \(\chi^R\). The resulting feedback closes on the same common metric.

**Single-counting convention.** The local Hessian of the parent action, including the direct metric variation of \(\zeta RX\), is assigned to \(\mathcal K^R_{\rm parent}\). The kernel \(\Pi^R_{\rm CTP}\) is the remaining renormalised retarded field-response contribution after local terms already contained in \(\mathcal K^R_{\rm parent}\) have been subtracted. Dynamical Higgs fluctuations and mixed Higgs–metric response generated by the \(\zeta\) vertex remain in the coupled CTP system; only the already-counted local parent term is excluded from \(\Pi^R_{\rm CTP}\). An alternative split is equivalent only if the complete operator \(\mathcal K^R_{\rm parent}-\Pi^R_{\rm CTP}\) is unchanged.


## 5. Conditional non-perturbative correlation estimates

The hidden-sector correlation analysis supplies conditional mathematical estimates for coarse path smoothing, block influence, covariance decay and multiscale conditional variance in the same \(SU(2)_D\) gauge measure. These estimates are auxiliary control conditions for the gauge sector; they are not an extra dynamical law, matter component or assumed numerical value in the cosmological source. Their physical use requires the uniform estimates and continuum matching stated below.

### 5.1 Exact path-density input

Let \(b=2^k\), let \(W\) denote the off-path links and let \(V_e\) be the product along coarse path \(e\). The exact path disintegration has a conditional path density \(p_e(V_e\mid W)\) with respect to Haar probability measure. For the SU(2) path estimate, define

\[
B_W=6\beta_W,
\qquad
q_W=\frac{4\beta_W}{4\beta_W+1},
\qquad
\eta_{b^{-2}}
=
48(1+6\beta_W)^2q_W^{\,b-4}.
\]

The path-product estimate gives uniform bounds on the density and its first two directional derivatives. In particular,

\[
\|p_e(\,\cdot\mid W)-1\|_\infty
\leq \eta_{b^{-2}},
\qquad
\|D_Xp_e(\,\cdot\mid W)\|_\infty
\leq B_W\eta_{b^{-2}}.
\]

When \(\eta_{b^{-2}}<1\), the path score obeys

\[
|a_e^X|
\leq
K_b,
\qquad
K_b=
\frac{B_W\eta_{b^{-2}}}{1-\eta_{b^{-2}}}.
\]

These are uniform path-smoothing inputs. By themselves, single-path closeness to Haar does not establish collective block decorrelation; the summed influence of the other cells must also be controlled.

### 5.2 Posterior block-influence stability

Let \(C^\zeta_{xy}\) be the finite-range block-influence matrix for the off-path measure, and suppose its row sum is uniformly bounded by \(\theta_\zeta<1\). Let \(S_e\) be the bounded coarse-cell neighbourhood on which the path density for link \(e\) depends. With the incidence bounds \(s_*\) and \(q_*\), define

\[
m_* = q_*(s_*-1),
\qquad
r_k=
\left(\frac{1+\eta_{b^{-2}}}{1-\eta_{b^{-2}}}\right)^{q_*},
\]

\[
L_k=2r_k-1,
\qquad
\delta_k=
\frac{\sqrt{r_k}-1}{\sqrt{r_k}+1}.
\]

The conditional-tilt stability estimate is

\[
C^\pi_{xy}(V)
\leq
L_kC^\zeta_{xy}
+
2\delta_k\,
\mathbf 1_{\{y\in N_p(x)\}},
\]

and hence

\[
\sup_x\sum_y C^\pi_{xy}(V)
\leq
L_k\theta_\zeta+2m_*\delta_k.
\]

As the path length grows and \(\eta_{b^{-2}}\to0\), \(L_k\to1\) and \(\delta_k\to0\). Thus a uniform base block-contraction estimate transfers to the path posterior at sufficiently coarse scales, with explicit multiplicative and local additive corrections.

### 5.3 Correlation decay and the direct force formulation

For a finite-range posterior influence matrix with row sum \(\theta_\pi<1\) and range \(R\), the Dobrushin covariance inequality gives decay with separation. For bounded observables supported on cell sets \(A\) and \(B\), at distance \(d(A,B)\), the influence expansion is bounded by a geometric factor proportional to

\[
\frac{|A|}{1-\theta_\pi}
\theta_\pi^{\lceil d(A,B)/R\rceil}.
\]

Applied to the path scores, whose magnitude is bounded by \(K_b\), this yields a polynomial covariance estimate of any fixed order \(p\) below the corresponding exponential-decay rate. The one-cube block-Poincaré criterion uses an order \(p>4\), together with its stated quantitative amplitude threshold.

There is also a direct fibre-force route. If \(H_c(V)\) is the induced coarse action, \(F_e^X\) is the marked-link force and \(\varsigma_V\) is the fibre law, the exact identity for distinct coarse links is

\[
D_e^X D_j^Y H_c(V)
=
-\operatorname{Cov}_{\varsigma_V}
(F_e^X,F_j^Y),
\qquad e\ne j.
\]

Uniform summability of these force covariances, together with a controlled distance tail, supplies a direct sufficient condition for the all-volume local variance estimate. This is an alternative formulation of the same correlation-control objective, not a new sector or interaction.

### 5.4 Conditional multiscale composition

The conditional-variance and projection estimates can be expressed through constants \(C_F\), \(R_D\) and \(\rho_X\). Define

\[
\sigma_{\rm split}
=
\frac{\rho_X\sqrt{R_D C_F}}{(n')^2}.
\]

The split estimate closes when

\[
\rho_X^2+\sigma_{\rm split}<1.
\]

For the multiscale recursion, suppose

\[
C_{B,j}\leq1+\epsilon_j,
\qquad
\sum_{j\geq1}\epsilon_j\leq S<\infty,
\]

and \(C_{A,j}\Gamma_{j+1}\leq A_*<\infty\) uniformly. Then the accumulated multiplicative loss is bounded by \(e^S\), and the resulting positive coercivity constant has the lower bound

\[
\bar\omega_*
\geq
\min\left(\bar\omega_0e^{-S},\frac{1}{A_*}\right)>0.
\]

These implications provide explicit, reusable quantitative criteria. Their application to the full non-Abelian Wilson measure requires uniform block-influence or fibre-force estimates, the uniform conditional-variance and projection bounds, summable scale losses, and a common continuum matching sequence. The algebraic implications are derived; the physical constants must be supplied by the corresponding non-perturbative estimates before they are used as numerical DQG inputs.

## 6. Integration into the DQG calculation chain

The integrated source and response structure is:

1. The single pure \(SU(2)_D\) action determines the renormalised gauge-field stress tensor and its Ward identities.
2. The trace anomaly supplies the gauge-invariant quantum trace of that same stress tensor.
3. The A31 glueball channels supply channel-resolved composite stress-energy, with finite-momentum form factors defined using the correct spin and normalisation.
4. The six contributions are summed once to obtain \(T_D^{\mu\nu}\).
5. CTP/2PI correlations and collision evolution determine the causal history of the source.
6. The retarded Quantum Thread susceptibility maps the complete source into the response of the existing Jordan-frame metric.
7. The scalaron, spin-2 metric sector and matter perturbations evolve together under the parent action and its conservation identities.

This interface supplies the same source to the background, perturbation, halo and observable calculations. It does not alter the A31 registry, the A44 reaction network, the R27 transport definition or the accepted inference records.

## 7. Canonical DQG 1.3 controls

The one controlling cosmological abundance remains

\[
\boxed{\Omega_D h^2=0.1149967320}.
\]

The additions in this chapter do not introduce a second abundance, change the A31 glueball spectrum, rescale the preserved occupation arrays, modify accepted MCMC chains or create a new cosmological fit. Form factors and non-perturbative correlation bounds are theoretical interfaces until their state-resolved numerical inputs and matching records are supplied.

The parent action, common Jordan-frame metric, single secluded \(SU(2)_D\) sector, six canonical configurations, summed dark-sector stress-energy and retarded Quantum Thread are components of one DQG 1.3.1 theory.
