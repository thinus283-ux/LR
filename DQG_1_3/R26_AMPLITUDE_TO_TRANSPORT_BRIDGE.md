# DQG 1.3.1 — R26 differential-amplitude to 21-pair transport bridge

**Role:** mathematical and numerical interface chapter for the one DQG 1.3.1 theory.  
**Canonical abundance:** \(\Omega_Dh^2=0.1149967320\).  
**Numerical execution:** Test 9, 23 December 2026.

This chapter makes explicit the map between a pair-resolved differential-amplitude archive and the transport moments used by the A31 kinetic system. It records the completed candidate-level calculation, its normalisation conventions and its exact numerical checks. It supplements the parent-action, CTP/2PI, confinement, A44, Einstein–Boltzmann and halo derivations; it introduces no second dark sector, extra metric, independent abundance or new fundamental interaction.

## 1. The 21-pair amplitude field

Let the A31 registry contain six internal configurations with masses \(m_i\) and degeneracies \(g_i\), \(i=0,\ldots,5\). The unordered incoming-pair index is

\[
\mathcal P=\{(i,j):0\leq i\leq j\leq5\},\qquad |\mathcal P|=21.
\]

A self-pair and a mixed pair are entries in the same one-sector collision basis. Their pair order is fixed lexicographically,

\[
(0,0),(0,1),\ldots,(0,5),(1,1),\ldots,(5,5).
\]

For each potential variant \(\alpha\), the archived differential object is a nonnegative pair-resolved grid

\[
\mathcal A_{ij}^{(\alpha)}(s,\mu)
\equiv \overline{|\mathcal M_{ij}^{(\alpha)}(s,\mu)|^2},
\qquad \mu=\cos\theta.
\]

The overbar denotes the spin-averaged convention declared by the archive metadata. The array organisation used in Test 9 is

\[
\mathcal A^{(\alpha)}
\in\mathbb R_{\geq0}^{21\times64\times48},
\]

with 64 invariant-energy nodes and 48 angular-cosine nodes. The numerical source builder fixes the same six masses, degeneracies and canonical pair order for both named variants.

## 2. Reproducible R26 candidate construction

The deterministic candidate builder implements a screened scalar-Yukawa Born-type ansatz. For a pair \((i,j)\), it defines the momentum-transfer proxy

\[
q_{ij}^{\,2}(s,\mu)
=\frac{s-(m_i+m_j)^2}{2}(1-\mu),
\]

with the numerical floor \(q^2\mapsto\max(q^2,10^{-8})\), and evaluates

\[
\mathcal A_{ij,\mathrm{cand}}^{(\alpha)}(s,\mu)
=
\left[
\frac{4\pi\alpha_\alpha m_{Y,\alpha}}
{q_{ij}^{\,2}(s,\mu)+m_{Y,\alpha}^{\,2}}
\right]^2.
\]

The two encoded parameter sets are

\[
(\alpha_{2021},m_{Y,2021})=(0.12,0.35\ \mathrm{GeV}),
\qquad
(\alpha_{2024},m_{Y,2024})=(0.18,0.28\ \mathrm{GeV}).
\]

The grid is sampled on \(s\in[0.1,50.0]\ \mathrm{GeV}^2\) with 64 nodes and \(\mu\in[-1,1]\) with 48 nodes. The builder metadata records the spin average, that the identical-final-state factor is not already included, the canonical pair order, common masses and degeneracies, the potential parameters and the explicit Born-level scalar-Yukawa candidate classification.

The \(q^2\) floor keeps the generated array finite in cells below a pair's on-shell threshold. Such cells are archive values, not physical on-shell scattering points. The transport construction maps velocities to the invariant \(s_{ij}\), enforces the common measured domain and does not extrapolate beyond it. A finite below-threshold grid cell is not silently interpreted as an allowed collision.

The candidate builder is a deterministic reconstruction of the recorded scalar-Yukawa input formula. It is not a lattice extraction, a coupled-channel SU(2)\(_D\) solution or a substitute for a source-resolved physical amplitude.

## 3. Relativistic invariant-energy map

The transport kernel uses the invariant relative speed. With \(\beta=v_{\mathrm{rel}}/c\),

\[
\gamma_{\mathrm{rel}}=(1-\beta^2)^{-1/2},
\]

and the pair invariant is

\[
\boxed{
s_{ij}(v_{\mathrm{rel}})
=m_i^2+m_j^2+2m_im_j\gamma_{\mathrm{rel}}.
}
\]

At threshold \(v_{\mathrm{rel}}\to0\), \(s_{ij}\to(m_i+m_j)^2\). This is the kinematic map used to evaluate each pair's archive at the requested relative speed. It keeps the energy variable tied to the actual two-particle masses rather than assigning one common threshold to all 21 channels.

For two variants and all 21 pairs, the allowed transport interval is the intersection of the invariant-energy support of every relevant pair:

