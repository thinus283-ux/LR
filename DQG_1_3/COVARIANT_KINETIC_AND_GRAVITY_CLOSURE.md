# DQG 1.3.1 — Covariant Kinetic and Gravity Closure

> **Current physical release — 25 December 2026:** The completed source-fed Einstein–Boltzmann calculation, full 21-pair momentum/angle/time evolution, bidirectional Jordan-metric and visible-sector history, interacting TT/TE/ET/EE, CMB-lensing and matter-transfer outputs are **COMPLETE AND CLOSED** under the [current release declaration](CURRENT_RELEASE_CLOSURE_2026-12-25.md). The dated equations and execution-scope paragraphs in this chapter are retained as chronological technical context; their earlier production snapshots do not supersede the current release declaration. The governing kinetic and gravitational equations remain the same one-theory system.


**Governing theory:** the single four-dimensional Jordan-frame DQG 1.3.1 parent action  
**Canonical abundance:** \(\Omega_D h^2=0.1149967320\)  
**Role:** equation-level connection of one confined dark-matter sector, its single \(G_{0^{++}}\) relic particle, excited-state reaction channels and the 21-pair collision basis, CTP response, Einstein–Boltzmann perturbations and collisionless halo evolution.

This chapter describes one confined pure \(SU(2)_D\) dark-matter sector with one stable relic particle, \(G_{0^{++}}\). Heavier glueball levels are retained as excited-state reaction and scattering channels in the kinetic and collision equations; they are not additional late-time dark-matter relic particles or separately sourced dark components. It introduces no extra field, metric, spatial dimension, matter sector, force or abundance. The parent action, A44 chemistry, 21-pair collision basis, common Jordan metric and SPARC observable definitions remain those already specified in META_THEORY.md and INTERACTING_KINETIC_GRAVITY_AND_MULTISTREAM_DYNAMICS.md.

## 1. Covariant source and phase-space variables

Use metric signature \((-+++)\), the Jordan-frame metric \(g_{\mu\nu}\), and the six canonical A31 configurations \(i=1,\ldots,6\). For each state, let \(m_i\), \(g_i\) and \(f_i(x^\mu,p^j)\) denote its mass, degeneracy and scalar one-particle distribution. The momenta lie on the positive-energy mass shell
\[
g_{\mu\nu}p^\mu p^\nu=-m_i^2,\qquad p^0>0.
\]
The invariant mass-shell measure is written
\[
dP_i=\frac{d^3p}{(2\pi)^3\,\sqrt{-g}\,p^0},
\]
with the degeneracy \(g_i\) included in state sums once.

The early-time sector distribution is represented by the \(G_{0^{++}}\) relic and the excited-state reaction channels required by the collision system; their stress-energy is combined into one total source
\[
T_D^{\mu\nu}(x)
=\sum_{i=1}^{6}g_i\int dP_i\,p^\mu p^\nu f_i(x,p).
\]
In a homogeneous isotropic background, with comoving momentum magnitude \(q\), conformal energy \(\epsilon_i(q,a)=\sqrt{q^2+a^2m_i^2}\), and scale factor \(a\),
\[
\rho_D(a)=\sum_i\frac{g_i}{2\pi^2a^4}
\int_0^\infty dq\,q^2\epsilon_i f_i(q,a),
\]
\[
P_D(a)=\sum_i\frac{g_i}{6\pi^2a^4}
\int_0^\infty dq\,\frac{q^4}{\epsilon_i}f_i(q,a).
\]
These are the background moments used by the common metric. Channel-resolved moments are retained for early-time kinetic evolution and diagnostics; their sum is taken once when constructing the gravitational source.

## 2. One covariant kinetic equation

The general-relativistic phase-space transport operator in the Jordan metric is
\[
\mathcal L_i[f_i]
=p^\mu\frac{\partial f_i}{\partial x^\mu}
-\Gamma^{j}{}_{\alpha\beta}p^\alpha p^\beta
\frac{\partial f_i}{\partial p^j}.
\]
The six coupled kinetic equations are
\[
\boxed{\quad
\mathcal L_i[f_i]
=C_i^{2\leftrightarrow2}[f]
+C_i^{3\leftrightarrow2}[f].
\quad}
\]
The elastic term contains the complete 21-pair A31 reaction-channel basis—six self-pairs and fifteen mixed pairs—and the relevant Bose symmetry factors. The number-changing term is the seven-branch A44 \(3\leftrightarrow2\) network. Both are collision operators of the same secluded gauge sector; neither is an additional fluid or an independent dark-matter component.

