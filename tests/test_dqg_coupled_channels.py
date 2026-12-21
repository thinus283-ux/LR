"""Regression tests for the A31 symmetry-blocked coupled-channel engine."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

SRC = Path(__file__).resolve().parents[1] / "A31_MCMC" / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dqg_coupled_channels import (
    CANONICAL_PAIR_ORDER,
    build_s_wave_channels,
    group_channels_by_jpc,
    s_matrix_unitarity_residual,
    two_body_threshold_audit,
    blockwise_two_body_window_audit,
    _validate_nbs_input,
    LIGHTEST_THREE_BODY_THRESHOLD_GEV,
    solve_coupled_s_wave_block,
    unitary_s_matrix_from_reactance,
)


def test_s_wave_basis_covers_all_21_pairs_and_has_10_jpc_blocks():
    channels = build_s_wave_channels()
    represented = {(c.i, c.j) for c in channels}
    blocks = group_channels_by_jpc(channels)
    assert len(CANONICAL_PAIR_ORDER) == 21
    assert represented == set(CANONICAL_PAIR_ORDER)
    assert len(channels) == 39
    assert len(blocks) == 10
    assert sum(len(v) for v in blocks.values()) == 39


def test_identical_spin_two_bosons_have_only_exchange_symmetric_spin_states():
    channels = build_s_wave_channels()
    identical_spin_two = [
        c for c in channels if c.i == c.j and c.i in (2, 4, 5)
    ]
    assert identical_spin_two
    assert all(c.L == 0 and c.S in (0, 2, 4) for c in identical_spin_two)


def test_real_symmetric_reactance_matrix_produces_unitary_s_matrix():
    rng = np.random.default_rng(731)
    raw = rng.normal(size=(7, 7))
    K = 0.5 * (raw + raw.T)
    S = unitary_s_matrix_from_reactance(K)
    assert s_matrix_unitarity_residual(S) < 1e-12


def test_free_two_channel_radial_problem_returns_identity_scattering():
    channels = group_channels_by_jpc()[(0, 1, 1)][:2]
    r_fm = np.linspace(0.0, 8.0, 96)
    potential = np.zeros((r_fm.size, len(channels), len(channels)))
    min_energy = max(c.threshold_GeV for c in channels) + 0.02
    energies = np.asarray([min_energy, min_energy + 0.02, min_energy + 0.04])
    result = solve_coupled_s_wave_block(
        r_fm, potential, channels, energies**2
    )
    assert np.all(result["open_channel_mask"])
    assert np.nanmax(result["unitarity_residual"]) < 1e-12
    assert np.nanmax(np.abs(result["S_matrix_open"] - np.eye(2))) < 2e-5
    assert np.nanmax(np.abs(result["K_matrix_open"])) < 2e-5


def test_three_body_threshold_audit_flags_pairs_requiring_inelastic_channels():
    audit = two_body_threshold_audit()
    assert audit["count_below"] == 7
    assert audit["count_at_or_above"] == 14
    assert audit["two_to_three_channels_potentially_open_for_pairs_at_or_above"] is True


def test_two_body_only_solver_rejects_three_body_open_region():
    channels = group_channels_by_jpc()[(0, 1, 1)][:2]
    r_fm = np.linspace(0.0, 8.0, 64)
    potential = np.zeros((r_fm.size, len(channels), len(channels)))
    from dqg_coupled_channels import LIGHTEST_THREE_BODY_THRESHOLD_GEV
    energy = LIGHTEST_THREE_BODY_THRESHOLD_GEV + 0.01
    try:
        solve_coupled_s_wave_block(r_fm, potential, channels, np.asarray([energy**2]))
    except ValueError as exc:
        assert "first omitted inelastic threshold" in str(exc)
    else:
        raise AssertionError("Two-body-only solver accepted energy above the 3-body threshold")


def test_coupled_radial_matching_uses_symmetric_unit_flux_k_matrix():
    channels = group_channels_by_jpc()[(0, 1, 1)][:2]
    r_fm = np.linspace(0.0, 8.0, 160)
    potential = np.zeros((r_fm.size, 2, 2))
    profile = np.exp(-((r_fm - 0.65) / 0.45) ** 2)
    potential[:, 0, 0] = 0.018 * profile
    potential[:, 1, 1] = -0.012 * profile
    potential[:, 0, 1] = 0.004 * profile
    potential[:, 1, 0] = potential[:, 0, 1]
    energy0 = max(c.threshold_GeV for c in channels) + 0.015
    energies = np.asarray([energy0, energy0 + 0.02, energy0 + 0.04])
    result = solve_coupled_s_wave_block(r_fm, potential, channels, energies**2)
    assert np.nanmax(result["K_symmetry_residual"]) < 2e-6
    assert np.nanmax(result["unitarity_residual"]) < 1e-12
    S = result["S_matrix_open"]
    for matrix in S:
        assert np.allclose(matrix, matrix.T, rtol=0.0, atol=2e-6)


def test_blockwise_audit_separates_elastic_windows_from_multiparticle_first_blocks():
    audit = blockwise_two_body_window_audit()
    assert audit["block_count"] == 10
    assert audit["blocks_with_two_body_only_open_window"] == 5
    assert audit["blocks_without_two_body_only_open_window"] == 5
    no_window = {
        (item["J"], item["parity"], item["charge_conjugation"])
        for item in audit["blocks"]
        if not item["has_two_body_only_open_window_below_three_body_threshold"]
    }
    assert no_window == {
        (1, -1, 1), (1, 1, 1), (3, -1, 1), (3, 1, 1), (4, -1, 1)
    }
    assert all(not item["three_body_selection_rules_resolved"] for item in audit["blocks"])


def test_nbs_energy_window_allows_closed_channels_as_evanescent_components():
    block = group_channels_by_jpc()[(0, 1, 1)]
    r_fm = np.linspace(0.0, 4.0, 32)
    thresholds = np.asarray([c.threshold_GeV for c in block])
    energies = np.linspace(
        float(np.min(thresholds)) + 0.005,
        LIGHTEST_THREE_BODY_THRESHOLD_GEV - 0.005,
        len(block) + 1,
    )
    assert np.max(thresholds) > np.max(energies)
    rng = np.random.default_rng(8122026)
    wavefunctions = rng.normal(size=(energies.size, len(block), r_fm.size))
    wavefunctions[:, :, 0] = 0.0
    validated = _validate_nbs_input(r_fm, energies, wavefunctions, block)
    assert validated[2].shape == wavefunctions.shape


def test_nbs_energy_window_rejects_levels_at_or_below_the_lowest_pair_threshold():
    block = group_channels_by_jpc()[(0, 1, 1)]
    r_fm = np.linspace(0.0, 4.0, 32)
    lowest = min(c.threshold_GeV for c in block)
    energies = np.linspace(lowest - 0.01, lowest + 0.01, len(block) + 1)
    wavefunctions = np.ones((energies.size, len(block), r_fm.size))
    try:
        _validate_nbs_input(r_fm, energies, wavefunctions, block)
    except ValueError as exc:
        assert "above the lowest two-body threshold" in str(exc)
    else:
        raise AssertionError("NBS input at/below the lowest two-body threshold was accepted")



def test_one_km_s_near_threshold_channel_is_still_open():
    from dqg_coupled_channels import MASSES_GEV

    channel = next(
        item for item in group_channels_by_jpc()[(0, 1, 1)]
        if item.i == 0 and item.j == 0 and item.S == 0
    )
    velocity_km_s = 1.0
    k = float(MASSES_GEV[0]) * velocity_km_s / (2.0 * 299792.458)
    energy = 2.0 * np.sqrt(float(MASSES_GEV[0])**2 + k*k)
    r_fm = np.linspace(0.0, 8.0, 128)
    potential = np.zeros((r_fm.size, 1, 1))
    result = solve_coupled_s_wave_block(
        r_fm, potential, (channel,), np.asarray([energy*energy])
    )
    assert bool(result["open_channel_mask"][0, 0])
    assert np.all(np.isfinite(result["S_matrix_open"][0]))
    assert result["unitarity_residual"][0] < 1e-12
    assert abs(result["S_matrix_open"][0, 0, 0] - 1.0) < 2e-5
