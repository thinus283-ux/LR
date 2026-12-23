# DQG 1.3.1 — Mathematical Closure and Cross-Scale Derivations

**Status:** canonical mathematical companion to [META_THEORY.md](META_THEORY.md)  
**Theory identity:** one four-dimensional Jordan-frame action and one continuous physical model  
**Canonical abundance:** \(\Omega_D h^2=0.1149967320\)  
**Common A44 coefficient:** \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\)

This chapter strengthens the derivations connecting the existing DQG 1.3.1 action, confined-sector spectrum, collision network, quantum response, cosmological perturbations and halo observables. It is an extension of the canonical theory, not a replacement for its parent action, existing chapters, source records or numerical results. Every result below uses the same metric, one pure \(SU(2)_D\) sector, the six internal A31 configurations, the complete 21-pair collision basis, the seven registered A44 branches and the one summed dark-sector stress-energy.

The distinction between a mathematical identity, a numerical control and a physical production result is maintained throughout. An equation can define the production calculation without implying that its physical inputs have already been produced.

---

## 1. Common conventions and one-sector variables

Use signature \((-+++)\), natural units \(c=\hbar=k_B=1\), reduced Planck mass \(M_{\rm Pl}\), and the Jordan-frame metric \(g_{\mu\nu}\). Spacetime indices are Greek; hidden adjoint indices are \(a,b,c=1,2,3\); the A31 configuration index is \(i=0,\ldots,5\).

The six A31 labels identify six mass/quantum-number configurations within one confined dark-matter sector. They are not six independent sectors or six independently adjustable relic abundances. A state index is retained wherever masses, degeneracies, thresholds, reaction amplitudes or kinetic occupations differ. The gravitational source is formed once by summing the corresponding stress-energy contributions.

The common-scale registry is

| \(i\) | Configuration | \(J^{PC}\) | \(g_i\) | \(m_i\) (GeV) | \(m_i/\Lambda_D\) |
|---:|---|---:|---:|---:|---:|
| 0 | \(G_{0^{++}}\), ground | \(0^{++}\) | 1 | 0.547349400168 | 6.35000000 |
| 1 | \(G_{0^{++}}^*\) | \(0^{++}\) | 1 | 0.886818943111 | 10.28830997 |
| 2 | \(T_{2^{++}}\) | \(2^{++}\) | 5 | 0.774337990488 | 8.98337742 |
| 3 | \(P_{0^{-+}}\) | \(0^{-+}\) | 1 | 0.871039762658 | 10.10524994 |
| 4 | \(U_{2^{-+}}\) | \(2^{-+}\) | 5 | 1.015802893693 | 11.78469982 |
| 5 | \(T_{2^{++}}^*\) | \(2^{++}\) | 5 | 1.045189809746 | 12.12562815 |

Here \(\Lambda_D=0.08619675593196852\,\mathrm{GeV}\), \(m_0/\Lambda_D=6.35\), and the common scale map from the R3 mass convention to the R26 common-scale convention is \(s_c=1.0946663982107\). In particular,
\[
m_i^{\rm R26}=s_c\,m_i^{\rm R3}.
\]
The R3 source arrays retain their native mass convention and checksums. A calculation must apply this map once, and only once, when converting conventions.

The one-scale origin is the Yang–Mills dimensional-transmutation relation
\[
\Lambda_D
=\mu\exp\!\left[-\int^{g_D(\mu)}\frac{dg}{\beta_D(g)}\right]
\times C_{\rm scheme},
\]
where \(C_{\rm scheme}\) represents the specified scheme and threshold matching convention. At one loop for pure \(SU(2)\),
\[
\beta_D(g_D)
=-\frac{22}{3}\frac{g_D^3}{16\pi^2}+O(g_D^5).
\]
The dimensionless ratios \(m_i/\Lambda_D\) are fixed nonperturbative spectrum-ledger outputs. They are not six additional fit parameters.

For the registered mass shell,
\[
p^\mu p_\mu=-m_i^2,\qquad p^0>0,
\qquad
d\Pi_i=\frac{d^3p_i}{(2\pi)^3\,2E_i}.
\]
The degeneracy \(g_i\) is included exactly once: either through explicit external-state sums or through the state-summed phase-space measure, according to the amplitude convention declared by the relevant calculation.

---

## 2. Parent action: variation, trace and conservation identities

### 2.1 Action and compact definitions

The single parent action is
\[
S=\int d^4x\sqrt{-g}\left[
\frac{M_{\rm Pl}^2}{2}
\left(R+\frac{R^2}{6M_\chi^2}-2\Lambda\right)
+\mathcal L_{\rm SM}
+\zeta RX
-\frac14G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right],
\qquad X=H^\dagger H .
\]
Define
\[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,\qquad
U(R,X)=\frac{M_{\rm Pl}^2}{2}f(R)+\zeta RX,
\]
\[
\mathcal F(R,X)=\frac{\partial U}{\partial R}
=\frac{M_{\rm Pl}^2}{2}
\left(1+\frac{R}{3M_\chi^2}\right)+\zeta X .
\]
The minimally metric-coupled stress tensor is
\[
T_{\mu\nu}^{(0)}
=-\frac{2}{\sqrt{-g}}\frac{\delta S_0}{\delta g^{\mu\nu}},
\]
where \(S_0\) contains \(\mathcal L_{\rm SM}\) and the hidden Yang–Mills action, but not the explicit \(\zeta RX\) term.

### 2.2 Exact metric and trace equations

Metric variation gives
\[
\boxed{
\mathcal F R_{\mu\nu}
-\frac12g_{\mu\nu}U
+\left(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu\right)\mathcal F
=\frac12T_{\mu\nu}^{(0)} .
}
\tag{2.1}
\]
The \(\zeta RX\) contribution is already contained in \(U\) and \(\mathcal F\). It is not also inserted into \(T_{\mu\nu}^{(0)}\).

Taking the trace,
\[
\mathcal F R-2U+3\Box\mathcal F=\frac12T^{(0)} .
\]
Using \(f_R=1+R/(3M_\chi^2)\) and \(f_{RR}=1/(3M_\chi^2)\),
\[
\boxed{
\frac{M_{\rm Pl}^2}{2}
\left(\frac{\Box R}{M_\chi^2}-R+4\Lambda\right)
+\zeta(3\Box X-RX)
=\frac12T^{(0)} .
}
\tag{2.2}
\]
This is the exact scalar curvature equation following from the stated action. It does not require introducing an independent scalaron field.

For constant \(X=\bar X\) in vacuum,
\[
R_{\rm vac}
=\frac{4\Lambda}{1+2\zeta\bar X/M_{\rm Pl}^2}.
\]
In a locally constant-\(X\) background, with \(\delta X=0\) and constant background curvature, the scalar curvature mode satisfies
\[
\left(\Box-M_{\chi,\rm eff}^2\right)\delta R
=\frac{M_\chi^2}{M_{\rm Pl}^2}\delta T^{(0)},
\qquad
M_{\chi,\rm eff}^2
=M_\chi^2\left(1+\frac{2\zeta\bar X}{M_{\rm Pl}^2}\right).
\tag{2.3}
\]
The constant-\(X\) expression is a controlled reduction of the full coupled scalar equation, not a replacement for Higgs-curvature mixing.

