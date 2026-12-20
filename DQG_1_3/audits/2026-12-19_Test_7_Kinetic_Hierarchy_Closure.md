# DQG 1.3 — Test 7 kinetic and perturbation-hierarchy closure specification

**Scope:** R3 v2 six-state phase-space source, R27 two-variant 21-pair transport data, and the transition from the collisional era to the Einstein–Boltzmann perturbation hierarchy.

**Canonical source:** one aggregate six-state dark component with fixed
\[
\Omega_D h^2 = 0.1149967320.
\]
The six species are the state-resolved representation of that single source. Their original occupation array, mass ordering and degeneracies remain unchanged.

## 1. Correct use of the R27 velocity table

The maintained R27 transport table contains 21 unordered pairs, two potential variants, and ten tabulated relative-velocity nodes from 1 to 17,500 km s\(^{-1}\).

The previous Test 7 rate routine used zero-valued interpolation outside that interval. That operation is not a physical low- or high-velocity limit: it sets the cross-section to zero simply because the query lies outside the stored table. In particular, it can make a late-time collision rate appear to vanish.

The corrected diagnostic evaluator uses constant endpoint holding outside the measured nodes to avoid creating artificial zero rates. This is an explicitly labelled numerical diagnostic continuation, **not** new physical transport data. The reported coverage remains the collision-flux fraction inside the original R27 velocity interval. Extrapolated contributions do not count as covered data and cannot open the production gate.

A full physical kinetic closure still requires the R27 transport calculation to supply the velocity domain needed by the R3 distribution, or a separately derived and validated low-/high-velocity scattering solution for each pair and potential variant. No unverified endpoint continuation is promoted as a physical prediction.

## 2. Linearized six-state Boltzmann hierarchy

For species \(i\), define
\[
\epsilon_i(q,a)=\sqrt{q^2+a^2m_i^2}, \qquad
f_i(\mathbf k,q,\mu,\tau)=f_{0i}(q,a)\,[1+\Psi_i(\mathbf k,q,\mu,\tau)].
\]

In Newtonian gauge, the scalar perturbation equation is written as
\[
\dot\Psi_i
+ik\mu\frac{q}{\epsilon_i}\Psi_i
+\frac{d\ln f_{0i}}{d\ln q}
\left(\dot\phi-ik\mu\frac{\epsilon_i}{q}\psi\right)
=\mathcal I_i^{(1)}[\Psi_1,\ldots,\Psi_6],
\]
where \(\mathcal I_i^{(1)}\) is the linearized, conformal-time collision operator derived from the same pairwise scattering amplitudes and phase-space normalization used in the background kinetic calculation.

Its Legendre moments must be evolved together with the metric and visible-sector perturbations. The right-hand side cannot be replaced by a collisionless switch while the relevant modes remain collisionally coupled.

## 2.1 Multistreaming, collective gravity and elastic exchange

Multistreaming is represented by a phase-space distribution with several occupied momentum directions at the same spatial position. It does not remove gravitational coupling. Every stream follows the geodesics of the same Jordan-frame metric, and the metric is sourced by the single summed dark-sector stress-energy together with the visible-sector source:

\[
\mathcal E_{\mu\nu}^{\rm Jordan}[g,R,X]
=T_{\mu\nu}^{\rm SM}+\sum_{i=1}^{6}T_{\mu\nu}^{(i)}.
\]

Consequently, there is no separate gravitational force for each stream and no loss of gravitational coupling at shell crossing. In the weak-field, non-relativistic limit, each stream obeys the same gravitational acceleration,

\[
\dot{\boldsymbol v}_{i,s}+H\boldsymbol v_{i,s}
=-\frac{1}{a}\nabla\Psi
+\boldsymbol a_{i,s}^{\rm coll}.
\]

Here s labels a stream within species i. Gravity acts on all streams through the common potential; the collisional term redistributes momentum among them. The stream labels are phase-space bins, not distinct gravitationally disconnected objects.

Collisionless particles do not physically merge when streams overlap. Their trajectories interpenetrate, while the collective potential can still bend trajectories, generate bound orbits, and form self-gravitating halos through collapse, time-dependent potentials and phase mixing. A conservative two-body gravitational encounter by itself does not capture an initially unbound pair, but this is not a prohibition on collective halo formation.

For DQG elastic self-scattering, the relevant additional process is pairwise momentum and energy exchange. Relative stream motion can be transferred into random kinetic motion and spread across the six populations. The event-level kernel therefore computes both outgoing four-momenta in the local frame and imposes

\[
\Delta p_a^\mu+\Delta p_b^\mu=0
\]

for every elastic event. Summing all pairs must conserve total dark-sector energy and momentum. Elastic scattering redistributes energy; it does not remove total energy. The resulting random velocity dispersion contributes to pressure and anisotropic stress and can either aid relaxation or provide support against further contraction. Its net effect on halo binding must be determined from the coupled gravity-plus-collision evolution, not assumed from the collision rate alone.

