# Dark Quantum Gravity 1.3 — R3 Boltzmann execution record

**Execution date:** 11 December 2026  
**Governing theory:** DQG 1.3, Final Integrated Edition, Revision 27  
**Single canonical abundance:** `Omega_D h^2 = 0.1149967320`

This record preserves the supplied R3 v1, v2 and v3 executions, their original source code, numerical grids, checks and diagnostics. The three calculations are A44 effective kinetic-equilibrium closures. Their saved arrays are not identified as the physical source-fed spectrum and are not used to define separate cosmological abundances. The one canonical source-fed abundance shown above governs DQG 1.3.

## 1. A31 state registry and A44 chemistry inputs

The three R3 execution programs preserve their numerical slot ordering, masses, degeneracies, channel indices, rate coefficient, branch fractions, initial entropy ratio and evolution equations. Their state labels are aligned with the canonical A31 registry.

| Slot | Canonical A31 state | R3 reference mass (GeV) | Degeneracy |
|---:|---|---:|---:|
| 0 | G_0++ ground state | 0.500014800 | 1 |
| 1 | Gstar_0++ first excitation | 0.810127126 | 1 |
| 2 | T_2++ ground state | 0.707373490 | 5 |
| 3 | P_0-+ ground state | 0.795712524 | 1 |
| 4 | U_2-+ ground state | 0.927956586 | 5 |
| 5 | Tstar_2++ first excitation | 0.954802131 | 5 |

The A44 seven-channel operational network is retained. Its branch fractions sum to unity. Its slot endpoints are (0,0), (0,1), (0,2), (2,2), (2,2), (2,2), and (0,5). The repeated (2,2) endpoints are distinct S-, D- and G-wave branches and are not merged.

## 2. Three preserved R3 numerical branches

| Branch | Numerical closure | Grid shape (a, species, q) | Checks |
|---|---|---:|---:|
| v1 | A44 six-configuration chemical evolution with common kinetic temperature / Maxwell–Boltzmann moments | (419, 6, 2400) | 11/11 |
| v2 | Independent visible-sector entropy evolution, A44 chemical evolution and phase-space reconstruction | (459, 6, 2401) | 16/16 |
| v3 | A44 seven-channel moment-projected momentum reconstruction | (2099, 6, 1201) | 16/16 |

The output NPZ files were reopened and checked for the expected three-dimensional shape, six-configuration axis, finite nonnegative occupation values, and strictly increasing scale-factor and momentum grids.

### v1

The energy-ledger maximum relative residual is (2.11\times10^{-16}), number and energy moment reconstruction residuals are (2.49\times10^{-14}) and (2.44\times10^{-14}), momentum-grid refinement residual is (2.57\times10^{-16}), and BDF tolerance variation is (4.05\times10^{-6}). The late-time equation-of-state parameter is (w_D=2.93\times10^{-24}).

### v2

The doubled momentum-grid result agrees to (6.35\times10^{-16}). The finite-difference energy residual is (3.60\times10^{-4}), entropy-ledger residual is (4.08\times10^{-7}), and phase-space number, energy and entropy residuals are (4.75\times10^{-6}), (1.68\times10^{-6}), and (1.63\times10^{-6}). Late comoving number and entropy residuals are both below (7\times10^{-16}). BDF tolerance variation is (3.12\times10^{-6}).

### v3

The projected number and total-energy residuals are (4.88\times10^{-15}) and (7.67\times10^{-16}). These are projection-enforced moment matches. Independent phase-space number and energy reconstruction residuals are (1.643\times10^{-3}) and (8.762\times10^{-3}); independent finite-difference energy residual is (1.295\times10^{-5}); entropy-ledger residual is (6.927\times10^{-8}). Collisionless comoving number and entropy residuals are below (5\times10^{-16}); BDF tolerance variation is (3.26\times10^{-6}).

The v3 source describes this as an effective momentum projection of the A44 integrated chemical rates: positive gain profiles are constructed to match species number rates and the total dark-sector energy moment. It is not labelled as a direct differential CTP collision-integral solution. Projection residuals and independent reconstruction residuals are reported separately.

## 3. Relic composition

The six component relic-budget CSV files are preserved. The configuration-resolved outputs remain branch diagnostics, not fitted composition targets and not additional cosmological density parameters.

## 4. Supplemental elastic kinetic diagnostics

Two post-chemistry calculations are retained separately:

- The Apex 6.89 elastic Galerkin calculation uses a classical dilute six-configuration mixture and a common isotropic event-cross-section comparator. It preserves six number invariants, total energy and three momentum components. Its collision-matrix quadrature difference is (6.88\times10^{-15}). The calculation is retained as a post-chemistry elastic diagnostic, not as the R3 source-fed spectrum or a physical mixed-channel relativistic transfer calculation.
- The Apex 6.87 post-chemistry BGK response calculation has conservation residual (1.62\times10^{-16}), exact streaming antisymmetry, ballistic integral error (1.76\times10^{-10}), and BDF/Radau differences below (1.2\times10^{-8}). It remains a conditional Newtonian post-chemistry response diagnostic.

## 5. Integration and preservation

The single canonical source-fed abundance remains fixed at `0.1149967320`. The R3 v1/v2/v3 numerical outputs remain A44 effective kinetic-equilibrium diagnostics. They are not averaged, not rescaled, and not substituted for the canonical value.

The R26 parent-boundary vector and common-scale mass and interaction records remain as recorded in the Revision 27 integrated ledger. The accepted R4 likelihoods and R5 halo, zoom and SPARC results remain attached to their original execution records and are preserved unchanged. No new R4 likelihood or R5 simulation is claimed by this R3 update.

## 6. Reproducibility contents

The companion reproducibility archive contains:

- Source-preserved R3 v1, v2 and v3 execution programs.
- All three NPZ phase-space arrays, chemical-history CSVs, relic-budget CSVs and JSON reports.
- Supplemental Apex 6.89 / 6.87 kinetic scripts, matrix data, JSON outputs and run logs.
- The combined machine-readable execution summary and canonical A31/A44 registry.
- Original source PDFs and checksums for the delivered files.

**Release statement:** This record preserves the three supplied R3 six-configuration execution branches and supplemental elastic diagnostics with their original declared scopes. DQG 1.3 uses one canonical source-fed cosmological abundance throughout.
