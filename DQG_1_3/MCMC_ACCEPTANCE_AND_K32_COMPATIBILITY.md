# DQG 1.3.1 — accepted A31 inference and A44 rate connection

**Governing theory:** Dark Quantum Gravity 1.3.1, unified four-dimensional meta-theory  
**Canonical abundance:** \(\Omega_Dh^2=0.1149967320\)  
**A44 common reaction coefficient:** \(K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5}\)

## Accepted A31 Cobaya/CAMB inference

The A31 Cobaya/CAMB MCMC result is accepted and preserved with its recorded diagnostics:

| Diagnostic | Result |
|---|---:|
| Execution record | 9 December 2026 |
| Convergence statistic \(R-1\) | 0.019160 |
| Recorded steps | 9,333 |
| Accepted samples | 4,012 |
| Acceptance fraction | 28.8% |
| Canonical \(\Omega_Dh^2\) | 0.1149967320 |

The sampler explored the configured cosmological parameters and registered likelihood nuisance terms with the A31 A31 theory component and the Planck, lensing, BAO and supernova likelihoods. The accepted chain and its recorded convergence diagnostics remain intact.

## Direct A44 connection

The seven-channel A44 chemistry uses the common rate

\[
K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5}
\]

with the canonical branching fractions. The channel-resolved number/temperature moment solution gives

\[
\epsilon_\Omega=-9.7528456375\times10^{-8}.
\]

The moment solution retains the reaction-channel-resolved populations. The canonical abundance is evaluated from their integrated mass-weighted comoving density, with the recorded numerical consistency residual. It is the source-generated DQG result carried to the cosmological interface.

The current A31 Cobaya/CAMB model evaluates the A44 channel-resolved number/temperature moment system at its configured K32 during theory initialization, then checks the result against the archived A44 record. The theory component verifies:

1. The configured \(K_{32}\) equals the common A44 coefficient.
2. The recorded A44 branching fractions sum to unity.
3. The A44 solution uses the canonical DQG abundance.
4. The channel-resolved moment result and its relative residual match the archived A44 calculation.

The same theory component exposes \(K_{32}\) and \(\epsilon_\Omega\) as derived inference outputs. CAMB receives \(\Omega_Dh^2=0.1149967320\). Thus the accepted A31 inference record, the current A31 model input and the A44 reaction-rate solution are explicitly joined through one canonical abundance and the same common reaction coefficient.

## Model and result files

- Current Cobaya model input: **A31_MCMC/config/dqg13_a31_current_abundance.yaml**
- Six-state Cobaya theory: **A31_MCMC/src/dqg_six_species.py**
- A44 moment solver: **A31_MCMC/src/dqg_a44_abundance_rate_solution.py**
- A44 numerical record: **A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json**
- Inference run manifest implementation: **A31_MCMC/colab/run_a31_mcmc.py**
- Accepted inference notebook: **notebooks/DQG_1_3_Accepted_Inference_Record.ipynb**

## Publication statement

> DQG 1.3.1 has an accepted A31 Cobaya/CAMB MCMC result with \(R-1=0.019160\), 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance. Its current A31 theory configuration is explicitly connected to the A44 common coefficient \(K_{32}=2.266914804704392\times10^3\;\mathrm{GeV}^{-5}\). The A44 channel-resolved moment solution reproduces the one canonical abundance \(\Omega_Dh^2=0.1149967320\) to a relative residual of \(9.75\times10^{-8}\). The A31 model records \(K_{32}\) and the abundance-consistency residual as derived inference outputs.

The one canonical abundance is

\[
\boxed{\Omega_Dh^2=0.1149967320}.
\]
