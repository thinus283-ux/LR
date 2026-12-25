# DQG 1.3.1 — Unified Variational, Kinetic and Observable Derivation

**Role:** equation-level bridge from the Jordan-frame parent action to the quantum source, the six-configuration collision system, cosmological perturbations and the collisionless halo limit.  
**Theory identity:** one four-dimensional metric, one parent action, one pure \(SU(2)_D\) sector and one summed dark-sector stress-energy.  
**Canonical abundance:** \(\Omega_D h^2=0.1149967320\).  
**Current physical release:** [25 December 2026 closure declaration](CURRENT_RELEASE_CLOSURE_2026-12-25.md).

This chapter collects the exact identities that make the stages of DQG 1.3.1 a single mathematical system. It supplements the full action and long-form derivations in [META_THEORY.md](META_THEORY.md), [CTP/2PI Dynamics](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md) and [Mathematical Closure and Cross-Scale Derivations](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md). The original source arrays, accepted inference records, SPARC results and recorded PASS results remain the numerical reference.

## 1. Parent action and compact variational notation

With signature \((-+++)\), natural units and \(X=H^\dagger H\), use the single Jordan-frame action
\[
S=\int d^4x\sqrt{-g}\left[
\frac{M_{\rm Pl}^2}{2}
\left(R+\frac{R^2}{6M_\chi^2}-2\Lambda\right)
+\mathcal L_{\rm SM}
+\zeta RX-\frac14G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right].
\tag{1.1}
\]
Set
\[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,\qquad
U(R,X)=\frac{M_{\rm Pl}^2}{2}f(R)+\zeta RX,
\]
\[
\mathcal F(R,X)=U_R
=\frac{M_{\rm Pl}^2}{2}\left(1+\frac{R}{3M_\chi^2}\right)+\zeta X,
\qquad
D_{\mu\nu}[Y]=g_{\mu\nu}\Box Y-\nabla_\mu\nabla_\nu Y.
\tag{1.2}
\]
The minimally metric-coupled stress tensor is
\[
T_{\mu\nu}^{(0)}
=-\frac{2}{\sqrt{-g}}\frac{\delta S_0}{\delta g^{\mu\nu}},
\tag{1.3}
\]
where \(S_0\) contains the Standard Model and hidden Yang–Mills terms but not \(\zeta RX\).

Metric variation gives
\[
\boxed{
\mathcal F R_{\mu\nu}-\frac12Ug_{\mu\nu}
+D_{\mu\nu}[\mathcal F]=\frac12T_{\mu\nu}^{(0)}.
}
\tag{1.4}
\]
Its trace is
\[
\boxed{
\mathcal F R-2U+3\Box\mathcal F=\frac12T^{(0)}.
}
\tag{1.5}
\]
Expanding the trace makes the scalaron and Higgs-curvature channels explicit:
\[
\boxed{
\frac{M_{\rm Pl}^2}{2}
\left(\frac{\Box R}{M_\chi^2}-R+4\Lambda\right)
+\zeta(3\Box X-RX)=\frac12T^{(0)}.
}
\tag{1.6}
\]
The scalaron is the propagating curvature degree of freedom already carried by \(R^2\). Equation (1.4) uses the Higgs-curvature term once, on the curvature side.

## 2. Exact Einstein-source representation

For an explicitly GR-form source accounting, define
\[
T_{\mu\nu}^{(R^2)}
=-\frac{M_{\rm Pl}^2}{3M_\chi^2}
\left[
RR_{\mu\nu}-\frac14R^2g_{\mu\nu}+D_{\mu\nu}[R]
\right],
\tag{2.1}
\]
\[
T_{\mu\nu}^{(\zeta)}
=-2\zeta X R_{\mu\nu}
+\zeta RXg_{\mu\nu}
-2\zeta D_{\mu\nu}[X].
\tag{2.2}
\]
Substitution of (1.2) into (1.4), with no approximation, gives
\[
\boxed{
M_{\rm Pl}^2\left(G_{\mu\nu}+\Lambda g_{\mu\nu}\right)
=T_{\mu\nu}^{(0)}
+T_{\mu\nu}^{(R^2)}
+T_{\mu\nu}^{(\zeta)}.
}
\tag{2.3}
\]
Thus the geometric operator is the ordinary four-dimensional Einstein tensor. The curvature and nonminimal-coupling contributions are accounted for once as action-derived source terms. Equation (2.3) is an algebraic rearrangement of the parent field equation, not a second metric theory.

### 2.1 Diffeomorphism identity and source exchange

