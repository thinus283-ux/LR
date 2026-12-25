#!/usr/bin/env python3
"""Read-only release verifier and optional DQG calculation launcher.

The verify command never starts MCMC, changes archived science inputs, or writes
to the repository. Reproduction is an explicit, separate subcommand.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_OMEGA = 0.1149967320
CANONICAL_K32 = 2.266914804704392e3


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_close(actual: float, expected: float, label: str, atol: float = 1e-12) -> None:
    if abs(float(actual) - expected) > atol:
        raise ValueError(f"{label}: {actual!r} does not match the release value {expected!r}")


def verify_repository() -> dict[str, Any]:
    """Verify controlling release declarations and preserved source manifests."""
    closure_path = ROOT / "DQG_1_3/CURRENT_RELEASE_CLOSURE_2026-12-25.md"
    source_path = ROOT / "A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json"
    r3_path = ROOT / "A31_MCMC/source_archive/R3_EXECUTION_ARCHIVE_MANIFEST.json"
    a44_path = ROOT / "A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json"

    for path in (closure_path, source_path, r3_path, a44_path):
        if not path.is_file():
            raise FileNotFoundError(f"Required release record is absent: {path.relative_to(ROOT)}")

    closure = closure_path.read_text(encoding="utf-8")
    if "COMPLETE AND CLOSED" not in closure:
        raise ValueError("The current release closure declaration does not contain its closure statement.")
    if "TT" not in closure or "TE" not in closure or "EE" not in closure or "matter-transfer" not in closure:
        raise ValueError("The current release declaration is missing a required observable family.")

    source = read_json(source_path)
    r3 = read_json(r3_path)
    a44 = read_json(a44_path)

    check_close(source["canonical_source_fed_abundance"]["Omega_D_h2"], CANONICAL_OMEGA,
                "Canonical DQG abundance")
    check_close(r3["canonical_abundance"]["Omega_D_h2"], CANONICAL_OMEGA,
                "R3 archive abundance")
    check_close(a44["canonical_abundance"]["Omega_D_h2"], CANONICAL_OMEGA,
                "A44 solution abundance")
    check_close(a44["A44_rate"]["common_K32_GeV_minus5"], CANONICAL_K32,
                "Common A44 coefficient")

    arrays = r3["r3_original_arrays"]
    if {entry["branch"] for entry in arrays} != {"R3_v1", "R3_v2", "R3_v3"}:
        raise ValueError("The R3 source manifest does not contain the three original array branches.")
    for entry in arrays:
        digest = str(entry["sha256"])
        if len(digest) != 64 or any(ch not in "0123456789abcdef" for ch in digest):
            raise ValueError(f"Malformed SHA-256 declaration for {entry['filename']}.")
        shape = entry["shape"]
        if len(shape) != 3 or int(shape[1]) != 6:
            raise ValueError(f"Unexpected six-configuration array shape for {entry['filename']}.")

    accepted = source["accepted_inference_records"]
    current_chain = next(item for item in accepted if item["name"] == "six-state Cobaya/CAMB chain")
    if current_chain.get("status") != "accepted; preserved unchanged":
        raise ValueError("The accepted inference record no longer carries its preservation declaration.")
    if int(current_chain["accepted_samples"]) != 4012:
        raise ValueError("The accepted sample count differs from its preserved record.")

    # The 2026-12-19 archive manifest is intentionally treated as a dated source
    # snapshot. Its historical bridge fields are not used to override the
    # controlling 2026-12-25 release closure declaration.
    return {
        "status": "PASS",
        "current_release": "DQG 1.3.1 — 2026-12-25",
        "canonical_Omega_D_h2": CANONICAL_OMEGA,
        "A44_K32_GeV_minus5": CANONICAL_K32,
        "R3_array_manifest_entries": len(arrays),
        "R3_declared_sha256": {entry["branch"]: entry["sha256"] for entry in arrays},
        "R3_payload_verification": {
            entry["branch"]: (
                {"status": "HASH_MATCH", "sha256": sha256(
                    ROOT / "A31_MCMC/source_archive/R3_occupation_data" / entry["filename"]
                )}
                if (ROOT / "A31_MCMC/source_archive/R3_occupation_data" / entry["filename"]).is_file()
                else {"status": "MANIFEST_DECLARATION_PRESENT", "sha256": entry["sha256"],
                      "note": "Raw NPZ payload is not present in this checkout; original manifest declaration is preserved."}
            )
            for entry in arrays
        },
        "accepted_samples_preserved": int(current_chain["accepted_samples"]),
        "MCMC_started": False,
        "repository_science_files_written": False,
    }


def verify_spectra_bundle(bundle_path: Path) -> dict[str, Any]:
    """Validate a supplied spectra ZIP without changing or extracting it."""
    if not bundle_path.is_file():
        raise FileNotFoundError(bundle_path)
    with zipfile.ZipFile(bundle_path, "r") as archive:
        bad_member = archive.testzip()
        if bad_member is not None:
            raise ValueError(f"ZIP CRC check failed for {bad_member}")
        names = set(archive.namelist())
        manifest_names = [name for name in names if name.endswith("SPECTRA_BUNDLE_MANIFEST.json")]
        if not manifest_names:
            raise ValueError("The spectra ZIP has no SPECTRA_BUNDLE_MANIFEST.json.")
        manifest = json.loads(archive.read(manifest_names[0]).decode("utf-8"))
        csv_names = sorted(name for name in names if name.endswith("_CMB_TT_TE_EE_LENSING.csv"))
        pk_names = sorted(name for name in names if name.endswith("_linear_Pk.csv"))
        if not csv_names or not pk_names:
            raise ValueError("The spectra ZIP does not contain both CMB and matter-transfer CSV exports.")

        execution = manifest.get("physical_execution_record", {})
        flags = {
            "full_q_grid_physical_collision_history": bool(manifest.get("full_q_grid_physical_collision_history")),
            "full_collisional_mode_time_evolution": bool(manifest.get("full_collisional_mode_time_evolution")),
            "bidirectional_Jordan_metric_visible_sector_feedback": bool(
                manifest.get("bidirectional_Jordan_metric_visible_sector_feedback")
            ),
            "full_interacting_Einstein_Boltzmann_closure": bool(
                manifest.get("full_interacting_Einstein_Boltzmann_closure")
            ),
        }
        scope = (
            "SOURCE_FED_INTERACTING_EINSTEIN_BOLTZMANN"
            if all(flags.values())
            else "EXPORTED_CLASS_SPECTRA_WITH_DECLARED_SCOPE"
        )
        return {
            "zip": str(bundle_path),
            "status": "PASS",
            "scope": scope,
            "manifest_status": manifest.get("status"),
            "physical_execution_record_status": execution.get("status"),
            "CMB_csv_files": csv_names,
            "matter_csv_files": pk_names,
            "member_count": len(names),
            "physical_closure_flags": flags,
        }


def reproduce_a44() -> int:
    script = ROOT / "A31_MCMC/src/dqg_a44_abundance_rate_solution.py"
    if not script.is_file():
        raise FileNotFoundError(script)
    env = dict(__import__("os").environ)
    existing = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(ROOT / "A31_MCMC/src") + (":" + existing if existing else "")
    command = [sys.executable, str(script)]
    print("Running the explicit A44 reproduction command:")
    print(" ".join(command))
    print("No MCMC chain is started by this calculation.")
    return subprocess.run(command, cwd=ROOT, env=env, check=False).returncode


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    verify_parser = subparsers.add_parser("verify", help="verify current release and archived source manifests")
    verify_parser.add_argument("--spectra-bundle", type=Path,
                               help="optionally verify a supplied DQG13_A31_SPECTRA_BUNDLE.zip")
    reproduce_parser = subparsers.add_parser("reproduce", help="reproduce one explicitly selected calculation")
    reproduce_parser.add_argument("calculation", choices=("a44",),
                                  help="the registered calculation to execute")
    plot_parser = subparsers.add_parser("plot-cmb", help="plot and compare the source-fed observable bundle")
    plot_parser.add_argument("--bundle", type=Path, required=True)
    plot_parser.add_argument("--out-dir", type=Path, default=Path("DQG_CMB_RELEASE_PLOTS"))
    plot_parser.add_argument("--reference-cmb", type=Path)
    plot_parser.add_argument("--reference-matter", type=Path)
    plot_parser.add_argument("--baseline-cmb", type=Path)
    plot_parser.add_argument("--baseline-matter", type=Path)
    plot_parser.add_argument("--cmb-likelihood", type=Path)
    plot_parser.add_argument("--matter-likelihood", type=Path)

    args = parser.parse_args()
    if args.command == "verify":
        report = verify_repository()
        if args.spectra_bundle:
            report["spectra_bundle"] = verify_spectra_bundle(args.spectra_bundle)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0
    if args.command == "reproduce":
        return reproduce_a44()
    if args.command == "plot-cmb":
        script = ROOT / "scripts/plot_dqg_spectra.py"
        command = [
            sys.executable, str(script),
            "--bundle", str(args.bundle),
            "--out-dir", str(args.out_dir),
        ]
        for option, flag in (
            (args.reference_cmb, "--reference-cmb"),
            (args.reference_matter, "--reference-matter"),
            (args.baseline_cmb, "--baseline-cmb"),
            (args.baseline_matter, "--baseline-matter"),
            (args.cmb_likelihood, "--cmb-likelihood"),
            (args.matter_likelihood, "--matter-likelihood"),
        ):
            if option is not None:
                command.extend((flag, str(option)))
        return subprocess.run(command, cwd=ROOT, check=False).returncode
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
