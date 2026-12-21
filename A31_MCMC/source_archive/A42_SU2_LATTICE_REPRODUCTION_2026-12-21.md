# A42 — SU(2) published-lattice elastic benchmark

**Archived validation:** 11/11 checks passed.  
**Source:** Yamanaka, Iida, Nakamura and Wakayama, *Phys. Rev. D* 102, 054507 (2020), DOI 10.1103/PhysRevD.102.054507.  
**Scope:** independent numerical reproduction of the published (0^{++}) HAL-QCD fit potentials; no new gauge configurations or NBS extraction were generated.

| Published fit form | Reproduced cross section | Published fit band | Result |
|---|---:|---:|---|
| Yukawa | (3.7195503343954757\,\Lambda^{-2}) | (2.5	ext{--}4.7\,\Lambda^{-2}) | Pass |
| Two-Gaussian | (17.976185287055028\,\Lambda^{-2}) | (14	ext{--}51\,\Lambda^{-2}) | Pass |

The two-Gaussian (x_{\max}) refinement difference is (1.7318707762599704\times10^{-12}). The trace-anomaly cubic-pole normalization gives (g_3/\Lambda=184.23587365849403), about 3.03% below the cited (A\simeq190\Lambda) value. The report distinguishes the Yukawa result near 3.72 from the two-Gaussian result near 17.98; they are not interchangeable.

The reproduction is a scalar elastic anchor. It does not supply mixed-channel differential amplitudes for all 21 A31 pairs, the coupled two-/three-glueball spectrum, a physical (2\leftrightarrow3) kernel or a five-point LSZ extraction. The contact quartic matching remains separately identified in the source report.

The reproducible benchmark source is maintained at `A31_MCMC/source_archive/A42_SU2_Lattice_2026-12-21/A42_SU2_Lattice_Reproduction.py`. It regenerates the full validation JSON, 11-check test register and CSV benchmark; the repository CI reruns all 11 checks. The original uploaded ZIP's SHA-256 remains in the upload manifest, while its executable source and result scope are represented by the checked-in reproduction and evidence records.
