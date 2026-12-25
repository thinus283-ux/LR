# DQG 1.3.1 — A31 input integration and execution record

**Date:** 21 December 2026  
**Framework:** Dark Quantum Gravity 1.3.1 — one four-dimensional Jordan-frame theory  
**Purpose:** record the uploaded input files, their integration, preserved numerical conventions and current execution interfaces. The A31 registry preserves the ground-state dark-matter relic and the excited glueball reaction channels used in the kinetic calculation. The historical NPZ and source-code term “species” is retained as a source-schema/API label; it does not define additional dark-matter relic particles.

## 1. Cosmological abundance provenance

The DQG 1.3.1 cosmological branch carries the DQG 1.2-derived source-fed result for the source-fed excited-state reaction network leading to the one dark-matter relic

[
\boxed{\Omega_D h^2=0.1149967320}.
]

DQG 1.2 Section 10.10 reports this value from the source-fed configuration-resolved effective kinetic solution using the accepted DQG chemistry network and Maxwell–Jüttner kinetic-equilibrium closure. The reported BDF/Radau agreement is (9.9\times10^{-10}). The abundance is calculated from late comoving species number densities and rest masses at (x=150). The distinct effective-chemistry replay near 0.1177709653 has different source and chemistry conventions and is not combined with this branch.

The DQG 1.3.1 A44 common-rate moment solution records

[
K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5},
\qquad
\epsilon_\Omega=-9.7528456375\times10^{-8}.
]

No abundance is calculated from the raw `Omega_i_h2_today` fields in the supplied historical R3 diagnostic arrays. No MCMC chain was started or modified.

## 2. Supplied R3 archives

The three uploaded source archives were read and checksum-verified. Each contains state-resolved occupation data with finite, nonnegative values. The stored array axis and original source metadata are retained for exact source compatibility.

| Source | Occupation shape |
|---|---:|
| R3 A31 | `(419, 6, 2400)` |
| R3 v2 | `(459, 6, 2401)` |
| R3 v3 moment-projected | `(2099, 6, 1201)` |

Their recorded R3 mass vector maps to the R26 common-scale A31 ledger with the common factor

[
m_{0,\mathrm{R26}}/m_{0,\mathrm{R3}}=1.0946663982106.
]

The recorded channel ordering and degeneracies match the canonical A31 source registry. These original arrays remain unchanged. Their metadata records the earlier (K_{32}=12166.635105\;\mathrm{GeV}^{-5}) used when those arrays were generated. The current R3 source runners carry the updated A44 coefficient, but the supplied saved q-dependent arrays do not represent a re-execution with that current coefficient. Their recorded moments are retained as the outputs of their respective runs.

## 3. Differential-amplitude integration

The two uploaded R26 files each contain 21 pair-resolved squared-amplitude blocks on a 64-point invariant-energy grid and a 48-point angular grid. Their metadata declares spin averaging, canonical unordered-pair ordering and the absence of an identical-final-state factor. They are classified as **Born-level scalar Yukawa differential-amplitude tables**.

A deterministic transport integration was generated over the common measured invariant-energy domain. It contains 21 unordered pairs, both potential variants and 192 logarithmic velocity nodes covering approximately 1 to 299,479 km/s. The integration applies the identical-pair factor once and converts cross-sections to cm²/g divided by the pair mean mass.

Two viscosity weights are retained because the source conventions differ:

[
\sigma_{V,\sin^2\theta}
=\int d\Omega\,(1-\cos^2\theta)\,\frac{d\sigma}{d\Omega},
]

[
\sigma_{V,\ell=2}
=\int d\Omega\,(1-P_2(\cos\theta))\,\frac{d\sigma}{d\Omega}
=\frac32\sigma_{V,\sin^2\theta}.
]

The uploaded R27 Test 2 notebook uses the first expression. The existing amplitude-reader moment routine uses the second. Both are stored so the convention is selected explicitly at the downstream interface. The generated transport table is **not** labelled as physical lattice-matched SU(2) scattering, and is not substituted for the R27 effective central-Yukawa transport archive.

## 4. Collision matrices

The uploaded `collision_matrices688.npz` contains `6_0` and `6_2` matrices of shape 72×72 and `10_0` of shape 120×120. Its source identity is the Apex 6.89 post-chemistry elastic-mixture calculation. It does not contain the current R27 A31 schema, which includes variant- and velocity-resolved collision generators, invariant bases, streaming matrices and collision Gram matrices. It is preserved as its own reference and is not loaded as the R27 physical collision operator.

