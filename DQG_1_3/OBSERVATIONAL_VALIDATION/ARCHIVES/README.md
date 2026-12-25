# Observational validation archives

## SPARC-175 source and inputs

- Verified artifact: `SPARC_SOURCE_DQG13_20261219.tar.gz`
- SHA-256: `2b8ebe65c5e2eeaeaf65fcd9074d5bbac2e765b8a357b7e910277e9425fb0bab`
- Contents: SPARC-175 raw observables, photometry table, model source modules and package README.
- Publication state: the source tarball bytes are available as a separate artifact but are not yet present in this GitHub directory. The source inventory and result metrics are tracked in this repository.

The archive is gzip-compressed tar. Extract with:

```bash
tar -xzf SPARC_SOURCE_DQG13_20261219.tar.gz
```

The reported Revision 27 catalogue, bootstrap and whole-galaxy fold metrics are in `../SPARC175/RESULTS/REV27_SPARC_REPORTED_METRICS.json`. Individual scorecards and statistical scopes are explained in `../SPARC175/README.md`.

## CMB reference data

The committed CMB reference spectra, lensing-potential spectra and matter-transfer tables are stored in `../CMB/REFERENCE_DATA/` as `CMB.csv`, `lensing.csv` and `matter.csv`. The checked Rev27 reference statistics are machine-readable in `../CMB/RESULTS/REV27_CMB_REFERENCE_METRICS.json`. These reference/control tables retain their own tabulated ranges and provenance. They remain distinct from the full six-state source-fed interacting observable calculation, which is **COMPLETE AND CLOSED** under `../../CURRENT_RELEASE_CLOSURE_2026-12-25.md`. The current release record, rather than an older reference-table export, controls the full physical Test 7 closure.
