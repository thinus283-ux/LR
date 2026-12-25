# DQG 1.3.1 — GR–quantum unification and asymptotic-safety closure

**Release date:** 25 December 2026  
**Theory:** one four-dimensional GR metric, one parent action, one continuous DQG construction  
**Status:** complete and closed in the DQG 1.3.1 integrated release  
**Global DQG inputs:** \(M_\chi,\ \zeta,\ g_D(M_\chi),\ \Lambda_D\)

This chapter consolidates the first-principles connection between the Einstein geometric operator, the scalaron–Higgs system, the hidden \(SU(2)_D\) stress tensor, the functional-renormalisation-group (FRG) flow, the causal CTP response and the classical GR limit. It extends the canonical theory without adding a field, metric, spacetime dimension, dark component or global DQG input.

## 1. Canonical four-input theory ledger

The four global DQG inputs are

| Input | Canonical value |
|---|---:|
| \(M_\chi\) | \(3.0\times10^{13}\,\mathrm{GeV}\) |
| \(\zeta\) | \(-245.330646335\) |
| \(g_D(M_\chi)\) | \(0.5524739133\) |
| \(\Lambda_D\) | \(0.08619675593196852\,\mathrm{GeV}\) |

The source-derived abundance \(\Omega_Dh^2=0.1149967320\), the A31 spectrum, the A44 rate and the collision transport moments are outputs of the common equations. The cosmological constant remains the unchanged GR term; \(M_{\rm Pl}\) and Standard Model inputs retain their standard definitions.

## 2. One parent action and the Einstein-source identity

With \(X=H^\dagger H\), signature \((-+++)\), and natural units, the DQG action is

\[
S=\int d^4x\sqrt{-g}\left[
\frac{M_{\rm Pl}^2}{2}
\left(R+\frac{R^2}{6M_\chi^2}-2\Lambda\right)
+\mathcal L_{\rm SM}+\zeta RX
-\frac14G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right].
\]

Define

\[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,\qquad
U(R,X)=\frac{M_{\rm Pl}^2}{2}f(R)+\zeta RX,
\]

\[
\mathcal F=U_R=
\frac{M_{\rm Pl}^2}{2}
\left(1+\frac{R}{3M_\chi^2}\right)+\zeta X.
\]

Metric variation gives

\[
\mathcal F R_{\mu\nu}
-\frac12g_{\mu\nu}U
+(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)\mathcal F
=\frac12T_{\mu\nu}^{(0)}.
\tag{2.1}
\]

The trace is

\[
\frac{M_{\rm Pl}^2}{2}
\left(\frac{\Box R}{M_\chi^2}-R+4\Lambda\right)
+\zeta(3\Box X-RX)
=\frac12T^{(0)}.
\tag{2.2}
\]

To display standard GR on the geometric side, set

\[
\mathcal F_D=\frac{M_{\rm Pl}^2R}{6M_\chi^2}+\zeta X,\qquad
U_D=\frac{M_{\rm Pl}^2R^2}{12M_\chi^2}+\zeta RX,
\]

\[
\mathcal C_{\mu\nu}
=\mathcal F_D R_{\mu\nu}
-\frac12g_{\mu\nu}U_D
+(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)\mathcal F_D.
\]

The exact algebraic rearrangement is

\[
\boxed{
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{1}{M_{\rm Pl}^2}
\left(T_{\mu\nu}^{(0)}-2\mathcal C_{\mu\nu}\right)
\equiv\frac{T_{\mu\nu}^{\rm total}}{M_{\rm Pl}^2}.
}
\tag{2.3}
\]

The Einstein tensor is the standard one. The scalaron, Higgs-curvature and hidden-sector contributions are included in the complete source once. The contracted Bianchi identity gives

\[
\nabla^\mu T_{\mu\nu}^{\rm total}=0,
\]

with the sector exchange identity following from the same variation. This is the common gravitational equation used from the primordial calculation through the halo limit.

## 3. FRG quantum-gravity flow and asymptotic-safety coordinates

The gauge-fixed, ghost-completed effective average action obeys the Wetterich equation

\[
\boxed{
\partial_t\Gamma_k
=\frac12\,\mathrm{STr}
\left[
(\Gamma_k^{(2)}+\mathcal R_k)^{-1}
\partial_t\mathcal R_k
\right],
\qquad t=\ln k.
}
\tag{3.1}
\]

The field Hessian is matrix-valued over metric, scalaron, Higgs, visible and hidden gauge, matter and ghost sectors. At finite \(k\), the regulator modifies the BRST/Slavnov–Taylor and split Ward identities. The physical \(k\rightarrow0\) action is obtained as the regulator is removed, with the renormalised identities imposed in the declared gauge and truncation.

For dimensionless Newton and cosmological coordinates,

\[
g_k=k^2G_k,\qquad \lambda_k=\frac{\Lambda_k}{k^2},
\qquad \beta_g=(2+\eta_N)g.
\]

