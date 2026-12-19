#!/usr/bin/env python3
"""Static integrity checks for the DQG 1.3 Revision 27 repository."""
from __future__ import annotations

import ast
import json
import math
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_OMEGA_D_H2 = 0.1149967320


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_fixed_density() -> None:
    cfg_path = ROOT / "A31_MCMC/config/dqg13_a31_fixed_density.yaml"
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    value = float(cfg["params"]["omega_D_kin"]["value"])
    assert math.isclose(value, CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14)
    assert "omega_D_kin" not in cfg["sampler"]["mcmc"].get("params", {})


def test_source_manifest() -> None:
    path = ROOT / "A31_MCMC/source_archive/R3_EXECUTION_ARCHIVE_MANIFEST.json"
    manifest = read_json(path)
    assert math.isclose(
        float(manifest["canonical_fixed_abundance"]["Omega_D_h2"]),
        CANONICAL_OMEGA_D_H2,
        rel_tol=0.0,
        abs_tol=1e-14,
    )
    scripts = manifest["original_R3_execution_scripts"]
    assert {Path(item["path"]).name for item in scripts} == {
        "DQG13_R3_v1_execution.py",
        "DQG13_R3_v2_execution.py",
        "DQG13_R3_v3_execution.py",
    }
    for item in scripts:
        blob_sha = item["github_blob_sha"]
        assert len(blob_sha) == 40 and all(ch in "0123456789abcdef" for ch in blob_sha)

    arrays = manifest["r3_original_arrays"]
    assert {item["branch"] for item in arrays} == {"R3_v1", "R3_v2", "R3_v3"}
    for item in arrays:
        digest = item["sha256"]
        assert len(digest) == 64 and all(ch in "0123456789abcdef" for ch in digest)
        assert item["shape"][1] == 6

    matrix_ref = manifest["separate_matrix_reference"]
    assert matrix_ref["arrays"]["6_0"] == [72, 72]
    assert matrix_ref["arrays"]["10_0"] == [120, 120]
    assert "not substituted" in matrix_ref["note"]


def test_r3_source_syntax() -> None:
    source_dir = ROOT / "A31_MCMC/source_archive/R3_execution"
    for path in sorted(source_dir.glob("DQG13_R3_v*_execution.py")):
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def test_archive_verifier_syntax() -> None:
    for path in [
        ROOT / "A31_MCMC/source_archive/verify_dqg13_r3_archive.py",
        ROOT / "A31_MCMC/colab/publish_dqg13_r3_release.py",
    ]:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def test_prediction_policy() -> None:
    path = ROOT / "PREDICTION_POLICY.md"
    content = path.read_text(encoding="utf-8")
    required = [
        "established observational data",
        "covariance",
        "not described as an independent prediction",
        "not promoted as a prediction",
    ]
    for phrase in required:
        assert phrase in content


def test_notebook_json_and_code_syntax() -> None:
    notebooks = [
        ROOT / "notebooks/DQG_1_3_Accepted_Inference_Record.ipynb",
        ROOT / "notebooks/DQG_1_3_R3_Source_Archive_Audit.ipynb",
        ROOT / "notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb",
        ROOT / "notebooks/DQG_R3_Six_Species_Source_Audit.ipynb",
        ROOT / "notebooks/DQG13_R3_Original_Data_Integrity.ipynb",
        ROOT / "notebooks/DQG13_R3_Publish_GitHub_Release.ipynb",
    ]
    for path in notebooks:
        nb = read_json(path)
        assert nb["nbformat"] == 4
        assert nb["cells"], f"No cells in {path}"
        for cell in nb["cells"]:
            if cell.get("cell_type") == "code":
                ast.parse("".join(cell.get("source", [])), filename=f"{path} cell")


def main() -> None:
    checks = [
        ("fixed density", test_fixed_density),
        ("R3 source manifest", test_source_manifest),
        ("R3 Python source syntax", test_r3_source_syntax),
        ("R3 archive verifier syntax", test_archive_verifier_syntax),
        ("observational prediction policy", test_prediction_policy),
        ("notebook structure and code syntax", test_notebook_json_and_code_syntax),
    ]
    for name, check in checks:
        check()
        print(f"PASS: {name}")
    print(f"All {len(checks)} repository-integrity checks passed.")


if __name__ == "__main__":
    main()
