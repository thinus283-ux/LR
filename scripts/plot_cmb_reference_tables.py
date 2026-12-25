#!/usr/bin/env python3
"""Rebuild the committed CMB/lensing/matter reference-control SVG figures.

These figures use only REFERENCE_DATA/*.csv. They are not labelled as the
source-fed interacting Test 7 spectra and they do not calculate data likelihoods.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np


def read_table(path: Path) -> tuple[list[str], dict[str, np.ndarray]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames:
            raise ValueError(f"No CSV header in {path}")
        rows = list(reader)
        if len(rows) < 3:
            raise ValueError(f"Expected at least three rows in {path}")
        columns: dict[str, np.ndarray] = {}
        for key in reader.fieldnames:
            try:
                values = np.asarray([float(row[key]) for row in rows], dtype=float)
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Column {key!r} in {path} is not numeric.") from exc
            if not np.isfinite(values).all():
                raise ValueError(f"Column {key!r} in {path} contains non-finite values.")
            columns[key] = values
        first = next(iter(columns.values()))
        if np.any(np.diff(first) <= 0):
            raise ValueError(f"First coordinate in {path} must be strictly increasing.")
        return list(reader.fieldnames), columns


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fractional_residual(model: np.ndarray, reference: np.ndarray) -> np.ndarray:
    floor = max(float(np.max(np.abs(reference))) * 1e-12, np.finfo(float).tiny)
    return (model - reference) / np.maximum(np.abs(reference), floor)


def configure_axis(ax: Any, xlabel: str, ylabel: str, logx: bool = False, logy: bool = False) -> None:
    if logx:
        ax.set_xscale("log")
    if logy:
        ax.set_yscale("log")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, which="both", alpha=0.25)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=Path("DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/REFERENCE_DATA"),
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/FIGURES"),
    )
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    cmb_path = args.data_dir / "CMB.csv"
    lensing_path = args.data_dir / "lensing.csv"
    matter_path = args.data_dir / "matter.csv"
    for path in (cmb_path, lensing_path, matter_path):
        if not path.is_file():
            parser.error(f"Required reference table not found: {path}")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cmb_headers, cmb = read_table(cmb_path)
    lens_headers, lens = read_table(lensing_path)
    matter_headers, matter = read_table(matter_path)

    ell = cmb["ell"]
    cmb_mask = ell >= 2
    ell = ell[cmb_mask]
    total_tt = cmb["total_TT"][cmb_mask]
    unlensed_tt = cmb["unlensed_scalar_TT"][cmb_mask]
    total_te = cmb["total_TE"][cmb_mask]
    unlensed_te = cmb["unlensed_scalar_TE"][cmb_mask]
    total_ee = cmb["total_EE"][cmb_mask]
    unlensed_ee = cmb["unlensed_scalar_EE"][cmb_mask]
    te_rms = float(np.sqrt(np.mean(unlensed_te**2)))

    fig, axes = plt.subplots(3, 2, figsize=(15, 12), constrained_layout=True)
    for ax, total, unlensed, label in (
        (axes[0, 0], total_tt, unlensed_tt, "TT"),
        (axes[1, 0], total_te, unlensed_te, "TE"),
        (axes[2, 0], total_ee, unlensed_ee, "EE"),
    ):
        ax.plot(ell, total, label=f"Total {label}")
        ax.plot(ell, unlensed, linestyle="--", label=f"Unlensed scalar {label}")
        ax.set_title(f"{label} reference spectrum")
        configure_axis(ax, "Multipole ell", f"C_ell {label}", logy=(label != "TE"))
        ax.legend()
    for ax, total, unlensed, label in (
        (axes[0, 1], total_tt, unlensed_tt, "TT"),
        (axes[1, 1], total_te, unlensed_te, "TE"),
        (axes[2, 1], total_ee, unlensed_ee, "EE"),
    ):
        if label == "TE":
            residual = (total - unlensed) / max(te_rms, np.finfo(float).tiny)
            ylabel = "RMS-normalized difference"
        else:
            residual = fractional_residual(total, unlensed)
            ylabel = "Fractional difference"
        ax.axhline(0.0, linewidth=0.9)
        ax.plot(ell, residual)
        ax.set_title(f"{label} internal total-to-unlensed difference")
        configure_axis(ax, "Multipole ell", ylabel)
    fig.suptitle(
        "DQG CMB reference/control spectra — ell 2–998",
        fontsize=16,
    )
    cmb_output = args.out_dir / "REFERENCE_CMB_TT_TE_EE_RESIDUALS.svg"
    fig.savefig(cmb_output, format="svg")
    plt.close(fig)

    lens_mask = lens["L"] >= 2
    fig, ax = plt.subplots(figsize=(11, 6), constrained_layout=True)
    ax.loglog(lens["L"][lens_mask], lens["C_phi_phi"][lens_mask], label="Reference C_L phi-phi")
    ax.set_title("DQG lensing-potential reference/control spectrum — L 2–998")
    configure_axis(ax, "Multipole L", "C_L phi-phi", logx=True, logy=True)
    ax.legend()
    lens_output = args.out_dir / "REFERENCE_LENSING_PHI_PHI.svg"
    fig.savefig(lens_output, format="svg")
    plt.close(fig)

    k = matter["k_Mpc_inv"]
    p_z0 = matter["P_z0_Mpc3"]
    p_z49 = matter["P_z49_Mpc3"]
    reconstructed = matter["P_reconstructed"]
    species_sum = matter["P_species_sum"]
    fig, axes = plt.subplots(3, 1, figsize=(11, 12), constrained_layout=True)
    axes[0].loglog(k, p_z0, label="P z=0")
    axes[0].loglog(k, p_z49, label="P z=49")
    axes[0].loglog(k, reconstructed, linestyle="--", label="Reconstructed")
    axes[0].loglog(k, species_sum, linestyle=":", label="Species sum")
    axes[0].set_title("Linear matter-transfer reference/control spectra")
    configure_axis(axes[0], "k [Mpc^-1]", "P_m(k) [Mpc^3]", logx=True, logy=True)
    axes[0].legend()
    axes[1].axhline(0.0, linewidth=0.9)
    axes[1].semilogx(k, fractional_residual(reconstructed, p_z0))
    axes[1].set_title("Reconstruction relative to z=0 table")
    configure_axis(axes[1], "k [Mpc^-1]", "(P reconstructed - P z=0)/P z=0", logx=True)
    axes[2].axhline(0.0, linewidth=0.9)
    axes[2].semilogx(k, fractional_residual(species_sum, reconstructed))
    axes[2].set_title("Species-sum closure relative to reconstructed total")
    configure_axis(axes[2], "k [Mpc^-1]", "(P species sum - P reconstructed)/P reconstructed", logx=True)
    fig.suptitle(
        "DQG matter-transfer reference/control spectra — 240 samples",
        fontsize=16,
    )
    matter_output = args.out_dir / "REFERENCE_MATTER_TRANSFER_RESIDUALS.svg"
    fig.savefig(matter_output, format="svg")
    plt.close(fig)

    outputs = (cmb_output, lens_output, matter_output)
    manifest = {
        "dataset_scope": "REFERENCE_CONTROL_TABLES_ONLY",
        "not_the_full_source_fed_interacting_Test7_bundle": True,
        "source_files": {
            cmb_path.name: {
                "sha256": sha256(cmb_path),
                "rows": int(len(cmb["ell"])),
                "columns": cmb_headers,
                "coordinate_range": [float(cmb["ell"][0]), float(cmb["ell"][-1])],
            },
            lensing_path.name: {
                "sha256": sha256(lensing_path),
                "rows": int(len(lens["L"])),
                "columns": lens_headers,
                "coordinate_range": [float(lens["L"][0]), float(lens["L"][-1])],
            },
            matter_path.name: {
                "sha256": sha256(matter_path),
                "rows": int(len(matter["k_Mpc_inv"])),
                "columns": matter_headers,
                "coordinate_range": [float(k[0]), float(k[-1])],
            },
        },
        "figures": {
            output.name: {"sha256": sha256(output), "bytes": output.stat().st_size}
            for output in outputs
        },
        "residual_definitions": {
            "TT": "(total_TT - unlensed_scalar_TT)/unlensed_scalar_TT",
            "TE": "(total_TE - unlensed_scalar_TE)/RMS(unlensed_scalar_TE)",
            "EE": "(total_EE - unlensed_scalar_EE)/unlensed_scalar_EE",
            "matter_reconstruction": "(P_reconstructed - P_z0)/P_z0",
            "matter_species_sum": "(P_species_sum - P_reconstructed)/P_reconstructed",
        },
        "likelihood_scope": (
            "No observational likelihood is calculated from internal reference residuals. "
            "A covariance likelihood requires a separate observed data vector and full covariance."
        ),
    }
    manifest_path = args.out_dir / "REFERENCE_FIGURE_MANIFEST.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "PASS",
        "dataset_scope": manifest["dataset_scope"],
        "outputs": [str(path) for path in (*outputs, manifest_path)],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
