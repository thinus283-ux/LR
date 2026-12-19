# DQG 1.3 — Test 3 execution record

**Date:** 19 December 2026  
**Notebook:** `A31_MCMC/colab/DQG13_A31_Test_3_R3_GitHub_Source_Integrity.ipynb`  
**Branch:** `main`  
**Commit tested:** `6eac365b5846047a2dba0dce89d030eff186f000`

## Supplied Colab result

```text
TEST 3 SUMMARY
PASS: 5
FAIL: 0
Commit: 6eac365b5846047a2dba0dce89d030eff186f000
Canonical abundance: 0.1149967320
MCMC rerun: NO
R3 solver rerun: NO
Google Drive scan: NO
Original NPZ byte/hash re-read: NOT PERFORMED.
Recorded NPZ shapes and SHA-256 metadata: VERIFIED.

TEST 3 RESULT: PASS — COMMITTED GITHUB SOURCE AND RECORD AUDIT
```

## Verified checks

1. Single canonical abundance `Omega_D h^2 = 0.1149967320`, fixed and unsampled; existing preservation and production-readiness records retained.
2. Six-state A31 registry, degeneracies `[1, 1, 5, 1, 5, 5]`, total degeneracy 18, and R3/R26 mass ledgers.
3. R3 v1, v2 and v3 source-program syntax, state order, degeneracies and R3 mass vectors.
4. Three saved R3 grid dimensions and their recorded SHA-256 metadata.
5. Cobaya bridge syntax and its six-state Revision 27 constants and documented scope.

## Scope

This is the GitHub source-and-record audit. It checks the archived file metadata and recorded checksums, but it does not reopen the original NPZ binary payloads or independently recompute their byte hashes. No R3 solver, CAMB, Cobaya or MCMC run was started. The accepted inference records and original numerical arrays were not modified.

**Recorded outcome:** 5 passed, 0 failed, based on the Colab output supplied for this execution.