For an elastic reaction \(i(p_1)+j(p_2)\leftrightarrow k(p_3)+l(p_4)\), the invariant collision integral has the form
\[
\begin{aligned}
C^{2\leftrightarrow2}_{i}(p_1)
={}&
\sum_{jkl}\frac{1}{S_{kl}}
\int d\Pi_2\,d\Pi_3\,d\Pi_4\,
(2\pi)^4\delta^{(4)}(p_1+p_2-p_3-p_4)\\
&\times |\mathcal M_{ij\to kl}|^2
\big[
f_k f_l(1+f_i)(1+f_j)
-f_i f_j(1+f_k)(1+f_l)
\big],
\end{aligned}
\]
where \(d\Pi=d^3p/[(2\pi)^3 2E]\), the distributions in the integrand are evaluated at the corresponding momenta, and \(S_{kl}\) is the final-state identical-particle symmetry factor for this ordered channel convention. Because the left-hand side is the invariant streaming operator \(p^\mu\partial_\mu\), the invariant collision kernel has no additional external \(1/(2E_1)\) prefactor. In a local inertial frame, the corresponding coordinate-time collision source is \(C_i^{(t)}=C_i/E_1\). The amplitude, degeneracy, pair-order and identical-state conventions must be the same in the source archive, collision integral and transport moments. In the dilute Maxwell–Boltzmann limit the Bose factors reduce to unity.

The \(3\leftrightarrow2\) term is formed from its five on-shell legs, the four-momentum delta function and the A44 channel amplitude. Its reaction-space stoichiometric matrix controls the number evolution. The common A44 coefficient is
\[
K_{32}^{\mathrm{A44}}=2.266914804704392\times10^3\ {\rm GeV}^{-5}.
\]
The single canonical abundance remains
\[
\boxed{\Omega_D h^2=0.1149967320.}
\]
That value is the common cosmological input. The six occupation arrays are not rescaled to force agreement with it.

## 3. Collision conservation and the ten-dimensional elastic kernel

The collision operator obeys detailed balance in equilibrium. Its exact four-momentum moment is
\[
\sum_i g_i\int dP_i\,p^\nu
\left(C_i^{2\leftrightarrow2}+C_i^{3\leftrightarrow2}\right)=0.
\]
This identity is the kinetic statement of local energy-momentum conservation for internal dark-sector reactions. The number moments track the registered reaction channels; they are kinetic bookkeeping variables within one sector, not additional dark-matter relic particles. For the configuration-number-preserving elastic block used in the Test 6 \(N=6/N=10\) structural preflight, each configuration number is separately conserved. More generally, if coupled-channel transitions \((i,j)\leftrightarrow(k,l)\) are active, only the linear number charges orthogonal to every active reaction vector remain conserved. If \(\nu_{ir}=N_{ir}^{\rm out}-N_{ir}^{\rm in}\), the exact condition is
\[
\nu^T c=0,
\qquad Q_c=\sum_i c_iN_i.
\]
The full operator's number-invariant space must therefore be computed from the transition set actually included; the ten-dimensional count is not assigned automatically to every coupled-channel extension. The general null-space result is derived in [Mathematical Closure and Cross-Scale Derivations](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md).

The seven registered \(3\leftrightarrow2\) branches change the configuration populations according to the A44 stoichiometric matrix; they do not conserve each configuration number separately. The A44 product-pair list is \((0,0),(0,1),(0,2),(2,2),(2,2),(2,2),(0,5)\), so indices 3 and 4 are not directly present in this number-changing subset. Their population redistribution is included in the completed full 21-pair two-body/multiparticle collision evolution. The total four-momentum identity remains valid in both eras.

