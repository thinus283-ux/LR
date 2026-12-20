# DQG 1.3 Revision 27 — current integrated record

**Record date:** 19 December 2026  
**Governing framework:** Dark Quantum Gravity 1.3, Final Integrated Edition, Revision 27  
**Status:** current repository record; this document incorporates the 19 December common-A44-rate result.

## 1. Governing physical structure

DQG 1.3 is one four-dimensional Jordan-frame theory with one parent action, one dynamical metric, the Standard Model, one secluded pure $SU(2)_D$ gauge sector, and the scalaron already carried by the $R^2$ term. The six A31 entries are state-resolved configurations of that one hidden gauge sector. Their distributions are tracked separately for kinetic calculations, while their stress tensors are summed once to form the unique dark-sector source for the common metric.

The six-state order and degeneracies remain fixed:

| Slot | A31 configuration | Degeneracy | R26 common-scale mass (GeV) |
|---:|---|---:|---:|
| 1 | $G_{0^{++}}$, ground | 1 | 0.547349400168 |
| 2 | $G_{0^{++}}^*$, first excited | 1 | 0.886818943111 |
| 3 | $T_{2^{++}}$, ground | 5 | 0.774337990488 |
| 4 | $P_{0^{-+}}$, ground | 1 | 0.871039762658 |
| 5 | $U_{2^{-+}}$, ground | 5 | 1.015802893693 |
| 6 | $T_{2^{++}}^*$, first excited | 5 | 1.045189809746 |

The common parent-boundary vector remains $M_\chi=3.0\times10^{13}\,\mathrm{GeV}$, $\zeta=-245.330646335$, and $g_D(M_\chi)=0.5524739133$. The common-scale masses and confinement scale are defined in `A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json`.

## 2. Controlling A44 cannibalism result

The current DQG 1.3 cosmological record uses one fixed source-fed abundance:

\[
\boxed{\Omega_D h^2=0.1149967320}
\]

This is the value in `A31_MCMC/config/dqg13_a31_current_abundance.yaml`. It is not a sampled MCMC parameter.

The 19 December A44 update reduces the common seven-channel $3\leftrightarrow2$ reaction coefficient while preserving the existing channel branching fractions:

| Quantity | Current result |
|---|---:|
| Previous common $K_{32}$ (GeV\(^{-5}\)) | 12,166.635105 |
| Current common $K_{32}$ (GeV\(^{-5}\)) | 2,266.914804704392 |
| Reduction in $K_{32}$ | 81.3677751889% |
| Branching-fraction sum | 0.9999999999999999 |
| Six-species moment-system result | 0.11499672078454624 |
| Relative residual to canonical abundance | \(-9.7528456375\times10^{-8}\) |
| Chemical relaxation crossing (\Gamma_{\rm chem}/H=1) | $x=M_0/T_D\simeq22.2102$ |

The numerical method solves the six-species number/temperature moment equations with the seven original A44 channels, the original branching vector, entropy and Friedmann inputs. The coefficient is changed inside the reaction rates; the final six-state density vector is not rescaled. The three R3 source programs now share the same current $K_{32}$.

The reproducible implementation is `A31_MCMC/src/dqg_a44_abundance_rate_solution.py`; its recorded result is `A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json`. The canonical A31 model configuration, theory guide, source archive manifests and regression tests all point to the same controlling abundance.

**Publication precedence:** the 12 December PDF is a dated manuscript snapshot. Its earlier A44 abundance line is superseded by the 19 December common-rate solution recorded in this repository. The current canonical value for DQG 1.3 is the boxed value above.

## 3. R3 source and array status

The three current R3 source runners use (K_{32}=2.2669148047\times10^3\,\mathrm{GeV}^{-5}). Their live Git blob identities and byte sizes are recorded separately from the pre-update source identities in `A31_MCMC/source_archive/R3_EXECUTION_ARCHIVE_MANIFEST.json`.

The original R3 v1/v2/v3 NPZ arrays remain byte-for-byte preserved with their original hashes, shapes, and moment-integrity records. Those arrays are retained as their recorded diagnostic datasets; they have not been rescaled or silently replaced. The updated full (q)-dependent R3 projection has **not** yet been re-executed with the common coefficient. The moment-network rate solution is completed at its stated scope; a fresh full distribution output is a separate execution product.

The R3 NPZ binaries are not stored in the current Git tree. Their filenames, sizes, shapes and SHA-256 identities are registered in the manifests and archive coverage audit. The original payload archive is intended to be released only after the actual files are supplied and pass the archive verifier.

## 4. R0–R5 execution ledger

