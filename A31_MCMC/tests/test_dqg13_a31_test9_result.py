from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "A31_MCMC/source_archive/DQG13_A31_TEST9_RESULT_2026-12-23.json"
NOTEBOOK = ROOT / "A31_MCMC/colab/DQG13_A31_Test9_R26_Candidate_Recovery_and_Transport.ipynb"


def load_record() -> dict:
    return json.loads(RECORD.read_text(encoding="utf-8"))


def test_test9_reproduces_both_candidate_grid_identities() -> None:
    result = load_record()
    assert result["candidate_archive_recovery"]["deterministic_rebuild_status"] == "PASS"
    variants = result["candidate_archive_recovery"]["variants"]
    assert set(variants) == {"R26_2021_Yukawa", "R26_2024_Yukawa"}
    expected = {
        "R26_2021_Yukawa": "1bb99ee6fe0e5d9a2b30f66b2c3ac5f0d8b73e35caba2fa40435ea6a3cd126f4",
        "R26_2024_Yukawa": "e0c0a2a87d86abc486ca72b28d60b1c29576935973bf72e0d37dcaff3a026c7d",
    }
    for name, digest in expected.items():
        item = variants[name]
        assert item["M2_sha256"] == digest
        assert item["rebuilt_maintained_reader_status"] == "PASS"
        assert item["spin_averaged"] is True
        assert item["identical_final_state_factor_included"] is False
    assert result["candidate_archive_recovery"]["M2_shape"] == [21, 64, 48]


def test_test9_transport_has_full_pair_variant_velocity_shape() -> None:
    result = load_record()
    transport = result["candidate_transport"]
    assert transport["status"] == "PASS"
    assert transport["classification"] == "CANDIDATE_ONLY_NOT_PHYSICAL_PRODUCTION_INPUT"
    assert transport["array_shape"] == [21, 2, 128]
    assert transport["velocity_node_count"] == 128
    assert transport["extrapolation_used"] is False
    lo, hi = transport["velocity_domain_km_s"]
    assert math.isclose(lo, 1.0, rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(hi, 299479.3232799128, rel_tol=0.0, abs_tol=1e-8)


def test_test9_angular_quadrature_convergence_is_recorded() -> None:
    result = load_record()
    q = result["candidate_transport"]["quadrature_max_relative_difference"]
    assert q["passed"] is True
    assert q["pass_threshold"] == 0.02
    assert math.isclose(q["sigma_T"], 0.008435299871950581, rel_tol=0.0, abs_tol=1e-15)
    assert math.isclose(q["sigma_V_P2"], 0.008583432898263752, rel_tol=0.0, abs_tol=1e-15)
    assert q["sigma_T"] < q["pass_threshold"]
    assert q["sigma_V_P2"] < q["pass_threshold"]


def test_test9_preserves_physical_input_boundary_and_nbs_inventory() -> None:
    result = load_record()
    nbs = result["physical_NBS_inventory"]
    assert nbs["expected_block_count"] == 10
    assert nbs["configured_drive_blocks_present"] == 0
    assert sum(x["two_body_window"] for x in nbs["blocks"]) == 5
    assert sum(not x["two_body_window"] for x in nbs["blocks"]) == 5
    assert all(not x["configured_drive_input_present"] for x in nbs["blocks"])
    assert result["physical_admission"]["status"] == "NOT_ADMITTED_CANDIDATE_ONLY"
    assert result["downstream_execution"]["full_q_grid_physical_collision_history_run"] is False
    assert result["downstream_execution"]["CLASS_handoff_run"] is False


def test_test9_preserves_canonical_abundance_and_prior_results() -> None:
    result = load_record()
    assert result["canonical_abundance_Omega_D_h2"] == 0.1149967320
    assert all(result["preservation"].values())
    assert result["overall_status"] == (
        "PASS_CANDIDATE_GRID_AND_TRANSPORT_TEST__PHYSICAL_SOURCE_GATE_REMAINS_OPEN"
    )


def test_test9_colab_notebook_is_a_valid_run_all_notebook() -> None:
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    assert notebook["cells"]
    text = "\n".join(
        "".join(cell.get("source", []))
        for cell in notebook["cells"]
    )
    for phrase in (
        "Runtime → Run all",
        "DQG13_A31_TEST9_CANDIDATE_RECOVERY",
        "derive_transport_from_physical_amplitudes",
        "quadrature_order=96",
        "HALQCD_NBS",
    ):
        assert phrase in text
