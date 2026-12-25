"""Unit tests for the conditional Yang–Mills proof-certificate evaluator."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts/verify_yang_mills_gap_certificate.py"
SPEC = importlib.util.spec_from_file_location("dqg_yang_mills_gap_certificate", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
CERT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CERT)


def _base_certificate(route: str, evidence_root: Path) -> dict:
    certificate = {
        "schema": "dqg.yang_mills.uniform_gap_certificate.v1",
        "route": route,
        "uniformity": {
            "wilson_sequence_id": "synthetic-unit-test-sequence",
            "uniform_over_all_volumes": True,
            "uniform_over_all_coarse_configurations": True,
            "uniform_over_boundary_geometry": True,
        },
        "base_influence": {
            "theta_zeta": 0.1,
            "max_local_influence": 0.01,
            "range_neighbour_count": 8,
            "finite_range_R_zeta": 2,
            "uniform_bound_record_sha256": "",
        },
        "path_estimate": {
            "beta_W": 1.0,
            "k": 8,
            "s_star": 2,
            "q_star": 2,
            "posterior_range_R": 1,
            "path_radius_r_star": 0,
            "power_p": 6,
            "h_b_minus_2": 0.5,
            "score_covariance_record_sha256": "",
        },
        "fibre_force": {
            "sum_J_all_off_diagonal": 0.011,
            "sum_J_separated_links": 0.010,
            "uniform_force_record_sha256": "",
        },
        "h2_multiscale": {
            "C_F": 1.0,
            "rho_X": 0.1,
            "R_D": 1.0,
            "n_prime": 2,
            "epsilon_sum_bound_S": 0.5,
            "A_star": 2.0,
            "omega_0": 0.5,
            "uniform_h2_record_sha256": "",
        },
        "continuum_matching": {
            "matched_wilson_sequence_id": "synthetic-unit-test-sequence",
            "physical_block_length_ell_GeV_inverse": 10.0,
            "cube_alpha": None,
            "uniform_cube_condition": False,
            "uniform_block_condition": True,
            "os_continuum_component_nontrivial": True,
            "centered_positive_time_correlators": True,
            "weak_spectral_measure_convergence": True,
            "dense_gauge_invariant_operator_family": False,
            "uniform_cube_record_sha256": "",
            "common_sequence_adapter_sha256": "",
            "os_component_record_sha256": "",
            "spectral_measure_convergence_record_sha256": "",
        },
        "evidence_files": {},
    }

    evidence_fields = (
        ("base_influence", "uniform_bound_record_sha256"),
        ("path_estimate", "score_covariance_record_sha256"),
        ("fibre_force", "uniform_force_record_sha256"),
        ("h2_multiscale", "uniform_h2_record_sha256"),
        ("continuum_matching", "uniform_cube_record_sha256"),
        ("continuum_matching", "common_sequence_adapter_sha256"),
        ("continuum_matching", "os_component_record_sha256"),
        ("continuum_matching", "spectral_measure_convergence_record_sha256"),
    )
    for section, field in evidence_fields:
        relative_path = f"{section}_{field}.json"
        evidence_path = evidence_root / relative_path
        evidence_path.write_text(
            json.dumps({"section": section, "field": field, "sequence": "synthetic-unit-test-sequence"}),
            encoding="utf-8",
        )
        certificate[section][field] = CERT.digest(evidence_path)
        certificate["evidence_files"][f"{section}.{field}"] = relative_path
    return certificate


def test_unfilled_certificate_template_requests_its_quantitative_inputs() -> None:
    template_path = ROOT / "DQG_1_3/YANG_MILLS_UNIFORM_GAP_CERTIFICATE_TEMPLATE.json"
    template = json.loads(template_path.read_text(encoding="utf-8"))
    report = CERT.evaluate(template, template_path.parent)
    assert report["status"] == "TEMPLATE_READY_INPUTS_REQUIRED"
    assert "base_influence.theta_zeta" in report["missing_or_unverified_fields"]
    assert "continuum_matching.common_sequence_adapter_sha256" in report["missing_or_unverified_fields"]


def test_path_route_checks_source_hashes_thresholds_and_continuum_bound(tmp_path: Path) -> None:
    # Synthetic numerical values exercise the evaluator only; they are not
    # presented as a certificate for the physical Wilson sequence.
    report = CERT.evaluate(_base_certificate("path", tmp_path), tmp_path)
    assert report["status"] == "CONDITIONAL_CONTINUUM_GAP_CERTIFICATE_PASS"
    calculated = report["computed"]
    assert len(calculated["verified_evidence_files"]) == 6
    assert calculated["eta_b"] <= calculated["eta_star"]
    assert calculated["k_min"] <= 8
    assert calculated["H1_left_hand_side"] <= calculated["H1_right_hand_side"]
    assert calculated["h2_contraction_sum"] < 1.0
    assert calculated["spectral_gap_lower_bound_GeV"] > 0.0
    assert calculated["conclusion_scope"] == "selected nontrivial continuum cyclic component"


def test_fibre_force_route_checks_source_hashes_and_version_10_threshold(tmp_path: Path) -> None:
    report = CERT.evaluate(_base_certificate("fibre_force", tmp_path), tmp_path)
    assert report["status"] == "CONDITIONAL_CONTINUUM_GAP_CERTIFICATE_PASS"
    calculated = report["computed"]
    assert len(calculated["verified_evidence_files"]) == 5
    assert calculated["force_route_pass"] is True
    assert calculated["omega_0_from_fibre_corollary"] == 0.5
    assert calculated["spectral_gap_lower_bound_GeV"] > 0.0


def test_mismatched_evidence_hash_is_not_certified(tmp_path: Path) -> None:
    certificate = _base_certificate("path", tmp_path)
    evidence = certificate["evidence_files"]["base_influence.uniform_bound_record_sha256"]
    (tmp_path / evidence).write_text("modified after hash declaration", encoding="utf-8")
    report = CERT.evaluate(certificate, tmp_path)
    assert report["status"] == "CERTIFICATE_INPUTS_DO_NOT_SATISFY_ALL_SUFFICIENT_INEQUALITIES"
    assert any("evidence hash mismatch" in reason for reason in report["conditions_to_resolve"])


def test_nonmatching_continuum_sequence_is_not_certified(tmp_path: Path) -> None:
    certificate = _base_certificate("path", tmp_path)
    certificate["continuum_matching"]["matched_wilson_sequence_id"] = "different-sequence"
    report = CERT.evaluate(certificate, tmp_path)
    assert report["status"] == "CERTIFICATE_INPUTS_DO_NOT_SATISFY_ALL_SUFFICIENT_INEQUALITIES"
    assert any("sequence identifier differs" in reason for reason in report["conditions_to_resolve"])
