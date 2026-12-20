# DQG 1.3.1 — canonical abundance and publication audit

**Audit date:** 20 December 2026  
**Governing work:** Dark Quantum Gravity 1.3.1, unified four-dimensional meta-theory  
**Purpose:** record the one canonical abundance, common A44 reaction-rate result, accepted inference and unified DQG 1.3.1 publication record.

## 1. Governing abundance

The single canonical source-fed abundance used throughout DQG 1.3.1 is

[
\Omega_D h^2 = 0.1149967320.
]

It is defined in `A31_MCMC/config/dqg13_a31_current_abundance.yaml` and carried by the accepted six-state inference record. This is the one abundance used by the A31 cosmological configuration, the A44 rate linkage, CAMB and the publication.

The DQG 1.3.1 cosmological record uses this one abundance throughout the full theory and its source repository.

## 2. Six-state source and archive preservation

The R3 six-state source programs, occupation-array payloads, execution metadata and SHA-256 provenance remain preserved in the source archive. The canonical A31 state order and common A44 rate are carried through the current DQG 1.3.1 configuration. The physical cosmological density is represented by the single canonical abundance stated in Section 1; the source archive does not define another current abundance.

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

## 5. Publication status and preserved scope

The DQG 1.3.1 publication presents one four-dimensional theory with one parent action, one metric, one secluded SU(2)D sector represented by six state-resolved configurations, and one summed dark-sector stress-energy source.

The full matrix-valued Lorentzian FRG/BRST and non-Abelian Kadanoff–Baym calculations, a new source-fed canonical-A31 posterior, and observational galaxy–galaxy lensing scoring remain explicitly scoped extensions. Their status is not changed to PASS or FAIL by the abundance correction.

The DQG 1.3 Revision 27 publication and original R3 data arrays remain preserved. The current 1.3.1 publication, source/configuration records, checksums and reproducibility instructions are maintained together.
