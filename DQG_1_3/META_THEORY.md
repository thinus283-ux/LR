# DQG 1.3 — Meta-Theory and the Quantum Thread

**Governing framework:** Dark Quantum Gravity 1.3, Final Integrated Edition, Revision 27  
**Author:** Thinus Pieterse  
**Meta-theory source:** *The Yang–Mills Mass Gap and the DQG Quantum Thread*, Version 9.0, 19 December 2026  
**Purpose:** define the mathematical architecture that joins the DQG parent action, hidden gauge sector, quantum stress-energy, causal metric response, lattice spectral programme, and cosmological calculations.

This document records the meta-theory as part of the one DQG framework. It does not create a second theory, a second metric, an additional material sector, or an independent force. The Quantum Thread is the reciprocal retarded response of the same four-dimensional metric to the complete renormalised stress-energy.

## 1. One parent action and one geometry

DQG is formulated on one four-dimensional Lorentzian spacetime with one dynamical metric (g_{mu
u}). Its supplied Revision 27 parent action is

[
S_{mathrm{DQG}}=int d^4x,sqrt{-g}left{
rac{M_{mathrm{Pl}}^2}{2}
left[R+rac{R^2}{6M_chi^2}-2Lambdaight]
+mathcal L_{mathrm{SM}}
+zeta R X
-rac14 G^a_{D,mu
u}G_D^{a,mu
u}
ight},
qquad X=H^dagger H .
]

The action contains:
- the four-dimensional Einstein–Starobinsky gravitational sector;
- the Standard Model;
- the stated nonminimal Higgs-curvature interaction;
- one secluded pure (SU(2)_D) gauge sector.

The curvature-squared term carries the scalaron degree of freedom. It is part of the metric sector already present in the parent action. The hidden sector is pure gauge; visible quarks remain in the Standard Model (SU(3)) sector.

The hidden gauge-field strength is
[
G^a_{D,mu
u}
=partial_mu A^a_{D,
u}-partial_
u A^a_{D,mu}
+g_D,epsilon^{abc}A^b_{D,mu}A^c_{D,
u}.
]

The nonminimal term (zeta R X) is varied exactly once. It may be kept explicitly on the source side of the metric equation or included in an effective gravitational tensor, but it must not be counted in both places.

For the vacuum branch of the supplied (R+R^2) sector, the trace equation gives
[
(Box-M_chi^2)(R-4Lambda)=0.
]
This identifies the propagating scalaron response contained in the same curvature-squared metric action.

## 2. The hidden (SU(2)_D) gauge dynamics

With Hermitian generators and the adjoint covariant derivative, the non-Abelian field strength is the commutator of covariant derivatives. The pure-gauge action yields
[
(D_mu G^{mu
u})^a=0,
qquad
D_mu G^a_{
uho}
+D_
u G^a_{homu}
+D_ho G^a_{mu
u}=0 .
]

The gauge-invariant stress-energy tensor in the Lorentzian convention used by DQG is
[
T_{mu
u}^{D}
=G^a_{mualpha}G_
u^{a alpha}
-rac14 g_{mu
u}G^a_{alphaeta}G^{a,alphaeta}.
]
On the Yang–Mills equations of motion it obeys
[

abla^mu T_{mu
u}^{D}=0.
]

The renormalised quantum trace contains the scale anomaly,
[
T^mu_{ mu}
=rac{eta(g_D)}{2g_D}
ig[G^a_{alphaeta}G^{a,alphaeta}ig]_{mathrm R},
]
up to the equation-of-motion operators and scheme-dependent contact terms specified in the source manuscript. The running coupling generates the Yang–Mills dimensional-transmutation scale. This is the gauge-theory origin of a nonperturbative mass scale; dimensional transmutation alone is not a proof of a positive spectral gap.

The distinction between pure hidden (SU(2)_D) and visible (SU(3)) QCD is maintained throughout. They have different field content and different physical roles.

## 3. The six-state A31 representation of one hidden sector

The six A31 configurations are state-resolved gauge-invariant configurations of the one pure (SU(2)_D) sector. Their state stress tensors are summed once to form the single hidden-sector source in the common metric equation.

| Slot | Canonical A31 state | Degeneracy | Revision 27 mass (GeV) |
|---:|---|---:|---:|
| 1 | (G_{0^{++}}) ground | 1 | 0.547349400168 |
| 2 | (G^*_{0^{++}}) first excited | 1 | 0.886818943111 |
| 3 | (T_{2^{++}}) ground | 5 | 0.774337990488 |
| 4 | (P_{0^{-+}}) ground | 1 | 0.871039762658 |
| 5 | (U_{2^{-+}}) ground | 5 | 1.015802893693 |
| 6 | (T^*_{2^{++}}) first excited | 5 | 1.045189809746 |

