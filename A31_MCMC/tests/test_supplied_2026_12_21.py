from pathlib import Path
import json
import os

import numpy as np
import pytest

from A31_MCMC.tools.audit_supplied_2026_12_21 import (
    OMEGA_D_H2, MASS_R3, MASS_R26, DEGENERACY, PAIR_ORDER,
    audit_r3, audit_collision_matrix, build_born_transport,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = Path(os.environ.get("DQG_INPUT_DIR", REPO_ROOT))


def _write_amplitude(path: Path, variant: str, alpha: float) -> None:
    s = np.linspace(0.1, 50.0, 64)
    mu = np.linspace(-1.0, 1.0, 48)
    pair_scale = np.asarray([1.0 + 0.03 * i for i in range(21)])[:, None, None]
    energy_shape = (1.0 + 0.1 * s[None, :, None])
    angle_shape = (1.0 + alpha * mu[None, None, :] ** 2)
    m2 = pair_scale * energy_shape * angle_shape
    metadata = {
        "potential_variant": variant,
        "spin_averaged": True,
        "identical_final_state_factor_included": False,
        "canonical_pair_order": [list(p) for p in PAIR_ORDER],
        "masses_GeV": MASS_R26.tolist(),
        "degeneracies": DEGENERACY.tolist(),
        "yukawa_alpha": alpha,
        "yukawa_mu_GeV": 0.3,
        "approximation": "test_fixture_only",
    }
    np.savez_compressed(path, s_grid_GeV2=s, cos_theta_grid=mu,
                        M2=m2, metadata_json=np.asarray(json.dumps(metadata)))


def test_dqg12_derived_abundance_is_preserved():
    assert OMEGA_D_H2 == 0.1149967320


def test_r3_mass_ledger_maps_to_r26_common_scale():
    scale = MASS_R26 / MASS_R3
    assert np.allclose(scale, scale[0], rtol=0, atol=3e-9)
    assert np.array_equal(DEGENERACY, [1, 1, 5, 1, 5, 5])


def test_born_amplitude_transport_integrator_uses_all_pairs(tmp_path):
    p1, p2 = tmp_path / "amplitude_2021.npz", tmp_path / "amplitude_2024.npz"
    _write_amplitude(p1, "R26_2021_Yukawa", 0.12)
    _write_amplitude(p2, "R26_2024_Yukawa", 0.18)
    metadata, arrays = build_born_transport(
        [p1, p2], velocity_nodes=32, angular_gauss_per_interval=2
    )
    assert arrays["sigma_total_over_mean_mass_cm2_g"].shape == (21, 2, 32)
    assert arrays["sigma_T_over_mean_mass_cm2_g"].shape == (21, 2, 32)
    assert arrays["sigma_V_sin2_over_mean_mass_cm2_g"].shape == (21, 2, 32)
    assert metadata["potential_variants"] == ["R26_2021_Yukawa", "R26_2024_Yukawa"]
    assert metadata["physical_lattice_status"].startswith("not lattice matched")
    assert np.all(np.diff(arrays["velocity_km_s"]) > 0)
    assert arrays["velocity_km_s"][0] == 1.0
    assert np.isfinite(arrays["sigma_T_over_mean_mass_cm2_g"]).all()
    assert np.all(arrays["sigma_T_over_mean_mass_cm2_g"] >= 0)
    ratio = arrays["sigma_V_legendre_over_mean_mass_cm2_g"] / arrays["sigma_V_sin2_over_mean_mass_cm2_g"]
    assert np.allclose(ratio, 1.5, rtol=2e-12, atol=2e-12)


def test_supplied_r3_arrays_are_readable_when_attached():
    names = [
        "DQG13_R3_A31_six_species_f_q_a.npz",
        "DQG13_R3_v2_six_species_f_q_a.npz",
        "DQG13_R3_v3_moment_projected_f_q_a.npz",
    ]
    if not all((DATA_ROOT / name).is_file() for name in names):
        pytest.skip("large original R3 binary inputs are not stored in this repository checkout")
    records = [audit_r3(DATA_ROOT / name) for name in names]
    assert [r["shape_f_grid"][1] for r in records] == [6, 6, 6]
    assert all(r["all_numeric_arrays_finite"] for r in records)
    assert all(r["common_scale_R26_over_R3"] == pytest.approx(1.0946663982106) for r in records)


def test_apex689_matrix_archive_is_not_r27_canonical_schema(tmp_path):
    path = tmp_path / "collision_matrices688.npz"
    np.savez_compressed(path, **{
        "6_0": np.eye(72), "6_2": np.eye(72), "10_0": np.eye(120),
    })
    result = audit_collision_matrix(path)
    assert result["array_shapes"] == {"6_0": [72, 72], "6_2": [72, 72], "10_0": [120, 120]}
    assert result["matches_current_R27_collision_schema"] is False
