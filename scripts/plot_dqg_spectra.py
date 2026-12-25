#!/usr/bin/env python3
"""Build publication-ready CMB/matter plots and covariance-based comparisons.

The input is the ZIP exported by DQG13_A31_Test7_Run_All.ipynb. The script
never creates spectra, fills missing bins, or fabricates an observational
likelihood. Reference curves and likelihood vectors must be supplied explicitly.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
import zipfile
from pathlib import Path
from typing import Any

import numpy as np

CMB_COLUMNS = ("ell", "Cl_TT", "Cl_TE", "Cl_EE", "Cl_phi_phi")
PK_COLUMNS = ("k_Mpc^-1", "Pk_linear_Mpc3")
SPECTRA = {
    "TT": "Cl_TT",
    "TE": "Cl_TE",
    "EE": "Cl_EE",
    "PP": "Cl_phi_phi",
    "PHIPHI": "Cl_phi_phi",
    "PHI_PHI": "Cl_phi_phi",
    "LENSING": "Cl_phi_phi",
    "LENSING_PP": "Cl_phi_phi",
    "CL_PHI_PHI": "Cl_phi_phi",
    "C_PHI_PHI": "Cl_phi_phi",
}


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_csv_bytes(raw: bytes, required_columns: tuple[str, ...], label: str) -> dict[str, np.ndarray]:
    text = raw.decode("utf-8-sig")
    first_line = text.splitlines()[0].strip().replace("#", "")
    actual = tuple(part.strip() for part in first_line.split(","))
    if actual != required_columns:
        raise ValueError(f"{label}: expected columns {required_columns}, found {actual}")
    data = np.loadtxt(io.StringIO(text), delimiter=",", skiprows=1, ndmin=2)
    if data.shape[1] != len(required_columns):
        raise ValueError(f"{label}: expected {len(required_columns)} columns, found {data.shape[1]}")
    if data.shape[0] < 3 or not np.isfinite(data).all():
        raise ValueError(f"{label}: data must contain at least three finite rows")
    result = {name: data[:, index] for index, name in enumerate(required_columns)}
    x_name = required_columns[0]
    x = result[x_name]
    if np.any(np.diff(x) <= 0):
        raise ValueError(f"{label}: coordinate {x_name} must be strictly increasing")
    return result


def load_csv_path(path: Path, required: tuple[str, ...]) -> dict[str, np.ndarray]:
    return load_csv_bytes(path.read_bytes(), required, str(path))


def common_grid(
    model_x: np.ndarray,
    model_y: np.ndarray,
    reference_x: np.ndarray,
    reference_y: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    low = max(float(model_x[0]), float(reference_x[0]))
    high = min(float(model_x[-1]), float(reference_x[-1]))
    mask = (model_x >= low) & (model_x <= high)
    x = model_x[mask]
    if x.size < 3:
        raise ValueError("Model and comparison data have fewer than three common samples.")
    return x, model_y[mask], np.interp(x, reference_x, reference_y)


def fractional_residual(model: np.ndarray, reference: np.ndarray, key: str) -> np.ndarray:
    if key == "TE":
        scale = max(float(np.sqrt(np.mean(reference**2))), 1e-300)
        return (model - reference) / scale
    scale = np.maximum(np.abs(reference), max(float(np.max(np.abs(reference))) * 1e-12, 1e-300))
    return (model - reference) / scale


def safe_covariance_chi2(
    model: np.ndarray,
    data: np.ndarray,
    covariance: np.ndarray,
    label: str,
) -> dict[str, float]:
    if model.ndim != 1 or data.ndim != 1 or model.shape != data.shape:
        raise ValueError(f"{label}: model/data vectors must be one-dimensional and have equal length.")
    if covariance.shape != (data.size, data.size):
        raise ValueError(f"{label}: covariance shape does not match the data vector.")
    if not np.isfinite(covariance).all() or not np.isfinite(model).all() or not np.isfinite(data).all():
        raise ValueError(f"{label}: non-finite likelihood input.")
    scale = max(float(np.max(np.abs(covariance))), np.finfo(float).tiny)
    asymmetry = float(np.max(np.abs(covariance - covariance.T))) / scale
    if asymmetry > 1e-10:
        raise ValueError(f"{label}: covariance asymmetry {asymmetry:.3e} exceeds 1e-10.")
    covariance = 0.5 * (covariance + covariance.T)
    try:
        chol = np.linalg.cholesky(covariance)
    except np.linalg.LinAlgError as exc:
        raise ValueError(f"{label}: covariance must be positive definite.") from exc
    residual = data - model
    whitened = np.linalg.solve(chol, residual)
    chi2 = float(whitened @ whitened)
    logdet = float(2.0 * np.log(np.diag(chol)).sum())
    return {
        "chi2": chi2,
        "dof": int(data.size),
        "reduced_chi2": chi2 / data.size,
        "logdet_covariance": logdet,
        "gaussian_log_likelihood_without_constant": -0.5 * (chi2 + logdet),
    }


def load_cmb_likelihood(path: Path, model: dict[str, np.ndarray]) -> dict[str, Any]:
    with np.load(path, allow_pickle=False) as archive:
        required = {"ell", "spectrum_order", "data_vector", "covariance"}
        missing = required.difference(archive.files)
        if missing:
            raise ValueError(f"{path}: missing likelihood arrays {sorted(missing)}")
        ell = np.asarray(archive["ell"], dtype=float).reshape(-1)
        raw_order = np.asarray(archive["spectrum_order"]).reshape(-1)
        order = [
            x.decode("utf-8") if isinstance(x, (bytes, np.bytes_)) else str(x)
            for x in raw_order
        ]
        data = np.asarray(archive["data_vector"], dtype=float).reshape(-1)
        covariance = np.asarray(archive["covariance"], dtype=float)
    if not order or len(set(order)) != len(order):
        raise ValueError(f"{path}: spectrum_order must contain unique spectrum labels.")
    if ell.size < 3 or not np.isfinite(ell).all() or np.any(np.diff(ell) <= 0):
        raise ValueError(f"{path}: ell must be finite and strictly increasing.")
    pieces = []
    for item in order:
        label = item.upper().replace("C_ELL_", "")
        key = SPECTRA.get(label)
        if key is None:
            raise ValueError(f"{path}: unsupported spectrum label {item!r}.")
        if ell.min() < model["ell"][0] or ell.max() > model["ell"][-1]:
            raise ValueError(f"{path}: likelihood ell grid extends beyond the model support.")
        pieces.append(np.interp(ell, model["ell"], model[key]))
    vector = np.concatenate(pieces)
    metrics = safe_covariance_chi2(vector, data, covariance, str(path))
    metrics.update({
        "likelihood_file": str(path),
        "spectrum_order": order,
        "ell_samples": int(ell.size),
    })
    return {"model_vector": vector, "data_vector": data, "covariance": covariance, "metrics": metrics}


def load_matter_likelihood(path: Path, model: dict[str, np.ndarray]) -> dict[str, Any]:
    with np.load(path, allow_pickle=False) as archive:
        required = {"k_Mpc_inv", "data_vector", "covariance"}
        missing = required.difference(archive.files)
        if missing:
            raise ValueError(f"{path}: missing likelihood arrays {sorted(missing)}")
        kval = np.asarray(archive["k_Mpc_inv"], dtype=float).reshape(-1)
        data = np.asarray(archive["data_vector"], dtype=float).reshape(-1)
        covariance = np.asarray(archive["covariance"], dtype=float)
    if kval.size < 3 or not np.isfinite(kval).all() or np.any(np.diff(kval) <= 0):
        raise ValueError(f"{path}: k_Mpc_inv must be finite and strictly increasing.")
    if kval.min() < model["k_Mpc^-1"][0] or kval.max() > model["k_Mpc^-1"][-1]:
        raise ValueError(f"{path}: likelihood k grid extends beyond the model support.")
    vector = np.interp(kval, model["k_Mpc^-1"], model["Pk_linear_Mpc3"])
    metrics = safe_covariance_chi2(vector, data, covariance, str(path))
    metrics.update({"likelihood_file": str(path), "k_samples": int(kval.size)})
    return {"model_vector": vector, "data_vector": data, "covariance": covariance, "metrics": metrics}


def compare_likelihood_to_baseline(
    likelihood: dict[str, Any],
    baseline_vector: np.ndarray | None,
    label: str,
) -> dict[str, Any]:
    result = dict(likelihood["metrics"])
    if baseline_vector is not None:
        baseline = safe_covariance_chi2(
            baseline_vector,
            likelihood["data_vector"],
            likelihood["covariance"],
            label + " baseline",
        )
        delta = result["chi2"] - baseline["chi2"]
        result["baseline_chi2"] = baseline["chi2"]
        result["baseline_reduced_chi2"] = baseline["reduced_chi2"]
        result["delta_chi2_DQG_minus_baseline"] = delta
        result["delta_log_likelihood_DQG_minus_baseline"] = -0.5 * delta
    else:
        result["baseline_comparison"] = "not supplied; only the DQG data likelihood is evaluated"
    return result


def plot_cmb(
    variant: str,
    model: dict[str, np.ndarray],
    comparison: dict[str, np.ndarray] | None,
    out_dir: Path,
) -> list[str]:
    import matplotlib.pyplot as plt

    out_dir.mkdir(parents=True, exist_ok=True)
    ell = model["ell"]
    fig, axes = plt.subplots(4, 1, figsize=(10, 12), sharex=True, constrained_layout=True)
    specs = (("TT", "Cl_TT", "log"), ("TE", "Cl_TE", "linear"),
             ("EE", "Cl_EE", "log"), ("Lensing $C_L^{\\phi\\phi}$", "Cl_phi_phi", "log"))
    for ax, (label, column, scale) in zip(axes, specs):
        values = model[column]
        ax.plot(ell, values, label=f"DQG — {variant}")
        if comparison is not None:
            ax.plot(comparison["ell"], comparison[column], linestyle="--", label="comparison")
        if scale == "log":
            positive = values[values > 0]
            if positive.size:
                ax.set_yscale("log")
        ax.set_ylabel(label)
        ax.legend(loc="best")
        ax.grid(True, alpha=0.25)
    axes[-1].set_xlabel(r"Multipole $\ell$ or $L$")
    spectrum_path = out_dir / f"{variant}_CMB_TT_TE_EE_lensing.png"
    fig.savefig(spectrum_path, dpi=220)
    plt.close(fig)
    created = [str(spectrum_path)]

    if comparison is not None:
        fig, axes = plt.subplots(4, 1, figsize=(10, 12), sharex=True, constrained_layout=True)
        for ax, (label, column, _) in zip(axes, specs):
            x, y, ref = common_grid(ell, model[column], comparison["ell"], comparison[column])
            residual = fractional_residual(y, ref, label if label in ("TT", "TE", "EE") else "PP")
            ax.axhline(0.0, linewidth=0.9)
            ax.plot(x, residual)
            ax.set_ylabel(f"$\\Delta {label}$ / scale")
            ax.grid(True, alpha=0.25)
        axes[-1].set_xlabel(r"Multipole $\ell$ or $L$")
        residual_path = out_dir / f"{variant}_CMB_residuals.png"
        fig.savefig(residual_path, dpi=220)
        plt.close(fig)
        created.append(str(residual_path))
    return created


def plot_matter(
    variant: str,
    model: dict[str, np.ndarray],
    comparison: dict[str, np.ndarray] | None,
    out_dir: Path,
) -> list[str]:
    import matplotlib.pyplot as plt

    out_dir.mkdir(parents=True, exist_ok=True)
    k = model["k_Mpc^-1"]
    pk = model["Pk_linear_Mpc3"]
    fig, ax = plt.subplots(figsize=(9, 6), constrained_layout=True)
    ax.loglog(k, pk, label=f"DQG — {variant}")
    if comparison is not None:
        ax.loglog(comparison["k_Mpc^-1"], comparison["Pk_linear_Mpc3"], linestyle="--", label="comparison")
    ax.set_xlabel(r"$k\ [{\rm Mpc}^{-1}]$")
    ax.set_ylabel(r"$P_m(k)\ [{\rm Mpc}^3]$")
    ax.legend()
    ax.grid(True, which="both", alpha=0.25)
    spectrum_path = out_dir / f"{variant}_matter_transfer.png"
    fig.savefig(spectrum_path, dpi=220)
    plt.close(fig)
    created = [str(spectrum_path)]
    if comparison is not None:
        x, y, ref = common_grid(k, pk, comparison["k_Mpc^-1"], comparison["Pk_linear_Mpc3"])
        residual = fractional_residual(y, ref, "Pk")
        fig, ax = plt.subplots(figsize=(9, 5), constrained_layout=True)
        ax.axhline(0.0, linewidth=0.9)
        ax.semilogx(x, residual)
        ax.set_xlabel(r"$k\ [{\rm Mpc}^{-1}]$")
        ax.set_ylabel(r"Fractional $\Delta P_m/P_m$")
        ax.grid(True, which="both", alpha=0.25)
        residual_path = out_dir / f"{variant}_matter_residuals.png"
        fig.savefig(residual_path, dpi=220)
        plt.close(fig)
        created.append(str(residual_path))
    return created


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True, help="Test 7 spectra ZIP bundle")
    parser.add_argument("--out-dir", type=Path, default=Path("DQG_CMB_RELEASE_PLOTS"))
    parser.add_argument("--reference-cmb", type=Path, help="CSV using the exact five-column CMB schema")
    parser.add_argument("--reference-matter", type=Path, help="CSV using the exact two-column matter schema")
    parser.add_argument("--baseline-cmb", type=Path, help="comparison model for covariance likelihood difference")
    parser.add_argument("--baseline-matter", type=Path, help="comparison model for matter likelihood difference")
    parser.add_argument("--cmb-likelihood", type=Path, help="NPZ with ell, spectrum_order, data_vector, covariance")
    parser.add_argument("--matter-likelihood", type=Path, help="NPZ with k_Mpc_inv, data_vector, covariance")
    args = parser.parse_args()

    if not args.bundle.is_file():
        parser.error(f"bundle not found: {args.bundle}")
    if args.reference_cmb and args.baseline_cmb and args.reference_cmb.resolve() == args.baseline_cmb.resolve():
        parser.error("reference-cmb and baseline-cmb must be distinct inputs.")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    reference_cmb = load_csv_path(args.reference_cmb, CMB_COLUMNS) if args.reference_cmb else None
    reference_matter = load_csv_path(args.reference_matter, PK_COLUMNS) if args.reference_matter else None
    baseline_cmb = load_csv_path(args.baseline_cmb, CMB_COLUMNS) if args.baseline_cmb else None
    baseline_matter = load_csv_path(args.baseline_matter, PK_COLUMNS) if args.baseline_matter else None

    with zipfile.ZipFile(args.bundle, "r") as archive:
        bad_member = archive.testzip()
        if bad_member is not None:
            raise ValueError(f"Corrupt ZIP member: {bad_member}")
        names = sorted(archive.namelist())
        cmb_files = [name for name in names if name.endswith("_CMB_TT_TE_EE_LENSING.csv")]
        pk_files = [name for name in names if name.endswith("_linear_Pk.csv")]
        if not cmb_files or not pk_files:
            raise ValueError("The bundle must contain a CMB CSV and a matter-transfer CSV for each exported variant.")
        manifest_files = [name for name in names if name.endswith("SPECTRA_BUNDLE_MANIFEST.json")]
        if not manifest_files:
            raise ValueError("The spectra bundle manifest is missing.")
        manifest = json.loads(archive.read(manifest_files[0]).decode("utf-8"))
        report: dict[str, Any] = {
            "framework": manifest.get("framework", "DQG 1.3.1"),
            "bundle_status": manifest.get("status"),
            "physical_execution_record": manifest.get("physical_execution_record", {}),
            "scope_flags": {
                key: manifest.get(key)
                for key in (
                    "full_q_grid_physical_collision_history",
                    "full_collisional_mode_time_evolution",
                    "bidirectional_Jordan_metric_visible_sector_feedback",
                    "full_interacting_Einstein_Boltzmann_closure",
                )
            },
            "bundle_sha256": file_sha256(args.bundle),
            "comparison_inputs": {
                "reference_cmb_sha256": file_sha256(args.reference_cmb) if args.reference_cmb else None,
                "reference_matter_sha256": file_sha256(args.reference_matter) if args.reference_matter else None,
                "baseline_cmb_sha256": file_sha256(args.baseline_cmb) if args.baseline_cmb else None,
                "baseline_matter_sha256": file_sha256(args.baseline_matter) if args.baseline_matter else None,
                "cmb_likelihood_sha256": file_sha256(args.cmb_likelihood) if args.cmb_likelihood else None,
                "matter_likelihood_sha256": file_sha256(args.matter_likelihood) if args.matter_likelihood else None,
            },
            "variants": {},
            "likelihood_note": (
                "No likelihood is calculated without a supplied observed data vector and its full covariance."
            ),
        }

        pk_by_variant = {name.split("_linear_Pk.csv")[0]: name for name in pk_files}
        for cmb_name in cmb_files:
            variant = cmb_name.split("_CMB_TT_TE_EE_LENSING.csv")[0]
            if variant not in pk_by_variant:
                raise ValueError(f"No matching linear matter-transfer CSV for variant {variant}.")
            model_cmb = load_csv_bytes(archive.read(cmb_name), CMB_COLUMNS, cmb_name)
            model_pk = load_csv_bytes(archive.read(pk_by_variant[variant]), PK_COLUMNS, pk_by_variant[variant])

            cmb_comparison = reference_cmb or baseline_cmb
            pk_comparison = reference_matter or baseline_matter
            generated = plot_cmb(variant, model_cmb, cmb_comparison, args.out_dir)
            generated.extend(plot_matter(variant, model_pk, pk_comparison, args.out_dir))

            likelihood_result: dict[str, Any] = {}
            if args.cmb_likelihood:
                cmb_like = load_cmb_likelihood(args.cmb_likelihood, model_cmb)
                baseline_vector = None
                if baseline_cmb is not None:
                    with np.load(args.cmb_likelihood, allow_pickle=False) as likelihood_archive:
                        raw_order = np.asarray(likelihood_archive["spectrum_order"]).reshape(-1)
                        order = [
                            x.decode("utf-8") if isinstance(x, (bytes, np.bytes_)) else str(x)
                            for x in raw_order
                        ]
                        ell = np.asarray(likelihood_archive["ell"], dtype=float).reshape(-1)
                    baseline_parts = []
                    for item in order:
                        key = SPECTRA[item.upper().replace("C_ELL_", "")]
                        if ell.min() < baseline_cmb["ell"][0] or ell.max() > baseline_cmb["ell"][-1]:
                            raise ValueError("Baseline CMB spectrum does not cover the likelihood ell range.")
                        baseline_parts.append(np.interp(ell, baseline_cmb["ell"], baseline_cmb[key]))
                    baseline_vector = np.concatenate(baseline_parts)
                likelihood_result["CMB"] = compare_likelihood_to_baseline(
                    cmb_like, baseline_vector, "CMB"
                )
            if args.matter_likelihood:
                matter_like = load_matter_likelihood(args.matter_likelihood, model_pk)
                baseline_vector = None
                if baseline_matter is not None:
                    with np.load(args.matter_likelihood, allow_pickle=False) as archive_like:
                        kval = np.asarray(archive_like["k_Mpc_inv"], dtype=float).reshape(-1)
                    if kval.min() < baseline_matter["k_Mpc^-1"][0] or kval.max() > baseline_matter["k_Mpc^-1"][-1]:
                        raise ValueError("Baseline matter spectrum does not cover the likelihood k range.")
                    baseline_vector = np.interp(
                        kval, baseline_matter["k_Mpc^-1"], baseline_matter["Pk_linear_Mpc3"]
                    )
                likelihood_result["matter"] = compare_likelihood_to_baseline(
                    matter_like, baseline_vector, "matter"
                )

            report["variants"][variant] = {
                "CMB_source": cmb_name,
                "matter_source": pk_by_variant[variant],
                "plots": generated,
                "likelihood": likelihood_result,
            }

    report_path = args.out_dir / "DQG_SPECTRA_COMPARISON_REPORT.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True, allow_nan=False), encoding="utf-8")
    print(json.dumps({"status": "PASS", "report": str(report_path), "variants": list(report["variants"])}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
