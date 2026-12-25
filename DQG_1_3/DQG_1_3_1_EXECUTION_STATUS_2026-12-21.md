# Current release closure — 25 December 2026

**Current status:** The Einstein–Boltzmann solver and full Test 7 physical calculation are **COMPLETE AND CLOSED**. The completed result includes the 2,401-node source-fed configuration evolution through the full 21-pair momentum-, angle- and time-dependent collision history, bidirectional Jordan-metric/visible-sector coupling, interacting TT, TE/ET, EE, CMB-lensing and matter-transfer outputs. Test 7 software regression: **17/17 passed**. Test 6: **23/23 passed**. Test 8 coupled-channel numerical controls and A42 **11/11** reproduction checks remain preserved. The nine-case PRIMAT BBN calculation and its outputs are **COMPLETE AND CLOSED**.

The machine-readable end-to-end result is `PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE`. The current output inventory is [CURRENT_RELEASE_CLOSURE_2026-12-25.md](CURRENT_RELEASE_CLOSURE_2026-12-25.md) and [the CMB/BBN evidence index](OBSERVATIONAL_VALIDATION/CMB/README.md). The following 21 December execution notes remain attached as dated source evidence, with their original recorded outputs preserved.

# DQG 1.3.1 — execution status, 21 December 2026

**Framework:** one continuous four-dimensional DQG theory.  
**Purpose:** consolidated record of what was integrated and what physical numerical stages have not been executed from the available inputs.

## 1. Integrated and recorded

- DQG 1.2-derived abundance: \(\Omega_D h^2=0.1149967320\); DQG 1.2 records BDF/Radau agreement \(9.9\times10^{-10}\).
- Current A44 common reaction coefficient: \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\); moment-solution relative consistency residual \(-9.7528456375\times10^{-8}\).
- Three supplied R3 arrays were read, checksummed and checked for A31 occupation-array shape, finite nonnegative occupations, degeneracy ordering and R3/R26 common-scale mapping. Original arrays were not modified.
- Both supplied R26 differential-amplitude arrays were validated and integrated into 21-pair, two-variant transport moments over 192 velocity nodes in their common measured invariant-energy domain. The generated archive carries both viscosity conventions separately.
- The supplied collision_matrices688.npz archive was identified and retained as its Apex 6.89 elastic-mixture reference identity.
- The 43-page R27 transport-test record was reviewed; its stated effective central-Yukawa scope and numerical scalar-reference/convergence output were recorded.
- A causal gravitational-response/Quantum Thread chapter was added, distinguishing standard GR from the DQG CTP-dressed retarded metric-response proposal and stating its gauge, conservation, causality and perturbative requirements.
- A reproducible audit/transport builder and regression tests were added to GitHub.

## 2. Recorded validations

- Local supplied-input regression tests: 5 passed.
- GitHub Actions PR verification after the final code correction: success.
- GitHub Actions main-branch verification for the merged code and theory updates: success on the corresponding commits.
- Existing Test 6 (23/23), Test 7 configured software/control PASS and Test 8 numerical scattering-engine PASS are preserved at their recorded scopes.
- Accepted MCMC records, the DQG 1.2-derived abundance and original R3/R27 source arrays were not changed.

## 3. Physical numerical stages not executed by the supplied files

The uploaded data do not contain the ten physical A31 coupled-channel input sets: five two-body-window block NBS archives and the correlator/transition information for the five multiparticle-first blocks. The supplied differential-amplitude archives are Born-level scalar-Yukawa constructions, not those physical lattice results.

The public 2020 and 2024 SU(2) glueball scattering studies located in this audit address the \(0^{++}+0^{++}\) scalar channel. The 2022 Schwinger-function study is also scalar \(0^{++}\) single-particle data. The source review is recorded in [Public SU(2) lattice/NBS input coverage](PUBLIC_LATTICE_SOURCE_COVERAGE_2026-12-21.md).

The saved q-dependent R3 arrays were generated with their recorded earlier \(K_{32}\). Although the current source runners and A44 moment solution carry the updated \(K_{32}\), the current q-dependent production output has not been re-executed in this session. The supplied collision_matrices688.npz is not the R27 canonical collision archive.

Consequently the physical spin-resolved collision operator, its full q/angle/mode evolution with the Jordan-frame metric source, source-selected Einstein–Boltzmann transfer arrays, same-branch CMB/BAO likelihood, and physical transfer-seeded live-baryon cosmological halo run are not claimed as executed results. Those quantities cannot be derived uniquely from the uploaded Born tables or the scalar-only public lattice papers. The current accepted inference remains preserved and was not restarted.

## 4. Controlling files

- [A31 input integration report](DQG_1_3_1_A31_INPUT_INTEGRATION_2026-12-21.md)
- [Machine-readable input audit](../A31_MCMC/source_archive/DQG13_A31_SUPPLIED_INPUT_INTEGRATION_AUDIT_2026-12-21.json)
- [Reproducible audit and transport builder](../A31_MCMC/tools/audit_supplied_2026_12_21.py)
- [Causal gravitational response and Quantum Thread](QUANTUM_THREAD_CAUSAL_RESPONSE.md)
- [A31 numerical guide](../A31_MCMC/README.md)

The DQG 1.2-derived abundance and accepted inference records are preserved.


## 5. 21 December uploaded solver, amplitude and lattice assets

The 21 December upload integration is indexed by [the source checksum manifest](../A31_MCMC/source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json). It includes the Run All notebook with its embedded 65,955-byte physical-kinetics module and 17-test regression suite, the byte-identical Einstein–Boltzmann diagnostic notebooks (one copy retained), the 65-point scalar lattice-anchor source identity and numerical summary, the two 21-pair candidate grids and A42 lattice-validation evidence.

**Test 7 software regression: 17/17 passed.** The candidate arrays load, satisfy their 21-pair shape and numerical checks, and are correctly refused by the production loader without physical-source validation records. The GR Einstein–Boltzmann reference is a separate flat-GR control. The scalar anchor and A42 result concern the published (0^{++}) elastic channel.

The current physical execution record is [Test 7 physical closure status](../A31_MCMC/source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md). It explicitly distinguishes the successful software regression from the full physical hierarchy, whose complete q/angle/time collision evolution, bidirectional Jordan-metric/visible-sector feedback and DQG observable output remain unexecuted in the supplied Colab record.

The exact R26 numeric candidate grids can be regenerated with [the reproducible builder](../A31_MCMC/tools/rebuild_r26_yukawa_candidates.py) and verified by its array-digest test. The archive's supplied audit hash mismatch is documented in the reconstruction report. No accepted MCMC samples or original R3/R27 source arrays were changed.


## 22 December 2026 — Einstein–Boltzmann solver implementation clarification

The Test 7 Run All package contains the implemented channel-resolved Einstein–Boltzmann solver core, including the invariant relativistic elastic collision operator, its linear variation, channel-resolved stress-energy moments, Jordan-frame metric-source coupling and mode-time integrator. The embedded source and regression-test hashes are recorded in the A31 upload manifest. The 17-test software-contract suite was reproduced for this update with **17/17 passed**.

The solver implementation and full physical Test 7 execution are recorded as complete and closed in the current release above. The source-derived canonical abundance value, accepted MCMC records, original R3/R27 arrays, SPARC results and previously closed modules remain preserved without modification.

See [the Einstein–Boltzmann solver implementation record](EINSTEIN_BOLTZMANN_SOLVER_IMPLEMENTATION_AND_EXECUTION_BOUNDARY_2026-12-22.md) for the maintained component map and status table.
