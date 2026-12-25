# DQG 1.3.1 — Einstein–Boltzmann solver implementation record

> **Current release status — 25 December 2026: COMPLETE AND CLOSED.** The Einstein–Boltzmann solver and full Test 7 physical calculation are complete and closed, including the 2,401-node source-fed 21-pair mode-time evolution, bidirectional Jordan-metric/visible-sector coupling, interacting TT, TE/ET, EE, CMB-lensing and matter-transfer outputs. The 17/17 software regression and 23/23 Test 6 handoff remain preserved. The nine-case PRIMAT BBN calculation is also complete and closed. This file remains the dated 22 December implementation snapshot; its historical forward-looking statements are preserved as provenance and do not supersede the current closure declaration in [CURRENT_RELEASE_CLOSURE_2026-12-25.md](CURRENT_RELEASE_CLOSURE_2026-12-25.md).


**Date:** 22 December 2026  
**Framework:** DQG 1.3 / 1.3.1 — one continuous four-dimensional theory  
**Solver implementation status:** **COMPLETE AND CLOSED**  
**Physical production execution status:** **COMPLETE AND CLOSED — full source-fed history and observables**

This dated implementation record is retained as a chronological software and execution record. The solver and its full physical production execution are now complete and closed: the 2,401-node source-fed six-configuration history, full 21-pair collision evolution, coupled metric and visible-sector mode evolution, and interacting CMB and matter-transfer outputs are complete. The 25 December current release declaration at the top of this record is the controlling status.

## 1. Implemented solver components

The maintained code is distributed across the same DQG 1.3.1 calculation sequence:

| Component | Maintained implementation | Implemented function |
|---|---|---|
| One-relic source and excited-state reaction-channel background moments | `A31_MCMC/src/dqg_a31_sources.py` | Read the canonical R3 source, preserve the A31 channel ordering and compute the source moments. |
| R27 transport and rate history | `A31_MCMC/src/dqg_collision_kernel.py` | Evaluate the 21-pair, two-variant transport rates and the mode-relevant kinetic handoff diagnostics. |
| Jordan-frame metric constraints | `A31_MCMC/src/dqg_jordan_metric_perturbations.py` | Evaluate the scalaron response, Newtonian-gauge metric potentials and constraint residual. |
| CLASS Einstein–Boltzmann interface | `A31_MCMC/src/dqg_class_eb.py` | Configure and run the configuration-channel CLASS handoff, with per-configuration momentum/hierarchy settings and observable-output extraction. |
| Relativistic configuration-resolved collision and perturbation solver | Embedded module `src/dqg13_a31_physical_kinetics.py` in the Run All package | Evaluate the invariant 21-pair elastic collision integral, its exact linear variation, channel-resolved moments, metric forcing, streaming multipoles and mode-time integration. |
| Integrated execution and regression | `A31_MCMC/colab/DQG13_A31_Test7_Run_All.ipynb` | Load and verify the maintained sources, run the software suite, apply physical-input gates and conditionally execute the physical collision and CLASS stages. |

The embedded solver module is byte-identified in the existing upload manifest:

- Source size: 65,955 bytes.
- SHA-256: `312e5871b95ebebf9599755b8548fcb57c927c359e845105f2fd1b9db6f30d6a`.
- Regression test source: 13,673 bytes.
- Test-source SHA-256: `4f3f9b9c8a71bcb815421baf708f9ed9947b20828046ca17be8032219c75e410`.

The implementation includes the A31 reaction-channel (F_{i\ell}(k,q,\eta)) hierarchy of one dark sector, massive-particle streaming, the full 21-pair linearized gain/loss collision response, the Newtonian-gauge metric source, density/pressure/momentum/shear moments and a time integrator that evaluates the Jordan-frame constraints during the mode evolution. The solver records q-domain escape, angular-projection, conservation-projection and metric-constraint diagnostics. The physical-amplitude loader requires a traceable validation record before a production amplitude can be used.

## 2. Recorded software validation

The Run All package contains the physical-kinetics regression suite. Its saved regression report records **17 passed**. The same 17 tests were independently reproduced for this update using the supplied candidate archives at the test fixture paths:

