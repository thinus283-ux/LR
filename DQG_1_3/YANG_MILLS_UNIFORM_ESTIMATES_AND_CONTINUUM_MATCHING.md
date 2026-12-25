# Yang–Mills Version 10 — Uniform Estimates and Continuum Matching Addendum

**Companion:** [Version 10.0 quantitative proof frontier](YANG_MILLS_QUANTUM_THREAD_V10_QUANTITATIVE_PROOF_FRONTIER.md)  
**Scope:** explicit uniformity conditions, coarse-scale selection, two alternative block estimates, multiscale stability and the common-sequence spectral limit.  
**Status:** conditional constructive theorem route for pure four-dimensional \(SU(2)\) Yang–Mills.

This addendum expands the quantitative interfaces already listed in Version 10. It keeps the pure-gauge spectral problem on the complete gauge-invariant Hilbert space, separate from the finite A31 phenomenological state registry. The DQG connection is made only after the pure-gauge continuum statement has been formulated.

The purpose is to make every implication executable as a sequence of inequalities and named certificates. Constants that belong to the Wilson measure, the uniform block estimate or the continuum adapter remain inputs to those certificates; no finite-volume sample is promoted to a volume-uniform theorem constant.

## 1. Uniformity domain and geometric constants

Let \(\Lambda_L\subset\mathbb Z^4\) be the finite hypercubic volume and \(E_L\) its oriented link set. Let \(V\) denote a coarse configuration and \(C^\zeta_{xy}(V;L)\) the nonnegative off-path influence matrix. The required base estimate is

\[
\boxed{
\Theta_\zeta
:=
\sup_{L\geq L_0}\ \sup_{V}\ \sup_{x\in E_L}
\sum_{y\in E_L}C^\zeta_{xy}(V;L)
\leq \theta_\zeta<1 .
}
\tag{1.1}
\]

The order of the suprema matters: the estimate is uniform in volume, coarse configuration and link location. It therefore includes links adjacent to every permitted boundary geometry.

Assume the kernel has range \(R_\zeta<\infty\):
\[
C^\zeta_{xy}(V;L)=0
\quad\text{when}\quad d_\infty(x,y)>R_\zeta .
\tag{1.2}
\]
Define the exact geometric neighbour count in the chosen link-distance convention by
\[
N_{R_\zeta}
=
\sup_{L,x}
\#\{y\in E_L:d_\infty(x,y)\leq R_\zeta\}.
\tag{1.3}
\]
If the local estimate
\[
c_\zeta
=
\sup_{L,V,x,y}C^\zeta_{xy}(V;L)
\tag{1.4}
\]
is available, then
\[
\Theta_\zeta\leq N_{R_\zeta}c_\zeta .
\tag{1.5}
\]
Thus a sufficient local certificate is \(N_{R_\zeta}c_\zeta<1\). Equation (1.5) is a finite-neighbour reduction; the uniformity required in (1.4) is still over all permitted volumes and configurations.

For the path-posterior estimate, fix support constants
\[
s_*\geq \sup_e|S_e|,
\qquad
q_*\geq\sup_x\#\{e:x\in S_e\},
\qquad
m_*=q_*(s_*-1).
\tag{1.6}
\]
These are determined by the declared path family and support-intersection convention. They are geometric inputs, not fit parameters.

## 2. Explicit coarse-scale selection

For Wilson coupling \(\beta_W>0\), let
\[
q_W=\frac{4\beta_W}{4\beta_W+1},\qquad
B_W=6\beta_W,
\qquad
\eta_{2^k-2}
=
48(1+6\beta_W)^2q_W^{\,2^k-4}.
\tag{2.1}
\]
Since \(0<q_W<1\), the path-density error decreases geometrically with \(2^k\).

Given the uniform base bound \(\theta_\zeta<1\) and support constants (1.6), define
\[
\eta_*=
\min\left\{
\frac12,\,
\frac{1}{4q_*},\,
\frac{1-\theta_\zeta}
{2q_*(8e\theta_\zeta+2m_*)}
\right\}.
\tag{2.2}
\]
The path-posterior contraction follows whenever
\[
\eta_{2^k-2}\leq\eta_*,
\qquad
\sup_{L,V,x}\sum_y C^\pi_{xy}(V;L)
\leq
\theta_\pi:=\frac{1+\theta_\zeta}{2}<1.
\tag{2.3}
\]

