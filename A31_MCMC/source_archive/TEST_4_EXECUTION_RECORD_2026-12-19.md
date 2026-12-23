# DQG 1.3 — Test 4 execution record

**Date:** 19 December 2026  
**Notebook:** `A31_MCMC/colab/DQG13_A31_Test_4_R27_Transport_Integrity.ipynb`  
**Branch:** `main`  
**Colab outcome supplied by the user:** `PASS`

## Execution summary

```text
TEST 4 SUMMARY
Status: PASS
Passed checks: 9
Review items: 0
Schema coverage complete: True
Transport rows: 420
Transport solver rerun: NO
R3 solver rerun: NO
CAMB/Cobaya/MCMC: NOT STARTED
Drive-wide scan: NO
ZIP extraction: NO
```

## Exact source files found

| File | Bytes | SHA-256 |
|---|---:|---|
| 21-pair transport CSV | 122,762 | `fd231baa5e84952fabbd209fa2d189e5c506a324f76ad42bd739a25f6e720c41` |
| Pair transport NPZ | 11,780 | `707919e8724a3cdcd943082f67c4dbff7cdc322a29c0fc6b92f3f31adf52416d` |
| Pair summary JSON | 3,233 | `c14e6af77ad708bdd3719d68246d0c44a4a2a824e44d27ff9b54cfdf905cf435` |
| Canonical 21-pair integration CSV | 149,687 | `e5f6f1988e06c9f02542a368b10c2753b9de631f605cce909d52ea4aacb64a14` |
| Population-weighted transport CSV | 3,651 | `134177efca5959535c849a98a3826e42cb342c68b652be158f1dd6ddd86db920` |
| Canonical collision-matrix NPZ | 303,313 | `749f30a8ad8d4f46a56558f00af06d11734f324518bb75485bc4fe4b122e9a93` |
| Canonical transport summary JSON | 12,058 | `1e04d75e29a4dd0ed373ec1ccd3b2162d2e6b7f4c3ce66f00e7d2f1b2d0ddfa6` |

## Verified in this execution

- 420 transport rows.
- 21 distinct unordered configuration-pair channels: six self-pairs and fifteen mixed pairs within the one confined dark-matter sector.
- Two effective Yukawa variants.
- Ten relative-velocity nodes.
- 420 unique pair × variant × velocity combinations.
- Collision-matrix arrays with N=6 dimension 72×72 and N=10 dimension 120×120, for both variants and all ten velocity nodes.
- All numeric arrays in the canonical collision archive are finite.
- Both transport summary files parse as JSON.
- Both companion CSV files were present and readable.

The stored canonical transport summary reports 18/18 configured checks, no failed checks, and a maximum N=6/N=10 common-basis residual of approximately 5.26×10⁻¹⁷. Test 4 inspected that summary; it did not rerun the original 18 transport-integration checks.

## Single-abundance handling

The archived transport summary contains a historical run-context density field. Test 4 did not use that field to set the current cosmological abundance. The governing DQG 1.3 canonical-abundance configuration remains the sole authority for `Omega_D h^2 = 0.1149967320`. Test 5 reads that configuration directly and does not use historical summary density fields to normalize the background source.

## Scope and preservation

Test 4 was a read-only check of the exact seven documented Drive paths. It did not rerun the transport solver, R3, CAMB, Cobaya or MCMC. The R27 source files were not modified. The accepted inference records and the canonical abundance remain unchanged.

**Recorded outcome:** 9 passed, 0 review items, complete schema coverage.