The canonical ordering and common-scale masses are recorded in `A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json`. The original R3 phase-space arrays retain their stored slot ordering. Their metadata labels are preserved as source labels; the canonical A31 slot names are read from the ordered mass and degeneracy ledger. No occupation array is reordered by the metadata reader.

The single fixed cosmological abundance is
[
oxed{Omega_D h^2=0.1149967320.}
]
It is not an MCMC-sampled parameter. The six state-resolved contributions combine into this one dark-sector abundance and one total stress-energy source.

## 4. The DQG Quantum Thread: reciprocal retarded metric response

The Quantum Thread is the retarded functional response of the same common metric to the complete renormalised stress-energy. It is defined through the matter effective action and the metric equation; it is not an additional material field.

For the matter effective action (Gamma_m), the inverse-metric variation convention is
[
rac{deltaGamma_m}{delta g^{mu
u}(x)}
=-rac12sqrt{-g(x)},langle T_{mu
u}(x)angle .
]

Differentiating with respect to a matter-field coordinate (Phi^A) gives the mixed matter–metric response vertex,
[
rac{delta^2Gamma_m}
{deltaPhi^A(z),delta g^{mu
u}(x)}
=-rac12
rac{delta!left[sqrt{-g(x)}
langle T_{mu
u}(x)angleight]}{deltaPhi^A(z)}.
]
This vertex is derived from the same effective action that determines matter propagation and the metric source. It is not inserted a second time as a separate interaction.

Let the complete gauge-fixed and constraint-reduced metric equation be
[
E_A[g](x)=T_A(x),
]
where (A) denotes a symmetric tensor index pair in a fixed convention. Linearisation about a background (ar g) defines the retarded metric operator
[
delta E_A(x)=int d^4z,K^R_{AB}(x,z)h^B(z),
qquad
K^R_{AB}(x,z)=
left.rac{delta E_A(x)}{delta g^B(z)}ight|_{ar g,mathrm{ret}} .
]
On the physical response subspace, after gauge and constraint identities have been imposed, its retarded inverse is
[
chi^R_{AB}(x,y)=ig[(K^R)^{-1}ig]_{AB}(x,y).
]
The metric response is therefore
[
h^A(x)=int d^4y,sqrt{-g(y)},
chi^R_{AB}(x,y),deltalangle T^B(y)angle,
]
or, in the DQG index convention,
[
chi^R_{mu
u}{}^{alphaeta}(x,y)
=left.
rac{delta g_{mu
u}(x)}
{deltalangle T_{alphaeta}(y)angle}
ight|_{mathrm{ret}} .
]

Retarded support restricts the response to the causal past. Its physical channels include spin-2 response, the scalaron trace response, matrix mixing and matter polarisation. Momentum dependence describes the wavelength dependence of the response; it does not introduce a second metric or a new matter-energy component.

## 5. Real-time quantum dynamics and the stress-energy feedback

The closed-time-path (CTP) / two-particle-irreducible (2PI) description supplies causal real-time evolution. The non-Abelian Kadanoff–Baym equations encode the time-dependent correlation functions, while the action-derived renormalised stress-energy supplies the source in the common metric equation. The reciprocal feedback is:

1. the parent action defines the matter and metric equations;
2. the real-time quantum dynamics determines the evolving matter correlations;
3. the complete renormalised stress-energy is obtained from that dynamics;
4. the retarded Quantum Thread response determines the metric response;
5. the updated geometry acts on the same matter sector.

The matter–metric vertex, stress tensor and retarded metric kernel are linked by functional differentiation. They are not independent terms to be counted more than once.

The wider DQG programme retains its functional renormalisation-group and BRST structure, the non-Abelian real-time quantum dynamics, multichannel hidden-sector chemistry, relativistic kinetic evolution and the coupled metric response. Their source definitions and implementation records remain part of this repository's research chain.

## 6. Lattice Yang–Mills and the continuum spectral programme

The pure (SU(2)) Yang–Mills analysis uses the Wilson lattice action
[
S_W[U]=eta_Wsum_p
left[1-rac12operatorname{ReTr}U_pight],
qquad
eta_W=rac{4}{g_0^2},
]
with Haar probability measure on each link. Transfer-matrix and correlation-function criteria connect a nonzero continuum theory to a positive physical spectral gap.

The supplied Version 8 core and Version 9.0 update develop a conditional synthesis of:
- the independently assessed construction of a selected nontrivial Wightman continuum component;
- the one-cube and block-Poincare conditional spectral-gap implications;
- Osterwalder–Schrader positivity and a nonzero trace-packet transfer ratio;
- a common Wilson-sequence and operator-insertion matching condition;
- multiscale composition criteria for preserving a positive block-Poincare constant.

For a matched common sequence, a uniform one-cube estimate (D_G(n_k,alpha_G)), with (n_k a_kleqell_G) and (0<alpha_G<1), implies the conditional bound
[
Delta_Ggeqrac{log(1/alpha_G)}{2ell_G}>0.
]
The block-Poincare route gives the corresponding conditional lower bound in terms of its positive block constant. These implications are stated with their hypotheses; the numerical lower bounds are not asserted until those hypotheses are verified along the required continuum sequence.