The smallest admissible integer scale can be selected before evaluating the score covariance. Set
\[
C_W=48(1+6\beta_W)^2.
\]
If \(\eta_*\geq C_W\), \(k_{\min}=2\) already satisfies the path bound. Otherwise,
\[
\boxed{
k_{\min}
=
\max\left[
2,\,
\left\lceil
\log_2\left(
4+\frac{\log(\eta_*/C_W)}{\log q_W}
\right)
\right\rceil
\right].
}
\tag{2.4}
\]
The selected scale is \(b=2^{k_{\min}}\). This expression is a direct inversion of (2.1), and its output should be checked by substituting the resulting integer back into \(\eta_{2^k-2}\leq\eta_*\).

The logarithmic score is bounded by
\[
K_b=\frac{B_W\eta_{b-2}}{1-\eta_{b-2}}.
\tag{2.5}
\]
For finite posterior range \(R\), the Green kernel
\[
D=(I-C^\pi)^{-1}=\sum_{n=0}^\infty(C^\pi)^n
\tag{2.6}
\]
is well-defined as a nonnegative operator on bounded functions, with row-sum norm bounded by
\[
\|D\|_{\infty\to\infty}
\leq\frac{1}{1-\theta_\pi}.
\tag{2.7}
\]
Equations (2.5)–(2.7) isolate the path, contraction and resolvent factors entering the score-covariance estimate.

## 3. Uniform score-covariance certificate

For \(p>4\), define
\[
c_D=-\frac{\log\theta_\pi}{R},\qquad
M_p(c_D)=
\begin{cases}
1,&p\leq c_D,\\[2mm]
(p/c_D)^p e^{-(p-c_D)},&p>c_D,
\end{cases}
\tag{3.1}
\]
and
\[
A_p=
\frac{s_*}{1-\theta_\pi}
\theta_\pi^{-2r_*/R}M_p(c_D).
\tag{3.2}
\]
The resulting bound is
\[
\left|
\operatorname{Cov}_{\pi_V}(a_e^X,a_j^Y)
\right|
\leq
A_pK_b^2(1+d_\infty(e,j))^{-p}.
\tag{3.3}
\]
In four dimensions \(p>4\) makes the radial link-counting series summable. Under the Proposition 168 counting convention,
\[
S_p=3+320\left(1+\frac{1}{p-4}\right),
\qquad S_6=483.
\tag{3.4}
\]
The sufficient all-volume H1 condition is therefore
\[
\boxed{
A_pK_b^2S_p\leq\frac{1-h_{b-2}}{3}.
}
\tag{3.5}
\]
For \(p=6\), the explicit comparison is
\[
483A_6K_b^2\leq\frac{1-h_{b-2}}{3}.
\tag{3.6}
\]

A complete H1 certificate contains the same values of \(s_*,q_*,m_*,R_\zeta,R,r_*,\theta_\zeta,h_{b-2}\) for every volume and boundary in the declared sequence. A table of separate finite-volume values is useful numerical evidence, while the theorem input is the uniform inequality (3.5).

## 4. Independent fibre-force certificate

The fibre-force route begins from
\[
D_e^XD_j^YH_c(V)
=
-\operatorname{Cov}_{\varsigma_V}(F_e^X,F_j^Y).
\tag{4.1}
\]
For the \(SU(2)\) normalization and the \(c=1/17,\ R=1\) corollary used in Version 10, define
\[
J_{ej}
=
\sup_{L,V}\sup_{|u|=|v|=1}
\left|
\operatorname{Cov}_{\varsigma_V}
(F_e^u,F_j^v)
\right|.
\tag{4.2}
\]
The stated sufficient threshold is
\[
\boxed{
\sup_{L,V}\sum_{e\ne j}J_{ej}
\leq \frac{2}{17\pi^2}
=0.0119201393\ldots .
}
\tag{4.3}
\]
The corresponding separated-link version is
\[
\boxed{
\sup_{L,V}\sum_{d_\infty(e,j)>1}J_{ej}
\leq \frac{2}{17\pi^2}.
}
\tag{4.4}
\]
When the corollary's hypotheses are met, (4.3) or (4.4) supplies the initial block-Poincaré parameters \(\bar\omega_0=1/2\) and \(n_0\geq2\). The covariance in (4.2) is the full non-Abelian Wilson-fibre covariance. A Gaussian fibre calculation can check normalization and summability order, but is not a substitute for the uniform bound on (4.2).

The two routes are alternatives:
- the path route certifies the posterior contraction, score covariance and H1 inequality (3.5);
- the fibre-force route certifies the force-covariance inequality (4.3) or (4.4).

Either route must deliver a volume-/boundary-uniform input to the same multiscale H2 stage.

## 5. H2 composition and scale stability

