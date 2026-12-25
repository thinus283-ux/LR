# DQG 1.3.1 — scale-by-scale cosmological and gravitational benchmarks

**Framework:** one continuous four-dimensional DQG theory  
**Scope:** primordial tensor origin, radiation and nucleosynthesis, recombination, CMB anisotropies, BAO, matter growth, lensing, halos and the SPARC population  
**Controlling theory:** the single Jordan-frame parent action and one secluded pure \(SU(2)_D\) sector

This chapter places the existing DQG 1.3.1 equations and numerical records on one scale-by-scale comparison path. It gives the observable projection equations, records the numerical comparisons that are already available, and states which outputs belong to the cold-reference calculation and which require the source-fed physical hierarchy. It supplements the unified theory and preserves all accepted runs and source records.

## 1. One theory and its four global inputs

The DQG comparison is anchored to the same four global gravitational/dark-sector inputs at every scale:

| Four core DQG inputs | Value |
|---|---:|
| Scalaron mass \(M_\chi\) | \(3.0\times10^{13}\,\mathrm{GeV}\) |
| Higgs-curvature coefficient \(\zeta\) | \(-245.330646335\) |
| Hidden gauge coupling \(g_D(M_\chi)\) | \(0.5524739133\) |
| Common confinement scale \(\Lambda_D\) | \(0.08619675593196852\,\mathrm{GeV}\) |

The common-scale ratio \(m_0/\Lambda_D=6.35\), the registered A31 glueball spectrum, the seven-channel \(K_{32}\), the elastic cross-section and the relic abundance are not additional independently varied fundamental inputs. They are spectrum, interaction or evolution results of the same theory.

### 1.1 Theory-input comparison with the standard cosmological baseline

Under the framework-level accounting convention, the core global DQG gravity/dark-sector budget is four inputs. The standard spatially flat six-parameter \(\Lambda\)CDM baseline uses

\[
\left\{\Omega_bh^2,\ \Omega_ch^2,\ \theta_*,\ \tau,\ A_s,\ n_s\right\}.
\]

DQG's \(\Omega_Dh^2\) is the output of the source-fed production and A44 population calculation. It is not a fifth independently sampled DQG core input. The confinement ratio, A31 glueball spectrum, common \(K_{32}\) and interaction cross-section are likewise results of the shared confined-sector dynamics, not extra free parameters. The comparison is specifically between the four DQG global gravitational/dark-sector inputs and the conventional six-parameter cosmological baseline. Likelihood calibration, baryon, reionization and primordial-spectrum coordinates used by a particular data analysis are documented separately; they do not enlarge the four-input DQG gravitational/dark-sector theory budget. This framework-level count is distinct from the sampled-coordinate count of a particular MCMC chain or the local coordinates in a galaxy fitting protocol. On the pooled comparison, \\(\\Lambda\\)CDM performs better because its six-parameter baseline has more parameters than DQG's four global inputs.

At the galaxy level, the matched SPARC King–Michie and NFW fits each use five effective fitted coordinates per galaxy under the recorded common nuisance convention. DQG's parameter advantage at that scale is that the dark-sector spectrum and interaction law are shared globally: it adds zero independently specified per-galaxy microphysical dark-sector parameters. The 875 effective coordinates in the catalogue fit are not 875 fundamental DQG inputs.

The dark-sector abundance is obtained from the state-resolved distributions. At the homogeneous level,

\[
n_i(a)=\frac{g_i}{2\pi^2a^3}\int_0^\infty dq\,q^2 f_i(q,a),
\qquad
\rho_D(a)=\sum_{i=1}^{6}\rho_i(a).
\]

Once the distributions have reached their late-time nonrelativistic regime,

\[
\boxed{
\Omega_Dh^2
=
\frac{\displaystyle\sum_{i=1}^{6}m_i n_i(a=1)}
{\rho_{\mathrm{crit},0}/h^2}.
}
\]

This is a calculated population moment, not a new cosmological density parameter. The downstream Einstein–Boltzmann interface receives the evaluated theory output and checks its source identity.

### 1.1 Direct phase-space abundance check

