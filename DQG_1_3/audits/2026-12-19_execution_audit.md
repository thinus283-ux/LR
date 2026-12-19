# DQG 1.3 Revision 27 — canonical abundance and publication audit

**Audit date:** 19 December 2026  
**Governing work:** Dark Quantum Gravity 1.3, Final Integrated Edition, Revision 27  
**Purpose:** record the single abundance correction, preserve the original R3 diagnostics and accepted inference, and make the DQG publication sequence explicit.

## 1. Governing abundance

The single canonical source-fed abundance carried into DQG 1.3 is

[
\Omega_D h^2 = 0.1149967320.
]

It is fixed in `A31_MCMC/config/dqg13_a31_fixed_density.yaml`; it is not a sampled MCMC parameter. This is the accepted source-fed reference carried forward from DQG 1.2.

No abundance average of the R3 v1/v2/v3 effective outputs is used to define the physical cosmological density.

## 2. R3 values preserved as diagnostics

The original R3 occupation arrays and replay outputs remain preserved. Their direct moment sums are:

| R3 record | Direct moment sum | Interpretation |
|---|---:|---|
| v1 | 0.10796111354043984 | A44 effective kinetic-equilibrium diagnostic |
| v2 | 0.10934552155672378 | A44 effective kinetic-equilibrium diagnostic with independent visible-sector entropy evolution |
| v3 | 0.10934904014629283 | A44 moment-projected effective kinetic-equilibrium diagnostic |

These three outputs are not the physical source-fed spectrum and are not competing canonical cosmological abundances. They are retained individually with their original grid dimensions, source scripts, logs, moment residuals and SHA-256 records. They are not averaged or rescaled.

The historical value 0.1088852251 remains only in the earlier R25 parent-boundary sensitivity calculation as a legacy A44 diagnostic reference. It is not the present canonical source-fed density. The R26 parent-boundary vector and common-scale transport results are retained as previously recorded; this correction does not silently change them.

## 3. Accepted results preserved

The following records remain unchanged:

- Six-state MCMC: (R-1=0.019160), 4,012 accepted samples, 9,333 recorded steps, 28.8% acceptance.
- Twelve-parameter MCMC: (R-1=0.023271).
- R27 A31 transport: 21 unordered pairs, two effective Yukawa variants, ten velocity nodes, 420 rows, 72×72 and 120×120 moment matrices, 18/18 configured checks.
- R27 common-basis maximum residual: (5.255505659069\times10^{-17}).

No MCMC chain is restarted, replaced or reinterpreted by this publication correction. No original R3 array is rewritten.

## 4. A31 bridge and production readiness

The unreleased six-state Cobaya bridge now uses the Revision 27 canonical A31 state order, degeneracies and R26 common-scale masses. The confinement-scale input is the value consistent with (m_0/\Lambda_D=6.35) and (m_0=0.547349400168\,\mathrm{GeV}), rather than the parent scalaron scale (M_\chi).

The bridge remains an aggregate moment-shape implementation. It does not yet load the physical R3 occupation NPZ files or the complete 21-pair physical differential-amplitude set. The production source manifest therefore remains `production_integration_complete: false`, and the runner refuses to launch a new production chain until the required source inputs and source-fed Einstein–Boltzmann implementation are connected and verified.

This is a preserved execution boundary. It does not invalidate the previously accepted MCMC records or the executed R27 transport checks.

## 5. SIEP evaluation status

The prior DQG 1.3 evaluation under SIEP remains **PASS with its previously declared UNKNOWN items retained**. The abundance correction does not change the original evaluation protocol, gate definitions or acceptance criteria. No replacement score or more restrictive protocol is introduced by this update.

SIEP Theory Index 1.4.0 is the separate evidence-evaluation software. Its own release validation records 88/88 application tests in both source and clean-wheel environments and 56/56 historical regression checks in both environments. Those are SIEP software-release checks; they are not a new DQG candidate score.

The DQG SIEP assessment remains after the DQG 1.3 theory record in the repository's publication order. SIEP source files, tests, licence, metadata and release archive are not edited by this DQG update.

## 6. Publication status and preserved scope

The DQG 1.3 Revision 27 publication is presented as one four-dimensional theory with one parent action, one metric, one secluded SU(2)D sector represented by six state-resolved configurations, and one summed dark-sector stress-energy source.

The full matrix-valued Lorentzian FRG/BRST and non-Abelian Kadanoff–Baym calculations, a new source-fed canonical-A31 posterior, and observational galaxy–galaxy lensing scoring remain explicitly scoped extensions. Their status is not changed to PASS or FAIL by the abundance correction.

The corrected manuscript note, source/configuration records, checksums and reproducibility instructions are maintained together. The original uploaded Revision 27 PDF and original R3 data arrays are preserved; the corrected publication PDF is a separately named release artifact.
