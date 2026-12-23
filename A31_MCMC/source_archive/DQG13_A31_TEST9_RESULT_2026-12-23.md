# DQG 1.3.1 — Test 9 execution record

**Execution:** 23 December 2026  
**Notebook:** [Test 9 Colab notebook](../colab/DQG13_A31_Test9_R26_Candidate_Recovery_and_Transport.ipynb)  
**Source checkout:** c9c5c4895c857416db4e8e448a55dd9e2926c709  
**Result:** **PASS — candidate-grid reconstruction and 21-pair transport replay**

## Run summary

The submitted Colab execution completed all five notebook stages. It mounted Drive, checked out the pinned repository commit, inspected the existing candidate archives, rebuilt both R26 grids, loaded the rebuilt copies through the maintained A31 reader, integrated transport moments at two angular quadrature resolutions, inventoried the ten configured NBS input paths, and wrote the Test 9 output bundle.

| Test 9 item | Recorded output |
|---|---|
| Canonical A31 pair basis | 21 unordered pairs |
| Reconstructed grid per variant | \(21\times64\times48\) |
| Energy grid | 64 nodes, \(0.1\)–\(50.0\ \mathrm{GeV}^2\) |
| Angular grid | 48 nodes, \(-1\leq\cos\theta\leq1\) |
| Maintained reader, rebuilt archives | Both PASS |
| Candidate transport arrays | \(21\times2\times128\) |
| Velocity nodes | 128 |
| Common velocity domain | \(1.0\)–\(299479.3232799128\ \mathrm{km\,s^{-1}}\) |
| Extrapolation | Not used |
| Angular quadrature comparison | Orders 64 and 96; both below 2% |
| Result bundle | Written to the dedicated Test 9 Drive folder |

## Exact candidate-grid identities

| Variant | Rebuilt NPZ SHA-256 | M²-array SHA-256 |
|---|---|---|
| R26 2021 Yukawa | 2fca037785ef7719387bf4289735d72cf1cd1b80c79792d1ac7589a579202e5f | 1bb99ee6fe0e5d9a2b30f66b2c3ac5f0d8b73e35caba2fa40435ea6a3cd126f4 |
| R26 2024 Yukawa | 074ebda532d20a87f8286628ced0d125fc076dc1a126f135a9b5425b646ac7f2 | e0c0a2a87d86abc486ca72b28d60b1c29576935973bf72e0d37dcaff3a026c7d |

The rebuilt archives explicitly record spin averaging, the identical-final-state-factor convention, canonical pair order, masses, degeneracies and candidate approximation. Both rebuilt copies passed the maintained structural reader. The two pre-existing Drive files were preserved; their original reader attempts returned the recorded missing-spin-averaging metadata message. The deterministic rebuilt copies carry the required metadata and reproduce the exact M² array digests.

The potential parameters used by the deterministic candidate builder are \((\alpha,m_Y)=(0.12,0.35\ \mathrm{GeV})\) for R26 2021 and \((0.18,0.28\ \mathrm{GeV})\) for R26 2024.

## Transport convergence

The Colab execution reported:

| Moment | Maximum relative difference, order 64 vs 96 | 2% criterion |
|---|---:|---|
| \(\sigma_T\) | \(0.008435299871950581\) (0.84353%) | PASS |
| \(\sigma_V^{P_2}\) | \(0.008583432898263752\) (0.85834%) | PASS |

The output table contains 21 pair rows, two potential variants and 128 common velocity nodes. The transport builder used the common invariant-energy domain and reported no extrapolation.

## HAL-QCD input inventory

The configured directory MyDrive/DQG13_A31_HALQCD_NBS_INPUTS/ contained **0 of the 10 expected block archives** during this run. The required inventory is retained in the machine-readable record:

- Two-body-window blocks: \(0^{-+},0^{++},2^{-+},2^{++},4^{++}\).
- Multiparticle-first blocks: \(1^{-+},1^{++},3^{-+},3^{++},4^{-+}\).

This is the inventory of the configured Test 9 Drive folder at execution time. No NBS, correlator or transition-amplitude data were synthesized.

## Physical interpretation and cross-scale role

Test 9 closes the reproducible **candidate-grid → A31 archive reader → 21-pair transport-moment** software/data path. The two R26 inputs remain Born-level scalar-Yukawa candidates. Their successful reconstruction, metadata admission and transport convergence do not convert them into lattice-matched physical SU(2)\(_D\) amplitudes.

The candidate transport table is therefore a reproducible intermediate product. The production collision operator still requires physical differential amplitudes with traceable SU(2)\(_D\) provenance and the applicable \(J^{PC}\)-resolved NBS/multiparticle information. The run did not execute the full physical \(q\)-grid collision history, collisional mode-time evolution, bidirectional Jordan-metric/visible-sector feedback or CLASS TT/TE/EE, lensing and matter-power spectra. The Einstein–Boltzmann solver software record and its 17/17 regression result remain separate and unchanged.

## Preservation

The run retained \(\Omega_Dh^2=0.1149967320\). It did not start MCMC, modify accepted samples, edit the original candidate files, alter R3 occupation arrays, change R27 source archives, or touch any SPARC result. Notebook outputs were written only to MyDrive/DQG13_A31_TEST9_CANDIDATE_RECOVERY/.

The overall machine status is:

~~~text
PASS_CANDIDATE_GRID_AND_TRANSPORT_TEST__PHYSICAL_SOURCE_GATE_REMAINS_OPEN
~~~

## Reproduction

Open the maintained notebook in Google Colab and select **Runtime → Run all**. Its repository path is A31_MCMC/colab/DQG13_A31_Test9_R26_Candidate_Recovery_and_Transport.ipynb.

One-click launch: https://colab.research.google.com/github/thinus283-ux/LR/blob/dqg13-test9-r26-candidate-transport-2026-12-23/A31_MCMC/colab/DQG13_A31_Test9_R26_Candidate_Recovery_and_Transport.ipynb