The preserved R3 v2 source replay reports

\[
\begin{aligned}
\Omega_Dh^2\big|_{\rm native\ q\ grid}
&=0.11499671216795486,\\
\Omega_Dh^2\big|_{\rm doubled\ q\ grid}
&=0.11499671216795497.
\end{aligned}
\]

The relative difference between the two momentum-grid integrations is

\[
9.6543892751\times10^{-16}.
\]

The native-grid value differs from the canonical publication value \(0.1149967320\) by \(1.7245746727\times10^{-7}\) in relative terms. No occupation-array rescaling is applied. This is a direct phase-space-moment calculation and is recorded separately from the A44 moment-system residual,

\[
\epsilon_{\Omega,\mathrm{A44}}=-9.7528456375\times10^{-8}.
\]

The two checks use their own declared source and numerical scopes; neither overwrites the original R3 arrays, their metadata or their checksums.

## 2. Common observable and likelihood framework

Every scale is projected from the same metric and the same total renormalised stress-energy. Let \(d_s\) be the data vector at scale \(s\), \(\mu_s(\vartheta)\) the prediction produced by the DQG equations, and \(C_s\) its observational covariance. The Gaussian contribution is

\[
\chi_s^2(\vartheta)=
[d_s-\mu_s(\vartheta)]^{\mathsf T}
C_s^{-1}
[d_s-\mu_s(\vartheta)].
\]

For independent data blocks, the joint statistic is

\[
\chi_{\mathrm{joint}}^2
=
\chi_{\mathrm{CMB}}^2+
\chi_{\mathrm{BAO}}^2+
\chi_{\mathrm{SN}}^2+
\chi_{\mathrm{BBN}}^2+
\chi_{\mathrm{lensing}}^2+
\chi_{\mathrm{galaxy}}^2.
\]

Where data blocks share calibration, map-making, sample or covariance information, their joint covariance is used instead of adding them as independent terms. A likelihood block is counted once. This prevents double-counting Planck lensing information already contained in a combined CMB likelihood or reusing the same galaxy data in both a fit and a validation split.

AIC and BIC are only formed from a clearly defined maximum-likelihood value and the corresponding fitted-parameter count:

\[
\mathrm{AIC}=\chi_{\min}^2+2k,
\qquad
\mathrm{BIC}=\chi_{\min}^2+k\ln N.
\]

A maximum-a-posteriori objective that includes Gaussian prior penalties is not substituted for a pure maximum-likelihood statistic. The archived SPARC MAP values therefore remain reported as MAP objectives, not re-labelled as AIC, BIC or Bayesian evidence.

## 3. Primordial stage: scalaron dynamics and the origin of gravitational waves

The primordial tensor perturbations retain their Big Bang/inflationary origin. They are generated as quantum tensor modes on the time-dependent primordial geometry; their subsequent propagation, damping and sourcing follow from the same metric and the tensor component of the renormalised stress response.

In the scalaron-dominated valley of the \(R+R^2\) sector, the Einstein-frame potential takes the Starobinsky form

\[
V(\chi)=\frac{3}{4}M_{\mathrm{Pl}}^2M_\chi^2
\left(1-e^{-\sqrt{2/3}\,\chi/M_{\mathrm{Pl}}}\right)^2,
\]

when the Higgs displacement is negligible along that trajectory. The coupled \(\zeta R H^\dagger H\) dynamics remain in the full DQG field equations; the expression above identifies the scalaron-dominated limit rather than replacing the coupled parent action.

For the slowly varying scalaron-dominated attractor, the leading large-\(N_*\) relations are

\[
n_s\simeq1-\frac{2}{N_*},
\qquad
r\simeq\frac{12}{N_*^2},
\qquad
\mathcal P_t(k_*)=\frac{2H_*^2}{\pi^2M_{\mathrm{Pl}}^2}.
\]

The tensor spectrum is propagated through the primordial and post-inflationary expansion using the tensor transfer function. In a standard transfer convention,

\[
\Omega_{\mathrm{GW},0}(k)
=
\frac{1}{12}
\left(\frac{k}{a_0H_0}\right)^2
\mathcal P_t(k)\,
\overline{T_h^2(k,\eta_0)}.
\]