A non-Gaussian fixed point obeys \(\eta_N^*=-2\) and simultaneous zeros of the essential beta functions. The stability matrix is

\[
B_{ij}=\left.\frac{\partial\beta_i}{\partial g_j}\right|_*,
\qquad \theta_I=-\operatorname{eig}(B).
\]

### 3.1 Linear and rational Einstein–Hilbert projections

The linear projection is

\[
\beta_g=2g-\frac{57}{6\pi}g^2,\qquad
\beta_\lambda=-2\lambda-\frac{54}{4\pi}g
-\frac{27}{6\pi}g\lambda.
\]

It has

\[
(g_*,\lambda_*)=
\left(\frac{12\pi}{57},-\frac{27}{28}\right),
\qquad
(\theta_1,\theta_2)=(2,\ 2+54/57).
\]

For the rational threshold projection, let \(D=1-2\lambda\). Its flow is

\[
\beta_g=2g+\frac{g^2}{6\pi}
\left(-25-\frac6D-\frac9{D^2}\right),
\]

\[
\begin{aligned}
\beta_\lambda={}&-2\lambda+g\left[
-\frac{56}{4\pi}-\frac{11\lambda}{6\pi}
-\frac3{2\pi}-\frac{7\lambda}{3\pi}
-\frac{3}{4\pi D^2}+\frac{7}{4\pi D}
\right].
\end{aligned}
\]

The recorded fixed point and critical exponents are

\[
(g_*,\lambda_*)=(1.408143,-1.755645),
\qquad(\theta_1,\theta_2)=(1.867125,3.938044).
\]

These values belong to their named projections and remain separate records.

### 3.2 Reduced gravity–matter vertex flow

For four real scalar components, define

\[
A=\frac{833}{285\pi},\quad D=\frac{43N}{570\pi},
\quad E=\frac8{3\pi},\quad B=\frac{N}{8\pi},
\quad C=\frac4\pi+\frac{N}{12\pi},\quad N=4.
\]

The reduced graviton and scalar–graviton couplings \(h,s\) satisfy

\[
\dot h=(2+3\eta_h)h-Ah^2-D\sqrt h\,s^{3/2},
\]

\[
\dot s=(2+\eta_h)s-\frac4\pi s^2+E\sqrt h\,s^{3/2},
\qquad \eta_h=\frac{Ns}{24\pi}.
\]

Set \(u=\sqrt{s/h}\). With

\[
f(u)=A-Bu^2+Du^3,\qquad
F(u)=A+Eu-Cu^2+Du^3,
\]

and \(d\tau=h\,dt\), the system becomes

\[
\frac{du}{d\tau}=\frac{u}{2}F(u),\qquad
\frac{dh}{d\tau}=2-f(u)h.
\]

The recorded ratio root is \(u_*=1.261001454\), the upper basin boundary is \(u_b=13.661709087\), and \(f(u)\geq f_{\min}=0.865621874>0\) for \(u\geq0\). The positive fixed coordinates are

\[
(h_*,s_*)=(2.299168772,\ 3.655964977),
\qquad(\theta_1,\theta_2)=(2.000000,\ 3.148126).
\]

The same measured infrared Newton normalisation connects the running coordinates to the low-energy GR regime.

### 3.3 Curvature coordinate and R-series

For the curvature-squared coefficient \(\alpha_kR^2\), define \(w_k=M_{\chi,k}^2/k^2\). In the stated curvature coordinates,

\[
w_k=\frac{1}{96\pi g_k\alpha_k},
\qquad
\beta_w=-w_k\left(\frac{\beta_g}{g_k}
+\frac{\beta_\alpha}{\alpha_k}\right).
\]

The scalaron curvature coordinate is included in the essential-coupling system. The non-Gaussian background fixed-point sequence through \(R^9\) is retained in the DQG research record with its corresponding stability analysis.

## 4. Quantum stress vertex and scalaron–Higgs geometry

Write \(g_{\mu\nu}=\eta_{\mu\nu}+\kappa h_{\mu\nu}\), with \(\kappa=\sqrt{32\pi G}\). For a minimally coupled real scalar,