| Stage | Integrated result | Current evidence boundary |
|---|---|---|
| R0 — primordial source | Finite-band scalaron, four-component Higgs Hartree and quadratic-gauge evolution with an action-matched stress-energy ledger; H96/K24 reference; 95th-percentile normalized continuity residual (3.5026\times10^{-5}); recorded resolution/cutoff variations below 2%. | Closed at the stated finite-band Hartree/gauge truncation and its recorded conservation/convergence checks. |
| R1–R2 — confinement and A31/A44 | One pure $SU(2)_D$ sector, six canonical configurations, seven reversible A44 channels, common-scale mass propagation and 27/27 spectrum/threshold checks. | Executed results are retained at their stated spectrum, threshold and common-scale scope. |
| R3 — chemistry and six-state source | Common A44 rate solved with the reduced $K_{32}$; six-species moment result agrees with the canonical abundance to (9.75\times10^{-8}) relative. | Moment-network rate solution completed. Full (q)-dependent R3 projection with the updated coefficient remains a separate pending run; original NPZ arrays remain untouched. |
| R4 — background, perturbations and inference | Archived 2,501 CMB/lensing multipoles, 240 matter-transfer samples, CAMB/CLASS cold-reference comparisons, PRIMAT outputs, and the two accepted MCMC convergence records. | Accepted chains are preserved. The current A31 bridge is an aggregate moment-shape bridge, not yet the complete R3-array-fed collisional Einstein–Boltzmann hierarchy. |
| R5 — nonlinear structure and galaxies | Pressure-matched halo reference, live halo records, 175-galaxy SPARC population work, out-of-fold controls and one-halo weak-lensing forecasts. | Galaxy–galaxy lensing forecasts are not a measured (\Delta\Sigma) likelihood; the corresponding observational catalogue and covariance are not present in the current record. |

The accepted 9 December six-state Cobaya/CAMB chain (`R-1=0.019160`, 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance) is the current DQG 1.3 inference record and uses the single canonical abundance, `Omega_D h^2=0.1149967320`. Its A31 theory component is now explicitly linked to the A44 common rate `K32=2266.914804704392 GeV^-5`: the bridge checks the archived six-species moment result and residual and exposes `K32_A44` and `A44_relative_abundance_residual` as derived outputs. CAMB receives the same canonical abundance. The 29 November twelve-parameter cold-reference chain (`R-1=0.023271`, 33,691 stored samples and 93,002 weighted draws) is retained unchanged as a historical reference record; it does not define a second DQG abundance or contribute a second parameter set to the current theory. Its original run-input provenance remains recorded in the source archive manifest. The accepted six-state chain remains preserved with its recorded convergence diagnostics.

## 5. R27 A31 transport integration

The Revision 27 transport record comprises:

- 21 unordered A31 pair blocks: six self-pairs and fifteen mixed pairs;
- two effective spin-independent Yukawa variants;
- ten relative-velocity nodes from 1 to 17,500 km s(^{-1});
- 420 pair/variant/velocity rows;
- population-weighted collision matrices at (72\times72) and (120\times120);
- ten registered collision invariants; and
- 18/18 configured integration checks, including collision-invariant, dissipative-structure and common-basis comparisons.

The maximum recorded (N=6/N=10) common-basis residual is (5.255505659069\times10^{-17}). The effective Yukawa moments are kept distinct from angle-resolved microscopic amplitudes. The current repository contains the implementation, execution notes, audit notebooks and provenance records; the original R27 transport CSV/NPZ and canonical collision-matrix NPZ payloads are not all present as tracked Git binaries.

## 6. Cosmological and perturbation handoff

The current A31 Cobaya/CAMB configuration retains the canonical abundance and A31 registry and includes the common A44 K32 input. The theory component reads the A44 rate record, verifies the six-species moment residual and exports K32 and that residual as derived inference outputs. Its cosmological mapping remains the aggregate six-state moment-shape bridge; it does not load the original R3 occupation NPZs or the complete physical 21-pair spin-averaged differential-amplitude set.

Test 7 specifies the physical linearized six-state Boltzmann hierarchy, conservation identities, dissipative-sign conditions, horizon-entry requirements and a gated collisionless handoff. A full pass requires an actual mode-time evolution of the physical collisional operator, its metric and visible-sector source connection, and converged (TT), (TE), (EE), lensing and matter-transfer observables. The current record does not label a structural matrix preflight as that full execution.

The current accepted inference remains associated with the A44 rate through the same canonical abundance. The physical source-fed Einstein–Boltzmann handoff and the aggregate six-state Cobaya component are recorded as distinct calculation scopes.

