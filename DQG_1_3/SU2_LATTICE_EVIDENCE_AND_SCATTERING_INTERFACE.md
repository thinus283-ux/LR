# DQG 1.3.1 — SU(2) Lattice Evidence and the Scattering-Amplitude Interface

This note connects the existing A45–A49 analytic and finite-volume SU(2) work to the single DQG 1.3.1 kinetic and gravitational theory. It preserves the interpretation of each numerical record and defines the mathematical interface through which lattice observables enter the A31 collision operators.

The A31 registry identifies the single stable dark-matter relic particle, \(G_{0^{++}}\), together with the excited glueball channels needed by the confined-sector scattering calculation. These channels share one pure \(SU(2)_D\) origin, one common Jordan metric, the A44 chemistry and the theory-derived canonical abundance \(\Omega_Dh^2=0.1149967320\). The lattice calculations supply interaction information for this one dark-matter theory; they do not introduce additional relic particles, a second hidden sector or a second set of relic parameters.

## 1. Amplitude and unitarity results

### A45 — tree-level amplitude audit

The A45 source enumerates 26 tree diagrams for the scalar logarithmic-potential amplitude, evaluates the threshold expression, and performs independent kinematic and permutation checks. The recorded maximum absolute errors are:

| Invariant | Recorded maximum absolute error |
|---|---:|
| 122,880 external-leg permutation tests | \(6.661338147750939\times10^{-16}\) |
| Lorentz-boost invariance | \(5.551115123125783\times10^{-16}\) |
| On-shell conditions | \(7.327471962526033\times10^{-15}\) |
| Four-momentum conservation | \(8.881784197001252\times10^{-16}\) |
| Analytic versus quadrature elastic S-wave | \(3.166911177743259\times10^{-14}\) |

The one-channel elastic K-matrix benchmark records unitarity and optical residuals of \(2.220446049250313\times10^{-16}\) across 2,048 points. The thermal Sobol integration reports relative statistical errors below \(3.70\times10^{-4}\) in the supplied temperature grid, with separate coarse/fine refinement checks.

The A45 normalization is conditional on the specified threshold-rate convention and logarithmic potential. Its elastic K-matrix calculation is a one-channel benchmark. These are exact algebraic and numerical checks within that defined scalar model; the archived values are not reinterpreted as a physical all-channel SU(2) matrix element.

### A46 — inverse unitarity and coupled-channel projection

A46 evaluates the inverse \(2\to3\) phase-space integral with identical-particle factors, applies detailed balance, and checks a rank-one flux-normalized projection onto one normalized three-body continuum direction. Its recorded independent numerical checks include:

- Maximum energy-projection unitarity residual: \(4.449192704011971\times10^{-16}\).
- Maximum energy-projection refinement change: \(4.365496681088278\times10^{-4}\).
- 4,096 random diagonal-parameter tests; maximum difference from the analytic optimum: \(6.661338147750939\times10^{-16}\).
- Maximum independent QMC comparison difference: \(2.3890275065530098\times10^{-4}\).
- Inverse-threshold scaling exponent: \(2.000694298907664\).

The rank-one projection is a mathematically unitary two-channel example and a useful amplitude-consistency tool. Its free diagonal scan is a non-identifiability demonstration, not a fitted DQG coupling. The physical one-sector glueball-channel scattering problem uses the full channel-resolved scattering matrix and the same A31 state registry.

## 2. Finite-volume SU(2) correlator programme

### A47 — independent Wilson SU(2) pilot

The A47 source records pure Wilson SU(2) ensembles at \(\beta=2.2\), with \(L=4,N_t=8\) and \(L=6,N_t=12\), hot and cold starts, 100 equilibration sweeps, and 400 and 300 saved measurements respectively. The lattice test suite checks the heat-bath conditional distribution against the \(I_2/I_1\) ratios and records gauge-algebra consistency errors at approximately machine precision.

The measured observable is the spatial-plaquette scalar operator and its centered polynomial correlators. The connected mixed fifth cumulant is assembled after subtracting its ten \(2+3\) partitions. At the two supplied volumes the mixed \(2+3\) lag-one estimates are \(-0.0768341253\pm0.0940193662\) and \(0.0061426202\pm0.1025044369\), respectively, using the report's block-resampling errors. The correlator matrix and its whitened generalized-eigenvalue analysis are operator-basis diagnostics.

### A48 — larger operator basis and ensemble series

A48 advances the same Wilson lattice programme with six measurement series, multiple smearing levels, and a 15-operator basis. The archived samples combine \(L=4,\beta=2.2\), \(L=6,\beta=2.2\), and \(L=6,\beta=2.35\) ensembles. The correlator record includes scalar lag-one and lag-two terms, the connected five-point cumulant, and a momentum-pair/triple normalized cross-correlation.

The held-out variational projections are preserved with their train/test identities. The reported effective masses are early-time cosh diagnostics; they are not substituted for asymptotic finite-volume energy levels. The complete operator and block-resampling results remain in the original A48 archive.

### A49 — independent lattice replication

A49 adds four fresh \(6^3\times12\) Wilson SU(2) chains at \(\beta=2.35\), with seeds 6491–6494, 120 burn-in updates and 200 saved measurements per chain. Together with the two A48 baseline chains, the combined record contains 1,500 correlated measurements.

The combined six-step smeared scalar lag-one statistic is \(0.29859691894740215\). The pooled connected fifth-cumulant statistic is \(0.0003295946340182154\); its block-resampling standard errors range from \(0.0508787390\) to \(0.0661537754\) across the reported block sizes. The combined report's absolute z-score is below \(0.0065\) across those choices. The 15-operator generalized-eigenvalue holdout is separately identified as a projection diagnostic, not a finite-volume energy-level fit.

