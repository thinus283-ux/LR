# DQG 1.3 — conserving A31 collisional moment evolution

**Purpose:** provide a time-domain evolution layer for the existing R27 six-state collision and streaming moment matrices. This is an additional kinetic component within DQG 1.3; it does not change the six-state registry, R3 occupation archive, background abundance, metric sector, or accepted inference records.

## 1. Evolution equation

For a Fourier mode with scale factor a, moment vector X, and comoving wavenumber k, the driver advances

\[
\frac{dX}{d\ln a}=
\left[\frac{k}{aH}\,S_N+
\frac{\Gamma_{\rm tr}}{H}\,\widehat C_N(v_{\rm eff})\right]X+J_{\rm metric}.
\]

S_N is the stored R27 streaming matrix in its supplied moment-basis normalization. C_N(v) is the symmetric R27 collision matrix interpolated only between the ten measured R27 velocity nodes. The collision matrix is divided by the magnitude of its most negative eigenvalue, so the source-fed transport rate Gamma_tr/H supplies the characteristic relaxation scale. The operator retains its full matrix shape and null space.

J_metric is the metric forcing already projected into the same N=6 or N=10 moment basis. The evolution driver accepts this vector as an explicit input. It does not manufacture that projection from the ten conservation vectors: the physical map from the q-dependent Newtonian-gauge source to the saved moment basis must be supplied and checked by the source-fed Einstein–Boltzmann bridge.

## 2. Exact operator contracts

The loader verifies both resolutions and both Yukawa variants against the archived data structure:

- N=6: 72 moments, ten invariant directions, 2 variants × 10 velocity nodes.
- N=10: 120 moments, ten invariant directions, 2 variants × 10 velocity nodes.
- Collision matrices are symmetric, preserve the ten invariant directions, and have no positive eigenvalue beyond numerical tolerance.
- Streaming matrices are antisymmetric in the supplied basis.
- Collision Gram matrices are finite and positive semidefinite.
- Velocity interpolation is logarithmic and closed outside the original measured R27 interval. No endpoint holding is used to create physical input.

For each integrated history, the result includes invariant drift, the collision-invariant residual, the maximum collision quadratic form, and the state norm history. With no metric forcing, the collision contribution satisfies

\[
X^T\widehat C_N X\leq 0,
\]

and the antisymmetric streaming contribution does not create norm growth in the coefficient-space Euclidean metric.

## 3. Six-state physical interpretation

The 21 unordered elastic pairs exchange momentum and redistribute particle kinetic energy while conserving total dark-sector four-momentum. The six individual elastic species numbers are also conserved. Those six number invariants plus total energy and three momentum invariants give the ten-dimensional null space tested by the R27 matrices.

The R27 rate calculation supplies the collision frequency from the six-state partner distributions. The matrix evolution advances the non-conserved perturbation moments under that collision rate, while streaming transports perturbations between moments. The collision term damps non-equilibrium distortions without damping the ten conserved directions.

## 4. Verification

The test suite exercises:
1. both matrix resolutions and both potential variants;
2. conservation of all ten invariant directions;
3. negative collision entropy production and damping of non-conserved perturbations;
4. norm preservation under collision-free antisymmetric streaming;
5. exact exponential relaxation for a constant transport rate;
6. explicit integration of an already-projected metric source;
7. rejection of velocities outside the measured R27 table;
8. rejection of a collision generator containing a growing mode.

These are numerical-contract tests of the moment propagator. Local synthetic matrix tests do not stand in for a physical run using the Drive matrices.

## 5. Production handoff still required

A full Test 7 Einstein–Boltzmann closure must additionally supply and verify:
- the original binary R3 six-state occupation source and the original R27 transport and collision-matrix payloads;
- event-weighted Gamma_tr/H and v_eff histories with measured velocity support over the entire interval used by the solver;
- the q-dependent projection of the Newtonian-gauge metric source onto the N=6/N=10 basis;
- coupled metric constraint evolution, conservation of total energy and momentum including the gravitational source, and a converged transition to the collisionless hierarchy after actual kinetic decoupling;
- the CMB TT/TE/EE, lensing, and linear matter-transfer comparisons already specified by Test 7.

The 1–17,500 km/s R27 table is not extended by this module. Outside-domain events remain uncovered until the original Yukawa scattering calculation or an independently validated differential-scattering solution supplies those velocities. The module therefore cannot by itself authorize a full Einstein–Boltzmann pass.

## 6. Preservation

The theory-derived canonical abundance remains

\[
\Omega_D h^2=0.1149967320.
\]

The module reads R27 matrix inputs without editing them. It does not rewrite R3 arrays, change either potential variant, alter accepted MCMC chains, or launch a new MCMC run.