Taking the covariant divergence of the left-hand variational operator in (1.4), and using
\[
\nabla^\mu R_{\mu\nu}=\frac12\nabla_\nu R,\qquad
\nabla^\mu D_{\mu\nu}[Y]=-R_{\nu\lambda}\nabla^\lambda Y,
\tag{2.4}
\]
gives
\[
\nabla^\mu\left[
\mathcal F R_{\mu\nu}-\frac12Ug_{\mu\nu}
+D_{\mu\nu}[\mathcal F]\right]
=-\frac12 U_X\nabla_\nu X
=-\frac12\zeta R\nabla_\nu X.
\]
Consequently, on the coupled matter equations,
\[
\boxed{\nabla^\mu T_{\mu\nu}^{(0)}
=-\zeta R\nabla_\nu X.}
\tag{2.5}
\]
This is the exact exchange identity associated with the explicit \(RX\) interaction. It is not an independent violation of total conservation: the curvature-source terms in (2.1)–(2.2) carry the compensating divergence, and
\[
\boxed{
\nabla^\mu\left(
T_{\mu\nu}^{(0)}
+T_{\mu\nu}^{(R^2)}
+T_{\mu\nu}^{(\zeta)}
\right)=0.
}
\tag{2.6}
\]
Equations (2.3) and (2.6) give a direct conservation check for every background and perturbation calculation. They also prevent the \(\zeta RX\) contribution from being counted both in the curvature operator and in the matter source.

## 3. CTP/2PI response and the kinetic projection

Let \(G_{ab}(x,y)\) denote the contour two-point function, with \(a,b\) contour indices. The renormalised two-particle-irreducible effective action \(\Gamma_{\rm 2PI}[g,G]\) defines the self-energy through its stationarity equation:
\[
\frac{\delta\Gamma_{\rm 2PI}}{\delta G_{ab}(x,y)}=0,
\qquad
G^{-1}=G_0^{-1}-\Sigma.
\tag{3.1}
\]
The retarded, advanced and statistical components of \(G\) and \(\Sigma\) determine the causal response and fluctuation kernels. Their Wigner transforms provide the controlled gradient expansion from the contour equations to a phase-space transport equation. The retarded kernel acts on the same metric perturbation \(h_{\mu\nu}\); it is not a new degree of freedom.

For each internal configuration \(i=0,\ldots,5\), let \(f_i(x,p)\) be its on-shell occupation. In a local orthonormal frame the invariant measure is
\[
dP_i=\frac{g_i\,d^3p}{(2\pi)^3E_i},\qquad
E_i=\sqrt{\mathbf p^2+m_i^2},
\tag{3.2}
\]
where each degeneracy \(g_i\) is included exactly once. The covariant kinetic equation is
\[
\boxed{
p^\mu\frac{\partial f_i}{\partial x^\mu}
-\Gamma^\lambda_{\alpha\beta}p^\alpha p^\beta
\frac{\partial f_i}{\partial p^\lambda}
=C_i[f].
}
\tag{3.3}
\]
The collision functional contains the complete symmetry-allowed two-body pair basis and the seven reversible A44 number-changing branches. The pair count is
\[
N_{\rm pair}=\frac{6(6+1)}2=21,
\tag{3.4}
\]
comprising six self-pairs and fifteen mixed pairs. These are channels within one confined particle's internal excitation spectrum.

## 4. Collision invariants, stress-energy and entropy production

Define the number current and stress-energy tensor by
\[
N_i^\mu=\int dP_i\,p^\mu f_i,\qquad
T_D^{\mu\nu}=\sum_{i=0}^{5}\int dP_i\,p^\mu p^\nu f_i.
\tag{4.1}
\]
Taking the zeroth and first momentum moments of (3.3) gives
\[
\nabla_\mu N_i^\mu=\int dP_i\,C_i[f],
\qquad
\boxed{
\nabla_\mu T_D^{\mu\nu}
=\sum_i\int dP_i\,p^\nu C_i[f].
}
\tag{4.2}
\]
For every reaction \(r\), let \(\Delta n_i^{(r)}\) be its net change in configuration \(i\). Microscopic four-momentum conservation gives the collision-invariant identity
\[
\sum_i\int dP_i\,p^\nu C_i[f]=0
\tag{4.3}
\]
for internal collisions when all incoming and outgoing channels of the reaction are included. Therefore the full hidden-sector collision system redistributes energy and momentum between its internal configurations without creating a spurious net four-force. The stress-energy entering (2.3) is the single sum in (4.1).

