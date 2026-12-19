# DQG 1.3 — Independent Replication Checklist

Use one completed copy of this checklist per independently executed calculation. Preserve raw logs and output files with the record. Do not overwrite an existing run or accepted inference archive.

## Run identity

- Reviewer / institution:
- Date and time (UTC offset):
- Repository commit SHA:
- Branch or release tag:
- Operating system:
- Python version:
- Solver versions:
- Hardware / accelerator, if relevant:

## Input provenance

| Input | Exact filename and version | SHA-256 verified? | Source URL or archive path |
|---|---|---|---|
| R3 occupation arrays | | | |
| R27 transport table | | | |
| R27 collision matrices | | | |
| Differential amplitudes | | | |
| A31 common-scale ledger | | | |
| Likelihood / observational data | | | |

Do not replace a missing physical input with a synthetic fixture or a similarly named earlier archive. Record a missing input explicitly.

## Calculation reproduced

- Calculation / test identifier:
- Governing equations or code entry point:
- Exact command or notebook:
- Configuration and parameter file:
- Fixed canonical abundance used: `0.1149967320`
- Were any accepted chains started, resumed or modified? Expected answer for a non-MCMC replication: **No**.
- Output directory and retained logs:

## Numerical comparison

| Quantity | Revision 27 reference | Independent result | Difference | Units / convention |
|---|---:|---:|---:|---|
| | | | | |
| | | | | |
| | | | | |

Record absolute and relative differences where meaningful. State the norm, denominator and handling of zero-valued reference entries.

## Checks and outcome

| Check | PASS / FAIL / NOT RUN | Evidence file or log |
|---|---|---|
| Input hashes | | |
| Registry and state ordering | | |
| Conservation identities | | |
| Numerical convergence | | |
| Solver output finiteness | | |
| Observational comparison | | |
| End-to-end result reproduction | | |

## Reviewer notes

- Exact differences:
- Physical interpretation:
- Numerical or implementation observations:
- Reproduction scope not covered:
- Suggested correction, with file and line references:

## Completion declaration

I confirm that this record describes the calculation actually executed, that synthetic fixtures are not presented as physical inputs, and that any unavailable source files or incomplete calculations are identified explicitly.

Reviewer signature / identifier:
