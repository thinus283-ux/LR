# DQG 1.3 — CTP/2PI derivation and R0–R5 mathematical closure

**Governing theory:** Dark Quantum Gravity 1.3, Final Integrated Edition, Revision 27  
**One canonical abundance:** \(\Omega_D h^2=0.1149967320\)  
**Purpose:** derive the real-time quantum source and response equations from the DQG action, show their kinetic and gravitational handoffs, and state exactly which R0–R5 calculations are closed at their recorded scopes.

This chapter is part of the same DQG theory. It introduces no new field, metric, gauge sector, matter component or cosmological abundance. It makes explicit the mathematical relationships already used by the primordial, confinement, six-state kinetic, cosmological, halo and galaxy calculations.

A distinction is maintained throughout:

- **Formal closure** means the equations, variations, kernels, conservation identities and boundary data are specified consistently.
- **Execution closure** means the corresponding DQG physical inputs have been run through the stated numerical solver and the output has passed its declared checks.
- **Cross-scale closure** means the output of one stage has actually been supplied to the next stage without changing the physical source, state registry or normalization.

These are connected properties, but they are not interchangeable.

---

## 1. The common action and the real-time contour

The DQG parent action is written in the Jordan frame,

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

The curvature-squared term carries the scalaron. The secluded pure \(SU(2)_D\) theory is one gauge sector. Its six A31 configurations are state-resolved confined states, not six independently sourced dark sectors.

For a real-time calculation, the common initial density operator is \(\widehat\rho_0\), specified on an initial Cauchy surface \(\Sigma_0\). The forward and backward metric histories are \(g^+_{\mu\nu}\) and \(g^-_{\mu\nu}\). The closed-time-path (CTP) generating functional is

\[
Z[g^+,g^-]
=
{\rm Tr}\!\left[
U_{g^+}(t_f,t_0)\,\widehat\rho_0\,
U_{g^-}(t_f,t_0)^\dagger
\right].
\]

For a field multiplet \(\Phi^A\), including metric fluctuations, scalaron, Higgs, visible and hidden gauge fields, matter fields and the gauge-fixing ghost sector, its path-integral representation is

\[
\begin{aligned}
Z[g^+,g^-]
={}&
\int {\cal D}\Phi_+{\cal D}\Phi_-\,
\rho_0[\Phi_+^0,\Phi_-^0]\,
\delta_{\Sigma_f}[\Phi_+-\Phi_-]
\\
&\times
\exp\!\left\{
iS_{\rm gf+gh+ct}[\Phi_+,g^+]
-iS_{\rm gf+gh+ct}[\Phi_-,g^-]
\right\}.
\end{aligned}
\]

The final-surface delta functional implements the trace: the two histories are joined at \(\Sigma_f\). The initial density matrix is the same physical state on both branches. Gauge fixing, ghosts and counterterms are included on both branches with the same renormalisation prescription.

The influence functional and its action are

\[
{\cal F}[g^+,g^-]=Z[g^+,g^-],
\qquad
S_{\rm IF}[g^+,g^-]=-i\ln{\cal F}[g^+,g^-].
\]

Unitarity gives

\[
{\cal F}[g,g]=1,
\qquad
S_{\rm IF}[g,g]=0,
\qquad
S_{\rm IF}[g^+,g^-]^*=-S_{\rm IF}[g^-,g^+] .
\]

These identities are exact consequences of the closed contour and common initial state. They are the starting point for the causal source, response and noise terms.

## 2. Keldysh rotation, response and noise

Define average and difference fields by

\[
g_c=\frac12(g^++g^-),
\qquad
g_\Delta=g^+-g^- .
\]

For any source \(J_A\) coupled to a renormalised operator through \(S_J=-\int_x J_A(x){\cal O}^A(x)\), write

\[
J_c=\frac12(J^++J^-),
\qquad
J_\Delta=J^+-J^- .
\]

The CTP action is real on the physical diagonal \(J_\Delta=0\). Its expansion through second order in the difference source is