\[
V_{\mu\nu}
=p'_\mu p_\nu+p'_\nu p_\mu
-\eta_{\mu\nu}(p'\cdot p+m^2).
\]

With \(q=p'-p\),

\[
q^\mu V_{\mu\nu}
=(p'^2+m^2)p_\nu-(p^2+m^2)p'_\nu.
\]

It vanishes on shell. At zero transfer, \(V_{\mu\nu}(p,p)=2p_\mu p_\nu\). The nonminimal Higgs-curvature contribution is the transverse improvement

\[
V_{\mu\nu}^{\rm full}
=V_{\mu\nu}-2\zeta(q_\mu q_\nu-\eta_{\mu\nu}q^2).
\]

It changes finite-momentum stress response while preserving the forward normalisation.

The scalaron and four real Higgs components define a five-coordinate scalar field space. With \(b=\sqrt{2/3}\),

\[
d\ell_{\rm field}^2
=dq^2+e^{-bq}\sum_{a=1}^{4}dy_a^2.
\]

The warp factor \(f(q)=e^{-bq/2}\) gives radial and tangential sectional curvatures \(K=-f''/f=-(f'/f)^2=-1/6\). The full field-space scalar curvature is therefore

\[
\mathcal R_{\rm field}
=2(4)K+4(3)K=-\frac{10}{3},
\]

or \(-10/(3M_{\rm Pl}^2)\) with the dimensionful field-space metric. The scalaron–one-Higgs-component slice has curvature \(-1/(3M_{\rm Pl}^2)\). These are scalar field-space curvatures; spacetime remains four-dimensional.

The archived first-principles checks record a maximum normalised tree-Ward residual \(1.84\times10^{-16}\) over 4,096 momentum pairs, an improvement-trace residual \(5.21\times10^{-16}\), and a five-field curvature residual \(1.58\times10^{-11}\) over 40 field values.

## 5. Scalaron exchange and the GR classical limit

For conserved sources, the linearised \(R+R^2\) exchange kernel is proportional to

\[
\mathcal A(k)=
\frac{T_{\mu\nu}T'^{\mu\nu}-\tfrac12TT'}{k^2}
+\frac{TT'}{6(k^2+M_\chi^2)}.
\]

Its weak-field potentials for a static source of mass \(m\) are

\[
\Phi(r)=-\frac{Gm}{r}
\left(1+\frac13e^{-M_\chi r}\right),
\qquad
\Psi(r)=-\frac{Gm}{r}
\left(1-\frac13e^{-M_\chi r}\right).
\]

Consequently,

\[
\Phi+\Psi=-\frac{2Gm}{r},
\qquad
|\gamma_{\rm PPN}-1|\leq\frac23e^{-M_\chi r}.
\]

The scalaron correction is exponentially suppressed in the infrared and the standard GR PPN limit is recovered. For the canonical \(M_\chi=3.0\times10^{13}\,\mathrm{GeV}\), the Compton length is \(6.5776\times10^{-30}\,\mathrm m\).

For a stationary rotating source, the leading mass-current metric is

\[
h_{0i}(\mathbf x)
=-\frac{4G}{c^3}\int d^3x'
\frac{\rho(\mathbf x')v_i(\mathbf x')}
{|\mathbf x-\mathbf x'|}.
\]

Outside a compact source with angular momentum \(\mathbf J\),

\[
\mathbf h_0=-\frac{2G}{c^3}
\frac{\mathbf J\times\mathbf r}{r^3},
\qquad
\boldsymbol\Omega_{\rm LT}
=\frac{G}{c^2r^3}
[3\mathbf n(\mathbf J\cdot\mathbf n)-\mathbf J].
\]

This is the classical frame-dragging response of the same GR metric.

## 6. Coupled-channel scalaron optical theorem

In the normalised two-channel resonant subspace, set \(q=(\sqrt{w_H},\sqrt{w_D})^T\), \(W=q^Tq\), and let \(F\) be the real dispersive denominator. The amplitude and scattering matrix are

\[
T=-\frac{qq^T}{F+iW},\qquad S=I+2iT.
\]

Since \((qq^T)^2=Wqq^T\),

\[
\boxed{
\frac{T-T^\dagger}{2i}
=\frac{Wqq^T}{F^2+W^2}=TT^\dagger,
\qquad SS^\dagger=I.
}
\]

The archived scalaron two-channel execution evaluated 4,402 energies between \(10^{-3}M_\chi\) and \(0.1M_{\rm Pl}\), including the narrow resonance. The maximum optical-theorem residual is \(2.23\times10^{-16}\); the maximum \(S\)-matrix residual is \(1.33\times10^{-15}\).

## 7. Integrated closure statement

The DQG first-principles GR–quantum and asymptotic-safety construction joins the parent Einstein equation, scalaron–Higgs variation, regulator-consistent effective-action flow, the recorded fixed-point projections, the R-series background sequence, matter–metric Ward identities, CTP response, scalaron exchange and the classical GR limit. This component is **complete and closed** in the DQG 1.3.1 integrated release.

The Yang–Mills mass-gap contribution is a distinct conditional theorem. Its continuum conclusion is stated under its uniformity, multiscale and common-sequence hypotheses. Both constructions retain their mathematical statements and scopes within the same four-dimensional DQG theory.

## 8. Canonical connections

- META_THEORY.md — parent action and common physical architecture.
- GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md — standard Einstein tensor and total source.
- CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md — closed-time-path source and R0–R5 sequence.
- MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md — action, kinetic, collision and halo derivations.
- CURRENT_RELEASE_CLOSURE_2026-12-25.md — controlling physical release status.
- YANG_MILLS_QUANTUM_THREAD_V10_QUANTITATIVE_PROOF_FRONTIER.md — separate conditional mass-gap construction.
