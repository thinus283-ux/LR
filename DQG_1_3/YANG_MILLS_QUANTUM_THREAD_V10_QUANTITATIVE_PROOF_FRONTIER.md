# Yang–Mills spectral-gap route and the DQG Quantum Thread

**Companion:** *The Yang–Mills Mass Gap and the DQG Quantum Thread*, integrated Version 10.0  
**Date:** 25 December 2026  
**Theory connection:** DQG 1.3.1 — one four-dimensional GR metric and one pure \(SU(2)_D\) gauge sector  
**Role:** quantitative, conditional proof-frontier contribution for pure four-dimensional \(SU(2)\) Yang–Mills theory

This chapter places the Version 9.0/10.0 research contribution inside the DQG repository's mathematical map. Version 10.0 preserves the 52-page Version 9.0 core and adds a 12-page quantitative supplement. It develops checkable consequences of the one-cube/path-smoothing estimates, the finite-range posterior influence argument, the fibre-force alternative, and the H2/multiscale composition route.

The result is a **partial constructive route** toward a positive continuum spectral gap for pure four-dimensional \(SU(2)\) Yang–Mills theory. The final implication is conditional on the uniform estimates and common-sequence continuum matching stated below. This chapter does not claim an unconditional solution of the Clay problem. The mathematical contribution is the explicit reduction of the proof frontier to quantitative constants and sufficient inequalities.

## 1. Spectral target and separation from the DQG state registry

Let \(\mathcal H_{\mathrm{phys}}\) be the reconstructed gauge-invariant Hilbert space of pure four-dimensional \(SU(2)\) Yang–Mills theory, and let \(H\geq0\) be its Hamiltonian with vacuum energy subtracted. The target is

\[
\operatorname{Spec}(H)\subset\{0\}\cup[\Delta_{\mathrm{YM}},\infty),
\qquad \Delta_{\mathrm{YM}}>0,\qquad \dim\ker H=1.
\]

For a lattice transfer matrix \(T_a=e^{-a_tH_a}\), the finite-lattice gap is

\[
\Delta_a=-\frac{1}{a_t}\log\frac{\lambda_{1,a}}{\lambda_{0,a}}.
\]

A physical lower bound requires uniform control along a continuum sequence; a finite-lattice gap in lattice units alone does not provide that conclusion.

The spectral construction is formulated for the complete gauge-invariant Hilbert space of pure \(SU(2)\). It is not defined by, or truncated to, the six A31 configurations used in DQG phenomenology. The pure-gauge spectral step is established first. Its renormalised stress-energy is then connected to the DQG metric response.

## 2. SU(2) path smoothing and posterior score

For coarse path length \(b=2^k\) and Wilson coupling \(\beta_W\), define

\[
B_W=6\beta_W,\qquad
q_W=\frac{4\beta_W}{4\beta_W+1},\qquad
\eta_{b-2}=48(1+6\beta_W)^2q_W^{\,b-4}.
\]

The path-density estimates are

\[
\|p_e(\cdot\mid W)-1\|_\infty\leq\eta_{b-2},
\qquad
\|D_Xp_e\|_\infty\leq B_W\eta_{b-2},
\]

\[
\|D_XD_Xp_e\|_\infty\leq(B_W^2+B_W)\eta_{b-2}.
\]

For \(\eta_{b-2}<1\), the logarithmic score

\[
a_e^X(W,V_e)=D_X\log p_e(V_e\mid W)
\]

obeys

\[
|a_e^X|\leq K_b,\qquad
K_b=\frac{B_W\eta_{b-2}}{1-\eta_{b-2}}.
\]

At fixed coarse configuration \(V\), define the off-path posterior

\[
\pi_V(dW)=
\frac{\prod_{e\in E}p_e(V_e\mid W)}{D(V)}\,
\zeta_{k,L}(dW),
\qquad
D(V)=\int\prod_{e\in E}p_e(V_e\mid W)\,\zeta_{k,L}(dW).
\]

The mixed derivative of the coarse effective action is the score covariance:

\[
D_e^XD_j^YH_c(V)
=-\operatorname{Cov}_{\pi_V}(a_e^X,a_j^Y),
\qquad e\ne j.
\]

Thus the collective posterior covariance is the quantity entering the uniform block estimate.

## 3. Bounded-tilt stability and explicit contraction threshold

For probability measures \(\mu,\nu\) and a tilt \(w\) satisfying \(0<m\leq w\leq M\), set \(\mu_w=w\mu/\mu(w)\) and \(\nu_w=w\nu/\nu(w)\). The bounded-tilt inequalities are

\[
\operatorname{TV}(\mu_w,\nu_w)
\leq\left(2\frac{M}{m}-1\right)\operatorname{TV}(\mu,\nu),
\]

