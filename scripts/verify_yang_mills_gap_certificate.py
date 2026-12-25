#!/usr/bin/env python3
"""Evaluate a quantitative, conditional Yang–Mills spectral-gap certificate.

This utility computes the Version 10 thresholds from supplied constants. It
never infers volume-uniform estimates from finite samples and never converts
an unfilled template into a proof claim.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

FIBRE_FORCE_LIMIT = 2.0 / (17.0 * math.pi**2)


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def number(section: dict[str, Any], key: str, missing: list[str], positive: bool = False) -> float | None:
    value = section.get(key)
    if value is None or isinstance(value, bool):
        missing.append(key)
        return None
    try:
        value = float(value)
    except (TypeError, ValueError):
        missing.append(key)
        return None
    if not math.isfinite(value) or (positive and value <= 0.0):
        missing.append(key)
        return None
    return value


def require_true(section: dict[str, Any], key: str, missing: list[str]) -> bool:
    value = section.get(key)
    if value is not True:
        missing.append(key)
        return False
    return True


def require_hash(section: dict[str, Any], key: str, missing: list[str]) -> str | None:
    value = section.get(key)
    if not isinstance(value, str) or len(value) != 64:
        missing.append(key)
        return None
    if any(c not in "0123456789abcdef" for c in value):
        missing.append(key)
        return None
    return value


def evaluate(data: dict[str, Any], evidence_root: Path | None = None) -> dict[str, Any]:
    missing: list[str] = []
    conditions: list[str] = []
    details: dict[str, Any] = {}

    uniformity = data.get("uniformity") or {}
    sequence_id = uniformity.get("wilson_sequence_id")
    if not isinstance(sequence_id, str) or not sequence_id.strip():
        missing.append("uniformity.wilson_sequence_id")
        sequence_id = None
    for field in (
        "uniform_over_all_volumes",
        "uniform_over_all_coarse_configurations",
        "uniform_over_boundary_geometry",
    ):
        require_true(uniformity, field, missing)

    route = data.get("route")
    if route not in ("path", "fibre_force", "cube"):
        conditions.append("route must be path, fibre_force or cube")
        route = None

    omega_star = None
    if route == "path":
        base = data.get("base_influence") or {}
        theta = number(base, "theta_zeta", missing)
        c_local = number(base, "max_local_influence", missing)
        n_range = number(base, "range_neighbour_count", missing, positive=True)
        rz = number(base, "finite_range_R_zeta", missing)
        require_hash(base, "uniform_bound_record_sha256", missing)
        if theta is not None:
            if not 0.0 <= theta < 1.0:
                conditions.append("base theta_zeta must lie in [0,1)")
        if c_local is not None and n_range is not None and theta is not None:
            base_row_bound = c_local * n_range
            details["base_influence_row_bound"] = base_row_bound
            if base_row_bound > theta + 1e-14:
                conditions.append("N_R_zeta * c_zeta exceeds theta_zeta")
        if rz is not None and rz < 0.0:
            conditions.append("finite_range_R_zeta must be nonnegative")

        path = data.get("path_estimate") or {}
        beta = number(path, "beta_W", missing, positive=True)
        kval_raw = path.get("k")
        if isinstance(kval_raw, bool) or not isinstance(kval_raw, int) or kval_raw < 2:
            missing.append("path_estimate.k")
            kval = None
        else:
            kval = kval_raw
        s_star = number(path, "s_star", missing, positive=True)
        q_star = number(path, "q_star", missing, positive=True)
        R = number(path, "posterior_range_R", missing, positive=True)
        r_star = number(path, "path_radius_r_star", missing)
        p = number(path, "power_p", missing, positive=True)
        h = number(path, "h_b_minus_2", missing)
        require_hash(path, "score_covariance_record_sha256", missing)

        if p is not None and p <= 4.0:
            conditions.append("power_p must exceed the four-dimensional summability threshold p>4")
        if h is not None and not 0.0 <= h < 1.0:
            conditions.append("h_b_minus_2 must lie in [0,1)")
        if r_star is not None and r_star < 0.0:
            conditions.append("path_radius_r_star must be nonnegative")
        if s_star is not None and s_star < 1.0:
            conditions.append("s_star must be at least one")
        if q_star is not None and q_star < 1.0:
            conditions.append("q_star must be at least one")

        if (None not in (beta, kval, s_star, q_star, R, r_star, p, h, theta) and 0.0 <= theta < 1.0 and s_star >= 1.0 and q_star >= 1.0 and R > 0.0 and r_star >= 0.0 and p > 4.0 and 0.0 <= h < 1.0):
            q_w = 4.0 * beta / (4.0 * beta + 1.0)
            B_w = 6.0 * beta
            C_w = 48.0 * (1.0 + 6.0 * beta)**2
            b = 2**kval
            eta = C_w * q_w**(b - 4)
            m_star = q_star * (s_star - 1.0)
            eta_star = min(
                0.5,
                1.0 / (4.0 * q_star),
                (1.0 - theta) / (2.0 * q_star * (8.0 * math.e * theta + 2.0 * m_star)),
            )
            if eta_star >= C_w:
                k_min = 2
            else:
                scale_argument = 4.0 + math.log(eta_star / C_w) / math.log(q_w)
                k_min = max(2, math.ceil(math.log2(scale_argument)))
            theta_pi = 0.5 * (1.0 + theta)
            details.update({
                "q_W": q_w,
                "B_W": B_w,
                "block_length_b": b,
                "eta_b": eta,
                "eta_star": eta_star,
                "k_min": k_min,
                "m_star": m_star,
                "theta_pi": theta_pi,
            })
            if kval < k_min or eta > eta_star:
                conditions.append("selected path scale does not satisfy eta_b <= eta_star")
            if eta >= 1.0:
                conditions.append("eta_b must be below one before the logarithmic score bound is applied")
            else:
                K_b = B_w * eta / (1.0 - eta)
                c_D = -math.log(theta_pi) / R
                M_p = 1.0 if p <= c_D else (p / c_D)**p * math.exp(-(p - c_D))
                A_p = (s_star / (1.0 - theta_pi)) * theta_pi**(-2.0 * r_star / R) * M_p
                S_p = 3.0 + 320.0 * (1.0 + 1.0 / (p - 4.0))
                lhs = A_p * K_b**2 * S_p
                rhs = (1.0 - h) / 3.0
                details.update({
                    "K_b": K_b,
                    "A_p": A_p,
                    "S_p": S_p,
                    "H1_left_hand_side": lhs,
                    "H1_right_hand_side": rhs,
                })
                if lhs > rhs:
                    conditions.append("uniform score-covariance H1 inequality is not satisfied")

        h2 = data.get("h2_multiscale") or {}
        C_F = number(h2, "C_F", missing, positive=True)
        rho = number(h2, "rho_X", missing)
        R_D = number(h2, "R_D", missing, positive=True)
        n_prime = h2.get("n_prime")
        if isinstance(n_prime, bool) or not isinstance(n_prime, int) or n_prime < 2:
            missing.append("h2_multiscale.n_prime")
            n_prime = None
        S = number(h2, "epsilon_sum_bound_S", missing)
        A_star = number(h2, "A_star", missing, positive=True)
        omega0 = number(h2, "omega_0", missing, positive=True)
        require_hash(h2, "uniform_h2_record_sha256", missing)
        if rho is not None and not 0.0 <= rho < 1.0:
            conditions.append("rho_X must lie in [0,1)")
        if S is not None and S < 0.0:
            conditions.append("epsilon_sum_bound_S must be nonnegative")
        if None not in (C_F, rho, R_D, n_prime):
            split = rho * math.sqrt(R_D * C_F) / (n_prime**2)
            details["h2_split_parameter"] = split
            details["h2_contraction_sum"] = rho**2 + split
            if rho**2 + split >= 1.0:
                conditions.append("H2 split condition rho_X^2 + sigma_split < 1 is not satisfied")
        if None not in (S, A_star, omega0):
            omega_star = min(omega0 * math.exp(-S), 1.0 / A_star)
            details["omega_star"] = omega_star

    elif route == "fibre_force":
        force = data.get("fibre_force") or {}
        J_all_raw = force.get("sum_J_all_off_diagonal")
        J_far_raw = force.get("sum_J_separated_links")
        J_all = float(J_all_raw) if J_all_raw is not None else None
        J_far = float(J_far_raw) if J_far_raw is not None else None
        if J_all is None and J_far is None:
            missing.append("fibre_force.sum_J_all_off_diagonal or sum_J_separated_links")
        if any(value is not None and (not math.isfinite(value) or value < 0.0)
               for value in (J_all, J_far)):
            conditions.append("fibre-force covariance sums must be finite and nonnegative")
        require_hash(force, "uniform_force_record_sha256", missing)
        if J_all is not None or J_far is not None:
            passed_all = J_all is not None and J_all <= FIBRE_FORCE_LIMIT
            passed_far = J_far is not None and J_far <= FIBRE_FORCE_LIMIT
            details.update({
                "fibre_force_limit": FIBRE_FORCE_LIMIT,
                "all_off_diagonal_sum": J_all,
                "separated_link_sum": J_far,
                "force_route_pass": passed_all or passed_far,
            })
            if not (passed_all or passed_far):
                conditions.append("neither supplied uniform fibre-force covariance inequality reaches 2/(17 pi^2)")
        h2 = data.get("h2_multiscale") or {}
        C_F = number(h2, "C_F", missing, positive=True)
        rho = number(h2, "rho_X", missing)
        R_D = number(h2, "R_D", missing, positive=True)
        n_prime = h2.get("n_prime")
        if isinstance(n_prime, bool) or not isinstance(n_prime, int) or n_prime < 2:
            missing.append("h2_multiscale.n_prime")
            n_prime = None
        S = number(h2, "epsilon_sum_bound_S", missing)
        A_star = number(h2, "A_star", missing, positive=True)
        omega0 = 0.5
        require_hash(h2, "uniform_h2_record_sha256", missing)
        if rho is not None and not 0.0 <= rho < 1.0:
            conditions.append("rho_X must lie in [0,1)")
        if S is not None and S < 0.0:
            conditions.append("epsilon_sum_bound_S must be nonnegative")
        if None not in (C_F, rho, R_D, n_prime):
            split = rho * math.sqrt(R_D * C_F) / (n_prime**2)
            details["h2_split_parameter"] = split
            details["h2_contraction_sum"] = rho**2 + split
            if rho**2 + split >= 1.0:
                conditions.append("H2 split condition rho_X^2 + sigma_split < 1 is not satisfied")
        if None not in (S, A_star):
            omega_star = min(omega0 * math.exp(-S), 1.0 / A_star)
            details["omega_0_from_fibre_corollary"] = omega0
            details["omega_star"] = omega_star

    elif route == "cube":
        pass

    continuum = data.get("continuum_matching") or {}
    matched = continuum.get("matched_wilson_sequence_id")
    if not isinstance(matched, str) or not matched.strip():
        missing.append("continuum_matching.matched_wilson_sequence_id")
    elif sequence_id is not None and matched != sequence_id:
        conditions.append("continuum sequence identifier differs from the uniform-estimate sequence")
    ell = number(continuum, "physical_block_length_ell_GeV_inverse", missing, positive=True)
    for field in (
        "os_continuum_component_nontrivial",
        "centered_positive_time_correlators",
        "weak_spectral_measure_convergence",
    ):
        require_true(continuum, field, missing)
    require_hash(continuum, "common_sequence_adapter_sha256", missing)
    require_hash(continuum, "os_component_record_sha256", missing)
    require_hash(continuum, "spectral_measure_convergence_record_sha256", missing)
    if route == "cube":
        require_hash(continuum, "uniform_cube_record_sha256", missing)

    if route == "cube":
        alpha = number(continuum, "cube_alpha", missing, positive=True)
        require_true(continuum, "uniform_cube_condition", missing)
        if alpha is not None:
            if not 0.0 < alpha < 1.0:
                conditions.append("cube_alpha must lie strictly between zero and one")
            elif ell is not None:
                details["spectral_gap_lower_bound_GeV"] = math.log(1.0 / alpha) / (2.0 * ell)
                details["continuum_bound_route"] = "uniform_cube"
    elif route in ("path", "fibre_force"):
        require_true(continuum, "uniform_block_condition", missing)
        if ell is not None and omega_star is not None:
            details["spectral_gap_lower_bound_GeV"] = (
                16.0 / (625.0 * math.e**2 * ell)
            ) * omega_star
            details["continuum_bound_route"] = "uniform_block_Poincare"

    dense = continuum.get("dense_gauge_invariant_operator_family") is True
    details["conclusion_scope"] = (
        "generated gauge-invariant physical sector"
        if dense else "selected nontrivial continuum cyclic component"
    )

    # Check that each claimed source hash points to the actual evidence bytes.
    # The paths are relative to the certificate file, allowing a release bundle
    # to be moved without changing its internal evidence layout.
    evidence_map = data.get("evidence_files") or {}
    if route == "path":
        evidence_fields = [
            ("base_influence", "uniform_bound_record_sha256"),
            ("path_estimate", "score_covariance_record_sha256"),
            ("h2_multiscale", "uniform_h2_record_sha256"),
            ("continuum_matching", "common_sequence_adapter_sha256"),
            ("continuum_matching", "os_component_record_sha256"),
            ("continuum_matching", "spectral_measure_convergence_record_sha256"),
        ]
    elif route == "fibre_force":
        evidence_fields = [
            ("fibre_force", "uniform_force_record_sha256"),
            ("h2_multiscale", "uniform_h2_record_sha256"),
            ("continuum_matching", "common_sequence_adapter_sha256"),
            ("continuum_matching", "os_component_record_sha256"),
            ("continuum_matching", "spectral_measure_convergence_record_sha256"),
        ]
    elif route == "cube":
        evidence_fields = [
            ("continuum_matching", "uniform_cube_record_sha256"),
            ("continuum_matching", "common_sequence_adapter_sha256"),
            ("continuum_matching", "os_component_record_sha256"),
            ("continuum_matching", "spectral_measure_convergence_record_sha256"),
        ]
    else:
        evidence_fields = []

    root = (evidence_root or Path.cwd()).resolve()
    verified_evidence: dict[str, Any] = {}
    for section_name, hash_key in evidence_fields:
        record_key = f"{section_name}.{hash_key}"
        expected_hash = (data.get(section_name) or {}).get(hash_key)
        relative_path = evidence_map.get(record_key)
        if not isinstance(relative_path, str) or not relative_path.strip():
            missing.append(f"evidence_files.{record_key}")
            continue
        evidence_path = Path(relative_path)
        if not evidence_path.is_absolute():
            evidence_path = root / evidence_path
        evidence_path = evidence_path.resolve()
        if not evidence_path.is_file():
            missing.append(f"evidence_files.{record_key}.file")
            continue
        actual_hash = digest(evidence_path)
        verified_evidence[record_key] = {
            "path": str(evidence_path),
            "sha256": actual_hash,
        }
        if isinstance(expected_hash, str) and len(expected_hash) == 64 and actual_hash != expected_hash:
            conditions.append(f"evidence hash mismatch for {record_key}")

    details["verified_evidence_files"] = verified_evidence

    if missing:
        status = "TEMPLATE_READY_INPUTS_REQUIRED"
    elif conditions:
        status = "CERTIFICATE_INPUTS_DO_NOT_SATISFY_ALL_SUFFICIENT_INEQUALITIES"
    else:
        status = "CONDITIONAL_CONTINUUM_GAP_CERTIFICATE_PASS"

    field_sections = {
        "wilson_sequence_id": "uniformity",
        "uniform_over_all_volumes": "uniformity",
        "uniform_over_all_coarse_configurations": "uniformity",
        "uniform_over_boundary_geometry": "uniformity",
        "theta_zeta": "base_influence",
        "max_local_influence": "base_influence",
        "range_neighbour_count": "base_influence",
        "finite_range_R_zeta": "base_influence",
        "uniform_bound_record_sha256": "base_influence",
        "beta_W": "path_estimate",
        "k": "path_estimate",
        "s_star": "path_estimate",
        "q_star": "path_estimate",
        "posterior_range_R": "path_estimate",
        "path_radius_r_star": "path_estimate",
        "power_p": "path_estimate",
        "h_b_minus_2": "path_estimate",
        "score_covariance_record_sha256": "path_estimate",
        "sum_J_all_off_diagonal": "fibre_force",
        "sum_J_separated_links": "fibre_force",
        "uniform_force_record_sha256": "fibre_force",
        "C_F": "h2_multiscale",
        "rho_X": "h2_multiscale",
        "R_D": "h2_multiscale",
        "n_prime": "h2_multiscale",
        "epsilon_sum_bound_S": "h2_multiscale",
        "A_star": "h2_multiscale",
        "omega_0": "h2_multiscale",
        "uniform_h2_record_sha256": "h2_multiscale",
        "matched_wilson_sequence_id": "continuum_matching",
        "physical_block_length_ell_GeV_inverse": "continuum_matching",
        "cube_alpha": "continuum_matching",
        "uniform_cube_record_sha256": "continuum_matching",
        "uniform_cube_condition": "continuum_matching",
        "uniform_block_condition": "continuum_matching",
        "os_continuum_component_nontrivial": "continuum_matching",
        "centered_positive_time_correlators": "continuum_matching",
        "weak_spectral_measure_convergence": "continuum_matching",
        "common_sequence_adapter_sha256": "continuum_matching",
        "os_component_record_sha256": "continuum_matching",
        "spectral_measure_convergence_record_sha256": "continuum_matching",
    }
    qualified_missing = sorted({
        field if "." in field else f"{field_sections.get(field, 'input')}.{field}"
        for field in missing
    })

    return {
        "schema": "dqg.yang_mills.uniform_gap_certificate.result.v1",
        "status": status,
        "route": route,
        "wilson_sequence_id": sequence_id,
        "missing_or_unverified_fields": qualified_missing,
        "conditions_to_resolve": conditions,
        "computed": details,
        "interpretation": (
            "A PASS verifies the supplied quantitative sufficient conditions and matching records. "
            "It is a conditional theorem certificate on the stated continuum component; it does not "
            "replace the underlying mathematical proofs or expand the conclusion beyond the declared "
            "uniformity and operator-density domain."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--certificate",
        type=Path,
        default=Path("DQG_1_3/YANG_MILLS_UNIFORM_GAP_CERTIFICATE_TEMPLATE.json"),
    )
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if not args.certificate.is_file():
        parser.error(f"certificate not found: {args.certificate}")
    data = json.loads(args.certificate.read_text(encoding="utf-8"))
    report = evaluate(data, args.certificate.resolve().parent)
    report["input_sha256"] = digest(args.certificate)
    report_text = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)
    if args.out:
        args.out.write_text(report_text + "\n", encoding="utf-8")
    print(report_text)
    return 0 if report["status"] in (
        "TEMPLATE_READY_INPUTS_REQUIRED",
        "CONDITIONAL_CONTINUUM_GAP_CERTIFICATE_PASS",
    ) else 2


if __name__ == "__main__":
    raise SystemExit(main())
