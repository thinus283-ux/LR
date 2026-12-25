# DQG 1.3.1 — parameter economy and pooled-scorecard interpretation

**Purpose:** present the model-complexity context alongside the reported cosmological and galaxy-scale comparisons.  
**Preservation:** all recorded MCMC samples, source arrays, checksums, numerical scores and PASS records remain unchanged.

## 1. The four-input DQG theory budget

The canonical DQG 1.3.1 global gravitational/dark-sector input set is

\[
\left\{
M_\chi,\ \zeta,\ g_D(M_\chi),\ \Lambda_D
\right\},
\]

with the values recorded in the repository:

\[
\begin{aligned}
M_\chi &=3.0\times10^{13}\ {\rm GeV},\\
\zeta&=-245.330646335,\\
g_D(M_\chi)&=0.5524739133,\\
\Lambda_D&=0.08619675593196852\ {\rm GeV}.
\end{aligned}
\]

The canonical abundance,

\[
\Omega_Dh^2=0.1149967320,
\]

is calculated by the DQG production and population evolution. It is not a fifth independently selected global input. The confinement spectrum, common A44 rate and interaction quantities are outputs of the common confined-sector dynamics.

## 2. The six-parameter flat \(\Lambda\)CDM baseline

The conventional spatially flat six-parameter \(\Lambda\)CDM baseline is described by

\[
\left\{
\Omega_bh^2,\ \Omega_ch^2,\ \theta_*,\ \tau,\ A_s,\ n_s
\right\}.
\]

Under the framework-level theory-input accounting used in the DQG comparison, this is six global parameters compared with DQG's four global gravitational/dark-sector inputs. The baseline therefore has two additional independently adjustable global coordinates.

That difference is important when interpreting pooled fit performance. A model with a larger adjustable parameter budget has more freedom to follow a pooled data vector. A lower pooled residual is a valid reported fit result, but it should be read together with the number of global parameters used to obtain it. The comparison is not complete when the pooled value is quoted without the corresponding model-complexity context.

DQG's central economy is that the internal spectrum, common interaction law and relic abundance follow from the shared source and population equations. The evaluated abundance is passed to the cosmological calculation as a result of that evolution, rather than introduced as an independently adjustable dark-matter density.

## 3. Keep the cosmological and SPARC parameter counts distinct

The SPARC matched-nuisance table is a separate galaxy-scale comparison. Its recorded protocol uses five effective fitted coordinates per galaxy for DQG and five for the NFW flat-halo-prior comparator. The common nuisance treatment includes stellar mass-to-light scale, distance and inclination; the DQG state coordinates and saddle equality are documented in the machine-readable result.

The corresponding matched-nuisance scorecard covers 175 galaxies and 3,391 radii:

| Metric | DQG 1.3.1 | NFW flat-halo-prior | Simple MOND |
|---|---:|---:|---:|
| Data \(\chi^2\) | **8,983.75** | 10,823.70 | 14,960.56 |
| Nominal reduced data statistic | **3.571** | 4.302 | 5.220 |
| Median galaxy RMS (km/s) | **3.360** | 4.573 | 6.291 |
| Mean galaxy RMS (km/s) | **5.099** | 5.980 | 7.902 |
| Pooled RMS (km/s) | 10.277 | **9.530** | 11.355 |

For this specific SPARC table, DQG records the lower data \(\chi^2\), median galaxy RMS and mean galaxy RMS; NFW records the lower point-weighted pooled RMS. The pooled RMS gives equal weight to each measured radius, while the median and mean galaxy RMS give equal weight to each galaxy. These are different aggregations of the same 3,391-radius prediction set.

The local SPARC coordinate count must not be confused with the four-versus-six global cosmological input comparison. The latter is the parameter-economy defence for the DQG-versus-\(\Lambda\)CDM theory comparison. The former records the fitted-coordinate protocol for the specific DQG-versus-NFW galaxy scorecard. Keeping both counts visible makes the model-complexity argument clear without changing the numerical data.

## 4. How to present the pooled comparison

For any model comparison, the pooled residual should be presented with:

1. the exact data vector and covariance convention;
2. the pooled statistic and the galaxy-equal summaries;
3. the number and role of global theory inputs;
4. the number of local fitted and nuisance coordinates used by the particular fit; and
5. a clear distinction between the full cosmological \(\Lambda\)CDM baseline and a galaxy-level NFW halo comparator.

This presentation recognises the additional flexibility available to a higher-parameter cosmological baseline while retaining every recorded scorecard result. It also prevents a single pooled statistic from being treated as a complete measure of theory economy.

## 5. Canonical source records

- README.md — canonical four-input set and the source-derived abundance.
- DQG_1_3/SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md — four-versus-six cosmological theory-budget comparison and cross-scale observables.
- DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/README.md — complete 175-galaxy matched-nuisance scorecard.
- DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/RESULTS/META_THEORY_MATCHED_NUISANCE_2026-12-20.json — machine-readable sample size, fit protocol, metrics and comparator definitions.
- DQG_1_3/COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md — consolidated results and parameter-count context.

This is an explanatory companion to the existing evidence. It does not replace the scorecard, re-fit a comparator, change an input, or alter a completed result.