\[
\begin{aligned}
S_{\rm IF}[J_c,J_\Delta]
={}&
-\int_x J_{\Delta A}(x)\,\langle{\cal O}^A(x)\rangle
\\
&-\int_{xy}J_{\Delta A}(x)\,
D_R^{AB}(x,y)\,J_{cB}(y)
\\
&+\frac{i}{2}\int_{xy}J_{\Delta A}(x)\,
N^{AB}(x,y)\,J_{\Delta B}(y)
+O(J_\Delta^3,J_\Delta^2J_c,J_\Delta J_c^2).
\end{aligned}
\]

Here \(\int_x\equiv\int d^4x\sqrt{-g(x)}\), and \(\int_{xy}\) includes both invariant measures. In the source normalization \(J=h/2\), this reproduces the \(1/2\), \(1/4\) and \(i/8\) factors in the quadratic influence action of the Revision 27 primordial derivation.

The retarded response and symmetrized noise kernels are

\[
D_R^{AB}(x,y)
=
-i\,\Theta(t_x-t_y)
\left\langle[\widehat{\cal O}^A(x),\widehat{\cal O}^B(y)]\right\rangle
+D_{\rm contact}^{AB}(x,y),
\]

\[
N^{AB}(x,y)
=
\frac12
\left\langle
\left\{\delta\widehat{\cal O}^A(x),
\delta\widehat{\cal O}^B(y)\right\}
\right\rangle,
\qquad
\delta\widehat{\cal O}^A=\widehat{\cal O}^A-\langle\widehat{\cal O}^A\rangle.
\]

The contact term is the local second variation of the operator and action with respect to the external source. It is required for the metric Ward identities; the commutator term alone is not the complete metric response.

With this source convention the Kubo response is

\[
\delta\langle{\cal O}^A(x)\rangle
=
\int_y D_R^{AB}(x,y)\,\delta J_B(y).
\]

The minus signs in the influence-action expansion follow from the explicit interaction term \(S_J=-\int J_A{\cal O}^A\); they ensure that variation with respect to \(J_\Delta\) returns minus the induced source expectation. This fixes the response convention without relying on an implicit metric-sign choice.

The step function makes the response retarded. The noise kernel is positive semidefinite: for any real test function \(u_A\),

\[
\int_{xy}u_A(x)N^{AB}(x,y)u_B(y)
=
\left\langle
\left(\int_xu_A(x)\delta\widehat{\cal O}^A(x)\right)^2
\right\rangle
\geq0.
\]

Thus dissipation and fluctuations are two parts of the same quantum state. The noise kernel is not an additional matter reservoir. A KMS relation is imposed only for a stationary thermal subsystem; the primordial nonthermal state is specified by its actual \(\widehat\rho_0\) and time-dependent kernels.

For the metric source, the operator is the renormalised stress tensor. The metric response kernel therefore contains both the retarded stress-tensor commutator and the local metric-variation contact terms. The scalaron trace channel, the spin-2 response and matter polarisation are components of the response of the same Jordan-frame metric.

## 3. The 2PI effective action and self-consistent propagators

The CTP/2PI formulation promotes the mean field \(\bar\Phi^A\) and connected two-point function \(G^{AB}\) to independent arguments of the effective action. For real bosonic fields, one convenient convention is

\[
\begin{aligned}
\Gamma_{\rm 2PI}[\bar\Phi,G;g]
={}&
S[\bar\Phi;g]
+\frac{i}{2}{\rm Tr}_{C}\ln G^{-1}
+\frac{i}{2}{\rm Tr}_{C}\!\left(G_0^{-1}[\bar\Phi;g]G-\mathbf 1\right)
\\
&+\Gamma_2[\bar\Phi,G;g]
+\Gamma_{\rm ct}[\bar\Phi,G;g].
\end{aligned}
\]

\(\Gamma_2\) is the sum of two-particle-irreducible vacuum skeleton diagrams built from the full contour propagators and the vertices of the same DQG action. \(\Gamma_{\rm ct}\) contains the counterterms fixed by the chosen renormalisation conditions. For the full graded DQG field multiplet, ordinary traces and bosonic symmetry factors are replaced by the corresponding graded supertrace and field-specific factors; the gauge-fixing and ghost contributions are kept in the same functional.

The physical mean field and propagator solve the stationarity equations

\[
\frac{\delta\Gamma_{\rm 2PI}}{\delta\bar\Phi^A}=0,
\qquad
\frac{\delta\Gamma_{\rm 2PI}}{\delta G^{AB}}=0.
\]

