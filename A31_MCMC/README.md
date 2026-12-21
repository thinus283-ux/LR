# DQG 1.3.1 — A31 cosmology and solver

The A31 cosmology uses one canonical dark-sector abundance:

\[
\Omega_D h^2=0.1149967320.
\]

The six A31 configurations belong to one pure \(SU(2)_D\) sector and contribute to one summed dark-sector stress-energy source. Their canonical order, degeneracies and R26 common-scale masses are specified by **source_archive/R26_COMMON_SCALE_A31_LEDGER.json**.

## A44 common reaction rate and cosmological inference

The seven-channel A44 reaction network uses the common coefficient

\[
K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5}.
\]

The branching fractions and channel endpoints remain those of the canonical A44 registry. The six-species number/temperature moment solution reproduces the one canonical abundance with relative consistency residual

\[
\epsilon_\Omega=-9.7528456375\times10^{-8}.
\]

The only cosmological abundance published by DQG 1.3.1 is \(\Omega_D h^2=0.1149967320\).

The A31 Cobaya/CAMB bridge evaluates the six-species A44 moment equations at the configured common \(K_{32}\), checks the result against the archived A44 record, and verifies the branching-fraction normalization and canonical-abundance residual. It exposes **K32_A44** and **A44_relative_abundance_residual** as derived inference outputs. CAMB receives the single canonical abundance \(0.1149967320\).

The accepted six-state Cobaya/CAMB inference record is:

| Diagnostic | Accepted result |
|---|---:|
| \(R-1\) | 0.019160 |
| Recorded steps | 9,333 |
| Accepted samples | 4,012 |
| Acceptance fraction | 28.8% |
| \(\Omega_Dh^2\) | 0.1149967320 |
| A44 \(K_{32}\) model input | \(2.266914804704392\times10^3\;\mathrm{GeV}^{-5}\) |

The inference record, the A44 rate solution and the current Cobaya model now share the same canonical abundance and explicit rate reference.

The consolidated acceptance record is **../DQG_1_3/MCMC_ACCEPTANCE_AND_K32_COMPATIBILITY.md**.

**A44 sources**
- Solver: **src/dqg_a44_abundance_rate_solution.py**
- Numerical record: **source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json**
- The R3 v1/v2/v3 source runners carry the common coefficient.
- Original R3 occupation arrays and their hashes are preserved.

## Core implementation

- **config/dqg13_a31_current_abundance.yaml** — current A31 cosmology and A44 rate inputs.
- **src/dqg_six_species.py** — six-state Cobaya/CAMB theory component; verifies and reports the A44 \(K_{32}\) link.
- **src/dqg_a44_abundance_rate_solution.py** — common A44 rate and six-species moment solution.
- **src/dqg_a31_sources.py** — R3 occupation source, canonical A31 registry and R27 transport archive readers.
- **src/dqg_physical_transport.py** — transport reconstruction from available differential-amplitude inputs.
- **src/dqg_collision_kernel.py** — two-variant, 21-pair transport-rate and kinetic-boundary calculations.
- **src/dqg_collisional_kinetics.py** — collisional moment-evolution components.
- **src/dqg_jordan_metric_perturbations.py** — Jordan-frame trace, scalaron response and metric constraints.
- **src/dqg_class_eb.py** — six-species CLASS hierarchy and observable extraction after the kinetic handoff.
- **src/dqg_test7_controls.py** — GR CLASS, six-state startup and R27 matrix controls.
- **src/dqg_coupled_channels.py** — symmetry-blocked 39-channel, 10-block (L=0) scattering basis, HAL-QCD LO potential extraction, closed-channel propagation and unitary (S)-matrix solver.
- **colab/DQG13_A31_Test_7.ipynb** — the integrated source-integrity and configured-control notebook.
- **colab/DQG13_A31_Test7_Run_All.ipynb** — the 21 December one-click physical Test 7 workflow; the complete solver package is embedded in this notebook.
- **colab/DQG13_A31_Einstein_Boltzmann_Hierarchy_Results.ipynb** — the uploaded four-cell hierarchy diagnostics and their saved numerical output.