After chemical freeze-out, linearise the elastic collision operator around the state-resolved background:
\[
f_i=\bar f_i(1+\chi_i),\qquad
\delta C_i^{2\leftrightarrow2}
=-\bar f_i\,(\mathsf L\chi)_i.
\]
With the detailed-balance weight in the phase-space inner product, the linearised elastic operator can be represented as a nonnegative self-adjoint relaxation operator,
\[
\langle\chi,\mathsf L\chi\rangle\geq0.
\]
The coefficient-space collision generator is consequently negative semidefinite. For the configuration-number-preserving elastic block its null space contains six configuration-number modes, one common energy mode and three common momentum modes: the ten invariant directions tested by the \(N=6\) and \(N=10\) moment representations. These are kinetic invariants of that operator, not independent dark-matter relic components. When off-diagonal elastic conversion or number-changing reactions are included, the configuration-number part of the null space is replaced by the conserved charges of the complete active reaction matrix. The full mode count is then obtained from that matrix, together with the common energy and momentum invariants.

This distinction makes the background chemistry and perturbative elastic relaxation consistent without forcing them into one approximate rate law.

## 4. CTP response and the common metric

The hidden gauge source is derived from the renormalised closed-time-path effective action of the same \(SU(2)_D\) theory. Denote it by \(\Gamma_D[g^+,g^-]\), with the physical limit \(g^+=g^-=g\). Its metric variation gives the renormalised expectation value of the hidden stress-energy in the source convention of the parent action. The causal response to a metric perturbation is governed by the retarded stress-tensor kernel
\[
\Pi_R^{\mu\nu,\alpha\beta}(x,x')
=-i\,\Theta(t-t')
\left\langle
\left[T_D^{\mu\nu}(x),T_D^{\alpha\beta}(x')\right]
\right\rangle
+\Pi_{\rm contact}^{\mu\nu,\alpha\beta}(x,x').
\]
The contact term is the local contribution from metric variation of the stress tensor and the renormalised action. It is required for the Ward identities and is not optional.

At linear order the induced source is the retarded convolution of this kernel with the metric perturbation, together with the state-resolved kinetic response:
\[
\delta T_D^{\mu\nu}(x)
=\delta T_{D,\mathrm{kin}}^{\mu\nu}(x)
+\int d^4x'\sqrt{-g(x')}\,
\mathcal K_R^{\mu\nu,\alpha\beta}(x,x')\,
\delta g_{\alpha\beta}(x').
\]
Here \(\mathcal K_R\) denotes the retarded kernel in the source-variation convention fixed by the parent action, including the corresponding contact terms and normalisation. The Quantum Thread is this causal metric response; it is not a second metric or an independent propagating field.

The metric and matter equations are solved as one coupled system. Diffeomorphism invariance enforces the corresponding Bianchi/Ward identity: the complete source, including the nonminimal Higgs-curvature contribution in the convention chosen for the parent action, is covariantly conserved. The \(\zeta R H^\dagger H\) variation is included exactly once. This supplies the consistency condition linking the CTP source, the six kinetic equations and the Jordan-frame Einstein equations.

## 5. Linear Einstein–Boltzmann system

For scalar perturbations in conformal Newtonian gauge,
\[
ds^2=a^2(\eta)\left[-(1+2\psi)d\eta^2
+(1-2\phi)\delta_{ij}dx^i dx^j\right].
\]
Write the perturbed state distribution as
\[
f_i(\mathbf k,q,\mu,\eta)
=\bar f_i(q,\eta)\,[1+F_i(\mathbf k,q,\mu,\eta)],
\qquad
\epsilon_i=\sqrt{q^2+a^2m_i^2}.
\]
With \(\mathcal C_i^{(1)}\) denoting the first-order collision source in the conformal-time, energy-divided convention, the state-resolved linear equation is
\[
\boxed{
\dot F_i
+ik\mu\frac{q}{\epsilon_i}F_i
+\frac{d\ln\bar f_i}{d\ln q}
\left(\dot\phi-ik\mu\frac{\epsilon_i}{q}\psi\right)
=\mathcal C_i^{(1)}.
}
\]
Expanding
\[
F_i(\mu)=\sum_{\ell=0}^{\infty}
(-i)^\ell(2\ell+1)F_{i\ell}P_\ell(\mu)
\]
gives the coupled multipole hierarchies for the registered A31 reaction channels. The streaming term transfers power between adjacent multipoles; the collision term damps only the non-conserved combinations and leaves its exact invariant subspace undamped. The metric potentials are sourced by the summed density, momentum, pressure and anisotropic-stress moments of the A31 sector, together with the Standard Model species and the action-derived curvature response.

The Einstein equations are the metric variation of the same Jordan-frame parent action already given in the canonical theory chapter. The scalar constraint, momentum constraint, pressure evolution and traceless spatial equation are advanced with the kinetic hierarchy and retarded source. Solving the matter hierarchy on a prescribed metric and adding its stress only after the evolution would omit the feedback represented by \(\mathcal K_R\); the production system therefore uses a common time integration and verifies the constraint and Ward identities along the trajectory.

## 6. Mode-resolved kinetic decoupling

A single background scalar \(\Gamma/H\) is a useful diagnostic, but the physical transition is governed by the spectrum of the linearised collision operator and the Fourier mode being evolved. If \(\gamma_r(a)\) is a nonnegative relaxation eigenvalue for a non-conserved mode \(r\), define its accumulated optical depth by
\[
\tau_r(a_1,a_2)
=\int_{\ln a_1}^{\ln a_2}
d\ln a\,\frac{\gamma_r(a)}{H(a)}.
\]
For a mode \(k\), the streaming scale is \(k/(aH)\). A collisionless handoff is justified only when the relevant non-conserved modes have sufficiently small remaining optical depth, the measured velocity-domain coverage supports the collision integral over the interval, and the handoff occurs with the required perturbation modes and metric constraints consistently specified. The criterion is applied to all six populations and to the \(k\)-range used by the observable calculation.

The chemical endpoint \(x=M_0/T_D=150\) identifies the end of the A44 number-changing production stage. It is not, by definition, the elastic kinetic-decoupling epoch, and it does not by itself prove that all heavier configuration populations are negligible. Elastic transport is computed separately from the 21-pair rate source. Where an effective transport table is used, the calculation records the in-domain collision-event fraction; endpoint-held values may be used for finite diagnostic interpolation but are never counted as measured velocity support. The physical production calculation uses the amplitude-derived collision operator and its measured domain.

At the matching surface, the state-resolved distribution and the complete kinetic moments are passed continuously:
\[
f_i^{\mathrm{Boltzmann}}(a_{\rm kd})
=f_i^{\mathrm{Vlasov}}(a_{\rm kd}),
\]
with density, momentum, pressure and anisotropic stress matched from the same phase-space source. This makes the transition a change in the numerical representation of one distribution, not a new matter model.

## 7. Collisionless continuation and the half-pipe orbit

After elastic interactions become dynamically negligible, the same distributions obey the collisionless Vlasov equation. In a weak-field nonrelativistic limit,
\[
\frac{\partial f_i}{\partial t}
+\mathbf v\cdot\nabla_x f_i
-\nabla_x\Phi\cdot\nabla_v f_i=0,
\qquad
\nabla^2\Phi=4\pi G\,a^2(\rho-\bar\rho)
\]
in comoving coordinates with the conventional factors assigned to the chosen velocity and potential variables. All six internal configuration channels of the one confined sector source one common potential:
\[
\rho_D(\mathbf x,t)=\sum_i m_i\int d^3v\,f_i(\mathbf x,\mathbf v,t).
\]
The velocity-dispersion tensor and multistream stress follow from the second moments; they are not new forces.

For a bound orbit in a static spherical potential,
\[
\ddot r-\frac{L^2}{r^3}=-\partial_r\Phi,\qquad
\mathcal E=\frac12\dot r^2+\frac{L^2}{2r^2}+\Phi(r).
\]
An outward stream climbs the potential gradient and loses radial kinetic energy. At its turning point \(\dot r=0\); the same gravitational field reverses the radial motion, after which the stream accelerates inward and gains radial kinetic energy. The turning point is a regular point of the same orbit, not a collision or bounce between particles. Distinct orbital phases can occupy the same position with different velocities, producing shell crossing, phase-space folds and phase mixing. For a time-dependent halo, \(d\mathcal E/dt=\partial\Phi/\partial t\), so the static energy integral is replaced by the evolving potential history.

The transfer-seeded live-baryon implementation in A31_MCMC/colab/DQG13_A31_Cosmological_HalfPipe_Run.py advances the six dark populations and baryonic sheets in one common field. Its one-dimensional mode is a controlled dynamical realisation; its axis turnaround extent is not labelled as a spherical halo radius. Spherical halo and SPARC calculations retain their own geometry and scorecard definitions.

## 8. Observable projection

Once the coupled metric and distribution hierarchies are evolved, the resulting transfer functions feed the standard line-of-sight projection. For primordial curvature spectrum \(\mathcal P_{\mathcal R}(k)\),
\[
C_\ell^{XY}
=4\pi\int d\ln k\,
\mathcal P_{\mathcal R}(k)
\Delta_\ell^X(k)\Delta_\ell^Y(k),
\qquad X,Y\in\{T,E\}.
\]
The same evolved metric potentials source CMB lensing and the linear matter transfer. The numerical deliverables are TT, TE and EE spectra, the lensing-potential spectrum and the matter transfer/power spectrum, each compared with the corresponding supplied reference and covariance. The reference GR Einstein–Boltzmann run remains a control; it is not substituted for a DQG interacting spectrum.

The halo path then uses the matched post-decoupling phase-space distribution and the same summed stress-energy to compute density, velocity dispersion and lensing. Galaxy rotation curves are evaluated with the established SPARC mass model and its existing nuisance and validation definitions. The 20 December SPARC-175 scorecard and the separately defined five-fold held-out scorecard remain unchanged.

## 9. Numerical evidence attached to the equations

The source and regression records in the repository remain the numerical authority. The current connected components include:

- The R3 v2 source replay: 16/16 numerical and thermodynamic checks passed; the native occupation grid has shape \((459,6,2401)\). The recorded direct moment abundance is \(0.11499671216795486\), and the doubled-grid value is \(0.11499671216795497\), a relative difference of \(9.65\times10^{-16}\). The canonical cosmological abundance setting remains \(0.1149967320\); no occupation-array rescaling was applied.
- The R27 effective central-Yukawa transport calculation: 21 unordered pairs, two named potential variants and ten tabulated velocities (420 rows). Its scalar transport references and radial refinement checks are recorded in DQG_R27_A31_EFFECTIVE_TRANSPORT_REFERENCE_RESULT_2026-12-21.json. It is an effective-potential transport result, not a 21-channel SU(2) lattice extraction.
- The 65-point \(G_{0^{++}}\) scalar lattice anchor is a single-channel elastic input. Its exact single-channel unitarity checks remain distinct from the full A31 coupled-channel amplitude problem.
- The A42 finite-volume SU(2) pilot archives preserve their measured correlator data and analysis outputs. Their variational composite observables and five-point estimates remain lattice pilot evidence, not asymptotic scattering amplitudes or physical 21-pair differential kernels.
- The existing Test 7 software regressions, GR Einstein–Boltzmann control, accepted inference chains and SPARC-175 result records remain separate preserved results. Their statuses and values are not modified by this chapter.

The source-fed R3-to-R27 bridge workflow evaluates both effective transport variants against the successful R3 v2 source and preserves the resulting rate histories as a separate run artifact. The output states its effective-input scope and records whether the collisionless hierarchy gate is met; a diagnostic candidate is not promoted to a physical kinetic-decoupling time.

## 10. Unified closure statement

The mathematical chain is now expressed through one parent-action source, one covariant A31 kinetic equation, collision integrals with explicit conservation laws, one CTP retarded metric response, one coupled Einstein–Boltzmann hierarchy, a mode-resolved kinetic handoff and one collisionless Vlasov continuation. The same A31 mass spectrum, degeneracies, reaction-channel ordering and canonical abundance appear in every stage.

A physical full-history TT/TE/EE and lensing calculation requires the traceable physical SU(2) differential amplitudes and their complete source-fed collision history. The supplied effective Yukawa table and the single-channel \(G_{0^{++}}\) lattice anchor remain usable within their documented roles, but do not mathematically define the other twenty physical pair amplitudes. The chapter therefore completes the governing equation interfaces without substituting proxy data for a physical lattice result. All previously completed mathematical derivations, numerical checks, MCMC passes, SPARC fits and closed modules remain intact.


## 22 December 2026 — implemented solver cross-reference

The A31 Einstein–Boltzmann software implementation is present in the maintained Test 7 Run All package and the associated CLASS, Jordan-metric and R27 source modules. Its software-contract suite records 17/17 passing tests. The physical-input and full-history production gates are tracked separately from implementation status. See [the solver implementation record](EINSTEIN_BOLTZMANN_SOLVER_IMPLEMENTATION_AND_EXECUTION_BOUNDARY_2026-12-22.md) for the precise component map and completed-versus-production boundary.
