# Observational validation archives

## SPARC-175 source and inputs

- File: `SPARC_SOURCE_DQG13_20261219.tar.gz`
- Repository path: `DQG_1_3/OBSERVATIONAL_VALIDATION/ARCHIVES/SPARC_SOURCE_DQG13_20261219.tar.gz`
- SHA-256: `2b8ebe65c5e2eeaeaf65fcd9074d5bbac2e765b8a357b7e910277e9425fb0bab`
- Contains the SPARC-175 raw observables, photometry table, model source modules and package README.

The archive is a gzip-compressed tar file. Extract with:

```bash
tar -xzf SPARC_SOURCE_DQG13_20261219.tar.gz
```

The reported Revision 27 catalogue, bootstrap and whole-galaxy fold metrics are in `../SPARC175/RESULTS/REV27_SPARC_REPORTED_METRICS.json`. The individual scorecards and statistical scopes are explained in `../SPARC175/README.md`.

## CMB reference data

The CMB reference spectra, lensing-potential spectra and matter-transfer tables are recorded in the working evidence collection and summarized in `../CMB/RESULTS/REV27_CMB_REFERENCE_METRICS.json`. The numerical scope and CAMB/CLASS cross-check are detailed in `../CMB/README.md`.

The current GitHub repository does not yet include the original CMB multi-column CSV payloads. The checked reference statistics are reproduced in the metrics file; the full six-state collisional observable run remains separately governed by the Test 7 execution record.