Define the self-energy in the convention

\[
\Sigma_{AB}=2i\,\frac{\delta\Gamma_2}{\delta G^{BA}}.
\]

The second stationarity equation gives the contour Dyson equation

\[
G^{-1}=G_0^{-1}-\Sigma,
\qquad
(G_0^{-1}-\Sigma)\circ G=\mathbf 1_C,
\]

where \(\circ\) denotes contour convolution and all field, Lorentz and internal indices are contracted. The same vertices determine \(G_0^{-1}\), \(\Gamma_2\) and \(\Sigma\); the self-energy is not an independent phenomenological friction term.

A truncation is conserving when the retained \(\Gamma_2\) functional respects the relevant spacetime symmetries and all associated counterterms are included consistently. For a gauge theory, this condition is accompanied by the BRST/Slavnov–Taylor identities. A finite 2PI truncation does not automatically satisfy every local non-Abelian gauge identity; the regulator-modified identities and the required vertex relations remain explicit constraints on the truncation.

## 4. Statistical and spectral equations: the Kadanoff–Baym system

For bosonic fields, define the statistical and spectral functions

\[
F_{AB}(x,y)
=
\frac12\langle\{\widehat\Phi_A(x),\widehat\Phi_B(y)\}\rangle,
\qquad
\rho_{AB}(x,y)
=
i\langle[\widehat\Phi_A(x),\widehat\Phi_B(y)]\rangle.
\]

The greater and lesser functions are

\[
G^>_{AB}=F_{AB}-\frac{i}{2}\rho_{AB},
\qquad
G^<_{AB}=F_{AB}+\frac{i}{2}\rho_{AB}.
\]

The self-energy has the corresponding decomposition

\[
\Sigma^>_{AB}=\Sigma_{F,AB}-\frac{i}{2}\Sigma_{\rho,AB},
\qquad
\Sigma^<_{AB}=\Sigma_{F,AB}+\frac{i}{2}\Sigma_{\rho,AB}.
\]

Let \({\cal K}_{AC}(x)\) denote the local matrix differential operator obtained from the second variation of the DQG action about the evolving background. It contains the covariant d'Alembertian, the scalaron/Higgs mixing, gauge-fixed vector operators and the appropriate local mass and curvature terms. The two-time equations are

\[
\begin{aligned}
{\cal K}_{AC}(x)F_{CB}(x,y)
={}&
-\int_{t_0}^{x^0}d^4z\sqrt{-g(z)}\,
\Sigma_{\rho,AC}(x,z)F_{CB}(z,y)
\\
&+\int_{t_0}^{y^0}d^4z\sqrt{-g(z)}\,
\Sigma_{F,AC}(x,z)\rho_{CB}(z,y)
+{\cal I}_{F,AB}(x,y),
\end{aligned}
\]

\[
\begin{aligned}
{\cal K}_{AC}(x)\rho_{CB}(x,y)
={}&
-\int_{y^0}^{x^0}d^4z\sqrt{-g(z)}\,
\Sigma_{\rho,AC}(x,z)\rho_{CB}(z,y)
+{\cal I}_{\rho,AB}(x,y).
\end{aligned}
\]

The time limits are the causal memory limits. The terms \({\cal I}_{F,\rho}\) denote initial-correlation contributions. They vanish for the corresponding Gaussian initial-state construction; a non-Gaussian \(\widehat\rho_0\) supplies the appropriate initial-surface vertices and does not permit those terms to be omitted by convention.

The spectral function obeys its equal-time commutator and canonical-momentum conditions. The statistical function is fixed by the initial field covariance, field-momentum covariance and momentum covariance. These data, together with the renormalised self-energies, make the initial-value problem well posed.

For a physical non-Abelian solution, \(F_{AB}\), \(\rho_{AB}\), \(\Sigma_{F,AB}\) and \(\Sigma_{\rho,AB}\) retain their full matrix structure. The index set includes hidden gauge components, Lorentz projections, ghost contributions, scalaron-induced vertices and every retained memory channel. A scalar or diagonal entry can be used only after its projection has been derived from the complete matrix system.

