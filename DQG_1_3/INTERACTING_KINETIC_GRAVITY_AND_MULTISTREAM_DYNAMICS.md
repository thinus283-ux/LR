# DQG 1.3.1 — interacting kinetic gravity and multistream dynamics

This chapter develops the scattering, kinetic, metric-response, cosmological and halo stages of the same four-dimensional DQG theory. It uses one Jordan-frame metric, one parent action and one pure SU(2)_D dark-matter sector. The single late-time dark-matter relic particle is the lightest scalar glueball, \(G_{0^{++}}\). Heavier glueball levels are retained as excited-state reaction and scattering channels in the early-universe kinetic calculation, not as additional dark-matter relic particles. The cosmological normalization remains Omega_D h^2 = 0.1149967320 and the common A44 coefficient remains K32 = 2.266914804704392e3 GeV^-5.

## 1. One parent action and one common metric

The parent action is
\[
S=\int d^4x\sqrt{-g}\left[
\frac{M_{\rm Pl}^2}{2}\left(R+\frac{R^2}{6M_\chi^2}-2\Lambda\right)
+\mathcal L_{\rm SM}+\zeta R H^\dagger H
-\frac14G^a_{D\,\mu\nu}G_D^{a\,\mu\nu}
\right].
\]
The scalaron is the propagating scalar degree of freedom already carried by R^2. The hidden gauge theory is one pure SU(2)_D sector; its confined spectrum supplies the glueball relic and the excited-state channels required by the collision calculation.

With X=H^\dagger H,
\[
f(R)=R+\frac{R^2}{6M_\chi^2}-2\Lambda,\quad
F(R)=1+\frac{R}{3M_\chi^2},
\]
\[
\mathcal U(R,X)=\frac{M_{\rm Pl}^2}{2}f(R)+\zeta RX,\quad
\mathcal F=\frac{\partial\mathcal U}{\partial R}
=\frac{M_{\rm Pl}^2}{2}F+\zeta X,
\]
the metric equation is
\[
\mathcal F R_{\mu\nu}-\frac12g_{\mu\nu}\mathcal U
+(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)\mathcal F
=\frac12T_{\mu\nu}^{(0)}.
\]
The local zeta RX variation is included on the curvature side exactly once. The total dark stress-energy is T_D^{mu nu}=sum_i T_i^{mu nu}; it is summed once and sources the common metric. The complete action gives the conserved total identity
\[
\nabla_\mu(T_D^{\mu\nu}+T_{\rm SM}^{\mu\nu}+T_{\chi,H}^{\mu\nu})=0.
\]

## 2. A31 glueball spectrum and relic phase space

| Channel | Glueball level | Degeneracy | Mass (GeV) |
|---:|---|---:|---:|
| 1 | G_0++ ground | 1 | 0.547349400168 |
| 2 | G_0++ first excited | 1 | 0.886818943111 |
| 3 | T_2++ ground | 5 | 0.774337990488 |
| 4 | P_0-+ ground | 1 | 0.871039762658 |
| 5 | U_2-+ ground | 5 | 1.015802893693 |
| 6 | T_2++ first excited | 5 | 1.045189809746 |

For comoving momentum q and scale factor a,
\[
\epsilon_i(q,a)=\sqrt{q^2+a^2m_i^2},
\quad
n_i=\frac{g_i}{2\pi^2a^3}\int q^2f_i\,dq,
\]
\[
\rho_i=\frac{g_i}{2\pi^2a^4}\int q^2\epsilon_i f_i\,dq,
\quad
P_i=\frac{g_i}{6\pi^2a^4}\int\frac{q^4}{\epsilon_i}f_i\,dq.
\]
The single dark source is rho_D=sum_i rho_i, P_D=sum_i P_i and T_D^{mu nu}=sum_i T_i^{mu nu}. The same configuration registry, degeneracies, masses, pair ordering and normalisation apply in the chemistry, scattering, perturbation and halo calculations. The index i labels an internal configuration channel in one sector; the sum constructs one total dark-matter source.

## 3. Coupled-channel scattering and A31 amplitudes

