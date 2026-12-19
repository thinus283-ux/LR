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

The CMB reference spectra, lensing-potential spectra and matter-transfer tables are supplied separately in the CMB evidence archive. The checked reference statistics are machine-readable in `../CMB/RESULTS/REV27_CMB_REFERENCE_METRICS.json`. The original multi-column CSV payloads are not yet stored in this GitHub directory. Their cold-reference scope is distinct from the full six-state collisional observable run, which remains governed by the Test 7 execution record.