The finite-band H96/K24 R0 calculation is the executed scalaron–Higgs Hartree and quadratic-gauge approximation to this structure. The equations above define the frequency- and time-dependent extension. They do not convert an unexecuted full matrix kernel into an executed result.

## 5. Stress-energy from the same stationary functional

The renormalised stress tensor is obtained by varying the on-shell 2PI/CTP functional with respect to the metric. With the convention

\[
T_{\mu\nu}
=
-\frac{2}{\sqrt{-g}}\frac{\delta S_m}{\delta g^{\mu\nu}},
\]

the stationary effective source is

\[
\langle T_{\mu\nu}(x)\rangle_{\rm ren}
=
-\frac{2}{\sqrt{-g(x)}}
\left.
\frac{\delta\Gamma_{\rm CTP,on}}{\delta g_\Delta^{\mu\nu}(x)}
\right|_{g_\Delta=0}.
\]

The on-shell functional is evaluated at the solutions \(\bar\Phi_*(g)\) and \(G_*(g)\). Its total derivative contains terms proportional to \(\delta\Gamma/\delta\bar\Phi\) and \(\delta\Gamma/\delta G\); both vanish by the stationarity equations. The stress tensor is therefore the explicit metric variation of the same renormalised functional that generated the self-energies and memory kernels.

Diffeomorphism invariance gives the total Ward identity

\[
\nabla_\mu T_{\rm tot}^{\mu\nu}=0.
\]

When the total source is partitioned into interacting sectors,

\[
\nabla_\mu T_A^{\mu\nu}=Q_A^\nu,
\qquad
\sum_A Q_A^\nu=0.
\]

The homogeneous component reproduces the energy ledger,

\[
\dot\rho_A+3H(\rho_A+P_A)=Q_A^0,
\]

while the spatial components carry momentum transfer and enter the perturbed Einstein equations. This is why an energy-only exchange prescription is insufficient for the full inhomogeneous R4 hierarchy.

The same metric variation also generates the local contact terms in the retarded response. Consequently, the CTP response, the stress-energy ledger and the metric Ward identity are not separate corrections: they are three consequences of the same renormalised action.

## 6. From two-time quantum dynamics to six-state kinetics

The kinetic equations are obtained only after a controlled quasiparticle and gradient expansion of the two-time equations. In that limit the spectral function is concentrated near the physical mass shell and the statistical function is parametrised by the phase-space occupations \(f_i\). The resulting collision terms are cuts of the same self-energies that appear in the Kadanoff–Baym equations.

For a \(2\leftrightarrow2\) process \(i(p_i)+j(p_j)\leftrightarrow k(p_k)+l(p_l)\), the bosonic collision contribution has the form

\[
\begin{aligned}
C_i^{2\leftrightarrow2}(p_i)
={}&
\frac{1}{2E_i}
\sum_{jkl}\frac{1}{S_{ijkl}}
\int d\Pi_j\,d\Pi_k\,d\Pi_l\,
(2\pi)^4\delta^{(4)}(p_i+p_j-p_k-p_l)
\\
&\times
|\mathcal M_{ij\to kl}|^2
\Big[
f_k f_l(1+f_i)(1+f_j)
-f_i f_j(1+f_k)(1+f_l)
\Big],
\end{aligned}
\]

where

\[
d\Pi_a=\frac{d^3p_a}{(2\pi)^3\,2E_a}.
\]

\(S_{ijkl}\) contains the declared identical-particle and channel symmetry factors. The amplitude is spin averaged or summed according to the declared external-state convention, not by an implicit numerical normalization.

