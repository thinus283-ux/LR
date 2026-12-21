"""Published SU(2) lattice-fit anchor for ground-state 0++ glueball scattering."""
from __future__ import annotations

import numpy as np

from dqg_coupled_channels import (
    HBARC_GEV_FM,
    LIGHTEST_THREE_BODY_THRESHOLD_GEV,
    MASSES_GEV,
    group_channels_by_jpc,
    solve_coupled_s_wave_block,
)

C_KM_S = 299792.458
M_G_OVER_LAMBDA_D = 6.35
Z1_GAUSSIAN = 12.46
Z1_GAUSSIAN_STAT_ERROR = 0.35
Z2_GAUSSIAN = -40.0
Z2_GAUSSIAN_STAT_ERROR = 4.3
PUBLISHED_THRESHOLD_SIGMA_LAMBDA_D_MINUS2 = 3.716
PUBLISHED_THRESHOLD_SIGMA_STAT_ERROR = 0.052


def run_published_gg_lattice_anchor(velocity_nodes_km_s: np.ndarray | None = None) -> dict:
    """Re-solve the published Gaussian-fit 0++ + 0++ potential over 1–17500 km/s.

    The potential parameters are from Chu et al., Chinese Physics C 48 (2024)
    083108, DOI 10.1088/1674-1137/ad4e24, Eqs. (41)–(44). The NBS correlators
    themselves are not reconstructed by this function.
    """
    m_g = float(MASSES_GEV[0])
    lambda_d = m_g / M_G_OVER_LAMBDA_D
    if velocity_nodes_km_s is None:
        velocity = np.unique(np.concatenate((
            np.geomspace(1.0, 17500.0, 64), np.asarray([3000.0])
        )))
    else:
        velocity = np.asarray(velocity_nodes_km_s, dtype=float).reshape(-1)
        if velocity.size < 8 or np.any(~np.isfinite(velocity)):
            raise ValueError("At least eight finite velocity nodes are required")
        if np.any(velocity <= 0.0) or np.any(np.diff(velocity) <= 0.0):
            raise ValueError("Velocity nodes must be positive and strictly increasing")
        if velocity[0] < 1.0 or velocity[-1] > 17500.0:
            raise ValueError("The published-fit anchor is restricted to 1–17500 km/s")
        if not np.any(np.isclose(velocity, 3000.0, rtol=0.0, atol=1e-10)):
            velocity = np.sort(np.append(velocity, 3000.0))

    x = np.linspace(0.0, 12.0, 481)
    r_fm = x * HBARC_GEV_FM / m_g
    potential_profile_GeV = lambda_d * (
        Z1_GAUSSIAN * np.exp(-x * x / 8.0)
        + Z2_GAUSSIAN * np.exp(-x * x / 2.0)
    )
    channel = next(
        item for item in group_channels_by_jpc()[(0, 1, 1)]
        if item.i == 0 and item.j == 0 and item.S == 0
    )

    k_GeV = m_g * velocity / (2.0 * C_KM_S)
    sqrt_s_GeV = 2.0 * np.sqrt(m_g * m_g + k_GeV * k_GeV)
    if np.max(sqrt_s_GeV) >= LIGHTEST_THREE_BODY_THRESHOLD_GEV:
        raise ValueError("The 0++ anchor energy grid exceeds the two-body-only threshold domain")

    radial = solve_coupled_s_wave_block(
        r_fm,
        potential_profile_GeV[:, None, None],
        (channel,),
        sqrt_s_GeV * sqrt_s_GeV,
    )
    if not np.all(radial["open_channel_mask"][:, 0]):
        raise ArithmeticError("The scalar 0++ channel must be open over the requested velocity grid")

    s_scalar = radial["S_matrix_open"][:, 0, 0]
    phase = 0.5 * np.angle(s_scalar)
    sigma_phase = (
        4.0 * np.pi * np.sin(phase) ** 2 / (k_GeV * k_GeV)
    ) * lambda_d * lambda_d
    sigma_identical_event = 2.0 * sigma_phase
    index_3000 = int(np.argmin(np.abs(velocity - 3000.0)))
    scattering_length_mg = float(-phase[0] / (k_GeV[0] / m_g))
    sigma_from_scattering_length = (
        4.0 * np.pi * scattering_length_mg**2 / M_G_OVER_LAMBDA_D**2
    )

    max_unitarity = float(np.nanmax(radial["unitarity_residual"]))
    max_k_symmetry = float(np.nanmax(radial["K_symmetry_residual"]))
    checks = {
        "finite_positive_phase_cross_sections": bool(
            np.all(np.isfinite(sigma_phase)) and np.all(sigma_phase > 0.0)
        ),
        "all_energies_below_first_omitted_three_body_threshold": bool(
            np.max(sqrt_s_GeV) < LIGHTEST_THREE_BODY_THRESHOLD_GEV
        ),
        "published_threshold_cross_section_reproduced_within_reported_error": bool(
            abs(float(sigma_phase[0]) - PUBLISHED_THRESHOLD_SIGMA_LAMBDA_D_MINUS2)
            <= PUBLISHED_THRESHOLD_SIGMA_STAT_ERROR
        ),
        "low_velocity_scattering_length_matches_threshold_limit": bool(
            abs(float(sigma_phase[0]) - sigma_from_scattering_length) < 2.0e-4
        ),
        "3000_km_s_cross_section_change_below_0_2_percent": bool(
            abs(float(sigma_phase[index_3000] / sigma_phase[0]) - 1.0) < 0.002
        ),
        "open_channel_S_matrix_unitary": bool(max_unitarity < 1.0e-12),
        "real_reactance_matrix_symmetric": bool(max_k_symmetry < 2.0e-6),
    }
    if not all(checks.values()):
        raise ArithmeticError(f"Published GG lattice-fit anchor checks failed: {checks}")

    return {
        "status": "PASS_PUBLISHED_GG_LATTICE_FIT_ANCHOR",
        "source": {
            "citation": "Chu et al., Chinese Physics C 48 (2024) 083108",
            "doi": "10.1088/1674-1137/ad4e24",
            "source_equations": "Gaussian NBS-fit potential and s-wave phase-shift cross section, Eqs. (41)–(44)",
        },
        "fit_parameters": {
            "m_g_GeV": m_g,
            "m_g_over_Lambda_D": M_G_OVER_LAMBDA_D,
            "Lambda_D_GeV": lambda_d,
            "Z1": Z1_GAUSSIAN,
            "Z1_statistical_error": Z1_GAUSSIAN_STAT_ERROR,
            "Z2": Z2_GAUSSIAN,
            "Z2_statistical_error": Z2_GAUSSIAN_STAT_ERROR,
        },
        "summary": {
            "channel": "G_0++_gs + G_0++_gs, L=0, S=0, JPC=0++",
            "near_threshold_velocity_km_s": float(velocity[0]),
            "sigma_phase_LambdaD_minus2_near_threshold": float(sigma_phase[0]),
            "published_sigma_phase_LambdaD_minus2": PUBLISHED_THRESHOLD_SIGMA_LAMBDA_D_MINUS2,
            "published_sigma_statistical_error": PUBLISHED_THRESHOLD_SIGMA_STAT_ERROR,
            "scattering_length_mg_times_a": scattering_length_mg,
            "sigma_phase_LambdaD_minus2_at_3000_km_s": float(sigma_phase[index_3000]),
            "sigma_phase_LambdaD_minus2_at_max_velocity": float(sigma_phase[-1]),
            "sigma_identical_boson_event_LambdaD_minus2_near_threshold": float(sigma_identical_event[0]),
            "max_S_matrix_unitarity_residual": max_unitarity,
            "max_reactance_symmetry_residual": max_k_symmetry,
            "velocity_domain_km_s": [float(velocity[0]), float(velocity[-1])],
            "velocity_node_count": int(velocity.size),
        },
        "velocity_km_s": velocity.astype(float).tolist(),
        "phase_shift_rad": phase.astype(float).tolist(),
        "sigma_phase_LambdaD_minus2": sigma_phase.astype(float).tolist(),
        "sigma_identical_boson_event_LambdaD_minus2": sigma_identical_event.astype(float).tolist(),
        "S_matrix_real": np.real(s_scalar).astype(float).tolist(),
        "S_matrix_imag": np.imag(s_scalar).astype(float).tolist(),
        "unitarity_residual": np.asarray(radial["unitarity_residual"], dtype=float).tolist(),
        "K_symmetry_residual": np.asarray(radial["K_symmetry_residual"], dtype=float).tolist(),
        "checks": checks,
        "scope": {
            "input_kind": "PUBLISHED_SU2_LATTICE_FITTED_GG_POTENTIAL",
            "raw_NBS_correlators_included": False,
            "one_scalar_channel_only": True,
            "not_a_21_pair_archive": True,
            "not_a_ten_block_NBS_archive": True,
            "not_used_to_fill_missing_channels": True,
            "higher_partial_waves_included": False,
            "fit_parameter_uncertainties_propagated": False,
            "canonical_Omega_D_h2": 0.1149967320,
            "accepted_MCMC_modified": False,
            "original_R3_R27_inputs_modified": False,
        },
    }