The A49 data are gauge-invariant observable time series, not saved full gauge configurations. The report retains the original chain lengths, plaquette checks, resampling blocks, and held-out operator projections.

## 3. Finite-volume observables to physical amplitudes

For a chosen set of gauge-invariant operators \(O_a\), the Euclidean correlation matrix is
\[
C_{ab}(t;L)=\langle O_a(t)O_b^\dagger(0)\rangle_L.
\]
When a finite-volume state dominates a time window, its contribution is represented by
\[
C_{ab}(t;L)=
\sum_n Z_a^{(n)}(L)Z_b^{(n)*}(L)e^{-E_n(L)t}
+\text{higher-state contributions}.
\]
The generalized-eigenvalue problem
\[
C(t;L)v_n(t,t_0)=\lambda_n(t,t_0)C(t_0;L)v_n(t,t_0)
\]
is a basis-construction and state-isolation step. A stable energy level requires a resolved time dependence and an appropriate finite-volume analysis; a short-time projection or a cumulant alone is not an S-matrix element.

For coupled two-body channels, finite-volume levels constrain the real reaction matrix through a quantization condition of the form
\[
\det\!\left[\mathcal K^{-1}(E)+F(E,L)\right]=0,
\]
where \(F(E,L)\) is the known finite-volume geometric function in the selected partial-wave and channel basis. The coupled two-/three-particle system requires the corresponding generalized finite-volume quantization and integral-equation machinery, including the three-body interaction kernel and its channel couplings. Spin, parity, identical-state symmetries and the complete A31 glueball-channel registry are retained in the basis.

After determining the finite-volume spectrum and the corresponding matrix elements, the infinite-volume integral equations map the finite-volume information to the physical amplitudes. The resulting outputs required by the DQG kinetic system are:
\[
\mathcal M_{ij\rightarrow kl}(s,t)
\quad\text{for the 21 unordered A31 configuration-pair inputs,}
\]
and the state-resolved five-leg amplitudes
\[
\mathcal M_{ijk\rightarrow lm}
\quad\text{for the A44 number-changing reactions.}
\]
Their differential cross sections are integrated with the correct phase-space factors, degeneracies, and identical-particle symmetry factors to construct \(C_i^{2\leftrightarrow2}\) and \(C_i^{3\leftrightarrow2}\). The stress-energy moments are then summed once and coupled to the same Jordan-frame metric and CTP retarded response described in COVARIANT_KINETIC_AND_GRAVITY_CLOSURE.md.

This interface preserves the distinction between the observable that a lattice ensemble directly measures, the finite-volume spectrum inferred from correlators, the infinite-volume scattering amplitude, and the collision kernel used in cosmological evolution. Each is connected by an explicit mathematical map; they are not interchangeable data types.



## 3.1 Physical meaning of the 21-pair amplitude basis

The A31 labels distinguish the ground-state relic from the excited glueball reaction channels of one gauge sector. Their unordered incoming two-body combinations are
\[
\mathcal P=\{(i,j):0\leq i\leq j\leq5\},\qquad
|\mathcal P|=21=6\ \text{self-pairs}+15\ \text{mixed pairs}.
\]
“Self-pair” means two collision partners in the same registered reaction channel. It does not define an additional dark-matter relic particle or a free relic component. Spin, polarisation, identical-boson exchange and conserved \(J^{PC}\) symmetries resolve these 21 incoming pair labels into the coupled-channel basis.

The A44 chemistry is a distinct seven-branch number-changing subset with product-pair indices \((0,0),(0,1),(0,2),(2,2),(2,2),(2,2),(0,5)\). It does not contain configuration indices 3 or 4. Consequently, the A44 moment record alone does not establish how those two configurations redistribute toward the ground state. Their permitted two-body transitions and any open multiparticle channels must be determined by the coupled-channel scattering programme.

The physical amplitude production gate therefore continues to require the full 21-pair configuration basis, the symmetry-allowed inelastic transitions and the required multiparticle amplitudes. The effective R27 transport table and the single-channel \(G_{0^{++}}G_{0^{++}}\) lattice anchor remain valuable, separately scoped results; neither replaces the full physical pair-resolved amplitude set. This gate is required for the early collisional history and kinetic handoff, even if a separate, correctly source-matched calculation later demonstrates a small residual abundance in some heavier configuration.

## 4. Archive identity and preservation

The original replay bundles are retained as supplied source archives. Their SHA-256 identities are:

| Archive | SHA-256 |
|---|---|
| A45 amplitude reproducibility | 80dac201b919254d95e0321d12bdb3785861e98cdcaf4495df4f1fe5780865ba |
| A46 coupled-channel reproducibility | a1f32096466d06ff972af1132c0969090eff7dd225e8e4007e00d1635ecdef16 |
| A47 SU(2) lattice reproducibility | 3f86dc28abbf6037f607f31506e5605baa9d5ceb71eaf1313cbc740d09624657 |
| A48 lattice advancement | 8ec9d67650a4925786f60f3211ae5024e216a8bebd6b66c8e3cd07b3117bec4e |
| A49 independent lattice replication | 77e24da6e095791d98011bff0af0683abb24d6c664a6b0db1580bd9a27e19bfa |

The accepted A45–A49 outputs and all previously recorded software validations remain distinct, named source records. The single-channel \(G_{0^{++}}\) lattice anchor and the regenerated 21-pair effective Yukawa transport table also remain distinct from the full spin-resolved physical scattering amplitudes. The effective transport table is available for its defined central-potential role; it is not substituted for lattice-matched amplitudes.

The parent action, A31 glueball-channel registry, one-relic interpretation, canonical abundance, full 21-pair collision requirement, SPARC scorecards, accepted inference chains, and previously closed DQG derivations are unchanged by this evidence integration.
