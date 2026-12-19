# Contributing to DQG 1.3 Revision 27

Thank you for helping improve the reproducibility and presentation of this research repository.

## Preserve the research record

- Do not overwrite original R3 occupation arrays or accepted MCMC chain outputs.
- Keep the fixed A31 cosmology value at `Omega_D h^2 = 0.1149967320` unless a separately documented research decision changes it.
- Preserve source filenames, original paths, sizes and SHA-256 identities when moving numerical data.
- Keep separately produced numerical files under their own source identity and calculation scope.
- Do not replace a missing numerical input with an invented value.

## Before submitting a change

Run:

```bash
python tests/test_repository_integrity.py
python -m compileall -q A31_MCMC
```

For a change to the R3 archive or verifier, also run the full archive verifier against the complete release ZIP.

## Notebooks

Read-only audit notebooks do not modify original numerical data or start inference. Any notebook that intentionally launches a solver or sampler must be clearly separated from audit notebooks and write outputs into a new run directory.

## Numerical data submissions

A numerical-data update should include the original source filename and path, SHA-256 checksum and byte size, array keys and dimensions, units, species order and physical parameter metadata, and a concise record of the checks executed.

## Pull requests

Use a focused title, describe the research artifact being changed, list checks executed and identify numerical outputs that remain unchanged.