For bosonic occupations, define the kinetic entropy current
\[
s_D^\mu=-\sum_i\int dP_i\,p^\mu
\left[
f_i\ln f_i-(1+f_i)\ln(1+f_i)
\right].
\tag{4.4}
\]
Using (3.3),
\[
\nabla_\mu s_D^\mu
=-\sum_i\int dP_i\,C_i[f]\,
\ln\!\left(\frac{f_i}{1+f_i}\right)\geq0,
\tag{4.5}
\]
where the inequality follows from detailed balance and nonnegative transition probabilities for the complete forward/reverse collision set. Equality holds at detailed-balance equilibrium. Linearising around equilibrium therefore gives a nonnegative entropy-production quadratic form: if the linearised collision term is written \(C^{(1)}=-\mathcal L\,\delta f\), then
\[
\langle\delta f,\mathcal L\delta f\rangle_{\rm eq}\geq0.
\tag{4.6}
\]
The null space is the exact invariant subspace of the implemented reaction network. This identifies the non-decaying collision modes and supplies the operator basis for the mode-resolved kinetic-decoupling calculation.

## 5. FLRW source closure and the Einstein–Boltzmann hierarchy

For a homogeneous isotropic distribution, using comoving momentum \(q=ap\),
\[
\epsilon_i(q,a)=\sqrt{q^2+a^2m_i^2},
\]
\[
\rho_D(a)=\sum_i\frac{g_i}{2\pi^2a^4}
\int_0^\infty dq\,q^2\epsilon_i f_i,
\qquad
P_D(a)=\sum_i\frac{g_i}{6\pi^2a^4}
\int_0^\infty dq\,\frac{q^4}{\epsilon_i}f_i.
\tag{5.1}
\]
The common metric sees this total source, not six independently gravitating fluids. For the complete conserved source in (2.3), the FLRW continuity equation is
\[
\dot\rho_{\rm tot}+3H(\rho_{\rm tot}+P_{\rm tot})=0.
\tag{5.2}
\]
When the source is divided into interacting sectors, write
\[
\dot\rho_A+3H(\rho_A+P_A)=Q_A,\qquad
\sum_AQ_A=0.
\tag{5.3}
\]
The \(Q_A\) are defined by the corresponding first moments and action-derived source exchanges; they are not independent functions to be fitted.

For scalar Fourier modes, expand each occupation perturbation in angular multipoles,
\[
\delta f_i(k,q,\mu,\tau)
=\sum_{\ell=0}^{\infty}(-i)^\ell(2\ell+1)
F_{i\ell}(k,q,\tau)P_\ell(\mu).
\tag{5.4}
\]
The streaming operator couples adjacent \(\ell\)-multipoles. The linearised collision operator acts on the same six-configuration vector and damps the non-invariant combinations. The metric constraints and evolution equations are sourced by the summed density, momentum, pressure and anisotropic-stress moments of the six configurations together with the visible species and the action-derived curvature response. This is the coupled Einstein–Boltzmann system used by the R4/Test 7 numerical sequence.

If \(\gamma_r(a)\) is a nonnegative relaxation eigenvalue of a non-conserved mode \(r\), its accumulated optical depth is
\[
\tau_r(a_1,a_2)=
\int_{\ln a_1}^{\ln a_2}d\ln a\,\frac{\gamma_r(a)}{H(a)}.
\tag{5.5}
\]
The kinetic handoff is evaluated against the relevant mode set and Fourier range, rather than from a single background rate alone.

## 6. Observable projection and likelihood algebra

Let \(\mathcal P_{\mathcal R}(k)\) be the dimensionless primordial curvature spectrum and \(\Delta_\ell^X(k)\) the transfer function generated by the coupled metric and matter hierarchy. For \(X,Y\in\{T,E\}\),
\[
\boxed{
C_\ell^{XY}
=4\pi\int d\ln k\,
\mathcal P_{\mathcal R}(k)\Delta_\ell^X(k)\Delta_\ell^Y(k).
}
\tag{6.1}
\]
The lensing-potential spectrum is
\[
C_L^{\phi\phi}
=4\pi\int d\ln k\,\mathcal P_{\mathcal R}(k)
\left|\Delta_L^\phi(k)\right|^2.
\tag{6.2}
\]
With the matter transfer convention \(\delta_m(k,z)=T_m(k,z)\mathcal R(k)\),
\[
P_m(k,z)=\frac{2\pi^2}{k^3}
\mathcal P_{\mathcal R}(k)|T_m(k,z)|^2.
\tag{6.3}
\]
These expressions define the common projection of the interacting metric history into TT, TE, EE, lensing and matter-transfer observables.

