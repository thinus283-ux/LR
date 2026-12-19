"""Tests for amplitude-derived, no-extrapolation A31 transport tables."""
from __future__ import annotations
import json
import sys
from pathlib import Path

import numpy as np
import pytest

SRC = Path(__file__).resolve().parents[1] / "A31_MCMC" / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dqg_a31_sources import PhysicalAmplitudeArchive, MASSES_R26_GEV, DEGENERACIES
from dqg_physical_transport import (
    derive_transport_from_physical_amplitudes,
    invariant_s_from_relative_speed,
    GEV_TO_GRAM,
    GEV_INV2_TO_CM2,
    C_KM_S,
)


def _amplitude_file(path, scale=1.0, s_max=6.0, identical_factor=True):
    s = np.linspace(1.05, s_max, 256)
    mu = np.linspace(-1.0, 1.0, 65)
    pairs = [[i, j] for i in range(6) for j in range(i, 6)]
    m2 = np.empty((21, len(s), len(mu)))
    angular = 1.0 + 0.35 * mu + 0.15 * mu * mu
    for p in range(21):
        m2[p] = scale * (1.0 + 0.01 * p) * angular[None, :]
    meta = {
        "spin_averaged": True,
        "identical_final_state_factor_included": identical_factor,
        "canonical_pair_order": pairs,
        "potential_variant": "synthetic",
    }
    np.savez_compressed(
        path,
        s_grid_GeV2=s,
        cos_theta_grid=mu,
        M2_ij=m2,
        metadata_json=np.asarray(json.dumps(meta)),
    )
    return PhysicalAmplitudeArchive.load(path)


def test_invariant_s_relative_speed_mapping_is_relativistic():
    mi, mj = 0.55, 0.89
    s0 = float(invariant_s_from_relative_speed(mi, mj, 0.0))
    assert np.isclose(s0, (mi + mj) ** 2, rtol=0, atol=1e-14)
    s1 = float(invariant_s_from_relative_speed(mi, mj, 0.1 * C_KM_S))
    assert s1 > s0
    assert np.isfinite(s1)


def test_two_variant_amplitudes_build_full_common_velocity_domain(tmp_path):
    amp_2021 = _amplitude_file(tmp_path / "amp_2021.npz", 1.0)
    amp_2024 = _amplitude_file(tmp_path / "amp_2024.npz", 1.4)
    table = derive_transport_from_physical_amplitudes(
        [amp_2021, amp_2024], n_velocity_nodes=48,
        variants=("R26_2021_Yukawa", "R26_2024_Yukawa"),
        masses_GeV=MASSES_R26_GEV, degeneracy=DEGENERACIES,
        quadrature_order=48,
    )
    assert table.sigma_T_over_mean_mass_cm2_g.shape == (21, 2, 48)
    assert table.sigma_V_over_mean_mass_cm2_g.shape == (21, 2, 48)
    assert table.potential_variants == ("R26_2021_Yukawa", "R26_2024_Yukawa")
    assert table.metadata["extrapolation_used"] is False
    assert table.metadata["input_kind"] == "physical_spin_averaged_differential_amplitudes"
    assert table.velocity_km_s[0] >= 1.0
    assert table.velocity_km_s[-1] < 0.83 * C_KM_S
    assert np.all(np.isfinite(table.sigma_T_over_mean_mass_cm2_g))
    assert np.all(table.sigma_T_over_mean_mass_cm2_g > 0)
    assert np.all(table.sigma_V_over_mean_mass_cm2_g > 0)
    assert np.allclose(
        table.sigma_T_over_mean_mass_cm2_g[:, 1],
        1.4 * table.sigma_T_over_mean_mass_cm2_g[:, 0],
        rtol=3e-10,
    )


def test_pair_mean_mass_conversion_matches_cross_section_convention(tmp_path):
    amp = _amplitude_file(tmp_path / "amp_a.npz", 1.0)
    amp_b = _amplitude_file(tmp_path / "amp_b.npz", 1.0)
    table = derive_transport_from_physical_amplitudes(
        [amp, amp_b], n_velocity_nodes=20, quadrature_order=64,
    )
    pair_index = 0
    velocity = table.velocity_km_s[7]
    s = invariant_s_from_relative_speed(
        MASSES_R26_GEV[0], MASSES_R26_GEV[0], velocity,
    )
    _, sig_t, sig_v = amp.transport_moments(
        pair_index, np.asarray([s]), identical_pair=True, quadrature_order=64,
    )
    mean_mass = MASSES_R26_GEV[0]
    conversion = GEV_INV2_TO_CM2 / (mean_mass * GEV_TO_GRAM)
    assert np.isclose(table.sigma_T_over_mean_mass_cm2_g[pair_index, 0, 7], sig_t[0] * conversion, rtol=2e-10)
    assert np.isclose(table.sigma_V_over_mean_mass_cm2_g[pair_index, 0, 7], sig_v[0] * conversion, rtol=2e-10)


def test_amplitude_archive_must_cover_every_pair_threshold(tmp_path):
    amp_a = _amplitude_file(tmp_path / "amp_a.npz", s_max=4.0)
    amp_b = _amplitude_file(tmp_path / "amp_b.npz", s_max=4.0)
    with pytest.raises(ValueError, match="does not reach threshold"):
        derive_transport_from_physical_amplitudes([amp_a, amp_b], n_velocity_nodes=24)


def test_amplitude_input_requires_both_potential_variants(tmp_path):
    amp = _amplitude_file(tmp_path / "amp_a.npz")
    with pytest.raises(ValueError, match="Exactly two physical amplitude archives"):
        derive_transport_from_physical_amplitudes([amp])


def test_identical_final_state_factor_is_applied_exactly_once(tmp_path):
    included_a = _amplitude_file(tmp_path / "included_a.npz", identical_factor=True)
    included_b = _amplitude_file(tmp_path / "included_b.npz", identical_factor=True)
    absent_a = _amplitude_file(tmp_path / "absent_a.npz", identical_factor=False)
    absent_b = _amplitude_file(tmp_path / "absent_b.npz", identical_factor=False)
    included = derive_transport_from_physical_amplitudes(
        [included_a, included_b], n_velocity_nodes=20,
    )
    absent = derive_transport_from_physical_amplitudes(
        [absent_a, absent_b], n_velocity_nodes=20,
    )
    assert np.allclose(absent.sigma_T_over_mean_mass_cm2_g[0],
                       0.5 * included.sigma_T_over_mean_mass_cm2_g[0], rtol=1e-12)
    assert np.allclose(absent.sigma_T_over_mean_mass_cm2_g[1],
                       included.sigma_T_over_mean_mass_cm2_g[1], rtol=1e-12)