## 7. Higher-resolution quantum-gravity and real-time calculations

The current theory specifies the matrix-valued Lorentzian FRG/BRST system and the frequency-dependent non-Abelian Kadanoff–Baym/CTP kernel as the higher-resolution quantum-gravity and real-time interfaces. The finite-band CTP, scalar spectral, Ward-identity and reduced-flow executions remain valid at their recorded truncations. The full coupled matrix-valued FRG/BRST solution and full non-Abelian frequency-dependent Kadanoff–Baym solution are not represented as completed numerical outputs in this repository record.

## 7A. Real-time derivation and closure interpretation

The formal CTP/2PI construction, Keldysh response/noise kernels, matrix Kadanoff–Baym equations, stress-tensor variation and kinetic/Einstein–Boltzmann/halo handoffs are derived in [the CTP/2PI and R0–R5 mathematical closure chapter](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md).

R0 is executed and closed at its finite-band H96/K24 Hartree/quadratic-gauge CTP truncation. The full frequency-dependent non-Abelian matrix CTP/2PI system is a distinct higher-resolution calculation. Likewise, R0–R5 are integrated as a physical sequence with component results closed at their declared scopes; this is not a claim that every highest-resolution handoff has completed one continuous physical run. In particular, the full updated-q R3 projection and physical collisional Test 7 hierarchy remain distinct from the preserved R3 arrays, Test 5/6 preflights and cold-reference CMB outputs.

## 8. Repository completeness and reproducibility

The GitHub repository is the executable research companion to the manuscript. In addition to the integrated theory guide, it contains:

- the Jordan-frame and six-state source modules;
- the common A44 rate solver and machine-readable result;
- the canonical-abundance A31 Cobaya/CAMB model, common A44 K32 input and inference runner;
- the R27 transport, collision-kernel and collisional-kinetics modules;
- the Test 3–Test 7 Colab notebooks and read-only audit notebooks;
- R3 source, data and execution manifests with checksums;
- the R0–R5 execution register and detailed Test 7 closure specification;
- numerical regression tests and GitHub Actions CI.

The repository distinguishes source code, recorded numerical results, preserved raw data, and calculations that still require their original production inputs. A green repository-integrity workflow verifies the checks implemented in CI; it does not substitute for the outstanding Drive-backed full (q)-dependent R3 projection or physical collisional Einstein–Boltzmann execution.

## 9. Controlled continuation sequence

1. Supply and verify the registered original R3 NPZ payloads and the original R27 CSV/NPZ transport and collision-matrix payloads.
2. Execute the existing full (q)-dependent R3 projection path with the common reduced A44 coefficient, preserving the current raw arrays and writing a new, separately checksummed output set.
3. Rebuild the source manifest from the actual outputs and confirm the same single canonical abundance and six-state ordering.
4. Connect all physical 21-pair amplitudes and the R27 collision payload to the kinetic operator.
5. Complete the mode-time collisional Einstein–Boltzmann evolution, metric-source coupling and controlled CLASS/CAMB handoff.
6. Run the complete observable convergence suite before authorizing any new production inference chain.

No step in this sequence modifies the existing accepted MCMC records or rewrites the original R3 arrays.


## 20 December 2026 — matched-nuisance SPARC update

The current DQG 1.3 meta-theory King–Michie run completed 175 galaxies and 3,391 radii using the Revision 27 Chapter 9 nuisance protocol and five-effective-parameter budget. It records data chi-square 8,983.7487, pooled RMS 10.2767 km/s, median galaxy RMS 3.3600 km/s and mean galaxy RMS 5.0990 km/s. Relative to the Revision 27 DQG matched-nuisance score, these are improvements of 11.89%, 10.07%, 2.27% and 9.48%, respectively.

The same matched-nuisance scorecard places the current DQG data chi-square and galaxy-equal median/mean RMS below the archived NFW flat-halo-prior and fixed-a0 MOND controls. DQG pooled RMS is below MOND; the NFW pooled RMS remains lower than DQG pooled RMS. Comparator metrics are carried from the published Revision 27 Chapter 9 record, while the current run refreshes the DQG column. See [SPARC execution results](OBSERVATIONAL_VALIDATION/SPARC175/META_THEORY_MATCHED_NUISANCE_2026-12-20.md).

All 175 physical checks pass; 169 optimizer calls report successful termination, with six feasible retained states at the iteration limit. The full 3,391-row point prediction audit and every archive SHA-256 check pass. The fixed abundance and accepted inference chains are unchanged.