For a comparison data vector \(d\), model vector \(m\) and the corresponding full covariance matrix \(\mathsf C\), the Gaussian likelihood statistic is
\[
\chi^2(m)=(d-m)^{\mathsf T}\mathsf C^{-1}(d-m),
\qquad
-2\ln\mathcal L=\chi^2+\ln\det\mathsf C+\text{constant}.
\tag{6.4}
\]
For DQG and a comparison cosmology evaluated against the same data, bins and covariance,
\[
\Delta\chi^2
=\chi^2_{\rm DQG}-\chi^2_{\rm ref},
\qquad
\Delta\ln\mathcal L=-\frac12\Delta\chi^2.
\tag{6.5}
\]
The spectrum-to-spectrum numerical RMS comparisons, a solver convergence statistic and a data likelihood are different quantities. Equation (6.5) is evaluated only when the actual data vector and its full covariance are supplied; no likelihood value is inferred from a solver cross-check percentage.

## 7. Collisionless limit and the halo source

After the non-conserved collision modes have negligible remaining optical depth, the same distributions obey the collisionless Liouville equation. Use comoving position \(\mathbf x\), conformal time \(\tau\) and comoving canonical momentum \(\mathbf q_i=a m_i\mathbf v_i\) in the weak-field nonrelativistic limit:
\[
\boxed{
\frac{\partial f_i}{\partial\tau}
+\frac{\mathbf q_i}{a m_i}\cdot\nabla_{\mathbf x}f_i
-a m_i\nabla_{\mathbf x}\Phi\cdot\nabla_{\mathbf q_i}f_i=0,
\qquad
\nabla_{\mathbf x}^{2}\Phi
=4\pi G a^{2}(\rho-\bar\rho).
}
\tag{7.1}
\]
The physical dark-sector density is the sum of the six configuration moments,
\[
\boxed{
\rho_D(\mathbf x,\tau)
=a^{-3}\sum_{i=0}^{5}m_i
\int d^3q_i\,f_i(\mathbf x,\mathbf q_i,\tau).
}
\tag{7.2}
\]
The same total density, together with the visible matter density, sources the common Newtonian potential in the subhorizon weak-field limit. At the kinetic-to-Vlasov matching surface, the physical momentum in the Boltzmann distribution is mapped to the comoving canonical momentum of the Vlasov distribution; continuity is imposed with the Jacobian d³q = a_kd³ d³p:
\[
f_i^{\rm Vlasov}(a_{\rm kd},\mathbf x,\mathbf q_i)
=f_i^{\rm Boltzmann}
\left(a_{\rm kd},\mathbf x,\mathbf p_i=\frac{\mathbf q_i}{a_{\rm kd}}\right),
\qquad
\mathbf q_i=a_{\rm kd}\mathbf p_i,
\tag{7.3}
\]
implies continuity of every finite momentum moment for which the integrals converge. In particular, density, momentum density, pressure and anisotropic stress match without adding a new matter component or force. Subsequent shell crossing and phase mixing are the collisionless evolution of that same phase-space density in the common gravitational potential.

## 8. Mathematical and numerical closure map

| Bridge | Exact mathematical statement | Numerical evidence location |
|---|---|---|
| Parent action \(\rightarrow\) Einstein source | Equations (1.4)–(2.6), including the \(RX\) exchange identity | [GR formulation and source accounting](GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md) |
| CTP/2PI \(\rightarrow\) kinetic system | Stationary 2PI equations and covariant transport (3.1)–(3.3) | [CTP/2PI derivation](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md) |
| Collision network \(\rightarrow\) summed stress | Moment identity, collision invariants and entropy production (4.1)–(4.6) | A31 source, A44 and 21-pair execution records |
| Kinetic system \(\rightarrow\) cosmological modes | Six-configuration multipole hierarchy and mode optical depth (5.1)–(5.5) | [Current release closure](CURRENT_RELEASE_CLOSURE_2026-12-25.md) |
| Metric history \(\rightarrow\) observables | Line-of-sight and matter projections (6.1)–(6.5) | [CMB output index](OBSERVATIONAL_VALIDATION/CMB/README.md) |
| Kinetic system \(\rightarrow\) halo | Distribution and moment matching (7.1)–(7.3) | [SPARC-175 evidence](OBSERVATIONAL_VALIDATION/SPARC175/README.md) |

The resulting chain is a single variational and kinetic construction: one Jordan-frame parent action determines the metric and source, the CTP/2PI system supplies its causal quantum response, the A31 collision equations evolve the one confined dark sector, the Einstein–Boltzmann hierarchy evolves the common metric and visible perturbations, and the matched Vlasov system carries the same phase-space source into halo dynamics. The numerical closure and the preserved results are indexed in the [25 December 2026 release declaration](CURRENT_RELEASE_CLOSURE_2026-12-25.md).