Use the three H2 estimates
\[
\mu'(\operatorname{Var}(f\mid c))\leq C_F\Phi(f),
\tag{5.1}
\]
\[
\|\Pi F_x(g\circ c)\|\leq\rho_X\|g\|,
\tag{5.2}
\]
\[
\left\|\sum_xw_x(g_x)\right\|^2
\leq R_D\sum_x\|w_x(g_x)\|^2.
\tag{5.3}
\]
Their split parameter is
\[
\sigma_{\mathrm{split}}
=
\frac{\rho_X\sqrt{R_DC_F}}{(n')^2}.
\tag{5.4}
\]
The contraction condition is
\[
\rho_X^2+\sigma_{\mathrm{split}}<1.
\tag{5.5}
\]
For uniform bounds \(\bar C_F,\bar R_D<\infty\) and \(0\leq\bar\rho<1\), the explicit sufficient integer block ratio
\[
n'\geq
\max\left\{
2,\,
1+\left\lfloor
\sqrt{
\frac{\bar\rho\sqrt{\bar R_D\bar C_F}}
{1-\bar\rho^2}
}
\right\rfloor
\right\}
\tag{5.6}
\]
makes the split inequality strict.

Let the scale recursion be
\[
\Gamma_j=\prod_{i=1}^j C_{B,i}.
\]
If
\[
C_{B,j}\leq1+\epsilon_j,\qquad
\epsilon_j\geq0,\qquad
\sum_{j=1}^\infty\epsilon_j\leq S<\infty,
\tag{5.7}
\]
then
\[
\Gamma_j
\leq\prod_{i=1}^j(1+\epsilon_i)
\leq \exp\left(\sum_{i=1}^j\epsilon_i\right)
\leq e^S.
\tag{5.8}
\]
If \(C_{A,j}\Gamma_{j+1}\leq A_*<\infty\) uniformly, the propagated Poincaré parameter satisfies
\[
\boxed{
\bar\omega_*
\geq
\min\left\{\bar\omega_0e^{-S},\,A_*^{-1}\right\}>0.
}
\tag{5.9}
\]
For \(n_Ka_K\leq\ell\), the corresponding Version 10 block estimate is
\[
\boxed{
\Delta_{\mathrm{YM}}
\geq
\frac{16}{625e^2\ell}
\min\left\{\bar\omega_0e^{-S},\,A_*^{-1}\right\}.
}
\tag{5.10}
\]
Equation (5.10) is the all-scale consequence once the initial block estimate, H2 split and summable losses have been established with constants uniform on the full sequence.

## 6. Common-sequence continuum matching

A finite-lattice lower bound becomes a continuum statement only after the same Wilson sequence is used by the uniform estimate and the continuum construction. Let
\[
(\Lambda_{L_n},a_{s,n},a_{t,n},\beta_n),\qquad n\to\infty,
\tag{6.1}
\]
be the selected sequence. The matching data include:
1. the Wilson action, gauge group and transfer-matrix time convention;
2. the bare-coupling to renormalised-coupling map and common renormalisation scheme;
3. the spatial and temporal lattice spacings and the physical block-length sequence;
4. link orientation, boundary conditions and the finite-volume subsequence;
5. normalized Haar measure and the gauge-invariant observable algebra;
6. the renormalised trace operator, subtraction convention and smearing functions;
7. the positive-time reflected insertion and its two-time correlator;
8. the same sequence labels for the OS/Wightman construction and the uniform spectral estimate.

This adapter is a matching map, not an identification by similar notation. Each item must refer to the same finite-regulator action and the same subsequence.

### 6.1 Spectral-measure passage

For a centered gauge-invariant operator \(O_n\), write
\[
v_n=O_n\Omega_n,\qquad
C_n(t)=\langle v_n,e^{-tH_n}v_n\rangle
=\int_{[0,\infty)}e^{-tE}\,d\mu_n(E).
\tag{6.2}
\]
If a uniform block or cube estimate gives
\[
\operatorname{supp}\mu_n
\subseteq\{0\}\cup[\Delta_*,\infty)
\quad\text{for every }n,
\tag{6.3}
\]
and the common-sequence continuum construction gives weak convergence
\[
\mu_n\Rightarrow\mu
\tag{6.4}
\]
for the same normalized operators and time convention, then the support of the limit measure remains in the same closed set:
\[
\operatorname{supp}\mu
\subseteq\{0\}\cup[\Delta_*,\infty).
\tag{6.5}
\]
The implication follows because all \(\mu_n\) assign zero mass to every compact subset of \((0,\Delta_*)\), and weak convergence preserves the common closed support bound. If the selected gauge-invariant operators form a dense generating family of the reconstructed physical Hilbert space, the bound extends from their cyclic subspaces to the generated physical sector. For one selected nonzero operator alone, the theorem applies to its nontrivial continuum cyclic component.

The positive-time correlator then obeys
\[
C(t)=\int_{\{0\}\cup[\Delta_*,\infty)}e^{-tE}\,d\mu(E),
\tag{6.6}
\]
with the vacuum atom separated by centering. A nonzero centered state therefore has exponential decay governed by a strictly positive lower spectral endpoint. This is the continuum spectral implication; the sequence matching and support convergence are explicit hypotheses.

### 6.2 Cube and block lower bounds in physical units

For the cube route, a uniform \(D(n_k,\alpha)\) condition with \(n_ka_k\leq\ell\) and \(0<\alpha<1\) gives
\[
\Delta_{\mathrm{YM}}
\geq\frac{\log(1/\alpha)}{2\ell}.
\tag{6.7}
\]
For the block route, (5.10) gives the alternative physical lower bound. With the DQG confinement scale \(\Lambda_D\), write
\[
\ell=\frac{\kappa}{\Lambda_D},\qquad \kappa>0.
\tag{6.8}
\]
Then
\[
\Delta_{\mathrm{YM}}
\geq
\frac{\Lambda_D}{2\kappa}\log\frac1\alpha
\tag{6.9}
\]
for the cube route. The units are explicit: \(\ell\) has units of inverse energy and \(\Delta_{\mathrm{YM}}\) has units of energy.

## 7. Machine-checkable proof-certificate layout

A reproducible certificate should report the following blocks separately.

| Certificate block | Required quantitative content | Uniformity / matching domain |
|---|---|---|
| Base block influence | \(\theta_\zeta<1\), \(R_\zeta\), \(c_\zeta\), \(N_{R_\zeta}\) | all declared volumes, configurations, positions and boundaries |
| Path contraction | \(\beta_W,k,s_*,q_*,m_*,\eta_*,\eta_{2^k-2},\theta_\pi\) | same Wilson measure and path family |
| Score covariance | \(K_b,R,r_*,p,A_p,S_p,h_{b-2}\) and inequality (3.5) | all volumes and coarse configurations |
| Fibre-force alternative | \(J_{ej}\) and (4.3) or (4.4) | full non-Abelian fibre law, all volumes/configurations |
| H2 composition | \(C_F,\rho_X,R_D,n'\), inequalities (5.5)–(5.6) | common conditional-measure family |
| Scale recursion | \(\epsilon_j,S,A_*,\bar\omega_0,\bar\omega_*\) | complete scale sequence |
| Physical block scale | \(\ell\), \(n_ka_k\leq\ell\), and the resulting \(\Delta_*\) | same physical units and renormalisation convention |
| Continuum adapter | sequence identity, action, couplings, boundary data, trace operator and smearing | exactly the sequence in the uniform estimates |
| Spectral convergence | positive-time two-point measures and convergence record | selected OS/Wightman component; dense family for the full sector |

A machine-readable record should include the full numerical values, units, source hashes, the link-distance convention and explicit uniform_over_volume, uniform_over_configuration and common_sequence_id fields. A missing field leaves that certificate block unevaluated; it does not change the equations or the conditional theorem statement.

## 8. Conditional conclusion and DQG connection

The logical composition is
\[
\begin{aligned}
&\text{uniform Wilson block estimate}\\
&\quad\Longrightarrow\text{path posterior contraction and H1 score covariance}\\
&\quad\text{or uniform fibre-force covariance}\\
&\quad\Longrightarrow\text{initial block-Poincaré estimate}\\
&\quad\Longrightarrow\text{H2 split and summable multiscale propagation}\\
&\quad\Longrightarrow\inf_n\Delta_{a_n}^{\rm physical}>0\\
&\quad\Longrightarrow\text{common-sequence continuum spectral support gap}.
\end{aligned}
\tag{8.1}
\]
After the pure-gauge continuum statement is made, its renormalised stress-energy can be placed in the DQG parent action and its CTP retarded response. The metric susceptibility remains
\[
\chi_{\rm DQG}^R
=
\left[\mathcal K_{\rm parent}^R-\Pi_{\rm CTP}^R\right]^{-1}_{\rm ret},
\tag{8.2}
\]
for the one existing four-dimensional metric.

The contribution is therefore a quantified conditional route: its analytic steps, threshold values and continuum matching obligations are explicit, and its final spectral conclusion is stated at exactly the level implied by the uniform certificates.