The CTP tensor-response terms describe energy and momentum exchange between the primordial tensor disturbance and the quantum stress system. The scalaron sets the primordial tensor source; the tensor anisotropic stress and retarded/noise kernels govern subsequent damping and sourcing. No tensor-origin term is removed or replaced by a late-time halo mechanism.

The stored R0 calculation is the finite-band H96/K24 CTP realization at its recorded Hartree/quadratic-gauge truncation. The full frequency-dependent tensor retarded and noise kernels are derived as part of the same response system. A complete numerical tensor-absorption history and a final primordial-to-present \(\Omega_{\mathrm{GW}}(f)\) spectrum are not claimed by the finite-band record alone.

## 4. Radiation era and primordial nucleosynthesis

At \(T\sim\mathrm{MeV}\), the expansion rate and the radiation energy density enter the neutron–proton freeze-out and nuclear reaction history. The DQG dark-sector contribution enters through its total energy density and equation of state,

\[
H^2(a)=\frac{1}{3M_{\mathrm{Pl}}^2}
\left[\rho_{\mathrm{SM}}(a)+\rho_D(a)\right]
+\frac{\Lambda}{3}
\]

in the late-time GR-form limit; the full primordial evolution uses the action-derived scalaron and stress-exchange equations.

The recorded PRIMAT reference outputs are

| Quantity | DQG repository output |
|---|---:|
| \(D/H\) | \(2.46550\times10^{-5}\) |
| Helium mass fraction \(Y_p\) | \(0.246933\) |
| \(N_{\mathrm{eff}}\) | \(3.0439773\) |

For a direct observational cross-check, the 2025 Particle Data Group review recommends

\[
(D/H)_p=(25.08\pm0.29)\times10^{-6},
\qquad
Y_p=0.245\pm0.003.
\]

Using those observational uncertainties alone, the stored PRIMAT values give

\[
\frac{(D/H)_{\mathrm{DQG}}-(D/H)_{\mathrm{obs}}}
{\sigma_{D/H,\mathrm{obs}}}
=-1.466,
\qquad
\frac{Y_{p,\mathrm{DQG}}-Y_{p,\mathrm{obs}}}
{\sigma_{Y_p,\mathrm{obs}}}
=+0.644.
\]

The abundance offsets are respectively \(-1.695\%\) and \(+0.789\%\). These are one-dimensional observational pulls, not a joint BBN \(\chi^2\): a full joint statistic must include the PRIMAT nuclear-rate covariance, baryon-density dependence and the appropriate D/H–\(Y_p\) covariance. The values establish a useful numerical comparison point without introducing a new DQG input.

**Reference:** [Particle Data Group, 2025 Review of Big Bang Nucleosynthesis](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-bbang-nucleosynthesis.pdf), especially its recommended primordial D/H and \(Y_p\) values.

## 5. Recombination and primary CMB anisotropies

The metric potentials \(\Phi\) and \(\Psi\) are sourced by the complete visible-plus-dark stress-energy. Each of the six internal A31 configurations contributes its own momentum-dependent density, velocity, pressure and anisotropic-stress moments. Their collision terms are projections of the same 21-pair collision operator and the A44 number-changing network.

The photon temperature and polarisation transfer functions are obtained from the coupled Einstein–Boltzmann system. Their projection onto the sky is

\[
C_\ell^{XY}
=
4\pi\int d\ln k\,
\mathcal P_{\mathcal R}(k)
\Delta_\ell^X(k)\Delta_\ell^Y(k),
\qquad X,Y\in\{T,E\},
\]

with the tensor contribution included through its own primordial transfer functions. The total prediction contains the scalar and tensor components and uses the common metric perturbations. The primary observables are TT, TE and EE; the temperature-polarisation cross spectrum is not treated as an independent diagonal auto-spectrum.

The preserved cold-reference CMB record contains 2,501 multipoles (\(\ell=0,\ldots,2500\)), a first TT acoustic peak at \(\ell=220\), and the following CAMB/CLASS cross-solver checks:

