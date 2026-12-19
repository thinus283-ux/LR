# DQG 1.3 — Test 6 partial execution record

**Date:** 19 December 2026  
**Notebook:** `A31_MCMC/colab/DQG13_A31_Test_6_EB_Perturbation_Operator_Preflight.ipynb`  
**Initial execution commit:** `f47b1dbb2429b473ffe1312c4754ef6962b96362`  
**Corrected notebook commit:** `efd4733cdfdf4c8182c71bbe86616ab660bf61df`  
**Colab outcome supplied by the user:** stages 2–4 completed successfully; execution stopped at stage 5 due to a notebook field-name assumption.

## Completed in the supplied run

The supplied Colab output establishes the following successful checks:

- R3 v2 six-state occupation array loaded with shape `(459, 6, 2401)`; source size and SHA-256 matched the exact source-inventory record.
- R3 v2 grids and occupation values were finite, nonnegative and strictly ordered.
- The six R26/R3 masses shared one common factor, `1.0946663982107`, with maximum ratio spread `4.874e-13`.
- The dimensionful comoving-momentum coordinate was transformed by the same factor.
- Number, energy and pressure scale-covariance residuals were respectively `2.1719019811533147e-16`, `1.0892258101380854e-13` and `1.088281691358103e-13`.
- A single summed six-state stress-energy source was constructed using the sole fixed abundance `Omega_D h^2 = 0.1149967320`.
- The equation-of-state range was `[2.96339576e-24, 8.19661074e-02]`; the present-day value was `2.96339576e-24`.
- The maximum relative background-continuity residual was `3.65751074e-04`, within the stated `1e-3` acceptance bound.
- The late-time `rho*a^3` relative span was `1.30497828e-16`.
- Six-state number fractions summed to one at each sampled scale factor.

## Stage 5 code correction

The initial Test 6 notebook required an NPZ member named `pair_collision_rate_H0`. The exact R27 pair archive did not expose that member under that name, so the notebook raised a `KeyError` before loading the canonical collision and streaming matrices.

This was a notebook schema assumption, not a failure in the user's completed background calculations or a reported failure of the R27 source data. The pair archive had already matched the Test 4 SHA-256, and Test 5 had read the pair archive and checked its numeric arrays for finite values.

The corrected notebook now inspects the actual pair archive members and records each array's key, shape and dtype. It checks that the archive is nonempty and that all numeric arrays are finite. It no longer assumes a particular collision-rate field name or attempts to use a rate field that is not part of the confirmed schema. The canonical N=6 and N=10 collision, invariant-basis, streaming and Gram-matrix checks remain in place.

## Current execution status

**Test 6: PARTIAL — stages 2–4 completed; corrected stage 5 onward awaits a fresh Colab run.**

Stages 5–7 were not completed in the supplied run. No result is recorded for the kinetic operator checks or output bundle from that run. The corrected notebook is committed on `main` and is ready to rerun.

No CAMB, Cobaya, full metric-gravity perturbation hierarchy or MCMC run was started. The fixed abundance and original R3/R27 source files remain unchanged.
