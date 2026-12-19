# A31 input discovery status — 19 December 2026

This note records the findings from the 99-page Google Drive production-input audit PDF. It is an input-discovery record, not an MCMC result.

## Six-species distribution files found

| File | Grid shape | Stored \(\sum_i\Omega_i h^2\) |
|---|---:|---:|
| `DQG13_R3_Boltzmann_Production/DQG13_R3_A31_six_species_f_q_a.npz` | `(419, 6, 2400)` | 0.107961113496 |
| `DQG13_R3_IndependentEntropy_v2/DQG13_R3_v2_six_species_f_q_a.npz` | `(459, 6, 2401)` | 0.109345523630 |
| `DQG13_R3_MomentumProjected_v3/DQG13_R3_v3_moment_projected_f_q_a.npz` | `(2099, 6, 1201)` | 0.109349104050 |

All three records report the six-species mass vector
`[0.5000148, 0.810127126, 0.70737349, 0.795712524, 0.927956586, 0.954802131]` GeV
and degeneracies `[1, 1, 5, 1, 5, 5]`.

The R3-v2 metadata explicitly records `Rev9_abundance_is_comparison_only: 0.114996732`; its physical stored species sum is 0.109345523630. The three inspected distribution files therefore do not provide a physical stored abundance of 0.1149967320. Their occupation arrays must not be silently rescaled to force that value.

The momentum-projected v3 metadata states that its elastic operator and momentum-dependent CTP source are not included; its inelastic operator is an A44 moment-projected effective closure.

## Cobaya YAML findings

The `DQG13_R4_A31_FIXED_MEAN_RUNS/20261212_164059_UTC` YAML set is a CAMB plus Planck/PR4/BAO/PantheonPlus likelihood configuration. Its fixed `omch2` value is 0.1088852251. It does not declare the DQG six-species theory component.

The R27 fixed-cosmology YAML likewise uses CAMB and sets `omch2: 0.1088852251`; it does not declare `dqg_six_species.DQGGlueballSixSpecies`.

The existing `DQG_R4/chains/dqg_r4_6species_checkpointed.input.yaml` and `.updated.yaml` do declare `dqg_six_species.DQGGlueballSixSpecies`. They expose `omega_D_kin` as a sampled parameter and declare `m0_over_LambdaD: 6.35` and `LambdaD_GeV: 3.0e13`. This is the relevant historical six-species Cobaya interface to inspect for the A31 implementation; it is not yet confirmed to consume the present R3 phase-space NPZ as a fixed-density source.

## Theory module discovery limitation

The audit inspected 90 Python files in its configured search directories and reported 34 keyword matches. The matching previews include third-party CAMB and Planck PR4 likelihood code. The audit did not establish the location or full source of the project-specific `dqg_six_species.py` module.

The original module search roots did not include the full `DQG_R4` and `DQG_APEX_R4_MCMC` trees, even though those directories contain prior chain records and package files. A targeted recovery pass must search those locations and any archived source bundles for the exact class implementation.

## Existing records preserved

The audit found existing checkpoint and chain files under `DQG_R4/chains` and `DQG_APEX_R4_MCMC`. They are retained unchanged. The new A31 test must use a distinct output prefix and directory.

## Required before the new A31 chain

1. Recover and inspect the exact `dqg_six_species.DQGGlueballSixSpecies` Python source, including imports and any dependent source files.
2. Identify the correct physical six-species NPZ for the intended common abundance and record its exact mass/degeneracy registry and density calculation.
3. Construct a new fixed-density YAML that references the recovered theory module and the selected NPZ, rather than reusing the CAMB-only fixed-mean YAML or sampling the dark abundance independently.
4. Run a deterministic preflight that imports the module, loads the exact NPZ, evaluates background and likelihood at a reference point, and confirms the new output location is unique.
5. Only then launch the four-chain A31 MCMC with the agreed convergence threshold. Preserve accepted prior chains.

No production YAML or DQG theory module is represented by a placeholder in this repository. They will be committed only as the exact recovered files or a source implementation verified against the recovered interface.