For a channel \(\alpha:1+2+3\leftrightarrow4+5\), the on-shell bosonic cut for an external incoming leg 1 can be written
\[
\begin{aligned}
C_{1,\alpha}^{3\leftrightarrow2}(p_1)
={}&\frac{1}{2E_1 S_\alpha}
\int d\Pi_2\,d\Pi_3\,d\Pi_4\,d\Pi_5\,
(2\pi)^4\delta^{(4)}(p_1+p_2+p_3-p_4-p_5)
\,|{\cal M}_\alpha|^2
\,\Big[
f_4f_5(1+f_1)(1+f_2)(1+f_3)
\\
&\hspace{43mm}
-f_1f_2f_3(1+f_4)(1+f_5)
\Big],
\end{aligned}
\]
where \(S_\alpha\) contains the identical-particle and channel symmetry factors in the declared A31 normalization. Contributions with the external state on an outgoing leg are included by the corresponding inverse-channel assignment. The gain-minus-loss bracket vanishes for the detailed-balance equilibrium distributions because the Bose factors satisfy the energy-conserving equilibrium identity. Taking the species-number moments gives
\[
\dot n_i+3Hn_i=\sum_\alpha\nu_{i\alpha}\gamma_\alpha,
\qquad
\gamma_\alpha=K_\alpha(X_\alpha-Y_\alpha),
\]
in the dilute moment approximation used by A44. Here \(\nu_{i\alpha}\) is the stoichiometric matrix, and \(X_\alpha,Y_\alpha\) are the forward and inverse products of the appropriate equilibrium-normalised species densities. This is the operational seven-channel number/temperature system used by DQG; the coefficient \(K_{32}\) is its common moment-level normalization, not a replacement for the underlying microscopic matrix element.

For the registered reversible \(3\leftrightarrow2\) reactions, the corresponding cut has three incoming and two outgoing phase-space measures, the same four-momentum delta function, and the Bose enhancement factors for all five legs. Its number moments reduce to the A44 stoichiometric network when the declared dilute/equilibrium approximation is applied. The effective common \(K_{32}\) in that reduced network is a moment-level reaction coefficient; it is not an angle-resolved, frequency-dependent replacement for the underlying non-Abelian amplitudes.

The collision invariants follow by taking moments of the collision terms. For every reaction, four-momentum conservation gives

\[
\sum_i g_i\int d\Pi_i\,p_i^\nu C_i[f]=0.
\]

Number is conserved only for the corresponding stoichiometric combinations; a \(3\leftrightarrow2\) reaction changes total particle number while preserving total four-momentum. Microscopic reversibility gives the nonnegative entropy-production integrand

\[
(X-Y)\ln\!\left(\frac{X}{Y}\right)\geq0
\qquad (X,Y>0),
\]

which is the reaction-network H-theorem used by the A44 system.

For comoving momentum \(q\), define

\[
\epsilon_i(q,a)=\sqrt{q^2+a^2m_i^2}.
\]

The exact six-state FLRW moments are

\[
n_i(a)=\frac{g_i}{2\pi^2a^3}\int_0^\infty dq\,q^2 f_i(q,a),
\]

\[
\rho_i(a)=\frac{g_i}{2\pi^2a^4}\int_0^\infty dq\,q^2\epsilon_i f_i,
\qquad
P_i(a)=\frac{g_i}{6\pi^2a^4}\int_0^\infty dq\,
\frac{q^4}{\epsilon_i}f_i.
\]

The dark source is assembled once:

\[
\rho_D=\sum_{i=1}^{6}\rho_i,
\qquad
P_D=\sum_{i=1}^{6}P_i,
\qquad
T_D^{\mu\nu}=\sum_{i=1}^{6}T_i^{\mu\nu}.
\]

The kinetic equation is

\[
\frac{\partial f_i}{\partial t}
+\frac{\mathbf q}{a^2E_i}\cdot\nabla_{\mathbf x}f_i
-\nabla_{\mathbf x}\Phi\cdot\nabla_{\mathbf q}f_i
={\cal C}_i[f_1,\ldots,f_6],
\]

with the appropriate relativistic factors retained before the nonrelativistic limit. The summed energy moment gives the dark-sector continuity equation, including the exchange term from the primordial source when that coupling is active.

When \(q/(am_i)\ll1\), expand

\[
\epsilon_i=am_i+\frac{q^2}{2am_i}
-\frac{q^4}{8a^3m_i^3}+O\!\left(\frac{q^6}{a^5m_i^5}\right).
\]

For frozen nonrelativistic comoving occupations,

\[
\rho_i=m_i n_i+O(a^{-5}),
\qquad
n_i\propto a^{-3},
\qquad
P_i\propto a^{-5},
\qquad
w_i=\frac{P_i}{\rho_i}\propto a^{-2}.
\]

This is the derived CDM limit of the six distributions; it is not a separately added cold-dark-matter fluid.

