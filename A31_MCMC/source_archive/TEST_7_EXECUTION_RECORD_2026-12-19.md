# DQG 1.3 — Test 7 execution record

**Date:** 19 December 2026  
**Notebook:** `A31_MCMC/colab/DQG13_A31_Test_7_One_Click_Registry_Fix.ipynb`  
**Canonical abundance:** `Omega_D h^2 = 0.1149967320`

## Corrective addendum — velocity-domain and hierarchy gates

The user-supplied physical Colab execution reached the R27 kinetic report after the R3 metadata compatibility correction. It returned `AWAITING_R27_TRANSPORT_QUADRATURE_OR_COVERAGE` and correctly did not start CLASS. That run reported a near-zero late-time rate while most of the collision contribution lay outside the original 1–17,500 km/s velocity table.

Inspection of the committed rate routine identified two numerical handling issues in that run:

1. `np.interp(..., left=0, right=0)` set cross-sections to zero outside the tabulated velocity range. This is not a physical extrapolation and can artificially suppress the inferred collision rate.
2. The coverage ratio was weighted by particle flux but omitted the cross-section factor. It therefore did not measure the fraction of the collision integral supported by tabulated transport data.

The maintained code has been corrected:
- Out-of-range values use constant endpoint holding only to produce finite diagnostic rates.
- Extrapolated contributions remain excluded from the source-coverage numerator.
- Coverage is now weighted by the collision-rate integrand, including relative flux and cross-section.
- The full-pass gate remains closed unless the original R27 table itself supports at least 98% of the collision integral.
- The runner writes a concise status and blocker list instead of dumping the entire collision-history array into Colab output.

The original Colab values are retained as the execution record for the earlier code state. They are not reinterpreted as a valid kinetic-decoupling result after the numerical correction. No post-correction physical Colab result is claimed in this record.

## Perturbation-hierarchy closure requirement

The supplied Test 7 result also reported `k/(aH) = 31.2716` at the proposed common start for `k_max = 10 Mpc^-1`, and a radiation fraction of `0.9780874`. Those values do not satisfy the declared common super-horizon radiation-era initialization conditions. A collisionless CLASS hierarchy cannot be used as a substitute for collisional mode evolution across horizon entry and kinetic decoupling.

Test 6's 23/23 result remains a valid structural preflight: it verified the dimensionless collision/streaming matrix symmetry, invariant directions and damping-sign contracts. Its own saved record explicitly states that physical mode-time evolution and the metric perturbation hierarchy were not connected. The R27 moment table and the Test 6 normalized structural matrices must therefore not be described as a completed, physically normalized six-state perturbation collision operator.

A formal six-state linearized Boltzmann equation, its energy/momentum conservation identities, the mode-time requirement and the revised Test 7 gate are recorded in:

`DQG_1_3/audits/2026-12-19_Test_7_Kinetic_Hierarchy_Closure.md`

The revised one-click notebook is also indexed at:

`notebooks/DQG13_A31_Test_7_Kinetic_Closure.ipynb`

**Physical closure status:** pending. The revised code prevents false zero-rate decoupling and prevents an unauthorized collisionless CLASS start. It does not claim full Einstein–Boltzmann closure until the physical six-state collision operator is evolved with the metric hierarchy and the CMB/lensing and matter-transfer convergence checks are completed.

---


**Date:** 19 December 2026  
**Notebook:** `A31_MCMC/colab/DQG13_A31_Test_7_Source_Selected_Einstein_Boltzmann_Closure.ipynb`  
**Canonical abundance:** `Omega_D h^2 = 0.1149967320`

## Current Test 7 implementation

Test 7 now uses the exact maintained R27 A31 effective transport archive:

`MyDrive/DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA/DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.npz`

The archive represents the 21 unordered species pairs, two recorded effective Yukawa potential variants, and ten relative-velocity nodes. It contains the velocity-dependent `sigma_T_over_mean_mass_cm2_g` and `sigma_V_over_mean_mass_cm2_g` tables, the six-state mass and degeneracy registry, and the closure record.

The six-state kinetic calculation uses the existing transport data directly:
- identical-state pairs use the viscosity cross-section `sigma_V/m`;
- mixed-state pairs use the momentum-transfer cross-section `sigma_T/m`;
- the stored cross-section-per-mass values are converted to natural units using the pair mean rest mass;
- relative collision speeds are computed from the relativistic invariant product and mapped onto the stored R27 velocity nodes;
- both potential variants are evaluated independently;
- the first persistent low-rate crossing is recorded as a diagnostic candidate; the CLASS hierarchy start remains anchored to the R3 v2 kinetic endpoint, and the R3 frozen tail must independently pass the two-variant collision-rate and velocity-coverage gates.