\[
\mathcal V_{\mathrm{common}}
=
\bigcap_{\alpha=1}^{2}
\bigcap_{(i,j)\in\mathcal P}
\left\{
v\in(0,c):
s_{ij}(v)\in
[s_{\min}^{(\alpha)},s_{\max}^{(\alpha)}]
\right\}.
\]

The transport builder samples only inside this intersection. It fails closed if a requested node lies outside the common domain. No endpoint holding or extrapolation is used.

## 4. Differential cross-section and angular transport moments

For the elastic differential archives consumed by the A31 reader, the differential cross-section is evaluated as

\[
\frac{d\sigma_{ij}}{d\Omega}
=
\eta_{ij}
\frac{\mathcal A_{ij}(s,\mu)}{64\pi^2s},
\]

where \(\eta_{ij}=1\) for a mixed pair. For an identical self-pair, \(\eta_{ii}=1/2\) when the archive explicitly declares that the identical-final-state factor has not already been included; otherwise the factor is not applied again. This convention prevents a duplicate symmetry factor.

The momentum-transfer moment is

\[
\boxed{
\sigma_{T,ij}(s)
=
2\pi\int_{-1}^{1}
(1-\mu)\,
\frac{d\sigma_{ij}}{d\Omega}\,d\mu.
}
\]

The Test 9 viscosity moment uses the Legendre-\(P_2\) weighting

\[
\boxed{
\sigma_{V,ij}^{(P_2)}(s)
=
2\pi\int_{-1}^{1}
\bigl[1-P_2(\mu)\bigr]\,
\frac{d\sigma_{ij}}{d\Omega}\,d\mu,
\qquad
P_2(\mu)=\frac{3\mu^2-1}{2}.
}
\]

Consequently,

\[
1-P_2(\mu)=\frac32(1-\mu^2).
\]

The \(P_2\)-weighted viscosity convention is therefore \(3/2\) times the alternative \((1-\mu^2)\)-weighted convention for the same differential cross-section. The convention is stated explicitly so tables from different normalisations can be converted without changing their underlying amplitudes. The Test 9 output field named \(\sigma_V\) uses the \(1-P_2\) convention.

The angular integrals are evaluated with Gauss–Legendre nodes and weights. For quadrature order \(N_\mu\),

\[
\sigma_{T,ij}^{(N_\mu)}
=
2\pi\sum_{r=1}^{N_\mu}
w_r(1-\mu_r)
\left.\frac{d\sigma_{ij}}{d\Omega}\right|_{\mu_r},
\]

\[
\sigma_{V,ij}^{(P_2,N_\mu)}
=
2\pi\sum_{r=1}^{N_\mu}
w_r[1-P_2(\mu_r)]
\left.\frac{d\sigma_{ij}}{d\Omega}\right|_{\mu_r}.
\]

For comparison with the effective A31 rate convention, each result is divided by the pair mean rest mass

\[
\bar m_{ij}=\frac{m_i+m_j}{2},
\]

and the natural-unit area and mass are converted to \(\mathrm{cm}^2/\mathrm g\). The resulting transport arrays are pair-resolved and retain their two potential labels.

## 5. Quadrature and transport-table closure

For 21 pairs, two potential variants and 128 velocity nodes, the stored arrays have shape

\[
\boxed{(N_{\mathrm{pair}},N_{\mathrm{variant}},N_v)=(21,2,128).}
\]

The angular integration is repeated at orders 64 and 96. The recorded comparison statistic for each moment \(X\) is

\[
\delta_X=
\max_{i\leq j,\,\alpha,\,k}
\frac{
|X_{ij,\alpha,k}^{(96)}-X_{ij,\alpha,k}^{(64)}|
}{
\max\!\left(
|X_{ij,\alpha,k}^{(96)}|,
|X_{ij,\alpha,k}^{(64)}|,
10^{-300}
\right)
}.
\]

The predeclared acceptance condition is \(\delta_X<0.02\) for both transport moments. Test 9 recorded:

| Quantity | Maximum relative difference | Result |
|---|---:|---|
| \(\sigma_T\), orders 64 vs 96 | 0.008435299871950581 (0.84353%) | **PASS** |
| \(\sigma_V^{(P_2)}\), orders 64 vs 96 | 0.008583432898263752 (0.85834%) | **PASS** |

The common 128-node velocity interval reported by Colab was

\[
1.0\leq v_{\mathrm{rel}}
\leq299479.3232799128\ \mathrm{km\,s^{-1}},
\]

and the output metadata records no extrapolation. The two moments therefore satisfy the notebook's declared angular-quadrature convergence rule over the complete saved candidate transport table.

## 6. Test 9 execution record

The Colab run used the pinned source commit

\[
\texttt{c9c5c4895c857416db4e8e448a55dd9e2926c709}.
\]

Both reconstructed candidates reproduced the independently recorded M² array identities:

