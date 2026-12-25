# DQG 1.3.1 — A31 coupled-channel scattering programme

## Purpose

This calculation resolves the excited glueball reaction channels of one confined pure \(SU(2)_D\) dark-matter sector into symmetry-allowed two-body scattering channels and solves the coupled-channel interaction within each conserved \(J^{PC}\) block. The single stable dark-matter relic particle is G_0++; the other registered levels supply early-universe reaction/scattering channels rather than additional relic particles. This is the next numerical stage between the current 21-pair transport-moment archive and the physical channel-resolved collision operator.

The canonical state/configuration labels, common-scale masses, intrinsic spins, parities and charge-conjugations are read from the A31 registry in \`dqg_coupled_channels.py\`. The registered glueball levels share one common gauge-sector origin and one total cosmological abundance, which remains

\[
\Omega_D h^2=0.1149967320.
\]

The coupled-channel calculation does not start or modify MCMC and does not alter the R3 or R27 source archives.

## 1. Symmetry-resolved basis

For the registered glueball levels

\[
(G_{0^{++}},G_{0^{++}}^*,T_{2^{++}},P_{0^{-+}},
 U_{2^{-+}},T_{2^{++}}^*)
\]

the registered spins are \((0,0,2,0,2,2)\), intrinsic parities are \((+,+,+,-,-,+)\), and all have \(C=+\).

The 21 unordered incoming reaction-channel pairs are not 21 independent scalar amplitudes, 21 dark-matter relic particles, or 21 free interaction models. Each pair can contribute to one or more spin-coupled partial-wave states. In the initial \(L=0\) basis, \(J=S\); identical integer-spin bosons obey the symmetric exchange condition

\[
(-1)^{L+S}=+1.
\]

Applying these rules gives **39 spin-coupled channels in 10 independent \(J^{PC}\) blocks**, with every one of the 21 configuration-pair channels represented. Transitions between channels are allowed only inside a common conserved-symmetry block.

This is the complete \(L=0\) basis for the registered A31 glueball scattering channels. Higher orbital angular momenta and tensor-induced \(L\)-mixing are an explicit subsequent extension.

## 2.1 Multiparticle threshold audit

The lightest registered two-body state is the ground-state (0^{++}) glueball with mass (m_0=0.547349400168) GeV. The conservative three-ground-state threshold is therefore

[
W_{3G}=3m_0=1.642048200504 mathrm{GeV}.
]

Comparing all 21 pair thresholds with this value gives **7 pairs below** and **14 pairs at or above** the three-particle threshold. This is a conservative kinematic screen: the actual allowed three-body final states must still be resolved from conserved JPC and their partial waves.

### 2.2 Blockwise two-body energy windows

Applying the same threshold to each of the ten JPC blocks gives five blocks with at least one open two-body channel below W3 and five blocks with no two-body on-shell window before that boundary.

| JPC block | Channels | Lowest two-body threshold (GeV) | Channels below W3 | Two-body window |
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

The five elastic-window blocks are 0-+, 0++, 2-+, 2++, and 4++. The five multiparticle-first blocks are 1-+, 1++, 3-+, 3++, and 4-+. This classification says only whether a two-body channel is kinematically on shell below the first omitted three-body threshold. It does not assume that every pair above the threshold has an allowed 2-to-3 transition; those channels are determined by a separate blockwise selection-rule calculation.

The current radial solver enforces the two-body energy ceiling and refuses to report a two-body-only result above it. Closed two-body channels can still be retained below this ceiling through their evanescent radial components. This is why the NBS energy window is defined below the first omitted three-body threshold, not above every two-body threshold.

For the 14 affected incoming pairs, the complete programme must add the appropriate three-particle continuum channels and their physical (2\leftrightarrow3) amplitudes. The A44 common abundance-rate record is not a substitute for those differential, state-resolved amplitudes.

## 2. Coupled-channel scattering matrix

Within each block the input reactance matrix \(K(W)\) is real and symmetric below unaccounted inelastic thresholds. The scattering matrix is obtained with the Cayley transform

\[
S(W)=[I+iK(W)][I-iK(W)]^{-1}.
\]

This construction makes unitarity an explicit numerical invariant:

\[
S^\dagger S=I.
\]

The implementation retains closed channels in the coupled radial propagation and eliminates them using their decaying asymptotic boundary condition. Their virtual contributions therefore affect the open-channel scattering matrix even below their own thresholds.

## 3. Lattice input and HAL-QCD extraction

The physical input is a set of residue-normalised coupled-channel Nambu–Bethe–Salpeter (NBS) wavefunctions, obtained from gauge-invariant SU(2)D correlation functions. One archive is supplied for each \(J^{PC}\) block.

For the leading-order local derivative expansion, the reduced-radial NBS functions satisfy

\[
(E_n-\Delta_a-H_{0,a})u_{a n}(r)
=\sum_b V^{(0)}_{ab}(r)u_{b n}(r),
\qquad
H_{0,a}=-\frac{1}{2\mu_a}\frac{d^2}{dr^2}.
\]

At each radius the code obtains the common, energy-independent matrix \(V^{(0)}(r)\) from an overdetermined least-squares fit across the supplied energy levels. It records fit residuals, pre-symmetrisation matrix asymmetry and basis conditioning, then enforces the Hermitian potential convention by symmetric projection.

The extracted matrix is the leading term of the HAL-QCD derivative expansion. It is not identified with the exact nonlocal interaction. Its physical use requires stability under changes in energy window, operator basis, lattice spacing and volume, plus estimates of higher derivative terms.

The coupled radial equation is then propagated with DOP853. Open channels are matched to free Riccati–Bessel solutions; closed channels are matched to their decaying asymptotic solutions. The resulting real symmetric open-channel reactance matrix is converted into \(S\).

Method references:
- Glueball scattering in SU(2) Yang–Mills theory using NBS/HAL-QCD: [Phys. Rev. D 102, 054507 (2020)](https://doi.org/10.1103/PhysRevD.102.054507).
- Coupled-channel HAL-QCD method and NBS wavefunctions: [Phys. Rev. D 109, 074506 (2024)](https://doi.org/10.1103/PhysRevD.109.074506).
- SU(2) dark-glueball potential comparison used for the existing \(0^{++}\) anchor: [Chinese Physics C 48 (2024) 083108](https://doi.org/10.1088/1674-1137/ad4e24).

## 3.1 Published ground-state scalar lattice anchor

The Test 8 notebook now re-solves the published SU(2) lattice-fitted Gaussian potential for the single G_0++ + G_0++ elastic channel using the maintained radial S-matrix engine. The fit is

V_G(r) = Z1 Lambda_D exp[-(m_g r)^2/8] + Z2 Lambda_D exp[-(m_g r)^2/2],
with (Z1,Z2)=(12.46,-40.0) and m_g/Lambda_D=6.35.

Chu et al. report fit statistical errors 0.35 and 4.3 for Z1 and Z2, respectively. The notebook checks the near-threshold phase cross-section against the published 3.716 +/- 0.052 Lambda_D^-2 result and verifies S-matrix unitarity over 1–17,500 km/s.

This is a source-grounded one-channel scattering anchor derived from the published lattice NBS fit. The raw Euclidean correlators and residue-normalised multi-energy NBS functions are not supplied by the fit table/figure, so this calculation does not pass the ten-block raw-NBS archive gate and does not fill mixed or excited-state matrix elements.

Reference: Chu et al., Chinese Physics C 48 (2024) 083108, DOI 10.1088/1674-1137/ad4e24.

## 4. Drive input contract

The Colab notebook creates:

\`MyDrive/DQG13_A31_HALQCD_NBS_INPUTS/\`

It writes the exact block and channel ordering to:

\`DQG13_A31_COUPLED_CHANNEL_OUTPUTS/DQG13_A31_HALQCD_INPUT_SPECIFICATION.json\`

Each block file is named \`DQG13_A31_HALQCD_NBS_J{J}_P{p|m}_C{p|m}.npz\` and contains:

| Array | Required shape | Meaning |
|---|---|---|
| \`r_fm\` | \`(n_r,)\` | Increasing radial grid beginning at zero |
| \`cm_energies_GeV\` | \`(n_energy,)\` | Increasing centre-of-mass energy levels |
| \`reduced_radial_nbs_wavefunctions\` | \`(n_energy, n_channel, n_r)\` | Residue-normalised reduced-radial NBS functions |
| \`metadata_json\` | scalar JSON string | Source, lattice and channel-order declarations |

At least \(n_{\rm channel}+1\) linearly independent energy levels are required by the current overdetermined extraction. For a block with a two-body-only open window, supplied NBS levels must lie above the lowest two-body threshold in the block and below the first omitted three-body threshold. They do not need to exceed every channel threshold: closed channels remain in the basis as evanescent components. At least n_channel+1 increasing, linearly independent energy levels are required by the current overdetermined extraction. The metadata must declare:

- \`input_kind = A31_HALQCD_REDUCED_RADIAL_NBS\`;
- \`normalisation_status = SINGLE_PARTICLE_RESIDUES_REMOVED\`;
- exact \`channel_labels\` in the order printed in the input specification;
- lattice spacing, spatial extent and temporal extent;
- operator basis and energy-extraction record;
- source-correlator SHA-256 and ensemble provenance.

A transport table, a synthetic matrix or a filename match is not accepted as a lattice NBS input.

## 5. Colab execution

Run:

\`A31_MCMC/colab/DQG13_A31_Test_8_Coupled_Channel_Preflight.ipynb\`

using **Runtime → Run all**.

The notebook:
1. constructs and writes the 39-channel / 10-block manifest;
2. checks all 21 unordered pair combinations;
3. runs a deterministic synthetic \(S\)-matrix unitarity control in every block;
4. runs the free coupled-radial control, which must return \(S=I\);
5. writes the exact lattice/NBS input contract to Drive;
6. solves any correctly formatted, residue-normalised NBS block archive it finds;
7. records solved and missing blocks in a machine-readable JSON report.

Synthetic controls test numerical implementation only. They are never written as physical amplitudes and cannot pass the physical-input gate.

## 6. Connection to the collision operator

The current A31 physical-amplitude reader accepts pair-resolved spin-averaged differential \(|\mathcal M_{ij}|^2\) blocks. A coupled-channel result contains more information: transitions between distinct two-body channels and their complex phases.

The next interface step after lattice matching is therefore to project the block \(S\)-matrices onto the spin-resolved transition amplitudes, perform the correct initial-state spin averages and identical-particle factors once, and then construct:

- all 21 elastic incoming configuration-pair transport channels;
- symmetry-allowed inelastic two-body transitions;
- differential, transfer and viscosity cross-sections;
- configuration-resolved collision terms (using the established state-indexed implementation) with detailed balance and exact total energy-momentum conservation.

This projection must be completed before the coupled-channel outputs can be treated as production inputs to the cosmological collision hierarchy.

## 7. Scope and closure sequence

The current implementation closes the **basis construction and numerical scattering engine preflight**, not the external lattice calculation. Full physical closure proceeds in this order:

1. provide the five block-resolved NBS archives with a two-body-only open window;
2. resolve JPC-allowed three-body channels for the five multiparticle-first blocks, then provide their correlator and transition-amplitude inputs;
3. check energy-independent potential extraction and its stability;
3. extend the \(L=0\) calculation to required higher partial waves and tensor-induced mixing;
5. validate the infinite-volume scattering solution against finite-volume energy levels where available;
6. project the full spin-resolved \(S\)-matrices into differential transition amplitudes;
7. validate collision invariants, detailed balance, and velocity-domain convergence;
8. connect the full configuration-pair collision hierarchy to the Jordan-frame metric source and complete mode-time evolution.

The existing ground-state \(0^{++}+0^{++}\) lattice result is retained as a physical anchor for that one channel. It does not determine the mixed or excited-state interactions. No values are invented for those matrix elements.
