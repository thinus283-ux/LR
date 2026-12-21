from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from dqg_a31_sources import CANONICAL_OMEGA_D_H2, DEGENERACIES, MASSES_R26_GEV
from dqg_cosmological_multistream import (
    load_transfer_mode,
    run_transfer_seeded_halfpipe,
    _background_terms,
)


class _SyntheticOccupationSource:
    """Small smooth six-state fixture for exercising the integration wiring."""

    def __init__(self):
        self.a_grid = np.asarray([0.02, 0.1, 1.0], dtype=float)
        self.q_grid_GeV = np.linspace(1e-7, 1e-5, 241)
        self.masses_GeV = MASSES_R26_GEV.copy()
        self.degeneracy = DEGENERACIES.copy()
        self.canonical_Omega_D_h2 = CANONICAL_OMEGA_D_H2
        self.source_sha256 = "a" * 64

    def distribution_at(self, a, q_GeV=None):
        q = self.q_grid_GeV if q_GeV is None else np.asarray(q_GeV, dtype=float)
        scale = 2.0e-6 * (float(a) / 0.02) ** 0.3
        base = np.exp(-q / scale)
        return np.vstack([base * (1.0 + 0.1 * i) for i in range(6)])

    def canonical_normalization(self):
        return 1.0


def _write_transfer(path: Path):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["k_Mpc_inv", "P_z0_Mpc3", "P_z49_Mpc3"])
        writer.writerows([
            [0.05, 200.0, 40.0],
            [0.10, 80.0, 10.0],
            [0.20, 20.0, 2.0],
            [0.40, 5.0, 0.4],
        ])


def test_transfer_mode_uses_supplied_power_and_physical_box_normalisation(tmp_path):
    transfer = tmp_path / "matter.csv"
    _write_transfer(transfer)
    mode = load_transfer_mode(transfer, k_Mpc_inv=0.1, seed_redshift=49)
    expected_length = 2.0 * np.pi / 0.1
    expected_delta = np.sqrt(2.0 * 10.0 / expected_length**3)
    assert np.isclose(mode.box_length_Mpc, expected_length)
    assert np.isclose(mode.density_mode_amplitude, expected_delta)
    assert np.isclose(mode.P_today_Mpc3, 80.0, rtol=1e-12, atol=0.0)
    assert len(mode.transfer_file_sha256) == 64
    assert mode.bulk_velocity_amplitude_per_dln_a < 0.0


def test_background_terms_have_positive_matter_source_and_hubble_friction():
    e, omega_m, friction = _background_terms(
        0.02,
        H0_km_s_Mpc=67.4,
        omega_D_h2=CANONICAL_OMEGA_D_H2,
        omega_b_h2=0.02237,
    )
    assert np.isfinite(e) and e > 1.0
    assert 0.0 < omega_m < 1.0
    assert np.isfinite(friction)


def test_transfer_seeded_halfpipe_advances_live_baryons_in_one_field(tmp_path):
    transfer = tmp_path / "matter.csv"
    _write_transfer(transfer)
    mode = load_transfer_mode(transfer, k_Mpc_inv=0.1, seed_redshift=49)
    source = _SyntheticOccupationSource()
    result = run_transfer_seeded_halfpipe(
        source,
        mode,
        kinetic_decoupling_a=0.01,
        final_a=0.021,
        grid_points=32,
        radial_shells=2,
        angular_order=4,
        steps=8,
        grid_size=32,
        output_directory=tmp_path / "halfpipe",
    )
    assert result.status == "PASS_TRANSFER_SEEDED_LIVE_BARYON_HALFPIPE_EVOLUTION"
    assert result.canonical_Omega_D_h2 == CANONICAL_OMEGA_D_H2
    assert result.live_baryons and result.common_gravity_source
    assert result.binary_collision_terms_used is False
    assert result.final_dark_mass == result.initial_dark_mass
    assert result.final_baryon_mass == result.initial_baryon_mass
    assert 0.0 <= result.final_phase_space_fold_fraction <= 1.0
    assert 0.0 <= result.final_baryon_fold_fraction <= 1.0
    assert Path(result.output_npz).is_file()
    assert Path(result.output_csv).is_file()
    assert Path(result.output_json).is_file()