## Scientific validation sequence

1. **colab/DQG13_A31_Bridge_Preflight.ipynb** — canonical abundance, six-state order, common-scale masses and background quantities.
2. Test 3 — R3 source and registry integrity.
3. Test 4 — R27 21-pair, two-variant transport input integrity.
4. Test 5 — six-state background construction.
5. Test 6 — common-scale conservation and structural collision/streaming checks; recorded result 23/23.
6. Test 7 — FULL PASS for the configured source-integrity, GR-reference, archived matrix-propagator and multistream-control suite. The physical 21-pair collision, measured velocity coverage, coupled metric-mode evolution and observable convergence remain separately gated numerical stages.

The Test 7 kinetic equation and handoff conditions are in **../DQG_1_3/audits/2026-12-19_Test_7_Kinetic_Hierarchy_Closure.md**. Its execution status is recorded in **source_archive/TEST_7_EXECUTION_RECORD_2026-12-19.md**.

## Inference record and reproducibility

The six-state Cobaya/CAMB inference is an accepted result with \(R-1=0.019160\), 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance. Its model uses the one canonical abundance \(0.1149967320\) and the current A44 common \(K_{32}\). The current model reads the A44 JSON record, verifies the abundance-consistency residual, and includes the rate and residual among the derived inference outputs.

The canonical configuration is **config/dqg13_a31_current_abundance.yaml**. The run manifest records the same abundance, A44 coefficient, source-record path and configuration hashes. Existing accepted samples and original source arrays remain preserved.


## Test 8 — coupled-channel lattice programme

**Execution notebook:** `colab/DQG13_A31_Test_8_Coupled_Channel_Preflight.ipynb`.

The initial (L=0) basis covers all 21 unordered species pairs as 39 spin-coupled channels grouped into ten conserved (J^{PC}) blocks. The numerical engine verifies real-symmetric reactance-matrix unitarity, extracts the leading-order local HAL-QCD potential from residue-normalised coupled NBS wavefunctions, and propagates open and closed channels.

The notebook writes the exact ten-block basis and a blockwise energy-window audit to Drive. Five blocks have a two-body-only open window below the first omitted three-body threshold; five are multiparticle-first. Closed channels are retained as evanescent components, so NBS energy levels need only lie above the lowest open threshold in their block, not above every channel threshold. Synthetic matrices remain numerical controls only. A published-lattice-fit anchor re-solves the ground-state 0++ + 0++ Gaussian potential and checks the published threshold cross section and S-matrix unitarity; it is a one-channel anchor, not a ten-block NBS archive or 21-pair amplitude dataset. The other physical channels remain dependent on their channel-resolved lattice/NBS correlators and JPC-resolved multiparticle data.

**Recorded Colab run (2026-12-21):** the 21-pair, 39-channel, ten-block basis passed; all ten synthetic unitarity controls passed with maximum residual `6.676124522959109e-16`; and the free radial propagator passed with maximum `|S-I| = 1.1334983971081962e-11`. The run found 0/5 eligible elastic-window NBS block archives; the other five JPC blocks have no two-body-only on-shell window below the three-body threshold. The software preflight passed, and the scalar lattice-fit anchor is calculated separately while the remaining coupled physical channels await their NBS and multiparticle inputs. The machine-readable record is `source_archive/DQG13_A31_COUPLED_CHANNEL_TEST8_RESULT_2026-12-21.json`.


### Multiparticle scattering boundary

The lightest three-ground-state threshold is (3m_{0^{++}}=1.642048200504) GeV. A kinematic audit places 14 of the 21 unordered two-body pair thresholds at or above this value. Their full physical treatment requires the corresponding (2\leftrightarrow3) amplitudes and open three-body channels. The coupled two-body radial solver therefore enforces the conservative three-body energy ceiling; it does not mark the 21-pair scattering problem complete from elastic (2\to2) information alone.


## 21 December 2026 — supplied-input integration