## 5. Test 7 and Test 8 interfaces

The Test 7 record reports a PASS for the configured software, source-integrity and control suite, including the GR CLASS reference, archived R27 matrix-propagator control, Test 6 handoff, multistream control, Jordan vacuum trace and source-consistency checks. That PASS is scoped to the controls that executed. The physical q/angle/mode-resolved collision operator with its Jordan-frame metric-source projection was not executed in that run. Its recorded event-weighted transport coverage is about 10.04% over the tested post-chemical-endpoint history.

Test 8 has a complete (L=0) software basis of 39 spin-coupled channels in ten conserved (J^{PC}) blocks. Its ten numerical unitarity controls and free radial control passed. The published (0^{++}+0^{++}) lattice-fit calculation is a one-channel anchor.

The physical lattice stage requires the ten block-resolved NBS / multiparticle input sets. Five blocks have a two-body-only on-shell window below the first omitted three-body threshold: (0^{-+},0^{++},2^{-+},2^{++},4^{++}). The remaining five are multiparticle-first: (1^{-+},1^{++},3^{-+},3^{++},4^{-+}). Their corresponding physical correlators and transition information are needed for the complete unitary scattering problem.

## 6. Remaining numerical execution sequence

The executable sequence is:

1. Re-run the q-dependent R3 production with the current A44 common (K_{32}), preserving the supplied R3 files as original source records.
2. Populate the ten physical A31 scattering blocks from residue-normalised NBS and allowed multiparticle correlator data; then perform stability, higher-partial-wave and finite-volume checks.
3. Project the resulting spin-resolved amplitudes into the full 21-pair collision operator for the registered excited-state reaction channels of the one sector and validate collision invariants, detailed balance, velocity coverage and stress-energy conservation.
4. Execute the coupled configuration-resolved Einstein–Boltzmann hierarchy with the full 21-pair collision source and Jordan-frame metric projection through horizon entry and elastic kinetic decoupling; produce source-selected transfer functions and observables.
5. Seed the nonlinear six-configuration and baryon calculation from those transfer functions; carry out resolution, phase, stationarity and observable comparisons.

The accepted DQG 1.3.1 inference records are preserved. The previously recorded SPARC-175 and nonlinear tests remain valid within their declared numerical scopes.

## 7. Preservation and source provenance

The original R3 arrays, accepted MCMC records, DQG 1.2-derived abundance and R27 effective transport data remain preserved. The 2021/2024 Born-level amplitude tables, the generated transport table and the Apex 6.89 matrix set are each labelled by their own source identity. No file is promoted to a physical lattice input by filename or array shape alone.

Machine-readable input hashes, array dimensions, provenance classes and integration outputs are in [the supplied-input audit JSON](../A31_MCMC/source_archive/DQG13_A31_SUPPLIED_INPUT_INTEGRATION_AUDIT_2026-12-21.json). The deterministic builder and regression tests are linked from the A31 guide.


## 8. Published lattice-source coverage checked on 21 December

The public SU(2) glueball lattice papers located for this audit provide an independent scalar-channel anchor, not the complete A31 coupled-channel input set.

- Chu et al., *A comparative lattice analysis of SU(2) dark glueballs*, Chinese Physics C 48, 083108 (2024), [DOI: 10.1088/1674-1137/ad4e24](https://doi.org/10.1088/1674-1137/ad4e24), explicitly calculates the scalar \(J^{PC}=0^{++}\) glueball NBS wavefunction and the corresponding two-glueball interaction. Its method defines a scalar NBS wavefunction from two glueball operators and a correlator \(C_g(t,\mathbf r)\); the reported radial plots and fitted potential are scalar-channel results. The publication does not supply the ten A31 block-resolved residue-normalised multi-energy NBS archives required by Test 8.
- Yamanaka et al., *Glueball scattering cross section in lattice SU(2) Yang-Mills theory*, Physical Review D 102, 054507 (2020), [DOI: 10.1103/PhysRevD.102.054507](https://doi.org/10.1103/PhysRevD.102.054507), also studies scattering of two \(0^{++}\) glueballs.

These two publications substantiate the ground-state scalar lattice anchor. They do not provide the mixed-species/excited-state NBS correlators or JPC-resolved multiparticle transition amplitudes needed for the remaining A31 blocks. No such additional public raw dataset was identified in this source check. Accordingly, no numerical values are inferred for those channels from the scalar papers or from the supplied Born-level differential tables.