### 2.3 Full scalar fluctuation and Higgs-curvature mixing

Let \(h_{\mu\nu}=\delta g_{\mu\nu}\), \(h=g^{\mu\nu}h_{\mu\nu}\). For any background scalar \(\bar\varphi\),
\[
\delta(\Box\bar\varphi)
=-h^{\mu\nu}\nabla_\mu\nabla_\nu\bar\varphi
-\left(\nabla_\mu h^{\mu\nu}
-\frac12\nabla^\nu h\right)\nabla_\nu\bar\varphi .
\]
Consequently,
\[
\delta(\Box R)=\bar\Box\,\delta R+\delta(\Box\bar R),
\qquad
\delta(\Box X)=\bar\Box\,\delta X+\delta(\Box\bar X).
\]
The full linearised trace equation is
\[
\boxed{
\frac{M_{\rm Pl}^2}{2}
\left[
\frac{\bar\Box\,\delta R+\delta(\Box\bar R)}{M_\chi^2}
-\delta R
\right]
+\zeta\left[
3\bar\Box\,\delta X+3\delta(\Box\bar X)
-\bar X\,\delta R-\bar R\,\delta X
\right]
=\frac12\delta T^{(0)} .
}
\tag{2.4}
\]
The variation \(\delta T^{(0)}\) includes the metric and matter variations in the minimally coupled sector. Equation (2.4) keeps the scalaron and Higgs-curvature channels coupled whenever \(\delta X\) or the background gradients are dynamically relevant.

The same variation gives
\[
\delta\mathcal F
=\frac{M_{\rm Pl}^2}{6M_\chi^2}\delta R+\zeta\delta X,
\qquad
\delta U=\bar{\mathcal F}\delta R+\zeta\bar R\,\delta X.
\tag{2.5}
\]
The Higgs equation receives the explicit variation
\[
\delta(\zeta RX)=\zeta R
\left(H^\dagger\delta H+\delta H^\dagger H\right)
+\zeta X\,\delta R .
\]
Thus the scalar fluctuation system is derived from the same parent action and the same metric variation; no independent portal field is added.

### 2.4 Bianchi identity and exact exchange relation

Taking the covariant divergence of (2.1), using the contracted Bianchi identity and the scalar commutator identity, gives
\[
\boxed{
\nabla_\mu T^{(0)\mu}{}_{\nu}
=-\zeta R\,\nabla_\nu X .
}
\tag{2.6}
\]
This is the local exchange identity in the convention that assigns \(\zeta RX\) to the curvature side. Moving that term to an effective stress tensor moves the corresponding divergence with it. The complete action-derived source remains covariantly conserved.

### 2.5 FLRW equations and regular-branch conditions

For a spatially flat FLRW metric, \(H=\dot a/a\) and \(R=6(2H^2+\dot H)\), the independent equations are
\[
6\mathcal F H^2
=\rho^{(0)}+\mathcal F R-U-6H\dot{\mathcal F},
\tag{2.7}
\]
\[
-4\mathcal F\dot H
=\rho^{(0)}+p^{(0)}
+2\ddot{\mathcal F}-2H\dot{\mathcal F}.
\tag{2.8}
\]
The regular branch requires
\[
M_*^2\equiv2\mathcal F>0,\qquad
f_{RR}>0,\qquad M_{\chi,\rm eff}^2>0
\]
in the regime where the corresponding scalar mode is used. The first inequality keeps the tensor gravitational coefficient positive; the others preserve the scalaron branch in the stated approximation.

---

## 3. Pure SU(2)D dynamics and the common-scale bound-state spectrum

### 3.1 Gauge equation, stress tensor and trace anomaly

With adjoint indices \(a=1,2,3\),
\[
G^a_{D\,\mu\nu}
=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu
+g_D\epsilon^{abc}A^b_\mu A^c_\nu,
\qquad
(D_\mu Y)^a=\nabla_\mu Y^a+g_D\epsilon^{abc}A^b_\mu Y^c .
\]
The classical Yang–Mills equation is
\[
D_\mu G_D^{a\,\mu\nu}=0,
\]
and the classical stress tensor is
\[
T_{\mu\nu}^{D}
=G^a_{D\,\mu\alpha}G_{D\,\nu}{}^{a\,\alpha}
-\frac14g_{\mu\nu}G^a_{D\,\alpha\beta}G_D^{a\,\alpha\beta}.
\]
The renormalised pure-gauge trace contains the trace anomaly
\[
T^{D\,\mu}{}_\mu
=\frac{\beta_D(g_D)}{2g_D}
\left\langle G^a_{D\,\alpha\beta}G_D^{a\,\alpha\beta}\right\rangle_{\rm ren},
\qquad
\beta_D(g_D)=-\frac{22}{3}\frac{g_D^3}{16\pi^2}+O(g_D^5).
\tag{3.1}
\]
This anomaly is part of the same hidden-sector stress tensor used in the metric equation.

### 3.2 Gauge-invariant spectrum and composite stress tensor

For gauge-invariant operators \(\mathcal O_A\) with the same quantum numbers, the Euclidean correlation matrix has a spectral representation
\[
C_{AB}(t)
=\int_{E_{\rm th}}^\infty dE\,\rho_{AB}(E)e^{-Et}
=\sum_n Z_A^{(n)}Z_B^{(n)*}e^{-m_n t}
+\text{multi-particle contributions},
\tag{3.2}
\]
where \(Z_A^{(n)}=\langle0|\mathcal O_A|n\rangle\). The finite-volume energies, variational eigenvectors and scale matching supply the common-scale spectrum ledger. The six A31 entries are configurations in this one spectrum.