There are 21 unordered incoming configuration-pair labels \(\mathcal P=\{(i,j):0\leq i\leq j\leq5\}\). Their count is \(6(7)/2=21\): six self-pairs \((i,i)\) and fifteen mixed pairs \((i,j),i<j\). A self-pair is a two-body collision whose partners occupy the same configuration; it is not an independent dark-matter species or a separate interaction theory. The pair basis is resolved into total angular momentum, parity and charge-conjugation blocks. Spin and polarisation projectors are applied before channel summation.

For interpolating operators O_alpha, finite-volume correlation matrices are
\[
C_{\alpha\beta}(t,\mathbf P)=
\langle O_\alpha(t,\mathbf P)O_\beta^\dagger(0,\mathbf P)\rangle.
\]
Channel-resolved NBS wavefunctions define the nonlocal coupled interaction kernel:
\[
(E-H_{0,\alpha})\psi_\alpha(\mathbf r)
=\sum_\beta\int d^3r'\,
U_{\alpha\beta}(\mathbf r,\mathbf r';E)\psi_\beta(\mathbf r').
\]
The coupled finite-volume spectrum is encoded by
\[
\det[\mathcal K^{-1}(E)-\mathcal B(E,L)]=0,
\]
where K is the channel-space reaction matrix and B is the finite-volume geometric matrix in the same partial-wave basis. The infinite-volume amplitudes are obtained from the corresponding coupled integral equations, with open-channel thresholds and spin recoupling retained.

The relativistically normalised differential cross-section is
\[
\frac{d\sigma_{ij\to kl}}{d\Omega}
=\frac{1}{64\pi^2s}\frac{|\mathbf p_f|}{|\mathbf p_i|}
\frac{\overline{|\mathcal M_{ij\to kl}(s,\theta)|^2}}{S_{kl}},
\]
where S_kl is the identical-final-state factor in the selected convention. The transport moments are
\[
\sigma_T=\int d\Omega(1-\cos\theta)\frac{d\sigma}{d\Omega},
\quad
\sigma_V=\int d\Omega(1-\cos^2\theta)\frac{d\sigma}{d\Omega}.
\]
Identical-boson amplitudes are symmetrised before the angular integral, and their identical-state factor is applied once.

The supplied 65-node G_0++ ground-state lattice anchor carries the single-channel phase shift, elastic event cross-section and S-matrix arrays. Its maximum stored unitarity residual is 4.440892098500626e-16 and its K-symmetry residual is zero. It is the ground-state elastic lattice benchmark within that channel, not a substitute for the remaining configuration-pair amplitudes. The two R26 21-pair grids retain their supplied effective-Yukawa metadata and checksums; their role is the effective-potential transport calculation, not physical lattice matching of all 21 pair channels.

## 4. A44 number-changing chemistry

The seven reversible A44 \\(3\\leftrightarrow2\\) branches are represented by a stoichiometric matrix \\(S_{ia}\\). Their registered product-pair indices are \\((0,0),(0,1),(0,2),(2,2),(2,2),(2,2),(0,5)\\) in the canonical zero-based A31 ordering. The reverse orientation transfers the corresponding internal-configuration populations toward the lightest-state form. Configurations 3 and 4 do not occur in this seven-branch A44 subset; their redistribution is included in the completed full 21-pair two-body/multiparticle collision evolution. For reaction a, the chemical affinity is A_a=sum_i nu_in mu_i - sum_i nu_out mu_i and
\\[
\\dot n_i+3Hn_i=\\sum_aS_{ia}\\gamma_a,\\qquad
\\nabla_\\mu s_D^\\mu=\\sum_a\\frac{\\gamma_a A_a}{T_D}\\geq0.
\\]
The common A44 moment coefficient remains K32=2.266914804704392e3 GeV^-5. The source-fed abundance is Omega_D h^2=0.1149967320 with the recorded relative consistency residual -9.7528456375e-8. The canonical abundance is the source-derived population output and is not rescaled by SPARC or by the effective transport tables.


## 5. Relativistic configuration-resolved collision operator within one sector

