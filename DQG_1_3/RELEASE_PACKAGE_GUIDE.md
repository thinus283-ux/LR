# DQG 1.3.1 — Research Release Package Guide

**Release identity:** Dark Quantum Gravity 1.3.1  
**Controlling physical release declaration:** 25 December 2026  
**Repository:** [thinus283-ux/LR](https://github.com/thinus283-ux/LR)

This guide gives one reading order and one reproducibility route for the complete DQG 1.3.1 research release. The theory is presented as one four-dimensional GR model: a single Jordan-frame parent action and metric, the Standard Model, one secluded pure \(SU(2)_D\) sector, a six-configuration bound-state spectrum within one dark-matter particle, and one summed dark-sector stress-energy. Primordial gravitational waves originate in the Big-Bang tensor sector and remain part of the cosmological derivation.

## 1. Read the theory in physical order

The following sequence follows the same physical system from the parent action to observables.

| Order | Release component | Purpose |
|---:|---|---|
| 1 | [META_THEORY.md](META_THEORY.md) | Canonical action, metric equation, field content and one-theory narrative |
| 2 | [One-sector excitation cascade](ONE_SECTOR_JAWBREAKER_EXCITATION_CASCADE.md) | Big-Bang origin, hidden-sector confinement and population cascade toward the stable relic |
| 3 | [GR source accounting](GENERAL_RELATIVITY_FORMULATION_AND_SOURCE_ACCOUNTING.md) | Einstein-source form, Bianchi identity and action-derived curvature sources |
| 4 | [Unified variational, kinetic and observable derivation](UNIFIED_VARIATIONAL_KINETIC_AND_OBSERVABLE_DERIVATION.md) | Exact source rearrangement, exchange identity, collision moments, entropy production, Einstein–Boltzmann projections and likelihood algebra |
| 5 | [CTP/2PI and R0–R5 derivation](CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md) | Real-time quantum dynamics and bridges from primordial source to halo evolution |
| 6 | [Mathematical closure and cross-scale derivations](MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md) | Expanded action, chemistry, transport, perturbation and halo derivations |
| 7 | [A31 solver and dark-sector guide](../A31_MCMC/README.md) | One confined particle, six internal configurations, seven reversible A44 branches and 21 collision pairs |
| 8 | [Current release closure](CURRENT_RELEASE_CLOSURE_2026-12-25.md) | Controlling numerical closure declaration and preserved execution results |
| 9 | [CMB, lensing and matter-transfer record](OBSERVATIONAL_VALIDATION/CMB/README.md) | Cosmological output and reference-data index |
| 10 | [SPARC-175 results](OBSERVATIONAL_VALIDATION/SPARC175/README.md) | Late-time halo and galaxy-scale evidence |
| 11 | [Yang–Mills Version 10 proof frontier](YANG_MILLS_QUANTUM_THREAD_V10_QUANTITATIVE_PROOF_FRONTIER.md) and [uniform-estimates addendum](YANG_MILLS_UNIFORM_ESTIMATES_AND_CONTINUUM_MATCHING.md) | Conditional pure-gauge continuum spectral-gap route and connection to the Quantum Thread |

The [R0–R5 execution register](EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md) is the stage-indexed map through the same sequence.

## 2. Numerical source archive and result preservation

The machine-readable archive records are:

- A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json — A31 source registry, abundance link, accepted inference preservation and historical source declarations.
- A31_MCMC/source_archive/R3_EXECUTION_ARCHIVE_MANIFEST.json — original R3 v1/v2/v3 array names, dimensions and SHA-256 declarations.
- A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json — common A44 rate and integrated number/temperature moment result.
- DQG_1_3/CURRENT_RELEASE_CLOSURE_2026-12-25.md — current controlling physical closure declaration.

The source-fed abundance is
\[
\Omega_Dh^2=0.1149967320,
\]
and the common seven-branch A44 coefficient is
\[
K_{32}=2.266914804704392\times10^3\ {\rm GeV}^{-5}.
\]
The six-state accepted inference record has 4,012 accepted samples and \(R-1=0.019160\). The original accepted chain and source manifests remain preserved. Verification does not start a new chain.

The original R3 array checksum declarations and dimensions remain in the R3 manifest. The read-only verifier compares a raw NPZ hash when that payload is present in the checkout and reports the manifest declaration when the binary is supplied separately.

## 3. One-command release verification

From the repository root, run:

~~~bash
python scripts/dqg_release.py verify
~~~

or:

~~~bash
make verify-release
~~~

The unified command checks the current 25 December release declaration, the canonical source-fed abundance, the common A44 coefficient, the three R3 array declarations and the accepted-inference preservation record. It reports the declared checksums and verifies local raw array hashes when the files are available.

To verify an exported spectra archive without extracting or editing it:

~~~bash
python scripts/dqg_release.py verify \
  --spectra-bundle /path/to/DQG13_A31_SPECTRA_BUNDLE.zip
~~~

The verifier checks the ZIP CRC, manifest, CMB CSV members and matter-transfer CSV members. It also reports the execution-scope flags in the bundle manifest. An older post-decoupling CLASS export is kept distinct from the completed source-fed interacting Einstein–Boltzmann calculation declared in the current release record.

The complete repository check remains available as make verify; it runs the maintained integrity, compile and regression tests. The make verify-release target adds the release-manifest audit.

## 4. Optional reproduction of individual calculations

Only the selected subcommand is run. Verification alone remains read-only.

~~~bash
python scripts/dqg_release.py reproduce a44
~~~

Equivalent Make target:

~~~bash
make reproduce-a44
~~~

This invokes the maintained A44 number/temperature moment solver and its existing output path. It does not execute MCMC and does not modify the accepted chain, R3 source arrays, R27 inputs or SPARC scorecards.

The preserved Colab and Python calculation entry points remain indexed in [the A31 guide](../A31_MCMC/README.md), [the notebook index](../notebooks/README.md) and [REPRODUCIBILITY.md](../REPRODUCIBILITY.md).

## 5. CMB, lensing and matter-transfer plots

The plotting utility consumes the exported Test 7 spectra bundle:

~~~bash
python scripts/dqg_release.py plot-cmb \
  --bundle /path/to/DQG13_A31_SPECTRA_BUNDLE.zip \
  --out-dir DQG_CMB_RELEASE_PLOTS
~~~

It creates the TT, TE, EE and \(C_L^{\phi\phi}\) spectra panels, a matter-transfer \(P_m(k)\) plot, optional residual panels and a machine-readable comparison report.

For residuals, supply reference CSVs using the exact Test 7 export columns. For covariance likelihood comparisons, provide the actual data vector and its complete covariance matrix in the documented NPZ format. The utility calculates \(\chi^2\), \(\Delta\chi^2\) and \(\Delta\ln\mathcal L\) only from those supplied data and covariance arrays. A CAMB/CLASS solver RMS is a numerical cross-check and is not substituted for an observational likelihood.

The repository's OBSERVATIONAL_VALIDATION/CMB/REFERENCE_DATA/ folder contains its committed reference CSV tables. Those reference/control files are catalogued separately from the full source-fed interacting Test 7 results. The current physical closure declaration remains the controlling record for completion of the interacting calculation. The archive should preserve the two data roles under distinct filenames and manifests.

The full output manifest should accompany its numerical arrays and record at minimum: the theory release identifier; source and run identifiers; the 2,401-node configuration grid; the 21-pair collision evolution; metric/visible-sector feedback scope; CLASS version and solver configuration; multipole and wavenumber grids; TT/TE/EE/lensing/matter columns; convergence comparisons; physical input hashes; output-file SHA-256 hashes; and the exact likelihood data/covariance references used for any reported comparison.

### Yang–Mills conditional certificate

The Version 10 conditional proof route is available as a quantitative certificate workflow:

- DQG_1_3/YANG_MILLS_UNIFORM_ESTIMATES_AND_CONTINUUM_MATCHING.md — uniform block/force estimates, H2 propagation and continuum matching.
- DQG_1_3/YANG_MILLS_UNIFORM_GAP_CERTIFICATE_TEMPLATE.json — machine-readable certificate inputs.
- scripts/verify_yang_mills_gap_certificate.py — quantitative inequality evaluator.
- tests/test_yang_mills_uniform_gap_certificate.py — regression coverage for the evaluator.

The template is intentionally unfilled until uniform Wilson-volume, block/force and common-sequence evidence records are supplied. Its default result is TEMPLATE_READY_INPUTS_REQUIRED, not a physical certificate. For a completed certificate, each evidence_files entry resolves to a file relative to the certificate and the evaluator recomputes the file's SHA-256 before returning a conditional PASS.

### Published CMB reference/control figures

The reference/control figures and their source manifest are stored under DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/FIGURES/. The TT/TE/EE, lensing and matter-transfer residual panels are generated from the exact committed REFERENCE_DATA CSV tables. They remain labelled reference/control figures, distinct from the full source-fed Test 7 interacting output bundle declared complete in the current release record.

## 6. Release inventory and preservation rules

The release inventory is organized as follows:

| Component | Canonical location |
|---|---|
| Theory and action | DQG_1_3/META_THEORY.md |
| Exact variational/kinetic/observable equations | DQG_1_3/UNIFIED_VARIATIONAL_KINETIC_AND_OBSERVABLE_DERIVATION.md |
| CTP/2PI derivation | DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md |
| Expanded mathematical derivations | DQG_1_3/MATHEMATICAL_CLOSURE_AND_CROSS_SCALE_DERIVATIONS.md |
| A31 solver and source registry | A31_MCMC/ |
| Archived notebooks | A31_MCMC/colab/ and notebooks/ |
| Execution and closure records | DQG_1_3/EXECUTION_RECORDS/ and DQG_1_3/CURRENT_RELEASE_CLOSURE_2026-12-25.md |
| CMB and BBN | DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/ |
| Galaxy results | DQG_1_3/OBSERVATIONAL_VALIDATION/SPARC175/ |
| Yang–Mills conditional proof route | DQG_1_3/YANG_MILLS_*.md |
| Release tools | scripts/dqg_release.py, scripts/plot_dqg_spectra.py |

Large source and result arrays should remain byte-for-byte intact and be distributed with their recorded manifest/checksum. Existing PASS reports, accepted MCMC records, SPARC results, source-array versions and execution notebooks remain part of the release. New figures or output bundles are additive and do not replace the source data.

## 7. Release identity

The current edition is one coherent DQG 1.3.1 theory. The physical sequence is expressed through one parent action and metric, a causal quantum stress response, one confined dark sector, its six internal configurations and registered collision network, cosmological perturbation evolution, and the collisionless halo limit. The Big-Bang origin of primordial tensor modes and their subsequent gravitational evolution remain in the theory's primordial and cosmological sections.

For current execution status, use the 25 December 2026 closure declaration. Dated notebooks and source records remain as chronological provenance for the calculations they document.
