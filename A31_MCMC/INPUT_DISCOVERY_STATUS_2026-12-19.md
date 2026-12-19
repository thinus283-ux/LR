# A31 input discovery status — 19 December 2026

This note records findings from the 99-page Google Drive production-input audit PDF and defines the single abundance convention for the DQG 1.3 A31 test.

## Canonical DQG abundance

The single canonical dark-sector abundance used throughout DQG 1.3 is:

`Omega_D h^2 = 0.1149967320`

This is the designated DQG abundance for the A31 MCMC configuration. DQG 1.3 is to use this one value consistently; no separate abundance is to be introduced as a competing framework value.

The values stored in individual NPZ files below are retained as provenance records of those saved six-species array products. They are not alternate canonical DQG abundance choices and must not replace the designated value in the A31 configuration.

## Six-species distribution records

| Saved distribution record | Grid shape | Stored per-file species-sum record |
|---|---:|---:|
| `DQG13_R3_Boltzmann_Production/DQG13_R3_A31_six_species_f_q_a.npz` | `(419, 6, 2400)` | 0.107961113496 |
| `DQG13_R3_IndependentEntropy_v2/DQG13_R3_v2_six_species_f_q_a.npz` | `(459, 6, 2401)` | 0.109345523630 |
| `DQG13_R3_MomentumProjected_v3/DQG13_R3_v3_moment_projected_f_q_a.npz` | `(2099, 6, 1201)` | 0.109349104050 |

All three records specify the six-species mass vector
`[0.5000148, 0.810127126, 0.70737349, 0.795712524, 0.927956586, 0.954802131]` GeV
and degeneracies `[1, 1, 5, 1, 5, 5]`.

The R3-v2 metadata contains a field named `Rev9_abundance_is_comparison_only` with value 0.114996732. That is a metadata field label in the saved NPZ. It does not change the project decision above: the canonical DQG abundance for this A31 test is 0.1149967320. Preserve the original metadata as provenance; do not turn it into a second abundance convention.

The momentum-projected v3 metadata records its specific A44 moment-projected construction, including that its saved source does not include an elastic operator or momentum-dependent CTP source spectrum.

## Cobaya YAML findings

The `DQG13_R4_A31_FIXED_MEAN_RUNS/20261212_164059_UTC` YAML set is a CAMB plus Planck/PR4/BAO/PantheonPlus likelihood configuration. Its fixed `omch2` value is 0.1088852251. It does not declare the DQG six-species theory component.

The R27 fixed-cosmology YAML likewise uses CAMB and sets `omch2: 0.1088852251`; it does not declare `dqg_six_species.DQGGlueballSixSpecies`.

The existing `DQG_R4/chains/dqg_r4_6species_checkpointed.input.yaml` and `.updated.yaml` declare `dqg_six_species.DQGGlueballSixSpecies`. They expose `omega_D_kin` as a sampled parameter and declare `m0_over_LambdaD: 6.35` and `LambdaD_GeV: 3.0e13`. This is the relevant existing six-species Cobaya interface to inspect for the A31 implementation. The new A31 YAML must use the canonical fixed abundance `0.1149967320`, rather than sampling a second dark-abundance parameter.

## Theory module discovery

The audit inspected 90 Python files in its configured search directories and reported 34 keyword matches. The matching previews include third-party CAMB and Planck PR4 likelihood code. The audit did not establish the location or full source of the project-specific `dqg_six_species.py` module.

The original module search roots did not include the full `DQG_R4` and `DQG_APEX_R4_MCMC` trees. The next recovery pass must search those locations and archived source bundles for the exact class implementation and its dependent source files.

## Existing inference records preserved

The audit found existing checkpoint and chain files under `DQG_R4/chains` and `DQG_APEX_R4_MCMC`. They remain unchanged. The new A31 test must use a distinct output prefix and directory.

## Required A31 implementation

1. Recover and inspect the exact `dqg_six_species.DQGGlueballSixSpecies` Python source, including imports and dependencies.
2. Connect the selected six-species phase-space arrays to that implementation while using the one canonical DQG abundance `0.1149967320` throughout the A31 inference.
3. Preserve the array values and record their SHA-256 checksums, grid definitions, species registry, mass vector and degeneracies.
4. Construct a new fixed-abundance Cobaya YAML using the recovered theory component, the required likelihood set and the canonical abundance. Do not independently sample the abundance.
5. Run a deterministic preflight that imports the module, loads the exact NPZ, evaluates the reference cosmology and likelihood, and confirms the new output location is unique.
6. Launch the four-chain A31 MCMC with the agreed convergence threshold, keeping accepted prior chains untouched.

No production module or YAML is represented by a placeholder. The exact executable source and production configuration will be committed once recovered and connected to the selected phase-space arrays.