## 7. The R4 Einstein–Boltzmann handoff

For scalar perturbations in conformal Newtonian gauge,

\[
ds^2=a^2(\tau)\left[-(1+2\psi)d\tau^2
+(1-2\phi)d\mathbf x^2\right],
\]

write

\[
f_i(\mathbf k,q,\mu,\tau)
=f_{0i}(q,\tau)\,[1+\Psi_i(\mathbf k,q,\mu,\tau)].
\]

The linearised hierarchy is

\[
\dot\Psi_i
+ik\mu\frac{q}{\epsilon_i}\Psi_i
+\frac{d\ln f_{0i}}{d\ln q}
\left(\dot\phi-ik\mu\frac{\epsilon_i}{q}\psi\right)
=
{\cal I}^{(1)}_i[\Psi_1,\ldots,\Psi_6].
\]

The collision source is the linearisation of the same six-state collision functional used in the background kinetics. Expand

\[
\Psi_i(\mu)=\sum_{\ell=0}^{\infty}
(-i)^\ell(2\ell+1)\Psi_{i\ell}P_\ell(\mu).
\]

The monopole and dipole collision moments must obey the energy- and momentum-transfer identities obtained from the four-momentum moment of \({\cal C}_i\). The metric source, visible-sector perturbations and six hidden-state hierarchies are evolved together. A collisionless CLASS handoff is made only after the elastic rate is negligible for the modes being handed over.

A mode that enters the horizon while collisions remain effective must be evolved through that collisional interval. It cannot be initialized as if it had remained a collisionless super-horizon mode. The Test 7 horizon, collision-rate and radiation-era gates express this requirement in numerical form.

## 8. The R5 nonlinear handoff

After the controlled nonrelativistic limit, the same species distributions obey the Vlasov–Boltzmann equation in the common potential. In comoving position \(\mathbf x\) and canonical comoving momentum \(\mathbf p=a m_i\mathbf v\),

\[
\frac{\partial f_i}{\partial t}
+\frac{\mathbf p}{a^2m_i}\cdot\nabla_{\mathbf x}f_i
-m_i\nabla_{\mathbf x}\Phi\cdot\nabla_{\mathbf p}f_i
=C_i[f].
\]

The potential satisfies

\[
\nabla_{\mathbf x}^2\Phi
=
4\pi G a^2\left(\rho_b+\sum_i\rho_i-\bar\rho_{\rm tot}\right),
\]

with the homogeneous background and cosmological constant treated by the common Friedmann solution. Shell crossing and phase mixing are part of the collisionless transport term; they are not identified with hard-particle collisions. The right-hand side contains only the physical elastic collision operator.

For a spherical system, the observable circular speed follows from the same total potential,

\[
V_c^2(r)=r\,\frac{\partial}{\partial r}
\left(\Phi_D+\Phi_b+\Phi_\Lambda\right).
\]

The projected one-halo surface density and excess surface density are

