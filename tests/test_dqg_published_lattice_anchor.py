"""Tests for the published 0++ lattice-fit scattering anchor."""
from __future__ import annotations

from dqg_published_lattice_anchor import run_published_gg_lattice_anchor


def test_published_gg_lattice_fit_anchor_reproduces_threshold_and_is_unitary():
    result = run_published_gg_lattice_anchor()
    assert result["status"] == "PASS_PUBLISHED_GG_LATTICE_FIT_ANCHOR"
    assert all(result["checks"].values())
    summary = result["summary"]
    assert abs(
        summary["sigma_phase_LambdaD_minus2_near_threshold"]
        - summary["published_sigma_phase_LambdaD_minus2"]
    ) <= summary["published_sigma_statistical_error"]
    assert summary["max_S_matrix_unitarity_residual"] < 1.0e-12
    assert summary["velocity_domain_km_s"] == [1.0, 17500.0]
    assert result["scope"]["one_scalar_channel_only"] is True
    assert result["scope"]["not_a_21_pair_archive"] is True
    assert result["scope"]["raw_NBS_correlators_included"] is False
