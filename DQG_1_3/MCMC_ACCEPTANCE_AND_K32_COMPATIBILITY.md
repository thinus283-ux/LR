# DQG 1.3 — accepted MCMC result and K32 update compatibility

**Governing framework:** Dark Quantum Gravity 1.3, Revision 27  
**One current canonical abundance:** \(\Omega_D h^2=0.1149967320\)  
**Status:** the six-state Cobaya/CAMB MCMC is an accepted, converged result and remains preserved.

## 1. Accepted six-state MCMC result

The six-state Cobaya/CAMB chain executed on 9 December 2026 is the accepted current DQG 1.3 inference result.

| Recorded diagnostic | Accepted value |
|---|---:|
| Execution date | 9 December 2026 |
| Sampler | Cobaya MCMC with CAMB |
| Convergence statistic \(R-1\) | 0.019160 |
| Recorded steps | 9,333 |
| Accepted samples | 4,012 |
| Acceptance fraction | 28.8% |
| Fixed dark-sector abundance | \(\Omega_D h^2=0.1149967320\) |
| Record status | **Accepted; preserved unchanged** |

This is a completed MCMC result, not merely a prepared YAML file or a fixed-density background calculation. The sampler generated the recorded chain and convergence diagnostics. The dark-sector abundance was held fixed as a theory input while the other configured cosmological and calibration parameters were sampled.

A fixed model parameter does not turn an MCMC analysis into a non-MCMC calculation. It specifies which parameter is conditioned on while the sampler explores the remaining parameter space. The reported \(R-1\), accepted samples, steps and acceptance fraction are the actual recorded output of that sampling run.

## 2. Relationship to the 19 December \(K_{32}\) update

The accepted six-state chain predates the common-rate update: the chain ran on 9 December, and the A44 \(K_{32}\) rate solution was recorded on 19 December. These dates are kept explicit; the 9 December chain is not misdescribed as a newly executed post-update chain.

The rate update changes the common seven-channel A44 reaction coefficient to

\[
K_{32}=2.266914804704392\times10^3\,\mathrm{GeV}^{-5},
\]

while preserving the seven channel branching fractions. Its independently executed six-species number/temperature moment solution gives

\[
\Omega_Dh^2=0.11499672078454624,
\qquad
\frac{\Omega_{\rm moment}-\Omega_{\rm canonical}}
{\Omega_{\rm canonical}}
=-9.7528456375\times10^{-8}.
\]

The moment calculation does not rescale the species densities. It reproduces the already selected canonical abundance \(0.1149967320\) to the reported relative residual.

This update therefore provides an additional A44 rate/abundance consistency result. It does not change the fixed abundance used by the accepted six-state MCMC, the chain samples, the likelihood values or the recorded convergence statistic. The accepted chain remains accepted and valid under its recorded six-state Cobaya/CAMB configuration.

**No MCMC rerun is required merely to preserve or validate the accepted chain against this rate-only update:** the rate solver independently returns the same canonical density within the stated numerical residual, and the update explicitly records mcmc_started_or_modified = false. No new post-\(K_{32}\) chain is claimed.

## 3. The second accepted inference record

The twelve-parameter cold-reference chain from 29 November 2026 is also retained as an accepted historical comparison record:

| Recorded diagnostic | Preserved value |
|---|---:|
| Execution date | 29 November 2026 |
| \(R-1\) | 0.023271 |
| Stored samples | 33,691 |
| Weighted draws | 93,002 |
| Associated historical abundance | \(0.1088852251\) |
| Record status | **Accepted; preserved unchanged** |

This is not a competing current DQG 1.3 abundance. It remains a separate historical comparison with its original configuration and provenance.

## 4. Accepted inference versus future production integration

Three separate statements must not be conflated:

1. **Accepted MCMC:** the 9 December six-state Cobaya/CAMB chain is complete and accepted for the six-state cosmology component that it evaluated.
2. **A44 rate update:** the 19 December common-\(K_{32}\) moment calculation is complete at its stated number/temperature scope and reproduces the same canonical abundance.
3. **Higher-resolution source-fed calculation:** the full updated-\(q\) R3 distribution projection and physical collisional Einstein–Boltzmann hierarchy are separate calculations. A later production chain that uses those fully connected source inputs would be an additional result, not a condition for retroactively accepting the already completed chain.

The production runner's fail-closed gate applies only to a *new full source-fed production run*. It protects future sampling from starting before the physical R3 arrays, full pair amplitudes, R27 transport inputs and physical collisional Einstein–Boltzmann implementation have been connected. It does not apply retroactively to the accepted 9 December chain and does not revoke, invalidate or downgrade that result.

The existing source manifest, accepted-inference notebook and execution records preserve both chains. The 19 December rate update did not start, resume, overwrite, relabel or modify either accepted chain.

## 5. Canonical publication statement

The correct DQG 1.3 inference statement is:

> DQG 1.3 has an accepted six-state Cobaya/CAMB MCMC result with \(R-1=0.019160\), 4,012 accepted samples, 9,333 recorded steps and 28.8% acceptance. The run conditions on the single canonical abundance \(\Omega_Dh^2=0.1149967320\) while sampling the other configured cosmological and calibration parameters. The subsequent 19 December \(K_{32}\) revision independently reproduces that same canonical abundance to \(9.75\times10^{-8}\) relative residual without rescaling the density or modifying the accepted chain. The MCMC result remains accepted and unchanged.

The single current abundance remains

\[
\boxed{\Omega_Dh^2=0.1149967320}.