## 7. Version 9.0 proof-frontier additions

The Version 9.0 addendum strengthens the conditional route through explicit intermediate estimates:

- a posterior-tilt stability lemma for conditional laws under bounded reweighting;
- a posterior block-influence estimate derived from path-density control;
- finite-range Dobrushin covariance decay for path scores;
- an explicit insertion into the Proposition 168 all-volume (H^1) criterion;
- an exact fibre-force decorrelation alternative for obtaining the (H^1) / block-Poincare condition;
- quantitative split-parameter, overlap and multiscale-composition thresholds;
- a continuum trace-packet positivity argument and a common-sequence matching checklist.

These are derived implications with stated assumptions. The uniform off-path block-contraction estimate (or the corresponding force-decorrelation estimate), the weak-coupling (H^2) bounds, and the common-sequence continuum adapter remain explicit research targets. The manuscript does not claim an unconditional Clay mass-gap proof.

## 8. Numerical and observational interface

The theory's numerical programme is represented in the repository by the original source definitions, ledgers, execution notebooks, solver modules and validation records. The connected work includes:

- R3 six-state phase-space source and its source-integrity checks;
- the R26 common-scale six-state mass and degeneracy ledger;
- R27 21-pair transport for both effective Yukawa variants;
- collision-kernel and conserving collisional-moment calculations;
- Jordan-frame metric perturbation equations and the CLASS Einstein–Boltzmann interface;
- CMB temperature, polarisation and lensing spectra, linear matter transfer and power;
- BBN inputs, Planck likelihoods, DESI BAO and supernova likelihood configuration;
- accepted inference records and their read-only reproduction notebook.

The currently recorded R27 transport table contains 21 unordered pairs, two potential variants and ten relative-velocity nodes, for 420 pair/variant/velocity entries. The recorded collision-matrix resolutions are 72×72 and 120×120, with ten collision invariants. These source-defined data and structural checks are retained as part of DQG's evidence chain.

The Test 6 result is a structural collision/streaming-operator preflight. The Test 7 full physical result is a separate requirement: it must evolve the physically normalised momentum-resolved collision operator with the metric-source projection through the collisional era, then validate the CLASS handoff and convergence of the CMB, lensing and matter-transfer outputs. A startup control or a repository unit-test pass is not reported as that physical closure.

## 9. Canonical repository components

| Component | Authoritative repository location |
|---|---|
| Unified DQG overview and release identity | `README.md`, `RELEASE_NOTES.md` |
| Meta-theory and Quantum Thread | `DQG_1_3/META_THEORY.md` |
| A31 canonical mass/degeneracy ledger | `A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json` |
| R3 execution sources and registry | `A31_MCMC/source_archive/R3_execution/` |
| Source and numerical manifests | `A31_MCMC/source_archive/` |
| Six-state source and R27 readers | `A31_MCMC/src/dqg_a31_sources.py` |
| Physical transport calculation | `A31_MCMC/src/dqg_physical_transport.py` |
| Collision kernel and rates | `A31_MCMC/src/dqg_collision_kernel.py` |
| Collisional moment evolution | `A31_MCMC/src/dqg_collisional_kinetics.py` |
| Jordan-frame metric perturbations | `A31_MCMC/src/dqg_jordan_metric_perturbations.py` |
| CLASS Einstein–Boltzmann interface | `A31_MCMC/src/dqg_class_eb.py` |
| Test 3–7 execution notebooks and runner | `A31_MCMC/colab/` |
| Accepted inference and source audit notebooks | `notebooks/` |
| Automated numerical and integrity checks | `tests/` |

The original execution notebooks, validation results, replay records, source manifests, research audits and accepted inference records remain part of DQG's research record. They are not disposable duplicates and are not removed by the repository organisation work.

## 10. Preservation and reporting rules

1. Preserve the one four-dimensional DQG framework, its parent action, one common metric and one summed hidden-sector stress-energy source.
2. Preserve all six A31 states, their original occupation arrays, canonical ordering, masses and degeneracies.
3. Preserve both R27 effective Yukawa variants and all available scattering, collision, vertex, lattice, FRG/BRST, CTP/2PI, Kadanoff–Baym, BBN and CMB materials.
4. Preserve accepted MCMC chains and their records. Repository verification does not start, replace or reinterpret those chains.
5. Preserve prior validation notebooks and execution outputs with their dates, source identities and declared scope.
6. Do not fill a missing source archive or a missing numerical calculation with generated data presented as a physical result.
7. Distinguish source/code checks, structural operator checks, CLASS startup controls and complete physical Einstein–Boltzmann closure.

This meta-theory is part of DQG 1.3. The repository index points to its equations and connected implementations; it does not replace the original source manuscripts or numerical records.