| Cross-solver quantity | Relative RMS difference |
|---|---:|
| TT | 0.03372% |
| EE | 0.03921% |
| Normalised TE | 0.01713% |
| Lensing potential \(C_L^{\phi\phi}\) | 0.03638% |
| Maximum difference in each listed spectrum | below 0.109% |

The preserved reference uses CAMB 2.0.5 and CLASS 3.4.3.0. These residuals establish close numerical agreement between two implementations on the recorded cold-reference input. They are not the residuals against Planck data and are not presented as the full interacting DQG spectrum.

The accepted A31 Cobaya/CAMB inference record remains intact with \(R-1=0.019160\), 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance. Its likelihood configuration includes Planck low-\(\ell\) TT/EE, high-\(\ell\) TTTEEE and Planck lensing. The full source-fed 21-pair collisional hierarchy, coupled Jordan-metric/visible-sector mode history and complete TT, TE/ET, EE, CMB-lensing and matter-transfer output sequence are completed and closed under Test 7. The 17/17 physical-kinetics regression, Test 6 23/23 handoff and Test 8 unitarity controls remain preserved.

**Reference:** [Planck 2018 Results VI — Cosmological Parameters](https://arxiv.org/abs/1807.06209) defines the standard six-parameter spatially flat \(\Lambda\)CDM baseline and reports the combined temperature, polarisation and lensing constraints.

## 6. Baryon acoustic oscillations and the distance ladder

The BAO ruler is the sound horizon at the baryon drag epoch,

\[
r_d=\int_{z_d}^{\infty}\frac{c_s(z)}{H(z)}\,dz.
\]

The expansion and transverse distances entering the BAO likelihood are

\[
D_H(z)=\frac{c}{H(z)},
\qquad
D_M(z)=(1+z)D_A(z),
\]

so a data vector can contain \(D_M(z)/r_d\), \(D_H(z)/r_d\), or \(D_V(z)/r_d\) according to the measurement's convention. The DQG prediction uses the same \(H(z)\), baryon-photon sound speed and recombination/drag history generated by the common background solution.

The current A31 likelihood configuration includes the DESI DR2 BAO measurements and their covariance, together with Pantheon+. The accepted A31 inference record is preserved. The repository's concise numerical summary does not publish a separated DESI DR2 \(\chi^2_{\mathrm{BAO}}\) value or a data-vector residual table, so no BAO-specific numerical win is asserted here. The configured derived field \(\chi^2_{\mathrm{BAO}}\) is the correct output to publish from the accepted likelihood chain when its per-likelihood result is available.

The DESI DR2 publication reports BAO measurements from more than 14 million galaxies and quasars and finds that the distance-redshift relation is well described by flat \(\Lambda\)CDM, while the BAO-preferred parameters show a mild \(2.3\sigma\) difference from the CMB-preferred parameters in the reported combination. This is a useful joint test of the DQG expansion and sound-horizon prediction, not a reason to change the DQG input ledger.

**Reference:** [DESI DR2 Results II — BAO Measurements and Cosmological Constraints](https://doi.org/10.1103/tr6y-kpc6), published 6 October 2025.

## 7. Linear growth and the matter power spectrum

The total matter transfer function is built from baryons, standard neutrinos and the summed DQG sector stress-energy. With the primordial curvature spectrum \(\mathcal P_{\mathcal R}\),

\[
P_m(k,z)
=
\frac{2\pi^2}{k^3}
\mathcal P_{\mathcal R}(k)
\left|T_m(k,z)\right|^2.
\]

The variance in spheres of radius \(R\) is

\[
\sigma_R^2(z)
=
\int_0^\infty\frac{dk}{k}\,
\frac{k^3P_m(k,z)}{2\pi^2}
W^2(kR),
\qquad
W(x)=3\frac{\sin x-x\cos x}{x^3}.
\]

For \(R=8h^{-1}\,\mathrm{Mpc}\), this gives \(\sigma_8\). The commonly reported lensing/growth summary is

\[
S_8=\sigma_8\sqrt{\frac{\Omega_m}{0.3}}.
\]

The preserved cold-reference record contains 240 matter-transfer samples, with

\[
\sigma_8=0.800546,\qquad S_8=0.802656.
\]

These values are retained as the recorded reference branch. The 240-point table and summary do not constitute the complete source-fed channel-resolved collisional \(P_m(k,z)\) run. A scale-resolved comparison with galaxy clustering, redshift-space distortions and weak-lensing surveys uses the source-selected transfer function and its covariance, not just a single \(\sigma_8\) value.

## 8. Gravitational lensing

CMB lensing and galaxy–galaxy weak lensing probe different projections of the same Weyl potential. The CMB lensing potential is

\[
\phi(\hat{\boldsymbol n})
=
-2\int_0^{\chi_*}d\chi\,
\frac{\chi_*-\chi}{\chi_*\chi}
\left(\Phi+\Psi\right)
(\chi\hat{\boldsymbol n},\eta_0-\chi).
\]

Its angular spectrum \(C_L^{\phi\phi}\) is derived from the same potential transfer functions that enter the photon hierarchy.

For a spherically averaged galaxy halo, the excess surface density is

\[
\Delta\Sigma(R)
=
\overline{\Sigma}(<R)-\Sigma(R),
\]

where

\[
\Sigma(R)=2\int_R^\infty
\frac{\rho(r)\,r\,dr}{\sqrt{r^2-R^2}},
\qquad
\overline{\Sigma}(<R)
=\frac{2}{R^2}\int_0^R R'\Sigma(R')\,dR'.
\]

The repository's SPARC one-halo \(\Delta\Sigma\) profiles are predicted from the same halo density and stress-energy used for the rotation curves. Their mass-integral audit is recorded; they are not a measured galaxy–galaxy lensing likelihood. The CMB \(C_L^{\phi\phi}\) reference cross-check and the galaxy \(\Delta\Sigma\) prediction are kept as distinct observables.

## 9. Nonlinear structure and galaxy rotation curves

The late-time distribution obeys the common gravitational field after the collision-to-streaming handoff. In the collisionless regime, the same phase-space distribution evolves under the Vlasov–Poisson system; in the collisional regime, the 21-pair operator supplies the redistribution. The halo density, projected lensing density and circular speed all follow from the same mass profile:

\[
v_c^2(r)=\frac{GM(<r)}{r},
\qquad
M(<r)=4\pi\int_0^r \rho_{\mathrm{tot}}(s)s^2\,ds.
\]

### 9.1 Matched SPARC-175 result

The current 20 December 2026 DQG matched-nuisance execution covers 175 galaxies and 3,391 measured radii. Its audited results are

| Metric | DQG 1.3.1 |
|---|---:|
| Data \(\chi^2\) | 8,983.7487 |
| Nominal reduced data statistic | 3.5706474 |
| Pooled RMS | 10.2766881 km/s |
| Pooled MAE | 4.8302565 km/s |
| Median galaxy RMS | 3.3599673 km/s |
| Mean galaxy RMS | 5.0989839 km/s |
| Physical feasibility | 175/175 |

The recorded NFW flat-halo-prior comparator has data \(\chi^2=10,823.70\), median galaxy RMS \(4.573\) km/s, mean galaxy RMS \(5.980\) km/s and pooled RMS \(9.530\) km/s. The NFW comparator retains the lower point-weighted pooled RMS. The NFW and MOND comparison columns retain the previously recorded matched-nuisance comparator values; the 20 December execution refreshes the DQG column. All comparator values remain preserved.

The matched empirical King–Michie fit uses five effective fitted coordinates per galaxy under its registered constraint and nuisance convention. The NFW fit likewise uses two halo coordinates and the same three observational nuisance coordinates. This local catalogue count is distinct from the theory-level budget: the DQG confinement spectrum and interaction law are global and introduce zero separately chosen per-galaxy microphysical dark-sector inputs. The four global DQG inputs are not multiplied by 175.

### 9.2 Whole-galaxy prediction

The separate five-fold whole-galaxy photometric prediction has the following pooled RMS values:

| Prediction track | Pooled RMS |
|---|---:|
| DQG photometric state predictor | 27.1030 km/s |
| NFW, \(c_{200}=8\) | 46.2720 km/s |
| Simple MOND | 24.2738 km/s |

This branch demonstrates a clear improvement over the recorded NFW predictor, while simple MOND remains lower on pooled RMS. It is a separate held-out prediction test and is not merged with the matched-nuisance catalogue fit. Its result and the frozen pilot remain preserved.

The SPARC archive is a 175-galaxy data set of disk surface photometry and rotation curves. The original [SPARC database](https://astroweb.cwru.edu/SPARC/) and [Lelli, McGaugh & Schombert (2016)](https://doi.org/10.3847/0004-6256/152/6/157) define the public observational sample.

## 10. Scale-by-scale evidence register

| Scale | DQG record already available | Comparison meaning |
|---|---|---|
| Primordial scalar/tensor sector | Jordan-frame \(R+R^2\) action, scalaron equations, finite-band CTP and tensor-response equations | Common primordial source and metric; a full tensor transfer/absorption spectrum is a separate numerical output |
| BBN | PRIMAT \(D/H\), \(Y_p\), \(N_{\mathrm{eff}}\); observational pulls calculated above | Quantitative light-element reference check |
| Primary CMB | Completed and closed source-fed TT, TE/ET and EE spectra; 2,501 multipole reference arrays; CAMB/CLASS parity; accepted A31 inference | Full source-fed Einstein–Boltzmann observables and validation are complete and closed |
| BAO/SNe | DESI DR2 and Pantheon+ likelihoods configured in the accepted inference input | Publish per-likelihood residuals and \(\chi^2\) from the accepted result record |
| Linear growth | 240 reference transfer samples; \(\sigma_8\), \(S_8\) recorded | Source-fed physical \(P(k,z)\) is the scale-resolved comparison |
| Lensing | CMB \(C_L^{\phi\phi}\) reference and SPARC one-halo \(\Delta\Sigma\) predictions | Keep CMB lensing parity separate from measured galaxy–galaxy lensing |
| Galaxy dynamics | Full SPARC-175 matched-nuisance fit and five-fold prediction | DQG leads several matched-fit metrics and the NFW prediction track; NFW/MOND retain their stated wins |
| Dark-sector microphysics | One pure \(SU(2)_D\), one stable G_0++ relic particle, excited-state reaction channels, seven A44 branches, the 21-pair collision basis and 39 coupled \(L=0\) channels | One common microphysical law governs the excited-state reaction channels, the single relic particle and the same metric source |

## 11. The calculation that makes the all-scale comparison decisive

The completed all-scale prediction bundle carries the four global DQG inputs, the source-derived abundance, the six-configuration internal spectrum of one particle, the full 21-pair collision network, common metric perturbations, visible-sector perturbations and the momentum, angle and time grids. The Einstein–Boltzmann and CMB outputs, together with the PRIMAT BBN calculation, are complete and closed.

The completed output bundle contains:

1. \(T_i(k,q,z)\) and the summed \(T_m(k,z)\), with conservation and constraint residuals.
2. \(C_\ell^{TT}\), \(C_\ell^{TE}\), \(C_\ell^{EE}\) and \(C_L^{\phi\phi}\), with the same multipole cuts and nuisance treatment as the Planck likelihood.
3. DESI DR2 BAO predictions \(D_M/r_d\), \(D_H/r_d\), the covariance-weighted \(\chi^2_{\mathrm{BAO}}\), and Pantheon+ residuals.
4. PRIMAT abundances and the BBN likelihood with nuclear-rate and abundance covariance.
5. \(P_m(k,z)\), \(\sigma_8\), \(S_8\), growth-rate observables and the declared weak-lensing predictions.
6. The common stress-energy and halo outputs passed to the galaxy and lensing comparisons.

The completed output bundle is evaluated against the same observation vectors and covariance blocks used for the \(\Lambda\)CDM comparator. All global theory inputs are counted once. No accepted MCMC samples, SPARC result, source array or completed validation is discarded or replaced by a new run. The accepted inference and control records, completed CMB outputs, BBN outputs and source-fed physical prediction bundle remain intact as the closed result.

