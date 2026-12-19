#!/usr/bin/env python3
"""Publish the verified DQG 1.3 R3 archive as a GitHub Release asset.

Run in Google Colab. Keep GITHUB_TOKEN in Colab Secrets; never paste it into
a notebook cell, a repository file, or a chat message.
"""
from __future__ import annotations

import hashlib
import os
import time
import zipfile
from pathlib import Path
from urllib.parse import quote

import requests

REPOSITORY = "thinus283-ux/LR"
TAG = "v1.3.27-r3-data"
ASSET_NAME = "DQG13_R3_A31_Original_Data_Archive_2026-12-19.zip"
EXPECTED_SHA256 = "fa415da2cb2050971a32c5a5c03a927d056646a67dc12ecefe116f680cf3d8b9"
EXPECTED_BYTES = 174561679
DRIVE_PATH = Path("/content/drive/MyDrive") / ASSET_NAME
API = "https://api.github.com"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def get_token() -> str:
    token = None
    try:
        from google.colab import userdata
        token = userdata.get("GITHUB_TOKEN")
    except Exception:
        pass
    if token:
        return token.strip()

    from google.colab import output
    token = output.eval_js("""
    new Promise((resolve) => {
      const overlay = document.createElement('div');
      overlay.style.cssText = 'position:fixed;inset:0;z-index:999999;background:rgba(0,0,0,.68);display:flex;align-items:center;justify-content:center;padding:16px';
      const panel = document.createElement('div');
      panel.style.cssText = 'width:min(440px,95vw);background:white;color:#111;border-radius:14px;padding:18px;font:16px Arial';
      const heading = document.createElement('b');
      heading.textContent = 'GitHub release upload';
      const note = document.createElement('p');
      note.textContent = 'Enter a fine-grained token with Contents: Read and write for thinus283-ux/LR. The token stays masked and is used only in this Colab session.';
      const input = document.createElement('input');
      input.type = 'password'; input.autocomplete = 'off'; input.spellcheck = false;
      input.placeholder = 'GitHub token';
      input.style.cssText = 'box-sizing:border-box;width:100%;padding:12px;margin:10px 0;border:1px solid #888;border-radius:8px;font-size:16px';
      const buttons = document.createElement('div');
      buttons.style.cssText = 'display:flex;justify-content:flex-end;gap:10px';
      const cancel = document.createElement('button');
      cancel.textContent = 'Cancel';
      const submit = document.createElement('button');
      submit.textContent = 'Submit token';
      submit.style.cssText = 'background:#1967d2;color:white;border:0;border-radius:8px;padding:11px 15px;font-weight:bold';
      cancel.onclick = () => { overlay.remove(); resolve(null); };
      submit.onclick = () => { const t=input.value.trim(); if (!t) {input.focus(); return;} overlay.remove(); resolve(t); };
      buttons.append(cancel,submit); panel.append(heading,note,input,buttons); overlay.append(panel);
      document.body.append(overlay); input.focus();
    })
    """)
    if not token:
        raise RuntimeError("No GitHub token was supplied.")
    return token.strip()


def main() -> None:
    from google.colab import drive
    drive.mount("/content/drive", force_remount=False)

    archive = DRIVE_PATH
    if not archive.is_file():
        raise FileNotFoundError(
            f"Place the verified archive in Google Drive MyDrive as: {ASSET_NAME}"
        )

    actual_size = archive.stat().st_size
    actual_hash = sha256_file(archive)
    if actual_size != EXPECTED_BYTES or actual_hash != EXPECTED_SHA256:
        raise RuntimeError(
            "Archive identity does not match the verified release record. "
            f"Found {actual_size} bytes and SHA-256 {actual_hash}."
        )
    with zipfile.ZipFile(archive) as zf:
        corrupt = zf.testzip()
        if corrupt:
            raise RuntimeError(f"ZIP integrity check failed at {corrupt}")
    print("Archive size, SHA-256 and ZIP CRC checks passed.")

    token = get_token()
    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    })

    release_url = f"{API}/repos/{REPOSITORY}/releases/tags/{quote(TAG, safe='')}"
    response = session.get(release_url, timeout=60)
    if response.status_code == 404:
        response = session.post(
            f"{API}/repos/{REPOSITORY}/releases",
            json={
                "tag_name": TAG,
                "target_commitish": "main",
                "name": "DQG 1.3 Revision 27 — R3 Numerical Data",
                "body": (
                    "Verified R3 v1/v2/v3 six-species occupation arrays, R3 production "
                    "notebook and source programs, A44 registry/channel records, and "
                    "the separately identified Apex 6.89 elastic matrix reference. "
                    "The companion SHA-256 and numerical audit records are committed "
                    "under A31_MCMC/source_archive/."
                ),
                "draft": False,
                "prerelease": False,
            },
            timeout=60,
        )
    response.raise_for_status()
    release = response.json()

    matching = [asset for asset in release.get("assets", []) if asset.get("name") == ASSET_NAME]
    if matching:
        asset = matching[0]
        if asset.get("size") == EXPECTED_BYTES:
            print("Release asset already exists with the expected byte size:")
            print(asset.get("browser_download_url"))
            return
        raise RuntimeError(
            "A release asset with this name already exists but has a different size. "
            "It was not overwritten."
        )

    upload_url = release["upload_url"].split("{", 1)[0]
    with archive.open("rb") as handle:
        upload = session.post(
            upload_url,
            params={"name": ASSET_NAME},
            data=handle,
            headers={"Content-Type": "application/zip"},
            timeout=(60, 1800),
        )
    upload.raise_for_status()
    asset = upload.json()

    verify = session.get(release_url, timeout=60)
    verify.raise_for_status()
    verified_assets = [
        x for x in verify.json().get("assets", []) if x.get("name") == ASSET_NAME
    ]
    if not verified_assets or verified_assets[0].get("size") != EXPECTED_BYTES:
        raise RuntimeError("Release asset upload did not pass the final GitHub size check.")

    print("Release asset published and verified.")
    print("Release:", release.get("html_url"))
    print("Asset:", verified_assets[0].get("browser_download_url"))
    print("Bytes:", verified_assets[0].get("size"))
    print("SHA-256:", actual_hash)


if __name__ == "__main__":
    main()