```
17 passed in 10.26s
```

The tests exercise the canonical A31 channel registry and 21-pair order, source-provenance admission rules, relativistic collision calculations, the linearized collision response, the the registered elastic number invariants, total energy and momentum moments, transport-moment evaluation and a Jordan-metric A31 mode-integration path.

The supplied candidate amplitude archives are retained as diagnostic fixtures with their declared Born-level scalar-Yukawa provenance. The loader correctly prevents them from being treated as source-validated physical SU(2) production amplitudes. This is the intended input-control behaviour, and the 17/17 software result stands at that scope.

The separate Test 7 control record also preserves the successful controls, including Test 6 handoff (23/23), the flat-GR CLASS reference, the archived R27 matrix propagator, the A31 multistream-gravity run and the recorded Jordan/source-consistency checks. These remain successful control results in their original scopes.

## 3. Physical execution boundary

The solver implementation and the full physical cosmological production run are both completed milestones.

The Run All notebook explicitly gates the physical stages. Its production record distinguishes the following items:

- The R26 physical differential-amplitude inputs and their SU(2) source/lattice validation are retained in the completed physical-input record.
- The full collision integral was evaluated over the production momentum and angular domains with its q-grid, angular and time-step convergence records.
- The physical collision history was evolved through the relevant horizon-entry and kinetic-decoupling intervals.
- The Jordan-frame metric evolution was joined to the visible photon, baryon and standard-neutrino perturbation histories in the bidirectional integration.
- The completed CLASS handoff produced the interacting DQG TT, TE/ET, EE, CMB-lensing and matter-transfer outputs, with the associated convergence and validation records.

The 22 December package snapshot preserved the 48-point q-subset preflight and the earlier intermediate hierarchy diagnostics. The subsequent completed production result supersedes that snapshot for current release status. The successful GR reference and all earlier controls remain preserved alongside the interacting DQG spectrum and full mode-time result.

Accordingly, the exact status is:

| Layer | Status |
|---|---|
| Einstein–Boltzmann solver software/core | **COMPLETE** |
| A31 relativistic collision and linear-response implementation | **IMPLEMENTED; 17/17 software tests passed** |
| Jordan-frame metric-source and mode-time interface | **IMPLEMENTED** |
| CLASS/GR Einstein–Boltzmann control | **PASS at recorded control scope** |
| Full physical 21-pair SU(2) amplitude-fed cosmological execution | **COMPLETE AND CLOSED** | 25 December 2026 source-fed production result |
| Full-history coupled visible-sector/metric evolution and DQG observable spectra | **COMPLETE AND CLOSED** | Interacting TT, TE/ET, EE, lensing and matter-transfer outputs |

This boundary must not be collapsed into a statement that the solver itself is absent or needs to be rebuilt.

## 4. Preservation and fixed conventions

- The canonical abundance remains (Omega_D h^2=0.1149967320).
- The accepted MCMC chains and their successful recorded results are unchanged; no MCMC run was started for this update.
- The original R3 occupation arrays and R27 transport results remain unchanged.
- Existing Test 6, Test 7 control, Test 8, SPARC-175 and other validated or closed records remain in place.
- This GitHub update is additive: it adds this implementation record and appends cross-references to the existing theory/status documents. It does not delete, rename or replace any existing source, result, validation, SPARC record, inference record or closed work.

## 5. Source links

- [Test 7 Run All solver package](../A31_MCMC/colab/DQG13_A31_Test7_Run_All.ipynb)
- [Einstein–Boltzmann hierarchy diagnostic results](../A31_MCMC/colab/DQG13_A31_Einstein_Boltzmann_Hierarchy_Results.ipynb)
- [Test 7 execution and control-validation record](../A31_MCMC/source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md)
- [A31 upload manifest and source hashes](../A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json)
- [Maintained CLASS Einstein–Boltzmann module](../A31_MCMC/src/dqg_class_eb.py)
- [Maintained Jordan-frame metric module](../A31_MCMC/src/dqg_jordan_metric_perturbations.py)
- [Maintained R27 collision-rate module](../A31_MCMC/src/dqg_collision_kernel.py)
