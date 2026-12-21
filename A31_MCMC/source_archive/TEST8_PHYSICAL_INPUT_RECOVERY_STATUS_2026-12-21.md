# DQG 1.3.1 A31 Test 8 — physical-input recovery status

**Date:** 21 December 2026  
**Canonical abundance:** Omega_D h^2 = 0.1149967320

## Work completed in this recovery pass

- Corrected the NBS energy-domain contract: scattering levels must lie above the lowest two-body threshold in their block and below the first omitted three-body threshold. Closed channels remain as evanescent components; they do not need to be open.
- Added a deterministic, blockwise JPC threshold audit. Five blocks have a two-body-only on-shell window below W3 = 1.642048200504 GeV; five are multiparticle-first.
- Added a source-grounded 0++ + 0++ elastic anchor by re-solving the published 2024 SU(2) lattice-fitted Gaussian potential with the maintained radial S-matrix solver. The notebook saves the phase shift, S matrix, unitarity residual and cross-section table in JSON and NPZ form.
- Added automated regression tests for the channel-window classification, evanescent closed channels and the published scalar threshold cross-section.
- Kept the published scalar result separate from the 21-pair collision archive and ten-block NBS input interface.

## Blockwise energy-window audit

| JPC | Channels | Lowest two-body threshold (GeV) | Channels below W3 | Two-body-only window |
|---|---:|---:|---:|---|
| 0-+ | 4 | 1.418389 | 1 | Yes |
| 0++ | 8 | 1.094699 | 3 | Yes |
| 1-+ | 2 | 1.790141 | 0 | No |
| 1++ | 1 | 1.819528 | 0 | No |
| 2-+ | 6 | 1.563152 | 1 | Yes |
| 2++ | 9 | 1.321687 | 3 | Yes |
| 3-+ | 2 | 1.790141 | 0 | No |
| 3++ | 1 | 1.819528 | 0 | No |
| 4-+ | 2 | 1.790141 | 0 | No |
| 4++ | 4 | 1.548676 | 1 | Yes |

This is a kinematic threshold calculation. Three-body JPC selection rules and allowed partial waves have not yet been completed, so the fourteen pair thresholds above W3 are not automatically treated as allowed 2-to-3 transitions.

## Published scalar anchor

Source: Chu et al., Chinese Physics C 48 (2024) 083108, DOI 10.1088/1674-1137/ad4e24. The published Gaussian fit is Z1=12.46 +/- 0.35, Z2=-40.0 +/- 4.3, and m_g/Lambda_D=6.35. The notebook checks its near-threshold phase cross-section against 3.716 +/- 0.052 Lambda_D^-2.

The calculation re-solves the fitted potential; it does not reconstruct the original Euclidean NBS correlator. It supplies the G_0++ G_0++ elastic channel only and is not a ten-block NBS archive or a full 21-pair amplitude dataset. Fit-parameter uncertainties are recorded, not propagated in this anchor run.

## Physical inputs still required

The 21 December Test 7 record confirms that the two named R26 differential-amplitude archives were found in Drive, but their metadata identify Born-level scalar Yukawa constructions. They did not pass the lattice/nonperturbative physical-provenance gate and remain excluded from the production collision operator.

The Test 8 input directory previously contained none of the ten named JPC NBS NPZ files. For the present two-body-only solver, five eligible block archives remain required: 0-+, 0++, 2-+, 2++, and 4++. Each archive must include residue-normalised, multi-energy reduced-radial NBS functions, exact channel order, lattice spacing and volume, temporal extent, operator basis, correlated energy extraction, ensemble provenance, and a source-correlator SHA-256.

The other five blocks—1-+, 1++, 3-+, 3++, and 4-+—have no two-body-only on-shell window below W3. Their scattering calculation requires construction of the JPC-allowed multiparticle sectors and the corresponding two-to-three/three-to-two correlator and transition-amplitude information before a full unitary result can be formed.

## Preservation

The canonical abundance remains fixed at 0.1149967320. No MCMC was started; accepted chains and the original R3/R27 source archives were not modified.