The three supplied R3 archives have been read and checksummed. Their six-state masses map to the R26 ledger through the recorded common scale, while their stored kinetic arrays retain the earlier K32 metadata from the runs that generated them. They are preserved unchanged. The DQG 1.2-derived abundance remains `0.1149967320`, with its provenance in the DQG 1.2 source-fed A44 kinetic calculation; no R3 array sum is substituted for it.

The two supplied R26 21-pair differential grids have been integrated over their common measured invariant-energy domain. The resulting transport table is a separately classified spin-averaged Born-level scalar-Yukawa result. Both viscosity weights are retained explicitly because the supplied R27 transport notebook uses `1-cos(theta)^2`, whereas the current amplitude reader uses `1-P2(cos(theta))`; the latter is exactly 3/2 of the former for the same differential cross section. Neither table is labelled as physical lattice-matched SU(2) scattering.

The uploaded `collision_matrices688.npz` is the Apex 6.89 reference set and does not match the R27 canonical collision-archive schema. The physical A31 scattering engine remains the L=0 39-channel/10-block implementation; physical NBS and multiparticle correlation data are still needed to populate its physical interaction matrices.

See [the integrated input and execution record](../DQG_1_3/DQG_1_3_1_A31_INPUT_INTEGRATION_2026-12-21.md), [machine-readable audit](source_archive/DQG13_A31_SUPPLIED_INPUT_INTEGRATION_AUDIT_2026-12-21.json), and [reproducible audit tool](tools/audit_supplied_2026_12_21.py). The audit does not start MCMC, modify accepted chains, change the abundance, or rewrite original R3/R27 files.


## 21 December 2026 — abundance provenance

The cosmological value used by DQG 1.3.1 is the **DQG 1.2-derived source-fed six-species abundance** \(\Omega_D h^2=0.1149967320\). DQG 1.2 Section 10.10 records it from the A44 source-fed effective kinetic solution with BDF/Radau agreement \(9.9\times10^{-10}\). Do not use raw Omega_i_h2_today sums from historical R3 diagnostic archives as a replacement.

The current A44 moment solution is linked to \(K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5}\) and relative abundance consistency residual \(-9.7528456375\times10^{-8}\). The saved original R3 v1/v2/v3 occupation arrays retain the coefficients and provenance of the runs that generated them; they are preserved without rewriting or relabelling.


## 21 December 2026 — uploaded Test 7 solver and lattice evidence

The 21 December upload is integrated into the repository and indexed in **source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json**. The manifest records exact source checksums, sizes, duplicate-file identity, candidate-grid array digests, scalar-anchor results and the original archive audit discrepancy.

The new Run All notebook embeds the 65,955-byte physical-kinetics solver module, the regression suite, physical closure contract, input requirements, execution notebook and preflight records. Its independent software regression result is **17/17 passed**. The physical execution status is maintained separately in **source_archive/DQG13_A31_TEST7_PHYSICAL_CLOSURE_STATUS_2026-12-21.md**: the full physical 21-pair collision and bidirectional Jordan-metric/visible-sector hierarchy is not reported as executed.

The two uploaded Einstein–Boltzmann diagnostic notebooks were byte-identical; one copy is retained, with all three saved output layers recorded in the execution-status report.

The uploaded 65-point scalar (0^{++}) lattice-anchor file is recorded by its verified source SHA-256 and numerical summary in **source_archive/DQG13_A31_UPLOAD_MANIFEST_2026-12-21.json**. Its original uploaded file has not been replaced by a manually reconstructed binary. The A42 published-potential reproduction records 11/11 passing checks and remains a single-channel elastic benchmark. The two 21-pair R26 candidate amplitude grids are reproducible with **tools/rebuild_r26_yukawa_candidates.py**; a regression test checks their numerical array digests. The physical production loader continues to require a traceable physical-source validation record.

The canonical abundance \\(\\Omega_D h^2=0.1149967320\\), accepted MCMC samples, and original R3/R27 source records remain unchanged.
