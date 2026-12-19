# Dark Quantum Gravity 1.3 — R3 Boltzmann Execution Update

**Revision:** 10 (supplement to the 11 December 2026 Rev9 edition)  
**Execution date:** 11 December 2026  
**Scope:** Six-species R3 production / phase-space reconstruction, numerical replay, branch preservation and reproducibility.

## Release control

This is an additive execution update to DQG 1.3 Rev9. The Rev9 manuscript is preserved unchanged as the body of the updated publication. The fixed parent action, parameter vector and accepted R0–R2, R4 and R5 records are not modified by this update.

Fixed parent-action inputs remain

\[
M_\chi=3.0\times10^{13}\;\mathrm{GeV},\qquad
\zeta=-245.330646335,\qquad
g_D(M_\chi)=0.55175839.
\]

The single four-dimensional Jordan-frame geometry, one shared metric, positive cosmological constant, minimally coupled baryons, and absence of a fifth dimension or direct baryonic fifth force are retained.

## 1. A31 state registry and A44 chemistry inputs

The three R3 execution scripts were replayed with the same numerical state ordering, masses, degeneracies, channel indices, rate coefficient, branch fractions, initial entropy ratio and evolution equations. Only the display labels were normalized to the corrected A31 six-state registry; no numerical slot, mass, degeneracy or reaction endpoint was permuted.

| Slot | Canonical A31 state | Mass (GeV) | Degeneracy |
|---:|---|---:|---:|
| 0 | G_0++ ground state | 0.500014800 | 1 |
| 1 | Gstar_0++ first excitation | 0.810127126 | 1 |
| 2 | T_2++ ground state | 0.707373490 | 5 |
| 3 | P_0-+ ground state | 0.795712524 | 1 |
| 4 | U_2-+ ground state | 0.927956586 | 5 |
| 5 | Tstar_2++ first excitation | 0.954802131 | 5 |

The A44 seven-channel operational network was retained with \(K_{32}=1.2166635105\times10^4\;\mathrm{GeV}^{-5}\). Its reported branch fractions sum to unity. The slot endpoints are: (0,0), (0,1), (0,2), (2,2), (2,2), (2,2), and (0,5). The three repeated (2,2) endpoints are distinct S-, D- and G-wave branches and were not merged.

## 2. Three R3 numerical execution branches

| Branch | Numerical closure used | Grid shape (a, species, q) | \(\Omega_D h^2\) | Checks |
|---|---|---:|---:|---:|
| v1 | A44 six-species chemical evolution with common kinetic temperature / Maxwell–Boltzmann moments | (419, 6, 2400) | 0.1079611135404 | 11/11 |
| v2 | Independent visible-sector entropy evolution, A44 chemical evolution and phase-space reconstruction | (459, 6, 2401) | 0.1093455215567 | 16/16 |
| v3 | A44 seven-channel moment-projected momentum reconstruction | (2099, 6, 1201) | 0.1093490401463 | 16/16 |

All three original numerical cells were replayed locally from the source extracted from the user's supplied R3 PDFs. Their output locations were redirected to the execution directory. The corrected A31 names were applied as metadata only. The stored NPZ files were reopened and checked for the expected three-dimensional shape, six-species axis, finite nonnegative occupation values, and strictly increasing scale-factor and momentum grids.

### v1

The v1 result is \(\Omega_Dh^2=0.1079611135404\), with an energy-ledger maximum relative residual of \(2.11\times10^{-16}\), number and energy moment reconstruction residuals of \(2.49\times10^{-14}\) and \(2.44\times10^{-14}\), momentum-grid refinement residual \(2.57\times10^{-16}\), and BDF tolerance variation \(4.05\times10^{-6}\). The late-time equation-of-state parameter is \(w_D=2.93\times10^{-24}\).

### v2

The independent-entropy branch gives \(\Omega_Dh^2=0.1093455215567\). The doubled momentum-grid abundance is 0.1093455215567, with relative difference \(6.35\times10^{-16}\). The finite-difference energy residual is \(3.60\times10^{-4}\), the entropy-ledger residual is \(4.08\times10^{-7}\), the phase-space number / energy / entropy residuals are \(4.75\times10^{-6}\), \(1.68\times10^{-6}\), and \(1.63\times10^{-6}\); late comoving number and entropy residuals are both below \(7\times10^{-16}\). The BDF tolerance variation is \(3.12\times10^{-6}\).

