# DQG 1.3 — SPARC-175 archive integrity replay

**Execution date:** 21 December 2026  
**Release archive:** `DQG13_MetaTheory_Matched_SPARC_Release_2026-12-20.zip`  
**Archive SHA-256:** `66ae5bf4471e07a505171d5c577493b754b2296d9fde87c6477aa0d284e2747a`  
**Archive size:** 1,807,353 bytes  
**Repository baseline reviewed:** `472b418dc5f6043ab64fa09be6a58f5c342be845`

## Scope of this record

This is a maintainer-side archive-integrity replay of the supplied 20 December SPARC release. It records file checksum verification and execution of the package's included audit program. It is not presented as an independent external review or as a separate re-fit of the full King–Michie model.

## Reproduction environment

- Python 3.13.5
- NumPy 2.3.5
- SciPy 1.17.0

Commands executed from the extracted release directory:

```bash
sha256sum -c SHA256SUMS.txt
python audit/audit_results.py
```

## File integrity

The ZIP contains 19 entries: 18 payload files listed in `SHA256SUMS.txt` and the checksum manifest itself. **All 18 manifest-listed payload files returned `OK`.**

The payload covers the release README, audit code and result, raw SPARC observables, nuisance table, density lookup array, photometry, population results, 175-galaxy fitted curves, per-galaxy output, metrics, comparator record, current cosmology source, King solver, matched-fit source, population source and reproduction runner.

## Audit result

The included audit program returned:

```json
{
  "status": "PASS",
  "galaxies": 175,
  "radii": 3391,
  "physical_checks": 175,
  "SLSQP_success": 169,
  "data_chi2": 8983.748747672118,
  "pooled_rms_kms": 10.276688071462267,
  "pooled_mae_kms": 4.8302565244120546
}
```

The companion metrics file records:

- Median galaxy RMS: 3.359967313792024 km/s.
- Mean galaxy RMS: 5.09898385490587 km/s.
- Nominal reduced data statistic: 3.5706473559905065.
- All 175 fitted galaxy states passed the physical feasibility checks.
- 169 SLSQP runs terminated successfully; six additional states remained physically feasible at their configured iteration boundary and are identified in the per-galaxy results.

## Statistical record kept alongside this audit

The 20 December matched-nuisance population fit is kept distinct from the Revision 27 scorecard and from five-fold out-of-fold prediction. The public SPARC documentation retains:

| Scorecard | DQG result |
|---|---:|
| Revision 27 matched-nuisance pooled RMS | 11.428 km/s |
| 20 December matched-nuisance pooled RMS | 10.2766881 km/s |
| Five-fold photometric out-of-fold pooled RMS | 27.1030 km/s |

The corresponding NFW and MOND comparators and all reported metrics remain in the existing SPARC README and JSON files.

## Interpretation

The replay verifies that the supplied release is internally checksummed and that its included population audit reproduces the reported aggregate chi-square, pooled RMS and pooled MAE from the included result rows. It does not execute the full interacting DQG Einstein–Boltzmann hierarchy, and it does not substitute for an independent reviewer running the source from a clean environment.

The external reviewer template remains available at `DQG_1_3/PEER_REVIEW/INDEPENDENT_REPLICATION_CHECKLIST.md`.