\[
\Sigma(R)=2\int_R^{r_{\max}}
\frac{\rho(r)r\,dr}{\sqrt{r^2-R^2}},
\qquad
\Delta\Sigma(R)=\frac{2}{R^2}\int_0^R\Sigma(R')R'\,dR'-\Sigma(R).
\]

A predicted \(\Delta\Sigma\) profile is a forecast until compared with an observed galaxy–galaxy lensing catalogue using its source-redshift distribution, covariance and consistent one-/two-halo model.

## 9. The R0–R5 closure register

The Revision 27 PDF's J.5–J.6 closure language is scope-qualified: the chain is integrated and each stage is closed at the stated scope of the executed calculation. The detailed register below makes those domains explicit.

| Stage | Closed result retained in DQG 1.3 | Scope boundary still distinct from that result |
|---|---|---|
| Parent action / reduced UV flow | Jordan-frame parent action, metric variation, reduced gravity–matter fixed-point projections and the recorded stability certificates. | The full momentum-dependent matrix Lorentzian FRG with regulator-modified BRST/Slavnov–Taylor solution is a separate higher-resolution calculation. |
| R0 — primordial source | H96/K24 finite-band scalaron, four-component Higgs Hartree and quadratic-gauge CTP evolution; six finite-band configurations; action-matched stress-energy ledger; recorded Wronskian, Friedmann, exchange, cutoff and resolution checks. | This is a closed finite-band Hartree/quadratic-gauge CTP execution. The full frequency-dependent non-Abelian matrix Kadanoff–Baym kernel is not an executed R0 output. |
| R1–R2 — confinement, spectrum and chemistry | One pure \(SU(2)_D\) sector; canonical six-state A31 registry; 27/27 recorded spectrum/threshold checks; three-loop common-scale propagation; seven reversible A44 channels; R27 effective-Yukawa transport with 21 pairs, 420 rows and 18/18 configured checks. | The effective Yukawa moment table is not identical to a full spin-averaged, angle- and energy-resolved microscopic amplitude grid for all 21 physical pair channels. |
| R3 — distributions and abundance | Preserved v1/v2/v3 source records and array-integrity checks; updated common \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\); six-species moment solution \(0.11499672078454624\), within \(9.75\times10^{-8}\) relative of the one fixed abundance \(0.1149967320\). | The updated \(K_{32}\) has not yet been propagated through a fresh full-\(q\) R3 occupation projection. The preserved NPZ arrays remain unchanged and retain their original checksums. |
| R4 — background, perturbations and inference | Accepted inference records preserved under their recorded configurations; cold-reference CAMB/CLASS spectra and PRIMAT outputs; Test 5 background-source preflight; Test 6 linear kinetic-operator preflight; Test 7 GR and matrix-propagator controls. | The current physical six-state collisional mode-time hierarchy with metric/visible-sector source projection has not completed Test 7. Full \(TT/TE/EE\), lensing and matter-transfer convergence from that physical hierarchy is therefore not claimed. |
| R5 — halo and galaxy observables | Pressure-matched inner equilibrium; Eddington-initialized and live halo runs; recorded boundary/conservation checks; 175-galaxy SPARC population scorecards; whole-galaxy out-of-fold prediction records; one-halo lensing forecast profiles. | The SPARC scorecards retain their separate statistical scopes. The one-halo \(\Delta\Sigma\) profiles are forecasts, not an observed galaxy–galaxy lensing likelihood; the full source-fed cosmological assembly-to-halo-to-galaxy chain is a separate joined execution. |

### 9.1 CTP status

The CTP generating functional, Keldysh rotation, response/noise decomposition, 2PI stationarity equations, statistical/spectral propagators, Kadanoff–Baym memory equations and action-derived stress tensor are formally specified above. The executed R0 calculation is closed within its documented H96/K24 finite-band Hartree/quadratic-gauge truncation and its tested conservation/convergence criteria.

The full DQG CTP numerical solution would require the physical common initial density operator and its initial correlations, the renormalised matrix-valued non-Abelian gauge/ghost/scalaron self-energies, the complete frequency-dependent memory kernels and vertex functions, the regulator-modified gauge identities on the same truncation, and a solver run that emits and verifies those arrays. The six finite-band CTP configurations and their excellent ledger residuals remain completed results; they are not relabelled as the full matrix-valued CTP/2PI solution.

### 9.2 Cross-scale status

The PDF's integrated chain is complete as a research map and as a set of individually recorded calculations at their declared domains. It is not yet one fully executed source-fed numerical path across every stage. In particular, the updated \(K_{32}\) moment result, the preserved earlier R3 occupation arrays, the cold-reference CMB outputs and the partial Test 7 hierarchy are different, explicitly identified calculation products. They must be connected by the stated physical handoffs before the full R0–R5 source-fed observable chain is designated complete.

## 10. Canonical controls and preservation

The one current abundance is

\[
\boxed{\Omega_Dh^2=0.1149967320}.
\]

The CTP derivation and closure map do not alter the parent action, scalaron mass, Higgs-curvature coefficient, hidden coupling, A31 order, degeneracies, R26 common-scale masses, A44 branch fractions, original R3 arrays or accepted inference chains. No new numerical result, CMB spectrum, lensing spectrum, matter spectrum or MCMC chain is claimed by this formal derivation.

The same stress-energy source, state ordering and action normalization are used at every scale. The CTP source, A31 composite matter, R4 perturbations and R5 halo/galaxy observables remain components of one DQG 1.3 theory.