\[
\operatorname{TV}(\mu_w,\mu)
\leq
\frac{\sqrt{M/m}-1}{\sqrt{M/m}+1}.
\]

For coarse-cell support geometry, choose finite constants

\[
s_*\geq\sup_e|S_e|,\qquad
q_*\geq\sup_x\#\{e:x\in S_e\},\qquad
m_*=q_*(s_*-1).
\]

The induced local tilt ratio and its influence constants are

\[
r_k=\left(\frac{1+\eta_{b-2}}{1-\eta_{b-2}}\right)^{q_*},
\qquad L_k=2r_k-1,
\]

\[
\delta_k=\frac{\sqrt{r_k}-1}{\sqrt{r_k}+1}
=\tanh\!\left(\frac{q_*}{2}\operatorname{artanh}\eta_{b-2}\right).
\]

Suppose the off-path influence matrix \(C^\zeta\) has finite range \(R_\zeta\) and a uniform row-sum bound \(\sup_x\sum_y C^\zeta_{xy}\leq\theta_\zeta<1\). Then the posterior influence satisfies

\[
C^\pi_{xy}(V)
\leq L_kC^\zeta_{xy}
+2\delta_k\,\mathbf 1_{\{y\in N_p(x)\}},
\]

and consequently

\[
\boxed{
\sup_{V,x}\sum_yC^\pi_{xy}(V)
\leq L_k\theta_\zeta+2m_*\delta_k.
}
\]

For \(0\leq\eta\leq1/2\) and \(4q_*\eta\leq1\),

\[
L_k\leq1+8e q_*\eta,\qquad
\delta_k\leq q_*\eta.
\]

It follows that the explicit sufficient path threshold

\[
\boxed{
\eta_*=
\min\left\{
\frac12,\frac{1}{4q_*},
\frac{1-\theta_\zeta}{2q_*(8e\theta_\zeta+2m_*)}
\right\}
}
\]

ensures

\[
\boxed{
\eta_{b-2}\leq\eta_*
\quad\Longrightarrow\quad
\sup_{V,x}\sum_yC^\pi_{xy}(V)
\leq\theta_\pi=\frac{1+\theta_\zeta}{2}<1.
}
\]

This is a checkable transfer from a uniform off-path block estimate to a uniform posterior contraction estimate.

## 4. Finite-range score covariance and the all-volume H1 criterion

For finite posterior influence range \(R\) and row sums at most \(\theta_\pi<1\), the Dobrushin Green kernel is

\[
D=(I-C^\pi)^{-1}=\sum_{n\geq0}(C^\pi)^n.
\]

For observables with bounded oscillations and separated supports, the Dobrushin covariance inequality gives geometric spatial decay. With score support size \(s_*\), path radius \(r_*\), and \(K_b\) as above, the registered bound is

\[
|\operatorname{Cov}_{\pi_V}(a_e^X,a_j^Y)|
\leq
\frac{s_*K_b^2}{1-\theta_\pi}
\theta_\pi^{\lceil(|e-j|_\infty-2r_*)_+/R\rceil}.
\]

Define

\[
c_D=-\frac{\log\theta_\pi}{R},\qquad
M_p(c_D)=
\begin{cases}
1,&p\leq c_D,\\
(p/c_D)^p e^{-(p-c_D)},&p>c_D,
\end{cases}
\]

\[
A_p=
\frac{s_*}{1-\theta_\pi}
\theta_\pi^{-2r_*/R}M_p(c_D).
\]

Then

\[
\boxed{
|\operatorname{Cov}_{\pi_V}(a_e^X,a_j^Y)|
\leq A_pK_b^2(1+|e-j|_\infty)^{-p}.
}
\]

For \(p>4\), the Proposition 168 link-counting constant is

\[
S_p=3+320\left(1+\frac{1}{p-4}\right),
\qquad S_6=483.
\]

The corresponding sufficient covariance condition is

\[
\boxed{
A_pK_b^2S_p\leq\frac{1-h_{b-2}}{3}.
}
\]

For \(p=6\), this reads \(483A_6K_b^2\leq(1-h_{b-2})/3\). When the estimate is uniform over the permitted volumes and coarse configurations, it supplies the stated all-volume block-Poincaré input.

## 5. Independent fibre-force route

Let \(\varsigma_V\) be the fibre law and \(F_e^X\) the force associated with the marked interior link. The off-diagonal response is

\[
D_e^XD_j^YH_c(V)
=-\operatorname{Cov}_{\varsigma_V}(F_e^X,F_j^Y).
\]

Define

\[
J_{ej}=\sup_V\sup_{|u|=|v|=1}
|\operatorname{Cov}_{\varsigma_V}(F_e^u,F_j^v)|.
\]