Each state obeys the invariant Boltzmann equation
\[
p^\mu\partial_\mu f_i-\Gamma^\lambda_{\alpha\beta}p^\alpha p^\beta
\frac{\partial f_i}{\partial p^\lambda}=C_i[f].
\]
For elastic i+j<->k+l scattering, the collision integral is
\[
\begin{aligned}
C_i(p_i)=\frac{1}{2E_iS_{\rm in}}
\int d\Pi_jd\Pi_kd\Pi_l\,(2\pi)^4
\delta^{(4)}(p_i+p_j-p_k-p_l)
\overline{|\mathcal M|^2}\,
\Big[f_kf_l(1+f_i)(1+f_j)
-f_if_j(1+f_k)(1+f_l)\Big],
\end{aligned}
\]
where dPi_r=d^3p_r/[(2pi)^3 2E_r]. The channel sum includes the canonical degeneracies and identical-configuration factors exactly once. The complete elastic operator retains all 21 incoming configuration pairs; the physical coupled-channel calculation determines which transitions are allowed inside each conserved symmetry block. The collision moments satisfy
\[
\sum_i g_i\int d\Pi_i\,p_i^\nu C_i[f]=0
\]
for the closed hidden-sector collision block. Number-changing reactions conserve total four-momentum while changing particle number.

For
\[
\delta f_i(q,\mu,k,\tau)=\sum_{\ell=0}^{\infty}
(-i)^\ell(2\ell+1)F_{i\ell}(q,k,\tau)P_\ell(\mu),
\]
the collision multipoles are
\[
C_{i\ell}(q,k,\tau)=\frac{i^\ell}{2}
\int_{-1}^{1}d\mu\,P_\ell(\mu)C_i[\delta f].
\]
The monopole and dipole provide energy and momentum transfer; higher multipoles provide angular redistribution and anisotropic stress. The same q/angle quadrature is used in the collision integral and its perturbation.



### 5.1 Collision-mediated route to the lightest relic

The registered glueball masses run from \(m_0=0.547349400168\) GeV to \(m_{\max}=1.045189809746\) GeV, while \(2m_0=1.094698800336\) GeV. The heaviest registered excited-state channel lies below the two-ground-state decay threshold. The sector action has no dark photon or portal field that supplies a one-body radiative transition. The heavy-to-light population history is consequently carried by the collision terms: the seven registered reversible A44 branches and the symmetry-/threshold-allowed \(2\leftrightarrow2\) coupled channels, with multiparticle channels included where open.

The A44 branch list covers its seven registered number-changing channels. Population transfer through the other excited-state channels is determined by the applicable symmetry- and threshold-allowed coupled-channel interactions and any open multiparticle channels, rather than by the A44 subset alone. The complete 21-pair collision basis remains required for the early collisional evolution and kinetic handoff. These pair labels enumerate interactions, not additional dark-matter relic particles.

The A44 chemical endpoint \(x=M_0/T_D=150\) is not the elastic kinetic-decoupling epoch. The saved R3 q-dependent arrays retain their source-run coefficients; they are not treated as a new full-grid execution using the current common \(K_{32}\). Consequently, neither the endpoint label nor a state-fraction estimate from a differently versioned array retires the physical 21-pair collision requirement.

## 6. Jordan-frame metric response and Quantum Thread

Let K_parent^R be the retarded, gauge-fixed and constraint-reduced second variation of the parent gravitational action. The CTP response kernel is
\[
\Pi_{\mu\nu}{}^{\alpha\beta,R}(x,y)=
\left.\frac{\delta\langle T_{\mu\nu}(x)\rangle_{\rm ren}}
{\delta g_{\alpha\beta}(y)}\right|_{\rm ret}.
\]
The causal metric response is
\[
\chi_{\rm DQG}^R=[\mathcal K_{\rm parent}^R-\Pi_{\rm CTP}^R]^{-1}_{\rm ret}.
\]
The Quantum Thread is this retarded response operator of the one existing Jordan-frame metric.