The R3 v2 occupation input remains at:

`MyDrive/DQG13_R3_IndependentEntropy_v2/DQG13_R3_v2_six_species_f_q_a.npz`

Its expected SHA-256 remains:

`06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3`

The Test 6 handoff remains required and must retain its recorded 23 passed checks and zero review items. No R3 occupation array is rescaled or modified. The one canonical abundance remains unchanged, and accepted MCMC chains are not modified or rerun.

## Historical first input-selection attempt

The first Test 7 attempt stopped before the collision-rate calculation and before CLASS integration. Its resolver was looking for a separate 21-block differential-amplitude file with Mandelstam-`s` and `cos(theta)` grids. It also treated unrelated paths in the production shortlist as candidate amplitude files. The resulting output showed the three R3 occupation archives and many unrelated NPZ files being rejected for not having that amplitude schema.

That was a source-selection mismatch, not a CLASS hierarchy result. The 420-row R27 effective transport table and the 72×72/120×120 collision matrices were already recorded in the earlier R27 tests. The Test 7 kinetic path has therefore been changed to consume the existing R27 transport table directly. It is not relabelled as a differential-amplitude archive.

## Corrected solver components

The corrected execution uses:

- `A31_MCMC/src/dqg_a31_sources.py` — canonical R3 v2 occupation reader and R27 transport archive reader.
- `A31_MCMC/src/dqg_collision_kernel.py` — two-variant six-state collision-rate calculation, velocity-domain coverage and kinetic-decoupling report.
- `A31_MCMC/src/dqg_jordan_metric_perturbations.py` — Jordan-frame vacuum branch and metric-constraint calculations.
- `A31_MCMC/src/dqg_class_eb.py` — six separate CLASS non-cold species, full momentum/Legendre hierarchy, spectra and transfer outputs, and source-fed Jordan-frame response checks.
- `A31_MCMC/colab/DQG13_A31_Test_7_Run.py` — source selection, both-variant convergence comparison, common hierarchy-start selection and the 13-check result record.

The CLASS stage is only entered after the two R27 variant reports meet the kinetic, velocity-coverage, radiation-era and super-horizon gates. If those gates are not met, Test 7 writes a pending kinetic result and does not claim a full Einstein–Boltzmann pass.

The CLASS stage runs three comparisons: 1,200 momentum nodes with (l_{max}=25), 800 momentum nodes with (l_{max}=25), and 1,200 momentum nodes with (l_{max}=17). It compares TT/EE/TE, lensing and linear (P(k)), and checks reproduction of the one canonical dark abundance.

The CLASS implementation evolves the six NCDM hierarchies and evaluates the Jordan-frame scalaron/Higgs correction against the resulting metric transfer solution. It does not report a non-negligible extra Jordan source term inside CLASS; the regular cosmological branch is required to remain within its declared GR-limit bounds.

## Automated verification

**Latest repository verification:** GitHub Actions run #151, ID `50504334727`, commit `f4fa5dfdaa154db83ff37c2294899d6cbbfcee92`.

Result:
- repository integrity: **14/14 passed**;
- R27 transport-fed Einstein–Boltzmann unit checks: **PASS**;
- Python compilation of the A31 source tree: **PASS**.

The unit suite exercises the R27 21-pair × two-variant × ten-velocity schema, pair-order canonicalization, both six-state rate calculations, kinetic report generation and coverage histories, CLASS PSD writing, and Jordan-frame numerical contracts. This is software and numerical-contract verification; it is not a physical Colab CLASS execution.

## Physical execution status

**The corrected physical Colab run is still pending.** The first attempt did not reach the collision kernel or CLASS. The corrected notebook is now connected to the existing R27 transport input, and the automated solver checks pass. The physical result must still be generated by executing the updated Colab notebook against the user's mounted R3 v2, R27 transport and Test 6 files.

A full closure is recorded only when the physical run outputs `PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE` with all 13 checks passed and writes the CMB/lensing spectra, linear matter transfer, perturbation arrays and result JSON.

No new MCMC has been started. Accepted MCMC chains remain unchanged. No production manifest has been advanced by this Test 7 update.


## Corrective addendum — source-endpoint handoff and integrated coverage

The Colab output supplied on 19 December 2026 was generated by the earlier runner. It reported zero coverage under the earlier instantaneous-minimum coverage rule and selected a much later low-rate epoch as the proposed CLASS start. That output is preserved as the record for that code state; it is not the result of the current solver.