For \(SU(2)\), the stated geometric factor is \(\pi^2/2\). With \(c=1/17\) and \(R=1\), the two sufficient force-decorrelation bounds reduce to

\[
\boxed{
\sum_{e\ne j}J_{ej}\leq\frac{2}{17\pi^2}
=0.0119201393\ldots,
}
\]

and

\[
\boxed{
\sum_{|e-j|_\infty>1}J_{ej}\leq\frac{2}{17\pi^2}
=0.0119201393\ldots.
}
\]

Under the cited fibre-force corollary, these supply the alternative \(\bar\omega_0=1/2\), \(n_0\geq2\) route. The Gaussian fibre calculation is a benchmark for the expected summability order; the sufficient inequality is for the full non-Abelian Wilson fibre covariance.

## 6. H2 split and multiscale composition

Write the H2 ingredients as

\[
(F)\quad
\mu'(\operatorname{Var}(f\mid c))\leq C_F\Phi(f),
\]

\[
(X)\quad
\|\Pi F_x(g\circ c)\|\leq\rho_X\|g\|,
\]

\[
(D)\quad
\left\|\sum_xw_x(g_x)\right\|^2
\leq R_D\sum_x\|w_x(g_x)\|^2.
\]

The split contraction parameter is

\[
\sigma_{\mathrm{split}}
=\frac{\rho_X\sqrt{R_DC_F}}{(n')^2},
\]

and the sufficient inequality is

\[
\rho_X^2+\sigma_{\mathrm{split}}<1.
\]

For uniform constants \(\bar C_F<\infty\), \(\bar R_D<\infty\), and \(\bar\rho<1\), a sufficient integer block ratio is

\[
n'\geq
\max\left\{
2,\,
1+\left\lfloor
\sqrt{\frac{\bar\rho\sqrt{\bar R_D\bar C_F}}{1-\bar\rho^2}}
\right\rfloor
\right\}.
\]

For scale recursion, let \(\Gamma_j=\prod_{i=1}^jC_{B,i}\). If

\[
C_{B,j}\leq1+\epsilon_j,\qquad
\sum_{j\geq1}\epsilon_j\leq S<\infty,
\]

then \(\Gamma_j\leq e^S\). If \(C_{A,j}\Gamma_{j+1}\leq A_*<\infty\) uniformly, the multiscale parameter obeys

\[
\boxed{
\bar\omega_*\geq
\min\left(\bar\omega_0e^{-S},\frac1{A_*}\right)>0.
}
\]

At physical block size \(n_Ka_K\leq\ell\), the stated block-Poincaré route gives

\[
\boxed{
\Delta_{\mathrm{YM}}\geq
\frac{16}{625e^2\ell}
\min\left(\bar\omega_0e^{-S},\frac1{A_*}\right)>0.
}
\]

## 7. Continuum matching and the conditional spectral theorem

The independently assessed October 2026 construction supplies a selected nontrivial OS/Wightman continuum component within its stated existence scope. The one-cube and block-Poincaré results supply a conditional spectral implication. These ingredients are combined only when matched on a common Wilson sequence.

For a nonzero state \(v\) created by positive-time smearing of a centred gauge-invariant trace operator, the spectral theorem gives

\[
C(t)=\langle v,e^{-tH}v\rangle
=\int_{[0,\infty)}e^{-tE}\,d\mu_v(E)>0,
\]

and therefore, for \(u\geq0,\sigma>0\),

\[
\rho(u,\sigma)=\frac{C(2u+\sigma)}{C(2u)}>0.
\]

The common-sequence adapter identifies the Wilson action, generator and trace conventions, normalized Haar measures, bare-coupling conversion, lattice spacings, physical block lengths, boundary geometry, renormalised trace operator, smearing, reflected insertion, and the common volume subsequence on which the correlators and uniform cube estimate are available.

### Theorem 7.1 — matched-sequence conditional synthesis

Suppose (i) a selected nontrivial OS/Wightman continuum component is obtained from a Wilson sequence; (ii) the common-sequence adapter identifies it with the sequence used by the one-cube theorem; and (iii) either the uniform cube condition \(D(n_k,\alpha)\) holds with \(n_ka_k\leq\ell\), or the corresponding uniform block-Poincaré condition holds with parameter \(\bar\omega>0\). Then the selected continuum component has a positive spectral gap, with

\[
\Delta_{\mathrm{YM}}\geq\frac{\log(1/\alpha)}{2\ell}
\]

in the cube route, or the corresponding block-Poincaré lower bound above. The result concerns the selected continuum component; it does not assert sequence-independent uniqueness of all infinite-volume limits.

## 8. Conditional normalization in the DQG confinement unit

The DQG repository records

\[
\Lambda_D=0.08619675593196852\ \mathrm{GeV}.
\]

Writing the physical block length as \(\ell=\kappa/\Lambda_D\), the cube route gives

\[
\boxed{
\Delta_{\mathrm{YM}}\geq
\frac{\Lambda_D}{2\kappa}\log\frac1\alpha.
}
\]

For illustration, if a future uniform certificate established \(\alpha=1/2\) and \(\kappa=1\), the conditional implication would be

\[
\Delta_{\mathrm{YM}}\geq
\frac{\log2}{2}\Lambda_D
=0.0298735192\ \mathrm{GeV}.
\]

This is a conditional theorem-consequence benchmark, not a measured glueball mass. The coefficient \(\kappa\) and the lattice-to-\(\Lambda_D\) adapter must be defined in one renormalisation convention. No finite A31 spectrum table is used to prove the continuum bound.

## 9. Connection to the DQG Quantum Thread

The pure Yang–Mills spectral construction is formulated first. Its renormalised stress-energy and causal response are then connected to the DQG parent action. Let \(\mathcal K_{\mathrm{parent}}^R\) be the gauge-fixed, constraint-reduced retarded Hessian of the parent gravitational operator, and let \(\Pi_{\mathrm{CTP}}^R\) be the remaining renormalised retarded stress response, with local contact terms counted once. The existing DQG susceptibility is

\[
\boxed{
\chi_{\mathrm{DQG}}^R=
\left[\mathcal K_{\mathrm{parent}}^R-\Pi_{\mathrm{CTP}}^R\right]^{-1}_{\mathrm{ret}}.
}
\]

The metric response is

\[
\delta g_{\mu\nu}(x)=
\int d^4y\sqrt{-g(y)}\,
\chi_{\mu\nu}{}^{\alpha\beta,R}(x,y)
\delta\langle T_{\alpha\beta}(y)\rangle.
\]

This is the reciprocal causal response of the one existing four-dimensional GR metric to the complete renormalised stress-energy. It introduces no additional metric, field, spatial dimension or independent force.

## 10. Compact proof certificate and source map

The quantitative route is

\[
\begin{aligned}
&\text{SU(2) path-density bounds}
+\text{uniform off-path block contraction}\\
&\quad\Longrightarrow\text{posterior contraction with explicit }\eta_*\\
&\quad\Longrightarrow\text{finite-range score-covariance decay}\\
&\quad\Longrightarrow\text{Proposition 168 covariance threshold}\\
&\quad\Longrightarrow\text{all-volume block-Poincaré input};\\
&\text{uniform fibre-force covariance certificate}
\Longrightarrow\text{alternative route};\\
&\text{H2 split constants}+\text{summable scale losses}
\Longrightarrow\bar\omega_*>0;\\
&\text{OS component}+\text{common-sequence adapter}
+\text{spectral estimate}\\
&\quad\Longrightarrow\text{positive continuum spectral gap};\\
&\text{pure-gauge renormalised }T_{\mu\nu}
+\text{DQG parent Hessian and CTP response}\\
&\quad\Longrightarrow\text{the DQG Quantum Thread coupling}.
\end{aligned}
\]

The proof certificate lists the exact sufficient controls: a volume-/boundary-uniform base contraction; \(\eta_{2^k-2}\leq\eta_*\); the \(A_pK_b^2S_p\) covariance inequality or the fibre-force alternative; H2 constants and summable scale loss; and the common Wilson sequence with matched packet and two-time correlator convergence.

**Research status.** Version 10.0 strengthens Version 9.0 by deriving the bounded-tilt transfer, explicit threshold \(\eta_*\), finite-range score-covariance constant, fibre-force numerical target and DQG-scale translation. The positive continuum conclusion follows when the stated uniform block/force certificate, H2 composition and common-sequence compatibility hypotheses hold. These hypotheses are part of the mathematical statement and are not replaced by a finite glueball spectrum fit.

**References.** Bhattacharjee, Bhattacharya, Lockwood and Romanov, “One Cube Estimate Implies the Yang–Mills Mass Gap,” Version 7 (4 November 2026), Theorems 160–164 and Proposition 168; Bhattacharjee et al., “The Yang–Mills Mass Gap from One Bound at One Scale,” Version 5.3.0, Zenodo DOI 10.5281/zenodo.24210329; Yang–Mills Group, “Validation of the OpenAI Yang–Mills Construction,” independent assessment (10 November 2026); Dobrushin (1968); Dobrushin and Shlosman (1985); Pieterse, *The Yang–Mills Mass Gap and the DQG Quantum Thread*, Version 9.0/10.0.