The gravitational response of composite configurations is encoded in transition form factors
\[
\mathcal T_{\mu\nu}^{ij}(p',p)
=\langle G_j(p')|T^D_{\mu\nu}(0)|G_i(p)\rangle .
\tag{3.3}
\]
These form factors enter the hidden-sector retarded metric response. They are also the required input for assessing possible gravitational transition channels between different configurations.

### 3.3 One common scale, not six independent mass parameters

The common-scale mass representation is
\[
m_i=c_i\Lambda_D,
\qquad
\Lambda_D=0.08619675593196852\,\mathrm{GeV},
\]
with \(c_i\) given by the single R26 spectrum ledger in Section 1. The lightest registered state is \(G_{0^{++}}\), with \(m_0/\Lambda_D=6.35\). The remaining \(c_i\) are fixed spectrum outputs; they are not independently sampled SPARC halo parameters.

The historical R3 source mass vector is mapped to the R26 common-scale ledger by \(s_c=1.0946663982107\). Occupation arrays and source hashes remain in their original convention. For a source coordinate system in which \(m,q,T_D\) are all rescaled by a common factor \(s_c\), the momentum measure scales as \(s_c^3\), while energy density and pressure scale as \(s_c^4\), provided the dimensionless distribution is remapped consistently:
\[
q\mapsto s_c q,\quad m_i\mapsto s_c m_i,\quad T_D\mapsto s_c T_D,
\quad
n_i\mapsto s_c^3 n_i,\quad
\rho_i\mapsto s_c^4\rho_i,\quad P_i\mapsto s_c^4P_i.
\tag{3.4}
\]
These identities explain the common-scale covariance tests. They do not authorize rewriting or rescaling the stored R3 arrays.

---

## 4. CTP/2PI dynamics and the kinetic limit

### 4.1 One causal functional

The closed-time-path functional is built from one initial density operator and forward/backward histories of the same fields:
\[
Z[g^+,g^-]
=\operatorname{Tr}\!\left[
U_{g^+}(t_f,t_0)\,\widehat\rho_0\,U_{g^-}(t_f,t_0)^\dagger
\right],
\qquad S_{\rm IF}=-i\ln Z .
\]
Unitarity implies \(Z[g,g]=1\). With average/difference variables \(g_c=(g^++g^-)/2\) and \(g_\Delta=g^+-g^-\), the influence action contains the mean stress source, a retarded response kernel and a positive semidefinite noise kernel:
\[
S_{\rm IF}
=-\int_x g_{\Delta A}\langle T^A\rangle
-\int_{xy}g_{\Delta A}(x)\Pi_R^{AB}(x,y)g_{cB}(y)
+\frac{i}{2}\int_{xy}g_{\Delta A}(x)N^{AB}(x,y)g_{\Delta B}(y)+\cdots .
\tag{4.1}
\]
The local metric-variation contact terms belong to the response kernel and are required by the Ward identities.

The 2PI functional is stationary with respect to both the mean fields and full contour propagators:
\[
\frac{\delta\Gamma_{\rm 2PI}}{\delta\bar\Phi^A}=0,
\qquad
\frac{\delta\Gamma_{\rm 2PI}}{\delta G^{AB}}=0.
\]
Its functional derivatives generate the self-energies and Kadanoff–Baym equations. Their metric variation generates the renormalised stress tensor. The stress-energy ledger and the causal metric response therefore arise from the same functional.

### 4.2 Quasiparticle and Wigner reduction

The transition from two-time quantum dynamics to a one-particle kinetic equation requires a quasiparticle/gradient regime. In a narrow-pole projection for configuration \(i\), the retarded spectral density is concentrated near its mass shell:
\[
\rho_i(x,p)\simeq
2\pi Z_i(x,p)\,\operatorname{sgn}(p^0)\,
\delta\!\left(p^2+m_i^2\right).
\tag{4.2}
\]
The Wigner-transformed statistical propagator then defines \(f_i(x,p)\). The first-order gradient expansion of the Kadanoff–Baym equations gives the covariant transport operator plus gain-minus-loss collision terms. The approximation requires the spectral width to be small enough for a mass-shell description over the timescale of interest; if it is not, the full spectral kinetic equation remains the governing form.

To keep collision normalisation unambiguous, define \(\mathscr I_i\) as the invariant collision kernel on the right-hand side of
\[
p^\mu\partial_\mu f_i
-\Gamma^j{}_{\alpha\beta}p^\alpha p^\beta
\frac{\partial f_i}{\partial p^j}
=\mathscr I_i[f].
\tag{4.3}
\]
The corresponding local-frame coordinate-time collision source is \(C_i^{(t)}=\mathscr I_i/E_i\), because the time component of the invariant streaming operator is \(p^0\partial_t=E_i\partial_t\). Equivalently, if a code defines a time-normalised collision term with a prefactor \(1/(2E_i)\), its invariant right-hand side is \(2E_i C_i^{(t)}\). The factor \(1/(2E_i)\) must not be inserted a second time into the right-hand side of the invariant \(p\cdot\partial\) equation.

For \(i(p_1)+j(p_2)\leftrightarrow k(p_3)+l(p_4)\),
\[
\begin{aligned}
\mathscr I_i^{2\leftrightarrow2}(p_1)
={}&\sum_{jkl}\frac{1}{S_{kl}}
\int d\Pi_2\,d\Pi_3\,d\Pi_4\,
(2\pi)^4\delta^{(4)}(p_1+p_2-p_3-p_4)
|\mathcal M_{ij\to kl}|^2\\
&\times\left[
f_kf_l(1+f_i)(1+f_j)
-f_if_j(1+f_k)(1+f_l)
\right].
\end{aligned}
\tag{4.4}
\]
Here \(S_{kl}\) is the final-state identical-particle symmetry factor for the ordered channel convention. For a fixed incoming particle, the partner-state sum is performed once; no additional external \(1/(2E_1)\) factor belongs in this invariant \(p\cdot\partial\) equation. The A44 \(3\leftrightarrow2\) terms have five on-shell legs, the same four-momentum delta function, the declared identical-particle factors and Bose gain/loss factors. The common moment coefficient \(K_{32}\) is the normalization of the reduced A44 rate system; it does not replace the angle- and energy-resolved microscopic amplitudes.

### 4.3 Exact stress-energy moment

For the state-resolved distribution,
\[
T_i^{\mu\nu}=g_i\int dP_i\,p^\mu p^\nu f_i,
\qquad
T_D^{\mu\nu}=\sum_{i=0}^{5}T_i^{\mu\nu}.
\tag{4.5}
\]
Taking the first momentum moment of (4.3),
\[
\nabla_\mu T_D^{\mu\nu}
=\sum_i g_i\int dP_i\,p^\nu\mathscr I_i .
\tag{4.6}
\]
For an internally closed collision set, the exact four-momentum delta function gives
\[
\boxed{\sum_i g_i\int dP_i\,p^\nu
\left(\mathscr I_i^{2\leftrightarrow2}
+\mathscr I_i^{3\leftrightarrow2}\right)=0.}
\tag{4.7}
\]
Individual configuration-number moments need not vanish; the total four-momentum moment does. If a separately calculated exchange term is active in another sector, its four-vector appears with the opposite sign in the corresponding total action-derived conservation identity.

---

## 5. A44: exact reaction algebra and thermodynamics

### 5.1 Stoichiometric matrix

The forward orientation of branch \(a\) is
\[
3G_0\longrightarrow G_i+G_j,\qquad
\nu_{ka}=\delta_{ki}+\delta_{kj}-3\delta_{k0}.
\]
For the registered pair list
\[
(0,0),\ (0,1),\ (0,2),\ (2,2),\ (2,2),\ (2,2),\ (0,5),
\]
the exact stoichiometric matrix, in zero-based A31 ordering, is
\[
\boxed{
S=
\begin{pmatrix}
-1&-2&-2&-3&-3&-3&-2\\
0&1&0&0&0&0&0\\
0&0&1&2&2&2&0\\
0&0&0&0&0&0&0\\
0&0&0&0&0&0&0\\
0&0&0&0&0&0&1
\end{pmatrix}.
}
\tag{5.1}
\]
The number equations are
\[
\dot{\boldsymbol n}+3H\boldsymbol n=S\boldsymbol\gamma .
\tag{5.2}
\]
Direct linear algebra gives
\[
\operatorname{rank}S=4,\qquad
\ker S^T=\operatorname{span}\{\boldsymbol e_3,\boldsymbol e_4\}.
\tag{5.3}
\]
Thus the A44 subsystem has no number source for configurations 3 and 4. The three repeated \((2,2)\) columns are the same composition direction but retain three distinct branching weights and event rates. The seven branches are not seven independent composition directions.

Every column of \(S\) sums to \(-1\), so the total number moment obeys the useful identity
\[
\frac{d}{dt}\left(a^3\sum_i n_i\right)
=-a^3\sum_{a=1}^{7}\gamma_a .
\tag{5.4}
\]
The forward \(3\to2\) orientation reduces total particle number by one per reaction event; the inverse orientation restores it. Energy and momentum remain conserved by the exact collision integral.

### 5.2 Reaction density, affinity and entropy production

Let \(z_i=n_i/n_i^{\rm eq}\) be the Maxwell–Boltzmann fugacity ratios. For branch \(a=(i,j)\),
\[
\gamma_a
=K_{32}B_a\left(n_0^{\rm eq}\right)^3
\left(z_0^3-z_i z_j\right),
\tag{5.5}
\]
where \(\sum_a B_a=0.9999999999999999\) in the recorded input and
\[
(B_1,\ldots,B_7)=
(0.297767,\ 0.380706,\ 0.181516,\ 0.132798,\ 0.005254,\ 0.000208,\ 0.001751).
\]
The dimensions are
\[
[K_{32}]=\mathrm{GeV}^{-5},\quad
[n_0^{\rm eq}]=\mathrm{GeV}^3,\quad
[\gamma_a]=\mathrm{GeV}^4.
\]
For \(\mu_i=T_D\ln z_i\), the forward chemical affinity is
\[
\mathcal A_a=3\mu_0-\mu_i-\mu_j,\qquad
\frac{\mathcal A_a}{T_D}=\ln\frac{z_0^3}{z_i z_j}.
\tag{5.6}
\]
Therefore
\[
\gamma_a\frac{\mathcal A_a}{T_D}\geq0,
\qquad
\nabla_\mu s_D^\mu
=\sum_a\gamma_a\frac{\mathcal A_a}{T_D}\geq0,
\tag{5.7}
\]
because \((x-y)\ln(x/y)\geq0\) for \(x,y>0\). The A44 detailed-balance conditions are \(3\mu_0=\mu_i+\mu_j\) for the seven listed branches. In this subsystem they imply \(\mu_0=\mu_1=\mu_2=\mu_5=0\); \(\mu_3,\mu_4\) are not fixed by A44 alone.

### 5.3 Common temperature and energy closure

For Maxwell–Boltzmann equilibrium,
\[
n_i^{\rm eq}
=\frac{g_i m_i^2T_D}{2\pi^2}K_2(m_i/T_D),
\qquad
\bar E_i
=m_i\frac{K_1(m_i/T_D)}{K_2(m_i/T_D)}+3T_D .
\]
The common dark-sector pressure and energy density are
\[
P_D=T_D\sum_i n_i,\qquad
\rho_D=\sum_i n_i\bar E_i,\qquad
c_{V,i}=\left.\frac{\partial\bar E_i}{\partial T_D}\right|_{m_i}.
\]
From \(\dot\rho_D+3H(\rho_D+P_D)=0\) and (5.2),
\[
\boxed{
\frac{dT_D}{d\ln a}
=
\frac{-3(\rho_D+P_D)
-\sum_i\bar E_i\,dn_i/d\ln a}
{\sum_i n_i c_{V,i}},
\qquad
\frac{dn_i}{d\ln a}
=-3n_i+\frac{(S\boldsymbol\gamma)_i}{H}.
}
\tag{5.8}
\]
This equation includes the rest-mass and kinetic-energy redistribution caused by the reactions. It uses one common dark temperature and one total-sector energy ledger.

The active seven-branch A44 solver records the current common rate as \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\). The preserved [R26 common-scale ledger](../A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json) also retains its source-era field \(K_{32}=7740.3669\,\mathrm{GeV}^{-5}\). These are dated source records from different A44 rate evaluations: the current equations (5.5)–(5.8) use the active abundance-consistent value above, while the R26 ledger's original value and checksum remain preserved and are not substituted into that current solve. The source-fed moment solution reports \(\Gamma_{\rm chem}/H\simeq1\) at \(x=M_0/T_D\simeq22.2102\), and reaches the stored A44 endpoint \(x=150\) with relative abundance-consistency residual \(-9.7528456375\times10^{-8}\). The single total abundance is
\[
\Omega_D h^2
=\frac{\sum_i m_i n_i(a)a^3}{\rho_{\rm crit,0}/h^2}
=0.1149967320
\]
under the source's declared mass and critical-density convention. No density-array rescaling is used.

The marker \(x=150\) is the chemical-network endpoint. It is not, by definition, the elastic kinetic-decoupling epoch and does not prove that all heavier-configuration occupation is negligible.

---

## 6. The 21-pair basis, coupled channels and threshold completion

### 6.1 Exact pair count

The unordered incoming configuration-pair set is
\[
\mathcal P=\{(i,j):0\leq i\leq j\leq5\},
\qquad
|\mathcal P|=\frac{6(6+1)}2=21
=6\ {\rm self\!-\!pairs}+15\ {\rm mixed\ pairs}.
\tag{6.1}
\]
A self-pair denotes two collision partners in the same internal configuration. It is not a separate particle sector. Each pair is resolved by total spin \(S\), orbital angular momentum \(L\), total angular momentum \(J\), parity and charge conjugation:
\[
|s_i-s_j|\leq S\leq s_i+s_j,\qquad
|L-S|\leq J\leq L+S,
\]
\[
P_{ij}=P_iP_j(-1)^L,\qquad C_{ij}=C_iC_j.
\]
For identical integer-spin bosons,
\[
(-1)^{L+S}=+1.
\tag{6.2}
\]
The canonical A31 spin vector \((0,0,2,0,2,2)\) gives 39 spin-coupled \(L=0\) channels in ten \(J^{PC}\) blocks. Higher partial waves and tensor-induced \(L\)-mixing extend the same basis.

### 6.2 Coupled-channel unitarity

Within a conserved-symmetry block, use a unit-flux-normalised open-channel basis and a real symmetric dimensionless reaction matrix \(K(W)\):
\[
S(W)=[I+iK(W)][I-iK(W)]^{-1},
\qquad S^\dagger S=I.
\tag{6.3}
\]
Closed channels remain in the radial coupled equations through their evanescent components. When a restricted two-body calculation omits open multiparticle channels, full unitarity requires
\[
1-\sum_{\beta\in2b\ {\rm open}}|S_{\beta\alpha}|^2
=\sum_{\gamma\in{\rm multi\ open}}|S_{\gamma\alpha}|^2 .
\tag{6.4}
\]
The right-hand side is the flux that must be accounted for by the multiparticle completion; it is not a numerical correction to be discarded.

With the declared spin and identical-particle convention, the differential cross-section is
\[
\frac{d\sigma_{ij\to kl}}{d\Omega}
=\frac{1}{64\pi^2s}\frac{|p_f|}{|p_i|}
\frac{|\mathcal M_{ij\to kl}(s,\theta)|^2}{S_{kl}}.
\tag{6.5}
\]
The transport moments are
\[
\sigma_T=\int d\Omega\,(1-\cos\theta)\frac{d\sigma}{d\Omega},
\qquad
\sigma_V=\int d\Omega\,(1-\cos^2\theta)\frac{d\sigma}{d\Omega}.
\tag{6.6}
\]
Identical-boson amplitudes are symmetrised before angular integration; the identical-state factor is applied once.

### 6.3 Threshold screen and physical amplitude requirement

The first three-ground-state threshold is
\[
W_{3G}=3m_0=1.642048200504\,\mathrm{GeV},
\qquad 2m_0=1.094698800336\,\mathrm{GeV}.
\]
For incoming pair threshold \(W_{ij}=m_i+m_j\), the canonical 21-pair basis contains seven pairs with \(W_{ij}<W_{3G}\) and fourteen at or above it. This is a conservative kinematic screen. Actual \(2\leftrightarrow3\) accessibility is resolved separately by conserved \(J^{PC}\), partial waves and the three-body continuum.

The 21-pair physical-amplitude programme remains a required input to the early collisional history and kinetic handoff. The 420-row, two-variant R27 table is an effective transport result; the 65-node \(G_{0^{++}}G_{0^{++}}\) lattice result is a single-channel benchmark. Neither substitutes for physical, source-matched differential amplitudes across the 21-pair basis and the selection-rule-allowed multiparticle channels.

### 6.4 Differential-amplitude transport map and executed quadrature bridge

For the elastic differential archives consumed by the A31 reader, define the spin-averaged pair grid \(\mathcal A_{ij}(s,\mu)=\overline{|\mathcal M_{ij}(s,\mu)|^2}\), with \(\mu=\cos\theta\). The invariant energy at relativistic relative speed \(v\) is

\[
s_{ij}(v)=m_i^2+m_j^2+
\frac{2m_im_j}{\sqrt{1-(v/c)^2}}.
\tag{6.7}
\]

The archive reader's elastic differential-cross-section convention is

\[
\frac{d\sigma_{ij}}{d\Omega}
=\eta_{ij}\frac{\mathcal A_{ij}(s,\mu)}{64\pi^2s},
\qquad
\eta_{ij}=
\begin{cases}
1/2,&i=j\text{ and the archive has not already applied the identical-state factor},\\
1,&\text{otherwise}.
\end{cases}
\tag{6.8}
\]

The momentum-transfer moment is

\[
\sigma_{T,ij}=2\pi\int_{-1}^{1}(1-\mu)\frac{d\sigma_{ij}}{d\Omega}\,d\mu.
\tag{6.9}
\]

The A31 transport implementation's viscosity moment is

\[
\sigma_{V,ij}^{(P_2)}
=2\pi\int_{-1}^{1}[1-P_2(\mu)]
\frac{d\sigma_{ij}}{d\Omega}\,d\mu,
\qquad P_2(\mu)=\frac{3\mu^2-1}{2}.
\tag{6.10}
\]

Thus its saved \(\sigma_V\) convention is \(3/2\) times the alternative \((1-\mu^2)\)-weighted integral for the same differential cross-section. The convention must be retained when comparing tables; the two normalisations are related by an exact factor and do not represent different amplitudes.

The pair-mean-mass-normalised table is \(\sigma_{T,V}/\bar m_{ij}\), with \(\bar m_{ij}=(m_i+m_j)/2\), converted to \(\mathrm{cm}^2/\mathrm g\). The two potential variants are evaluated only on the common invariant-energy support of all 21 pairs. For each requested velocity node, every pair must remain inside its archive's measured \(s\)-domain; extrapolation is not used.

Test 9 executes this mapping on 128 velocity nodes and compares Gauss–Legendre angular quadrature orders 64 and 96. Its output shape is \(21\times2\times128\). The maximum relative differences are \(0.008435299871950581\) for \(\sigma_T\) and \(0.008583432898263752\) for \(\sigma_V^{(P_2)}\), both below 0.02. Both reconstructed \(M^2\) arrays match their recorded SHA-256 identities, and both rebuilt candidate archives pass the maintained structural reader. The exact run record, archive hashes and NBS inventory are in [Test 9](../A31_MCMC/source_archive/DQG13_A31_TEST9_RESULT_2026-12-23.md) and [its machine-readable result](../A31_MCMC/source_archive/DQG13_A31_TEST9_RESULT_2026-12-23.json); the full derivation and conventions are in [the R26 amplitude-to-transport bridge](R26_AMPLITUDE_TO_TRANSPORT_BRIDGE.md).

The Test 9 R26 inputs remain Born-level scalar-Yukawa candidates. Therefore this execution establishes deterministic candidate reconstruction, archive admission and candidate transport integration. It does not establish physical lattice-matched amplitudes, the full physical collision history or interacting cosmological spectra. The ten expected NBS blocks were absent from the configured Test 9 Drive input directory during the run and are listed in the execution record.

---

## 7. General collision invariants and the exact operator scope

For any active reaction \(r\), define its configuration multiplicity change
\[
\nu_{ir}=N_{ir}^{\rm out}-N_{ir}^{\rm in}.
\]
A linear number charge \(Q_c=\sum_i c_iN_i\) is conserved by the active reaction set if and only if
\[
\boxed{\nu^T c=0.}
\tag{7.1}
\]
Thus the number-charge invariant space is \(\ker\nu^T\). This is the correct general rule for a mixture with elastic conversion, number-changing reactions and open multiparticle channels.

The A44-only matrix has rank four and two independent number charges, \(N_3\) and \(N_4\). A number-preserving elastic operator that leaves each configuration count unchanged has six configuration-number invariants. Adding common energy and three-momentum gives the ten directions tested by the declared Test 6 elastic-operator preflight. If off-diagonal transitions \((i,j)\leftrightarrow(k,l)\) are activated, their vectors
\[
\nu_r=-e_i-e_j+e_k+e_l
\]
are added to the active reaction matrix, and the number-charge null space is recomputed. The full collision operator is not assigned the Test 6 invariant count unless its active reaction graph has that same null space.

Under detailed balance the linearised collision operator is nonnegative in its weighted inner product:
\[
\delta C=-\bar f\,\mathsf L\chi,\qquad
\langle\chi,\mathsf L\chi\rangle_{\bar f}\geq0.
\tag{7.2}
\]
Its null space is the span of the active collision invariants. All non-conserved modes have nonnegative relaxation eigenvalues \(\gamma_r\). This supplies the rigorous definition of the relaxation spectrum used by the kinetic-decoupling calculation.

---

## 8. Retarded metric response and Einstein–Boltzmann evolution

**Solver implementation status: COMPLETE.** The maintained Einstein–Boltzmann software core, including the configuration-resolved 21-pair collision/linear-response module, Jordan-frame metric-source interface, mode integrator and CLASS bridge, is implemented and its embedded physical-kinetics regression suite records **17/17 passed**. The separate source-validated full physical production run has its own input and full-history execution record. That production milestone does not mean that the solver software is absent, invalid or awaiting construction; see [the implementation record](EINSTEIN_BOLTZMANN_SOLVER_IMPLEMENTATION_AND_EXECUTION_BOUNDARY_2026-12-22.md).

### 8.1 The same metric susceptibility

Let \(\mathcal K_{\rm parent}^R\) be the gauge-fixed, constraint-reduced retarded Hessian of the parent gravitational action, with the local \(\zeta RX\) Hessian counted once. Let \(\Pi_{\rm CTP}^R\) be the remaining renormalised retarded stress response, including the contact terms required by the Ward identity in the same convention. The response of the one Jordan-frame metric is
\[
\boxed{
\chi_{\rm DQG}^R
=\left[\mathcal K_{\rm parent}^R-\Pi_{\rm CTP}^R\right]^{-1}_{\rm ret}.
}
\tag{8.1}
\]
The induced source and metric perturbation are related by the retarded convolution. The response has support only in the causal future, \(\chi^R(x,y)=0\) unless \(x\in J^+(y)\). This is the Quantum Thread: the dressed response of the existing metric, not a second metric or an additional force.

### 8.2 Linearised massive-particle hierarchy

In conformal Newtonian gauge,
\[
ds^2=a^2(\eta)\left[-(1+2\psi)d\eta^2+(1-2\phi)\delta_{ij}dx^i dx^j\right],
\qquad
\epsilon_i(q,a)=\sqrt{q^2+a^2m_i^2}.
\]
Write \(f_i=\bar f_i(q,\eta)[1+F_i(k,q,\mu,\eta)]\). In the conformal-time, energy-divided collision convention,
\[
\dot F_i+ik\mu\frac{q}{\epsilon_i}F_i
+\frac{d\ln\bar f_i}{d\ln q}
\left(\dot\phi-ik\mu\frac{\epsilon_i}{q}\psi\right)
=\mathcal C_i^{(1)}.
\tag{8.2}
\]
Expanding
\[
F_i(\mu)=\sum_{\ell=0}^\infty(-i)^\ell(2\ell+1)F_{i\ell}P_\ell(\mu)
\]
gives the configuration-resolved hierarchy. The collision monopole and dipole must satisfy the total energy and momentum identities; higher multipoles carry angular redistribution and anisotropic stress. The metric is sourced by the summed state moments and the visible-sector moments, with the scalaron/Higgs response obtained from the same linearised parent equation.

### 8.3 Mode-dependent kinetic handoff

For a non-conserved collision eigenmode \(r\), define
\[
\tau_r(a_1,a_2)
=\int_{\ln a_1}^{\ln a_2}d\ln a\,\frac{\gamma_r(a)}{H(a)}.
\tag{8.3}
\]
For Fourier mode \(k\), the streaming scale is \(k/(aH)\). A collisionless handoff is allowed only when the relevant non-conserved modes have sufficiently small remaining optical depth, physical velocity-domain coverage supports the collision integral over the interval, and the metric and visible-sector constraints are passed consistently. The A44 chemical endpoint \(x=150\) is not itself the elastic kinetic-decoupling time.

At the handoff surface \(a_{\rm kd}\), the same distributions and moments are matched:
\[
f_i^{\rm Boltzmann}(q,a_{\rm kd})
=f_i^{\rm Vlasov}(q,a_{\rm kd}),
\]
with density, momentum, pressure and anisotropic stress continuous. This is a change of numerical representation, not a new matter component.

---

## 9. Collisionless Vlasov–Poisson limit and half-pipe dynamics

### 9.1 Correct nonrelativistic Hamiltonian

For a particle in the weak-field nonrelativistic limit, use comoving position \(\mathbf x\), canonical comoving momentum \(\mathbf q\), and conformal time \(\eta\). Up to an irrelevant rest-energy term and the order retained in the Newtonian limit, the conformal Hamiltonian is
\[
H_i^{\rm conf}(\mathbf x,\mathbf q,\eta)
=\frac{q^2}{2am_i}+a m_i\psi(\mathbf x,\eta).
\tag{9.1}
\]
Hamilton's equations give
\[
\frac{d\mathbf x}{d\eta}=\frac{\mathbf q}{am_i},
\qquad
\frac{d\mathbf q}{d\eta}=-am_i\nabla_{\mathbf x}\psi .
\]
The collisionless distribution therefore obeys
\[
\frac{\partial f_i}{\partial\eta}
+\frac{\mathbf q}{am_i}\cdot\nabla_{\mathbf x}f_i
-am_i\nabla_{\mathbf x}\psi\cdot\nabla_{\mathbf q}f_i=0.
\tag{9.2}
\]
The common potential satisfies
\[
\nabla_{\mathbf x}^2\psi
=4\pi G a^2
\left[\bar\rho_b\delta_b+\sum_i\bar\rho_i\delta_i\right].
\tag{9.3}
\]
Liouville's theorem conserves phase-space density along characteristics. Shell crossing occurs when the Lagrangian map loses local invertibility; the Eulerian density is then the sum over streams at the same position.

### 9.2 Orbital energy and phase mixing

For a branch in a static spherical potential,
\[
\ddot r-\frac{L^2}{r^3}=-\frac{\partial\Phi}{\partial r},
\qquad
\mathcal E=\frac12\dot r^2+\frac{L^2}{2r^2}+\Phi(r),
\qquad
\frac{d\mathcal E}{dt}=0.
\tag{9.4}
\]
For a time-dependent self-consistent potential,
\[
\frac{d\mathcal E}{dt}=\frac{\partial\Phi}{\partial t}.
\tag{9.5}
\]
An outward bound stream loses radial speed while climbing the potential, reaches a turning point with \(\dot r=0\), and accelerates inward in the same field. Different orbital phases occupy the same radius with different velocities and generate phase-space folds and phase mixing.

For total density \(\rho\), bulk velocity \(\mathbf u\), and resolved streams \(s\), the coarse-grained stress is
\[
\Pi_{ij}
=\sum_s\rho_s(u_{s,i}-u_i)(u_{s,j}-u_j).
\tag{9.6}
\]
It is a momentum flux, not an extra force and not a late-time binary collision term.

---

## 10. King–Michie halo as the equilibrium closure of the same source

This section gives the exact phase-space density and dimensionless equations implemented by the 20 December matched-nuisance SPARC solver. It describes one anisotropic halo distribution and one total halo density, not six separately fitted halo fluids.

### 10.1 The distribution function and density integral

Let \(\mathcal E=\Psi(r)-v^2/2\) be the relative binding energy measured from the outer truncation surface, and let \(L=r v_t\) be angular momentum per unit mass. The lowered anisotropic King–Michie distribution is
\[
\boxed{
f(\mathcal E,L)
=f_0\left(e^{\mathcal E/\sigma_K^2}-1\right)
\exp\!\left[-\frac{L^2}{2r_a^2\sigma_K^2}\right]
\Theta(\mathcal E).
}
\tag{10.1}
\]
Here \(\sigma_K\) is the velocity scale and \(r_a\) is the anisotropy radius. The angular-momentum factor suppresses tangential motion as \(r/r_a\) grows, producing radial anisotropy.

Define
\[
W(r)=\frac{\Psi(r)}{\sigma_K^2},\qquad
k(r)=\left(\frac{r}{r_a}\right)^2,\qquad
y=\frac{v_t^2}{2\sigma_K^2},\qquad z=W-y.
\]
Integrating the radial velocity analytically gives
\[
\int_{-\sqrt{2\sigma_K^2z}}^{+\sqrt{2\sigma_K^2z}}
dv_r\left[
e^{z-v_r^2/(2\sigma_K^2)}-1
\right]
=
\sqrt{2\pi}\,\sigma_K
\frac{z^{3/2}}{\Gamma(5/2)}
\,{}_1F_1\!\left(1;\frac52;z\right).
\tag{10.2}
\]
The remaining tangential integral is the dimensionless density kernel
\[
\mathcal I(W,k)
=\int_0^Wdy\,
e^{-ky}\,
\frac{(W-y)^{3/2}}{\Gamma(5/2)}
\,{}_1F_1\!\left(1;\frac52;W-y\right).
\tag{10.3}
\]
Thus
\[
\rho_h(r)=2\pi\sqrt{2\pi}\,f_0\sigma_K^3
\,\mathcal I(W(r),k(r)).
\tag{10.4}
\]
At the centre \(k(0)=0\). The identity
\[
\mathcal I(W,0)
=\frac{W^{5/2}}{\Gamma(7/2)}
\,{}_1F_1\!\left(1;\frac72;W\right)
\tag{10.5}
\]
is the normalization used by the solver. Writing \(\rho_0=\rho_h(0)\),
\[
\boxed{
\rho_h(r)=\rho_0
\frac{\mathcal I(W(r),(r/r_a)^2)}
{\mathcal I(W_0,0)}.
}
\tag{10.6}
\]
Equations (10.3)–(10.6) are the density evaluation implemented by the solver's **den(W,k)** integral and its central normalization.

The velocity moments follow from the same distribution:
\[
\rho_h\sigma_r^2
=\int d^3v\,v_r^2 f,\qquad
\rho_h(\sigma_\theta^2+\sigma_\phi^2)
=\int d^3v\,v_t^2 f,
\]
\[
\beta(r)
=1-\frac{\sigma_\theta^2+\sigma_\phi^2}{2\sigma_r^2}.
\tag{10.7}
\]
No separate anisotropic stress law is added to the distribution.

### 10.2 Dimensionless self-consistent mass–potential system

Let \(M\) and \(R\) be the reference halo mass and radius, \(x=r/R\), and define
\[
m(x)=\frac{M_h(<Rx)}{M},\quad
s=\frac{\sigma_K^2}{GM/R},\quad
a=\frac{r_a}{R},\quad
D=\frac{4\pi R^3\rho_0}{M}.
\]
For the effective Plummer baryonic contribution and the positive-\(\Lambda\) acceleration, define
\[
\mu=\frac{M_b}{M},\qquad
b=\frac{R_e}{R},\qquad
\lambda=\frac{H_\Lambda^2R^3}{GM}.
\]
With \(W_0=W(0)\), the coupled equations are
\[
\boxed{
\frac{dW}{dx}
=-\frac{1}{s}
\left[
\frac{m(x)}{x^2}
+\frac{\mu x}{(x^2+b^2)^{3/2}}
-\lambda x
\right],
}
\tag{10.8}
\]
\[
\boxed{
\frac{dm}{dx}
=D x^2
\frac{\mathcal I(W,(x/a)^2)}{\mathcal I(W_0,0)}.
}
\tag{10.9}
\]
The first equation is the radial force equation in dimensionless form; the second is mass continuity for the King–Michie density. Their regular central expansion is
\[
m(x)=\frac{D}{3}x^3+O(x^5),
\qquad
W(x)=W_0-\frac{D/3+\mu/b^3-\lambda}{2s}x^2+O(x^4).
\tag{10.10}
\]
This is the central initialisation used by the radial solver.

### 10.3 First-saddle boundary and fitted coordinates

The first outer force-balance saddle \(x_s\) is the first positive root of
\[
\boxed{
C_{\rm force}(x_s)
\equiv
\frac{m(x_s)+\mu x_s^3/(x_s^2+b^2)^{3/2}}{x_s^2}
-\lambda x_s=0.
}
\tag{10.11}
\]
The lowered distribution truncates at that saddle:
\[
\boxed{C_s(\theta_K)\equiv W(x_s;\theta_K)=0.}
\tag{10.12}
\]
The enclosed dark mass fraction must also satisfy \(m(x_s)\leq1\), and the largest observed radius must lie inside the physical integration boundary.

For each galaxy the three equilibrium coordinates are
\[
\theta_{K,g}
=\left(\ln W_{0,g},\ \ln s_g,\ \ln D_g\right).
\tag{10.13}
\]
They obey the one saddle equality (10.12), leaving two effective halo-state degrees of freedom. The anisotropy ratio is fixed by the common reference value
\[
a=\frac{r_a}{R}
=\frac{7.794021461447332}{99.56763250466726}
=0.07827866612256734.
\tag{10.14}
\]
The quantities \(\mu,b,\lambda\) are computed from the baryonic data and the canonical cosmological background; they are not additional free halo coordinates.

The three observational nuisance coordinates are
\[
\nu_g=(\log_{10}\Upsilon_g,\ x_{D,g},\ x_{i,g}),
\tag{10.15}
\]
where \(x_D\) and \(x_i\) are standardized distance and inclination offsets from the SPARC Table 1 values. The Gaussian penalty is
\[
\chi^2_{\rm prior}
=\left(\frac{\log_{10}\Upsilon_g}{0.10}\right)^2+x_{D,g}^2+x_{i,g}^2.
\tag{10.16}
\]
The effective continuous parameter count is therefore
\[
k_g=3\ \text{halo coordinates}
-1\ \text{saddle equality}
+3\ \text{nuisance coordinates}
=5.
\tag{10.17}
\]
The common anisotropy ratio and the cosmological/baryonic dimensionless inputs are fixed or derived, not additional per-galaxy fit parameters.

### 10.4 SPARC force projection

For the fitted distance ratio \(d=D/D_0\) and corrected inclination \(i\),
\[
r=d\,r_0,\qquad
V_{\rm obs,corr}=V_{\rm obs}\frac{\sin i_0}{\sin i},
\qquad
e_{\rm corr}=e_0\frac{\sin i_0}{\sin i}.
\]
The code's signed-square baryonic convention is
\[
V_{\rm bar}^2
=d\left[
V_{\rm gas}|V_{\rm gas}|
+\Upsilon\left(
0.5V_{\rm disk}|V_{\rm disk}|
+0.7V_{\rm bulge}|V_{\rm bulge}|
\right)
\right].
\tag{10.18}
\]
The gas force term already contains the SPARC helium correction; it is not multiplied by 1.33 a second time in this velocity expression. The halo and total prediction are
\[
V_h^2(r)=\frac{GM\,m(r/R)}{r},
\qquad
V_{\rm model}^2(r)=V_h^2(r)+V_{\rm bar}^2(r)-H_\Lambda^2r^2.
\tag{10.19}
\]
The likelihood uses the corrected measured velocities and uncertainties:
\[
\chi^2_{\rm data}
=\sum_g\sum_{n\in g}
\left[
\frac{V_{{\rm model},g,n}-V_{{\rm obs,corr},g,n}}
{e_{{\rm corr},g,n}}
\right]^2.
\tag{10.20}
\]
The MAP objective adds the Gaussian nuisance penalty; the reported data \(\chi^2\) remains the unpenalised statistic.

The matched-nuisance model uses the registered stellar and baryonic mass conversions, including \(M_\star=0.5\,L\,10^9\,\Upsilon\,d^2\), \(M_{\rm gas}=1.33\,M_{\rm HI}\,10^9d^2\), the recorded halo-to-stellar population relation, and \(M=(1-f_b)M_h\). The reference radius follows \(R=R_{\rm ref}(M/10^{11}M_\odot)^{1/3}\), while \(H_\Lambda^2\) and \(f_b\) are derived from the single canonical background.

The 20 December scorecard remains the recorded result: 175 galaxies, 3,391 radii, \(\chi^2_{\rm data}=8,983.748747672114\), nominal reduced data statistic \(3.5706473559905065\), pooled RMS \(10.276688071462267\) km/s, pooled MAE \(4.8302565244120546\) km/s, median galaxy RMS \(3.359967313792024\) km/s, mean galaxy RMS \(5.09898385490587\) km/s, and 175/175 physical-feasibility passes. This mathematical description does not alter the original fit outputs.

---

## 11. One conservation chain from the action to the halo

The theory's cross-scale structure can be expressed as a sequence of exact identities and controlled projections:

1. The parent-action variation gives the Jordan metric equation (2.1), trace equation (2.2), full scalar fluctuation (2.4) and Bianchi exchange identity (2.6).
2. The renormalised \(SU(2)_D\) theory supplies one gauge-invariant spectrum and the composite stress tensor; the common-scale registry fixes the six internal configurations.
3. The CTP/2PI stationary functional supplies the causal stress source, self-energies, response/noise kernels and collision amplitudes.
4. The mass-shell/Wigner projection gives the covariant kinetic equations; exact collision moments produce the stress-energy identity (4.7).
5. The A44 number-changing subset is governed by the exact matrix \(S\), rate system and entropy production (5.1)–(5.8).
6. The elastic/inelastic scattering basis retains all 21 incoming configuration pairs, the symmetry-resolved coupled channels and the required multiparticle completion.
7. The collision operator's active reaction matrix determines its exact number-charge null space; its energy-momentum moments remain exact invariants.
8. The retarded metric susceptibility and Einstein–Boltzmann hierarchy evolve the same total source, with mode-dependent optical depth selecting the kinetic handoff.
9. The matched distributions obey the Hamiltonian Vlasov–Poisson system after collisions become dynamically negligible.
10. The King–Michie equilibrium, first-saddle condition, rotation-curve projection and lensing integrals connect the same total halo source to galaxy observables.

The equations do not equate the different regimes. Each transition has an explicit matching condition and its own physical-input gate.

---

## 12. Fixed numerical records and execution boundaries

The following existing records remain fixed by this mathematical extension:

- \(\Omega_D h^2=0.1149967320\), the common \(K_{32}\), the R26 common-scale ledger and all six masses/degeneracies.
- The original R3 occupation arrays, including the \((459,6,2401)\) R3 v2 schema and original SHA-256 identity; no occupation array is rescaled or rewritten.
- The full 21-pair R27 transport records, their two effective variants, velocity nodes, 420 entries, matrices and recorded 18/18 configured integration checks.
- Test 6's 23/23 linear-operator preflight at its declared operator scope.
- Test 7's 17/17 software regression and separately recorded physical-input gate.
- Test 8's 39-channel, ten-block \(L=0\) basis and numerical unitarity preflight.
- The accepted MCMC record \(R-1=0.019160\), 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance.
- Every existing SPARC-175 scorecard, including the 20 December matched-nuisance results and the separately defined held-out, bootstrap and pilot records.
- Every previously closed R0–R5 derivation and successful validation record.

The physical production chain still requires source-validated differential amplitudes over the full 21-pair basis, the symmetry-allowed multiparticle amplitudes, the full momentum/angle/time collision history, the bidirectional metric/visible-sector mode evolution and the resulting interacting observable spectra. Effective transport tables, single-channel lattice anchors and software regressions keep their own scopes and are not promoted into those physical-production results.

---

## 13. Canonical chapter map

| Theory layer | Primary chapter | Mathematical role |
|---|---|---|
| Parent action and field variation | [META_THEORY.md](META_THEORY.md) | Definition of the one Jordan-frame theory |
| Quantum initial state and CTP/2PI | [CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md) | Causal effective action, self-energies, response and noise |
| Gauge stress tensor and composite response | [GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md](GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md) | Trace anomaly, form factors and retarded response |
| State-pair basis and physical amplitudes | [SU2_LATTICE_EVIDENCE_AND_SCATTERING_INTERFACE.md](SU2_LATTICE_EVIDENCE_AND_SCATTERING_INTERFACE.md) and [A31/COUPLED_CHANNELS.md](../A31_MCMC/COUPLED_CHANNELS.md) | 21-pair basis, symmetry blocks, thresholds and amplitude inputs |
| A44 and configuration kinetics | [COVARIANT_KINETIC_AND_GRAVITY_CLOSURE.md](COVARIANT_KINETIC_AND_GRAVITY_CLOSURE.md) | Collision integrals, conservation, reaction moments and perturbations |
| Multistream and halo dynamics | [INTERACTING_KINETIC_GRAVITY_AND_MULTISTREAM_DYNAMICS.md](INTERACTING_KINETIC_GRAVITY_AND_MULTISTREAM_DYNAMICS.md) | Kinetic-to-Vlasov handoff and gravitational evolution |
| Galaxy-scale equilibrium and SPARC | [SPARC175 execution report](OBSERVATIONAL_VALIDATION/SPARC175/META_THEORY_MATCHED_NUISANCE_2026-12-20.md) | Exact King–Michie profile, nuisance protocol and observed scorecard |
| Numerical results | [Completed research and evidence ledger](COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md) | Preserved passes, execution scopes and source identities |

This chapter is the mathematical derivation companion to the same DQG 1.3.1 theory. It adds explicit identities and source-to-equation links without removing, renaming or replacing existing chapters, results, datasets or validation records.
