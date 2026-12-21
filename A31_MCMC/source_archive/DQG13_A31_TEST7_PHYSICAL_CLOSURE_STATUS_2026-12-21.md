# DQG 1.3.1 — Test 7 physical execution status
**Record date:** 21 December 2026  
**Canonical abundance:** `Omega_D h^2 = 0.1149967320`

## Result register

| Layer | Result | What the result establishes |
|---|---|---|
| Test 7 software regression | **PASS — 17/17** | The embedded physical-kinetics module passes its 17 regression tests, including conservation, detailed-balance, linear-response, refinement and physical-input admission controls. |
| Test 7 Run All notebook | **Integrated** | The 17-cell notebook is preserved in the repository and contains the solver package. Its uploaded copy has no saved Colab execution outputs. |
| Physical preflight | `PHYSICAL_CLOSURE_INPUTS_NOT_CONNECTED` | The production amplitude records do not satisfy the physical-source validation gate; the required source/handoff binaries are not connected in that recorded preflight. |
| GR Einstein–Boltzmann reference | **PASS — control only** | The recorded flat-GR CLASS calculation is a reference control, not an interacting DQG spectrum. |
| Scalar lattice anchor | **PASS — single channel** | The 65-point (0^{++}) fitted-potential anchor has maximum S-matrix unitarity residual (4.44\times10^{-16}). |
| Coupled physical Einstein–Boltzmann hierarchy | **Not executed** | No full physical 21-pair q/angle/time collision history and bidirectional visible-sector/Jordan-metric evolution are recorded. |

## 17-test software regression

The package embedded in `DQG13_A31_Test7_Run_All.ipynb` contains the source module, regression tests, physical-closure specification, input contract, physical-collision execution notebook and saved preflight records. The embedded module implements the relativistic elastic collision integral, the exact linear variation of its gain/loss functional, conservation projections, six-state stress-energy moments and a Jordan-frame mode-evolution interface.

The 17-test suite was run with the two supplied candidate NPZ files present in its expected candidate-input directory:

- Result: **17 passed**.
- Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, pytest 9.0.2.
- Solver source SHA-256: `312e5871b95ebebf9599755b8548fcb57c927c359e845105f2fd1b9db6f30d6a`.
- Regression-test source SHA-256: `4f3f9b9c8a71bcb815421baf708f9ed9947b20828046ca17be8032219c75e410`.

Both supplied amplitude files were found, parsed and checked for their declared 21-pair schema. Both were correctly refused by the production loader because they do not carry the required traceable physical SU(2) validation record. The tests therefore verify both successful numerical handling of candidate grids and the fail-closed physical provenance gate. This software result does not constitute a physical-production run.

## Uploaded Einstein–Boltzmann diagnostics

The two four-cell solver notebooks are byte-identical (SHA-256 `00f35345d317748035caa95f9b2da3c126058db3d38efd726bf74fefbe6e5f72`). One canonical copy is retained at `A31_MCMC/colab/DQG13_A31_Einstein_Boltzmann_Hierarchy_Results.ipynb`.

Their saved diagnostic records are preserved without being promoted to a full coupled calculation:

| Diagnostic layer | Coverage | Maximum conservation residual |
|---|---:|---:|
| Amplitude-connected hierarchy | mean pair-resolved coverage 0.423291 | (2.716\times10^{-8}) |
| Optical-depth / gain-loss layer | full-history optical-depth coverage 0.059916 | (2.746\times10^{-19}) |
| Velocity-domain layer | occupation fraction inside R27 domain 0.069125; restricted coverage 0.866768 | (1.805\times10^{-10}) |

These are intermediate recorded outputs from their respective layers. The notebooks themselves report additional blockers and do not claim the full mode-time hierarchy.

## Physical scope not yet executed

The current record does not show a production run of the full 2401-node R3-v2 momentum grid through the complete physical time history with all 21 physical differential amplitudes. It also does not show the complete coupled evolution of dark-sector multipoles, Jordan metric constraints and the photon, baryon and standard-neutrino hierarchies in one bidirectional time integration. The uploaded closure specification sets out those interfaces and their convergence controls; the uploaded Run All notebook gates the dependent stages on validated production inputs.

Consequently, this repository record makes no claim that DQG TT/TE/EE, CMB lensing or matter-power spectra from the fully interacting hierarchy have been numerically produced. The separate flat-GR CLASS control remains recorded as a successful reference calculation.

## Preserved results

- The canonical abundance remains `0.1149967320`.
- The accepted MCMC samples are unchanged; no MCMC was started by this integration.
- Original R3 occupation arrays and R27 source records are not rewritten.
- The A42 scalar lattice reproduction is recorded as a single-channel fitted-potential benchmark.
- The 21-pair amplitude candidates remain candidate inputs and are not admitted as physical production amplitudes.

## Reproduction

Open [the Test 7 Run All notebook](../colab/DQG13_A31_Test7_Run_All.ipynb) in Colab and run its cells in sequence. The package is embedded in the notebook. The standalone software regression result and the physical preflight result are distinct records; use the physical gates in the notebook before interpreting any production output.