| Variant | M² shape | M²-array SHA-256 |
|---|---|---|
| R26 2021 Yukawa | \((21,64,48)\) | \(\texttt{1bb99ee6fe0e5d9a2b30f66b2c3ac5f0d8b73e35caba2fa40435ea6a3cd126f4}\) |
| R26 2024 Yukawa | \((21,64,48)\) | \(\texttt{e0c0a2a87d86abc486ca72b28d60b1c29576935973bf72e0d37dcaff3a026c7d}\) |

Both rebuilt archives passed the maintained PhysicalAmplitudeArchive structural reader. The original Drive archives were not overwritten; their read attempts reported that the source metadata did not declare spin averaging, which the deterministic rebuilt copies supply explicitly.

The configured Drive directory MyDrive/DQG13_A31_HALQCD_NBS_INPUTS/ contained zero of the ten expected NBS block archives during this run. Five blocks have a two-body-only open window below the first omitted three-body threshold (\(0^{-+},0^{++},2^{-+},2^{++},4^{++}\)); five are multiparticle-first (\(1^{-+},1^{++},3^{-+},3^{++},4^{-+}\)). The exact filenames and presence flags are in the [machine-readable Test 9 result](../A31_MCMC/source_archive/DQG13_A31_TEST9_RESULT_2026-12-23.json).

The run produced a candidate-only 21-pair transport archive, JSON result, checksum manifest and ZIP bundle in MyDrive/DQG13_A31_TEST9_CANDIDATE_RECOVERY/. The notebook result string is:

\[
\texttt{PASS\_CANDIDATE\_GRID\_AND\_TRANSPORT\_TEST\_\_PHYSICAL\_SOURCE\_GATE\_REMAINS\_OPEN}.
\]

## 7. How the bridge enters the one kinetic theory

The transport table is an intermediate representation of angular information in the differential scattering archive. The 21-pair labels preserve the six-state collision bookkeeping. At the kinetic level, the same pair masses, degeneracies, distributions, thresholds and cross-section conventions enter the state-resolved Boltzmann collision terms. The collision moments then feed the six-state stress-energy moments; their sum enters the one Jordan-frame metric equation and the retarded metric-response/Einstein–Boltzmann hierarchy defined by the parent theory.

The table itself is not the full collision functional. A transport moment compresses angular information into a selected weighted integral; the full relativistic gain/loss operator requires the source-validated differential amplitudes and the corresponding distributions and transition channels. A candidate \(\sigma_T(v)\) or \(\sigma_V(v)\) must not be substituted for those missing angle-, energy- and channel-resolved physical objects. This separation preserves the exact mathematical role of the Test 9 result while making the transport interface reproducible.

## 8. Physical coupled-channel continuation

The Test 8 basis contains 39 spin-coupled \(L=0\) channels in ten \(J^{PC}\) blocks. The physical source path uses residue-normalised, energy-resolved NBS information to extract the relevant coupled-channel interaction and scattering data. The five two-body-window blocks require their corresponding two-body NBS matrices and source correlator metadata. The five multiparticle-first blocks additionally require the selection-rule-resolved multiparticle sectors and \(2\leftrightarrow3\), \(3\leftrightarrow2\) transition information.

The scalar \(0^{++}\) lattice anchor remains a benchmark for its own channel. It does not fill the other 20 incoming pair amplitudes or the multiparticle transition network. Once the complete traceable channel data are available, the same 21-pair basis and the same transport/moment definitions provide a consistent route into the already implemented collision and perturbation software.

## 9. Preservation and canonical identities

Test 9 retains the one canonical abundance,

\[
\Omega_Dh^2=0.1149967320.
\]

It does not restart or modify the accepted MCMC record; it does not rescale or rewrite R3 occupation arrays; it does not modify original R27 transport or matrix records; and it does not alter SPARC-175 results. The deterministic builder writes new candidates to the dedicated Test 9 output folder, leaving original Drive source files intact.

## 10. Reproduction and source map

- [Test 9 one-click Google Colab notebook](../A31_MCMC/colab/DQG13_A31_Test9_R26_Candidate_Recovery_and_Transport.ipynb)
- [Test 9 machine-readable execution record](../A31_MCMC/source_archive/DQG13_A31_TEST9_RESULT_2026-12-23.json)
- [Test 9 execution summary](../A31_MCMC/source_archive/DQG13_A31_TEST9_RESULT_2026-12-23.md)
- [Deterministic R26 candidate builder](../A31_MCMC/tools/rebuild_r26_yukawa_candidates.py)
- [Maintained amplitude reader and A31 source types](../A31_MCMC/src/dqg_a31_sources.py)
- [Maintained pair-transport integrator](../A31_MCMC/src/dqg_physical_transport.py)
- [Canonical six-state mass and degeneracy ledger](../A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json)
- [Test 8 coupled-channel result](../A31_MCMC/source_archive/DQG13_A31_COUPLED_CHANNEL_TEST8_RESULT_2026-12-21.json)

The derivation and the recorded candidate transport result form one additional, reproducible bridge within DQG 1.3.1. They do not modify the parent action, the A44 coefficient, the canonical abundance or any previously accepted numerical record.