The source definition in `A31_MCMC/src/dqg_a31_sources.py` sets the R3 v2 kinetic endpoint to the stored endpoint index and holds the saved comoving-momentum distribution fixed after that point. The CLASS start therefore cannot be moved to a later low-rate crossing while continuing to use that frozen distribution. The revised runner keeps the handoff at `source.a_kinetic_endpoint`, records the first persistent low-rate crossing separately, and requires the R27 diagnostic collision rate to remain below the declared collisionless threshold throughout the stored R3 tail.

The coverage calculation has also been revised. Rather than taking the minimum instantaneous coverage over all sampled epochs, it integrates the pair- and species-resolved collision-event weight divided by the expansion rate in (d\ln a), over the post-R3-endpoint interval up to the persistent low-rate candidate. Contributions supported by the original 1–17,500 km/s R27 nodes enter the covered numerator. Endpoint-held contributions remain in the denominator only and never count as measured transport support.

The latest implementation changes are in:
- `A31_MCMC/src/dqg_collision_kernel.py` — endpoint-anchored report and post-endpoint event-weighted coverage.
- `A31_MCMC/colab/DQG13_A31_Test_7_Run.py` — two-variant comparison and source-endpoint CLASS gate.
- `notebooks/DQG13_A31_Test_7_Kinetic_Closure.ipynb` — one-click notebook description and corrected code-cell serialization.

**Physical status:** not yet closed. A later low-rate crossing does not repair a frozen source distribution. If the R3 tail retains a significant R27 collision rate, the next physical operation is to evolve the six-state distribution through that interval using a physically normalized collision operator; the CLASS collisionless hierarchy remains disabled until that consistency is established. The R3 v2 checksum and six-state occupation array, both R27 potential variants, the single abundance `0.1149967320`, and all accepted MCMC records remain unchanged.



## Corrective interpretation — chemical freeze-out versus elastic kinetic decoupling

A source-level review of the preserved R3 v2 generator identifies the physical meaning of its endpoint. The R3 v2 integrator stops its A44 seven-channel 3-to-2 chemical network when x=M0/T_D=150. It then constructs the post-chemistry phase-space tail by repeating the endpoint f_i(q) array. This is the chemical-network freeze-out marker. It is not an independently calculated elastic 2-to-2 kinetic-decoupling epoch.

R27 supplies elastic transport moments, sigma_T/m and sigma_V/m, for the 21 pairs, two potential variants and ten relative-velocity nodes. Those data determine a separate elastic kinetic-decoupling history. The two boundaries must not be identified with one another.

The supplied Test 7 run therefore has the following interpretation:

- The a=2.105163e-11 source marker is the R3 chemical freeze-out boundary.
- The reported endpoint Gamma_tr/H q99 of 5.131520e11 is formed using endpoint-held R27 values for velocities outside the measured table. It is a diagnostic continuation, not a validated physical rate.
- The integrated in-table coverage of 0.1003814 means about 89.96% of the collision-event weight lies outside the measured 1–17,500 km/s interval. The actual early elastic rate and the kinetic-decoupling time are therefore not established by this table.
- The reported later low-rate crossing at a=1.627378e-4 is a candidate only. For the requested k_max=10 Mpc^-1 it occurs after horizon entry, so it cannot be used as a new primordial collisionless CLASS start.

The maintained reader now exposes a_chemical_endpoint and retains a_kinetic_endpoint only as a documented compatibility alias. Test 7 now records the R3 endpoint as chemical freeze-out, calculates the later candidate's horizon ratio, and identifies the required collisional mode-time evolution explicitly. The notebook text has been updated to match this physical sequence.

**Required physical completion:** extend the two-variant, 21-pair R27 transport calculation over the relative-velocity support of the six-state source and connect the physical q-, angle- and mode-resolved elastic collision operator to the linearized Einstein–Boltzmann hierarchy. The existing Test 6 normalized matrix checks remain the structural preflight; they are not substituted for this physical operator. The perturbations must be evolved from the radiation-era chemical boundary through horizon entry and elastic kinetic decoupling, then handed to the collisionless CLASS hierarchy with the evolved distribution and multipoles.

No additional GR or SR sector is indicated by this result: the current rate calculation already uses relativistic invariant relative velocity, and the background/metric path already includes the GR/Jordan-frame checks. The missing calculation is the physical elastic collision and mode-time evolution.

The R3 v2 array, both R27 variants, the single canonical abundance 0.1149967320, and accepted MCMC records remain unchanged. No new MCMC is started. This addendum records a software/interpretation correction; it does not claim the physical Test 7 closure is complete.
