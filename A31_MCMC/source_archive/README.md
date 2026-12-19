# DQG A31 source archive

This is the permanent destination for the physical A31 source inputs copied from Google Drive.

## Current state

The directory structure is reserved, but **the physical Drive payloads have not yet been uploaded**. The PDFs supplied in this conversation contain audit/source listings, not the full binary amplitude, matrix-element or six-species phase-space tables.

## Upload

Run [A31_DRIVE_TO_GITHUB_SYNC.ipynb](../colab/A31_DRIVE_TO_GITHUB_SYNC.ipynb) in Google Colab. It scans the DQG/A31/R27 source folders and relevant archives, copies the matched source and numerical files into `drive_material/`, records original paths and SHA-256 hashes, and pushes the result to this branch.

Files at least 40 MiB are tracked with Git LFS. Each file is capped below 1.9 GB in the sync run; oversized ZIP members and files are listed in the manifest rather than being silently represented as uploaded. Git LFS usage is subject to the account's available quota.

The archive sync leaves original Drive files and existing MCMC chains unchanged. It does not start the A31 MCMC.