The six species are not forced to share one temperature. If the elastic network reaches kinetic equilibrium, a common temperature is a possible limiting state and the non-relativistic dispersions obey `\langle v_i^2\rangle=3T_D/m_i`. Before equilibration or after species-dependent kinetic decoupling, each stored `f_i(q,a)` determines its own velocity dispersion. The Test 7 stream quadrature is therefore built separately from every species occupation array and retains the original six distributions.

When both labelled physical differential-amplitude archives are discovered by the active Test 7 runner, it constructs a four-shell, six-direction quadrature for each R3 species at the A44 chemical endpoint and evaluates the pair exchange for both R26 potential variants. The output is `DQG13_A31_MULTISTREAM_COLLISION_MOMENTS.json`, with the R3 checksum, canonical abundance, stream number densities, pair event records, species energy/momentum sources, stress sources and four-momentum residuals. An unsupported amplitude-energy point is reported as an explicit input-domain result; it is not replaced by a guessed cross-section.

The event-level implementation is `A31_MCMC/src/dqg_multistream_collisions.py`. For each pair it integrates the differential amplitude, boosts the outgoing four-momenta back to the local frame, and returns the collision changes in energy, momentum and spatial stress. The stress source is the change in `p_i p_j/E`; its trace and traceless parts track pressure and anisotropic-stress redistribution. A separate common-metric weak-field source applies the same gravitational acceleration to every stream. The module also converts a supplied six-state isotropic background occupation into number-preserving angular/radial quadrature bins without imposing a common temperature. These are event-level and moment-level kinetic components; full mode-time evolution still requires the physical gain/loss action on the momentum-dependent perturbations and the metric-source projection.

## 3. Required operator identities

The collision operator must be constructed so that pairwise detailed balance and the conserved quantities are retained. In a consistent normalization, the monopole energy-transfer sum and dipole momentum-transfer sum obey
\[
\sum_i g_i\int_0^\infty dq\,q^2\epsilon_i\,
\mathcal I^{(1)}_{i,0}(q)=0,
\]
\[
\sum_i g_i\int_0^\infty dq\,q^3\,
\mathcal I^{(1)}_{i,1}(q)=0.
\]

The collision block must also have the correct dissipative sign in the distribution-weighted inner product, with the number/energy/momentum invariant subspace preserved. These are physical-time operator requirements, not merely symmetry tests on a dimensionless matrix.

The Test 6 execution inspected N=6 and N=10 collision/streaming matrices after normalizing the matrices by their own Frobenius norms. That run explicitly tested structural damping, invariant and streaming identities; it did not calculate physical mode-time evolution or connect a metric perturbation source. Those checks remain valid as an operator preflight but are not themselves the physical collision term needed on the right-hand side above.

## 4. Why a single collisionless CLASS start is not yet authorized

The original Test 7 Colab output reported, at its proposed common hierarchy start,

- \(a=6.8209973922\times10^{-6}\);
- \(k/(aH)=31.2716\) for the requested \(k_{\max}=10\,\mathrm{Mpc}^{-1}\);
- radiation fraction \(0.9780874\);
- reported in-grid collision-flux coverage \(2.6196\times10^{-21}\).

The collision rate in that run was evaluated with zero cross-section outside the velocity table, so the very small late-time rate is not a valid decoupling measurement. The corrected evaluator removes that artificial zero, while preserving the strict coverage gate.

Independently, \(k/(aH)\gg1\) means the highest requested modes are already inside the horizon at that proposed start. A collisionless CLASS hierarchy initialized there cannot be represented as a common super-horizon primordial start for the full requested k-range. The radiation fraction also does not meet the declared radiation-era initialization condition.

Consequently, the valid next integration is a mode-time collisional perturbation evolution through horizon entry and kinetic decoupling, followed by a controlled transition to free streaming. A single common collisionless start is accepted only for modes that satisfy the horizon, radiation and collision-rate gates. It cannot be used to initialize modes that have already evolved through a collisional sub-horizon era.

## 5. Test 7 software contract

The one-click Test 7 notebook now:

1. Verifies the exact R3 v2 checksum, six-state shape, masses, degeneracies and single fixed abundance.
2. Verifies the R27 21-pair, two-variant, ten-node transport archive.
3. Uses nonzero endpoint-held rates for diagnostics rather than zeroing out-of-domain rates.
4. Reports original-table coverage separately; extrapolation never counts as source coverage.
5. Checks the common hierarchy start against the collision-rate, horizon and radiation-era conditions.
6. Starts the collisionless CLASS hierarchy only when those conditions are all satisfied.
7. Otherwise writes a compact, machine-readable blocking report and exits without starting CLASS or modifying MCMC.

A PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE result is reserved for an execution that actually evolves the physical six-state collision operator, couples it to the metric hierarchy, preserves the conservation identities, and passes the CMB/lensing and matter-transfer convergence comparisons. The current transport-fed collisionless CLASS path is not relabelled as that completed calculation.

## 6. Preservation

The correction leaves the following unchanged:

- DQG 1.3 as the framework under test;
- the single canonical abundance \(\Omega_D h^2=0.1149967320\);
- the six-state species ordering, masses and degeneracies;
- the original R3 v2 occupation array and its recorded checksum;
- both R27 potential variants and their source checksum;
- accepted MCMC chains and their reported convergence records.

No MCMC rerun is part of Test 7.