### v3

The moment-projected branch gives \(\Omega_Dh^2=0.1093490401463\), with doubled-grid abundance 0.1093836946304 and relative grid difference \(3.16916\times10^{-4}\). The maximum projected number and total-energy residuals are \(4.88\times10^{-15}\) and \(7.67\times10^{-16}\). These are projection-enforced moment matches. The independent phase-space number and energy reconstruction residuals are \(1.643\times10^{-3}\) and \(8.762\times10^{-3}\); the independent finite-difference energy residual is \(1.295\times10^{-5}\), and the entropy-ledger residual is \(6.927\times10^{-8}\). The collisionless comoving number / entropy residuals are \(3.33\times10^{-16}\) / \(4.44\times10^{-16}\); BDF tolerance variation is \(3.26\times10^{-6}\). The present equation-of-state parameter is \(w_D=3.82\times10^{-24}\).

The v3 source describes this branch as an effective momentum projection of the A44 integrated chemical rates: the positive gain profiles are constructed to match species number rates and the total dark-sector energy moment. It is not relabelled here as a direct differential CTP collision-integral solution. The enforced projection residuals and independent reconstruction residuals are reported separately.

## 3. Relic composition

The six component relic budgets are preserved in the companion CSV files. In the latest v3 realization, the ground-state scalar contributes approximately 96.25% of the total, followed by the ground tensor (1.163%), ground pseudoscalar (1.272%), scalar excitation (0.660%), ground pseudotensor (0.653%), and first tensor excitation (0.002%). These are the outputs of the v3 branch, not fitted composition targets.

## 4. Supplemental elastic kinetic diagnostics

Two older post-chemistry calculations were replayed and retained as separate diagnostics:

- The Apex 6.89 elastic Galerkin calculation uses a classical dilute six-species mixture and a common isotropic event-cross-section comparator. It preserves six number invariants, total energy and three momentum components (10 linear invariants); its collision-matrix quadrature difference is \(6.88\times10^{-15}\), and the recorded BDF/Radau comparisons are below \(9\times10^{-9}\). Its own source labels it a post-chemistry elastic diagnostic, not the R3 relic-abundance solver or a physical mixed-channel relativistic transfer calculation.
- The Apex 6.87 post-chemistry BGK response calculation has conservation residual \(1.62\times10^{-16}\), exact streaming anti-symmetry, ballistic integral error \(1.76\times10^{-10}\), and BDF/Radau differences below \(1.2\times10^{-8}\). It is a conditional Newtonian post-chemistry response diagnostic, not the source-selected relativistic transfer calculation.

These supplemental calculations are retained as checks on collision conservation and numerical transport, not substituted for the three main R3 abundance branches.

## 5. Branch control and integration into DQG 1.3

The Rev9 source-fed normalization \(\Omega_Dh^2=0.1149967320\) remains a separately recorded accepted baseline. The v1, v2 and v3 values are not rescaled, averaged, or silently substituted for that number. The latest v3 value is 4.9112% below the Rev9 comparison value. The v2-to-v3 relative difference is approximately 0.00322%.

The existing Rev9 R4 likelihoods and R5 halo / zoom / SPARC results remain attached to their original branch and are preserved unchanged. No new R4 likelihood or R5 simulation is claimed in this update. A future branch substitution would require a same-branch downstream rerun; this supplement does not perform one.

## 6. Reproducibility contents

The companion reproducibility archive contains:

- source-extracted R3 v1, v2 and v3 scripts with output paths redirected and A31 display labels normalized;
- all three NPZ phase-space arrays, chemical-history CSVs, relic-budget CSVs and JSON reports;
- supplemental Apex 6.89 / 6.87 kinetic scripts, matrix data, JSON outputs and run logs;
- the combined machine-readable execution summary and canonical A31/A44 registry;
- the three user-supplied R3 PDF source records, the Rev9 publication baseline, and this update note;
- SHA-256 checksums for the delivered files.

**Release statement:** This update records the successful replay and numerical audit of the three supplied R3 six-species execution branches and the supplemental elastic diagnostics. It preserves all established DQG 1.3 work and branch provenance without claiming that distinct abundance conventions are numerically identical.