The visible and hidden systems are evolved bidirectionally:
\[
\mathcal E_{\mu\nu}[g,\chi]
=\frac12(T_{\mu\nu}^{\rm SM}+T_{\mu\nu}^{D}),
\]
\[
\nabla_\mu T_D^{\mu\nu}=Q_D^\nu,\quad
\nabla_\mu T_{\rm SM}^{\mu\nu}+\nabla_\mu T_{\chi,H}^{\mu\nu}=-Q_D^\nu.
\]
The exchange four-vector Q_D^nu is generated by the same interaction vertices and collision integrals. For each Fourier mode,
\[
\dot F_{i\ell}=\mathcal T_{i\ell}[F_i,\Phi,\Psi]
+\mathcal C_{i\ell}[F_1,\ldots,F_6]
+\mathcal S_{i\ell}^{\rm vis}
+\mathcal S_{i\ell}^{\rm QThread}.
\]
Thus metric perturbations act on all six distributions while their perturbed stress-energy and exchange moments feed back into the visible and gravitational equations. The collisionless handoff is selected from the calculated mode-dependent interaction rate.

## 7. Einstein–Boltzmann observables

The background uses the same channel-resolved sector source and unchanged Lambda term. The mode hierarchy supplies transfer functions for visible species, hidden populations and metric potentials. The observable spectra are
\[
C_\ell^{XY}=4\pi\int d\ln k\,\mathcal P_{\mathcal R}(k)
\Delta_\ell^X(k)\Delta_\ell^Y(k),
\quad X,Y\in\{T,E,\phi\}.
\]
CMB temperature and polarisation, lensing and matter power use this common source-selected transfer solution. BAO and supernova distances use the same H(a). The joint likelihood is
\[
\chi^2_{\rm joint}=(\mathbf d-\mathbf t)^T\mathbf C^{-1}(\mathbf d-\mathbf t),
\]
with CMB, lensing, BAO and supernova contributions retained separately.

The repository carries the 2,501-point CMB and lensing reference arrays and 240-point matter-transfer reference array under OBSERVATIONAL_VALIDATION/CMB/REFERENCE_DATA. The recorded GR/CLASS reference control has H0=67.4 km/s/Mpc, Omega_m=0.3023860649, sigma8=0.8013482205, lmax=1200 and P(k) cutoff 2 Mpc^-1. The reference/control spectra and interacting DQG spectra retain their respective calculation conventions.

## 8. Live baryons, Vlasov–Poisson evolution and the half-pipe cycle

After kinetic decoupling, the six internal configuration distributions of the one confined dark-matter sector evolve collisionlessly in the common gravitational field. In comoving position x and canonical momentum q,
\[
\frac{\partial f_i}{\partial\tau}
+\frac{\mathbf q}{am_i}\cdot\nabla_{\mathbf x}f_i
-am_i\nabla_{\mathbf x}\Phi\cdot\nabla_{\mathbf q}f_i=0.
\]
The summed dark and baryonic density sources the same potential:
\[
\nabla_{\mathbf x}^2\Phi=4\pi Ga^2
\left[\bar\rho_b\delta_b+\sum_i\bar\rho_i\delta_i\right].
\]
The baryons evolve through their own continuity, Euler and energy equations. Their density is live and enters each common Poisson update; it is not an externally prescribed potential in the coupled halo evolution.

The coarse-grained momentum flux is the velocity-dispersion tensor
\[
\Pi_{jk}=\sum_i m_i\int(v_j-u_j)(v_k-u_k)f_i\,d^3v.
\]
For resolved streams s,
\[
\Pi_{jk}=\sum_s\rho_s(u_{s,j}-u_j)(u_{s,k}-u_k).
\]
This is the momentum flux of interpenetrating populations, not an additional force.

In a static spherical potential,
\[
\ddot r-\frac{L^2}{r^3}=-\frac{\partial\Phi}{\partial r},
\quad
\mathcal E=\frac12\dot r^2+\frac{L^2}{2r^2}+\Phi(r),
\quad \frac{d\mathcal E}{dt}=0.
\]
An outward bound stream climbs the potential and loses radial speed. At turnaround its radial velocity is zero; the same gravitational field accelerates the stream inward and restores radial kinetic energy. In an evolving halo dE/dt=partial Phi/partial t. Multiple orbital phases occupy the same position with different velocities, producing shell crossing, folds and phase mixing. No late-time binary collision term is introduced.

The halo diagnostics are measured from the Lagrangian phase-space sheets: fold fraction, turnaround fraction and radius, outbound and returning stream speeds, channel-resolved kinetic energy and momentum, phase-mixing moments, halo density and total potential. The same source normalization flows from the relativistic hierarchy into this post-decoupling regime.

