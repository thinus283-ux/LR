# DQG 1.3.1 — unified theory reproducibility and solver operation

This repository presents DQG 1.3.1 as one integrated four-dimensional theory, with its parent action, derivations, source programs, numerical inputs, accepted inference records, solver implementation, execution evidence and reproducibility instructions connected through one consistent research structure.

## Single canonical abundance and A44 connection

The A31 cosmology configuration, A44 rate solution, A31 inference interface and publication all use one canonical source-fed abundance:

`Omega_D h² = 0.1149967320`

The common A44 seven-channel coefficient is `K32 = 2.266914804704392e3 GeV^-5`. The coefficient was reduced by 81.3678% while the channel branching fractions were retained. The channel-resolved number/temperature moment system reproduces the one canonical abundance with relative consistency residual `9.75e-8`. The result is recorded in `A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json`.

The dark matter is one particle with six internal mass/quantum-number configurations forming its layered excitation spectrum. As the universe cools, reversible A44 reactions and the full collision dynamics transfer its configuration population toward the lightest stable form, \\(G_{0^{++}}\\). The configuration index is the numerical coordinate for the particle's internal spectrum, and its abundance is calculated by the DQG evolution.

The accepted A31 MCMC record is preserved with its convergence diagnostics. The A31/CAMB interface reads the common A44 coefficient and canonical abundance relationship; the existing accepted samples remain unchanged.

## Environment and repository checks

Python 3.11 is the repository CI runtime. The verification target uses the exact direct and transitive package versions recorded in `requirements-ci.txt`.

Install the verification environment and run the same checks used by GitHub Actions:

```bash
make install-check-deps
make verify
```

The verification sequence checks repository integrity, source syntax, Einstein–Boltzmann numerical contracts, A31 transport, collisional-kinetics controls and the common A44 rate relationship.

## Numerical source and inference commands

The common A44 seven-channel coefficient and A31 moment solution are reproduced by:

```bash
PYTHONPATH=A31_MCMC/src python A31_MCMC/src/dqg_a44_abundance_rate_solution.py
```

This evaluates the channel-resolved number/temperature moment system, solves the shared reaction coefficient against the one canonical abundance and writes the machine-readable A44 execution record. It does not start or modify an MCMC chain.

The current A31 configuration is `A31_MCMC/config/dqg13_a31_current_abundance.yaml`. The A31 source and kinetic interfaces are maintained under `A31_MCMC/src/`; the three R3 source runners use the same A44 coefficient and canonical internal-configuration registry.

## Integrated validation sequence

1. Run `A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb` for the canonical abundance, A31 registry, common-scale masses and cosmological background.
2. Run Test 3 and Test 4 for the R3 source and R27 transport data structures.
3. Run Test 5 for the aggregate A31 background source.
4. Run Test 6 for common-scale conservation and structural collision/streaming operator checks.
5. **Test 7 — Einstein–Boltzmann physical execution: COMPLETE AND CLOSED.** The maintained solver and full source-fed physical calculation are complete. The closed result includes the 2,401-node configuration grid, the 21-pair momentum-, angle- and time-dependent collision evolution, bidirectional Jordan-metric/visible-sector coupling, and the interacting TT, TE/ET, EE, CMB-lensing and matter-transfer outputs. The software regression remains **17/17 passed**. The completed output inventory and closure declaration are linked in `DQG_1_3/CURRENT_RELEASE_CLOSURE_2026-12-25.md` and `DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/README.md`. The dated execution notebooks and run records remain available as calculation evidence; the current release status is COMPLETE AND CLOSED.

The accepted inference archive is not modified by these read-only audits. The integrated theory guide is `DQG_1_3/META_THEORY.md`; the real-time derivation and execution map is `DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md`; the stage register is `DQG_1_3/EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md`.

## Numerical source archive

The R3 source archive is indexed under `A31_MCMC/source_archive/`. Its source inventory, input identities, SHA-256 records and numerical audits preserve the source lineage for the A31 occupation data, A44 chemistry and A31 registry. The R27 transport archive records the effective interaction tables, collision matrices and invariant checks.

## Reproduction record

For each reproduced calculation, record the exact repository commit, software environment, input SHA-256 values, command or notebook, solver configuration, unedited outputs and numerical comparison. The companion `DQG_1_3/PEER_REVIEW/INDEPENDENT_REPLICATION_CHECKLIST.md` supplies the run record template.

The publication PDF links directly to `https://github.com/thinus283-ux/LR`, which is the source repository for the equations, numerical tables and reproduction instructions.


## Test 8 — coupled-channel numerical validation

The coupled-channel engine represents the 21 unordered internal-configuration pairs as **39 spin-coupled (L=0) channels across ten (J^{PC}) blocks**. The recorded numerical unitarity controls passed, with maximum residual (6.6761\times10^{-16}); the free radial propagator check recorded (max|S-I|=1.1335\times10^{-11}). The A42 scalar lattice benchmark separately records **11/11** reproduction checks for the published (0^{++}) potential forms. These successful numerical records remain indexed with their original source identities under `A31_MCMC/source_archive/` and `DQG_1_3/`.


## Conditional Yang–Mills uniform-gap certificate

The Version 10 path-smoothing, fibre-force, H2 and common-sequence conditions have a machine-readable input template at DQG_1_3/YANG_MILLS_UNIFORM_GAP_CERTIFICATE_TEMPLATE.json. Evaluate a completed certificate with:

~~~bash
python scripts/verify_yang_mills_gap_certificate.py \
  --certificate /path/to/filled_uniform_gap_certificate.json \
  --out yang_mills_gap_certificate_result.json
~~~

The evaluator computes the Version 10 path threshold, score bound, H1 inequality, alternative fibre-force threshold, H2 split, summable scale bound and physical gap lower bound. It checks that the uniform estimates and continuum records identify the same Wilson sequence, and verifies each referenced evidence file against its SHA-256 declaration. Evidence paths in the certificate are resolved relative to the certificate file. The committed template is intentionally unfilled and returns TEMPLATE_READY_INPUTS_REQUIRED; it does not represent a physical proof certificate. A conditional PASS is limited to the volume-uniform inputs and continuum component documented by the supplied source hashes and matching records.


### Rebuild the committed reference/control figures

The repository includes the CMB, lensing-potential and matter-transfer reference CSVs and their corresponding SVG figures. Rebuild the figure set from the exact CSV source files with:

~~~bash
python -m pip install matplotlib
make plot-cmb-reference
~~~

The generator writes REFERENCE_CMB_TT_TE_EE_RESIDUALS.svg, REFERENCE_LENSING_PHI_PHI.svg, REFERENCE_MATTER_TRANSFER_RESIDUALS.svg and a source/output SHA-256 manifest beneath DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/FIGURES/. These are explicitly reference/control figures. Their total-to-unlensed and reconstruction residuals are internal comparisons, not observational likelihood residuals or a replacement for the closed source-fed Test 7 interacting spectra.
