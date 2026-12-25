# DQG 1.3.1 A31 — inference inputs and model scope

## Canonical abundance and A44 rate

The single current DQG abundance is

\[
\Omega_D h^2=0.1149967320.
\]

The common seven-channel A44 coefficient is

\[
K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5}.
\]

The A44 number/temperature moment system reproduces the single canonical abundance with relative consistency residual \\(-9.7528456375\\times10^{-8}\\). The calculation evolves the registered excited-state reaction channels that contribute to the early-universe history of the single stable dark-matter relic, using the canonical A31 channel ordering and unchanged A44 branching fractions.

The Cobaya theory component evaluates the A44 number/temperature moment system at the configured \(K_{32}\), compares the runtime result with the archived A44 solution, and verifies the branching-fraction normalization and abundance residual. It exposes **K32_A44** and **A44_relative_abundance_residual** as derived outputs. The derived CAMB **omch2** input is the same canonical abundance \(0.1149967320\).

## Accepted inference

The spectrum-resolved Cobaya/CAMB MCMC for the one confined dark-matter sector is an accepted inference result:

| Diagnostic | Value |
|---|---:|
| \(R-1\) | 0.019160 |
| Accepted samples | 4,012 |
| Recorded steps | 9,333 |
| Acceptance fraction | 28.8% |
| Canonical \(\Omega_Dh^2\) | 0.1149967320 |
| A44 common \(K_{32}\) | \(2.266914804704392\times10^3\;\mathrm{GeV}^{-5}\) |

The accepted chain record and current A31 model configuration are joined to the A44 rate solution through this common abundance and the recorded moment residual. The accepted samples and convergence diagnostics are preserved.

## Controlling source and configuration

- Theory component: **src/dqg_six_species.py**
- Current model input: **config/dqg13_a31_current_abundance.yaml**
- A44 moment solver: **src/dqg_a44_abundance_rate_solution.py**
- A44 numerical result: **source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json**
- Inference runner: **colab/run_a31_mcmc.py**
- Inference notebook: **colab/DQG13_A31_MCMC.ipynb**

## Cosmological component

The A31 Cobaya component evaluates the registered glueball spectrum and its reaction-channel-resolved aggregate phase-space shape, background equation of state, associated \(\Delta N_{\rm eff}\) contribution and free-streaming summary quantity. It routes **omch2** and **nnu** to CAMB. The A44 common rate is an explicit theory input and appears in the derived inference record.

The R3 \(f_{\rm grid}(a,\mathrm{species},q)\) NPZ schema retains its historical axis name \(\mathrm{species}\); that axis indexes the A31 early-time reaction channels; the stored label is retained for source compatibility. The A31 21-pair configuration-collision transport tables remain separately registered physical inputs. Their status and checksums are recorded in the source archive and execution records.

## Likelihoods

- Planck 2018 low-\(\ell\) TT and EE
- Planck 2018 high-\(\ell\) Plik TTTEEE lite native
- Planck 2018 lensing native
- DESI DR2 BAO
- Pantheon+

## Reproducibility

**colab/DQG13_A31_MCMC.ipynb** verifies the canonical abundance, the A44 common rate, the recorded moment residual, the derived CAMB **omch2** and the source-integration manifest. **colab/run_a31_mcmc.py** places the A44 coefficient, canonical abundance, source-record reference and configuration hashes in the run manifest. The accepted chain record, original R3 arrays and model source are retained.