## 9. SPARC-175 observables

The 20 December 2026 matched-nuisance King–Michie run covers 175 galaxies and 3,391 radii with Omega_D h^2 fixed at 0.1149967320.

| Metric | 20 December DQG result |
|---|---:|
| Data chi-square | 8,983.748747672114 |
| Nominal reduced data statistic | 3.5706473559905065 |
| Pooled RMS | 10.276688071462267 km/s |
| Pooled MAE | 4.8302565244120546 km/s |
| Median galaxy RMS | 3.359967313792024 km/s |
| Mean galaxy RMS | 5.09898385490587 km/s |
| Physically feasible states | 175/175 |

The Revision 27 scorecard remains separately recorded: chi-square 10,196.50, pooled RMS 11.428 km/s, median galaxy RMS 3.438 km/s and mean galaxy RMS 5.633 km/s. The matched-nuisance controls remain NFW (chi-square 10,823.70, median RMS 4.573, mean RMS 5.980, pooled RMS 9.530) and simple MOND (chi-square 14,960.56, median RMS 6.291, mean RMS 7.902, pooled RMS 11.355). The separate five-fold held-out photometric prediction scorecard retains pooled RMS 27.1030 km/s. Each scorecard retains its original sampling and prediction definition.

## 10. One continuous end-to-end evolution

\[
\begin{aligned}
&\text{Jordan-frame parent action and CTP response}\\
&\to \text{one pure }SU(2)_D\text{ sector and the G_{0^{++}} relic and its excited-state reaction channels}\\
&\to \text{confinement, coupled-channel scattering and A44 chemistry}\\
&\to f_i(q,a),\ C_i[f]\text{ and summed dark-sector stress-energy}\\
&\to \text{Jordan metric, visible-sector response and Einstein--Boltzmann modes}\\
&\to \text{source-selected transfer functions and observable spectra}\\
&\to \text{post-decoupling Vlasov--Poisson multistream halo evolution}\\
&\to \text{halo density, lensing and SPARC galaxy observables}.
\end{aligned}
\]
Every stage uses the same action, state registry, abundance, collision convention, stress-energy sum and metric-response definition.



## 11. Transfer-seeded live-baryon half-pipe execution

The post-kinetic-decoupling evolution has a runnable transfer-seeded implementation in `A31_MCMC/colab/DQG13_A31_Cosmological_HalfPipe_Run.py`. It reads the R3 occupation archive through the canonical A31 source loader, reads a selected linear matter-transfer mode, and requires the kinetic-decoupling scale factor as a distinct input. The seed is a real periodic cosine mode with `delta_mode = sqrt(2 P(k)/V)` and its growing-mode bulk velocity. The dark-sector phase-space populations are projected from their registered R3 momentum distributions; live baryonic sheets are added as an independently tracked gravitating component. Both components source and respond to the same Poisson solve at every expansion step.

The time coordinate is (N=\ln a). The comoving sheet equation is

\[
\frac{d^2x}{dN^2}+\left(2+\frac{d\ln H}{d\ln a}\right)\frac{dx}{dN}
=-\frac{1}{a^2H^2}\nabla_x\Phi,
\qquad
\nabla_x^2\Phi=\frac32\Omega_m(a)\,\delta.
\]

The recorded histories include the channel-resolved kinetic moments, live-baryon and dark mass, one common density and potential field, phase-space folds, turnaround fraction, the one-dimensional comoving turnaround-axis extent, outbound and returning stream speeds, velocity dispersion, and total momentum diagnostics. Expansion work is retained in the energy bookkeeping; total energy is not imposed as a constant in the time-dependent cosmological potential. No post-decoupling binary collision term is added.

The current solver is a plane-symmetric realization of the cosmological transfer mode. The axis turnaround extent is reported in Mpc and retains its one-dimensional geometric meaning. The seed transfer file, selected wavenumber, R3 SHA-256, kinetic-decoupling epoch, canonical abundance and complete numerical histories are written alongside the run outputs.

Regression coverage is in `tests/test_dqg_cosmological_multistream.py` and is included in `make verify`.
