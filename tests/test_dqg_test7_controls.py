"""Integration tests for independent Test 7 solver controls."""
from __future__ import annotations

import sys
import types
from pathlib import Path
from types import SimpleNamespace

import numpy as np

SRC = Path(__file__).resolve().parents[1] / "A31_MCMC" / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dqg_a31_sources import CANONICAL_OMEGA_D_H2, DEGENERACIES, MASSES_R26_GEV, SPECIES
from dqg_test7_controls import (
    inspect_r27_coefficient_payload,
    run_six_state_class_startup_control,
)


def test_r27_coefficient_payload_report_records_real_array_schema(tmp_path):
    path = tmp_path / "r27_transport.npz"
    y = np.arange(21 * 2 * 4, dtype=float).reshape(21, 2, 4)
    sigma = np.full((21, 2, 10), 2.5e-4)
    np.savez(path, Y_coefficients=y, sigma_total_GeV2=sigma)
    report = inspect_r27_coefficient_payload(path)
    assert report["Y_coefficients"]["present"]
    assert report["Y_coefficients"]["shape"] == [21, 2, 4]
    assert report["Y_coefficients"]["minimum"] == 0.0
    assert report["Y_coefficients"]["maximum"] == float(y.max())
    assert report["sigma_total_GeV2"]["shape"] == [21, 2, 10]


def test_six_state_class_startup_runs_and_writes_outputs(tmp_path, monkeypatch):
    class FakeClass:
        def __init__(self):
            self.parameters = None

        def set(self, parameters):
            self.parameters = dict(parameters)

        def compute(self):
            assert self.parameters["N_ncdm"] == 6
            assert "P_k_ini_type" not in self.parameters
            assert len(self.parameters["ncdm_psd_filenames"].split(",")) == 6
            assert self.parameters["ncdm_quadrature_strategy"].split(",") == ["3"] * 6
            q_maximum = self.parameters["ncdm_maximum_q"].split(",")
            assert len(q_maximum) == 6
            assert all(np.isclose(float(value), 24.0) for value in q_maximum)
            q_bins = self.parameters["ncdm_N_momentum_bins"].split(",")
            assert len(q_bins) == 6
            assert all(value.strip() == "100" for value in q_bins)

        def lensed_cl(self, lmax):
            ell = np.arange(lmax + 1)
            return {
                "ell": ell,
                "tt": np.ones_like(ell, dtype=float),
                "ee": np.ones_like(ell, dtype=float) * 0.5,
                "te": np.ones_like(ell, dtype=float) * 0.1,
                "pp": np.ones_like(ell, dtype=float) * 1.0e-8,
            }

        def pk_lin(self, k, z):
            return 100.0 / (1.0 + k * k + z)

        def get_background(self):
            return {
                "z": np.asarray([0.0, 1.0e8 - 1.0]),
                "H [1/Mpc]": np.asarray([2.2e-4, 1.0e8]),
            }

        def h(self):
            return 0.674

        def Om_ncdm(self, z):
            return CANONICAL_OMEGA_D_H2 / (0.674**2)

        def Hubble(self, z):
            return 67.4 / 299792.458

        def Omega_m(self):
            return 0.315

        def sigma8(self):
            return 0.811

        def struct_cleanup(self):
            return None

        def empty(self):
            return None

    monkeypatch.setitem(sys.modules, "classy", types.SimpleNamespace(Class=FakeClass))
    q = np.linspace(0.0, 2.0e-9, 81)
    source = SimpleNamespace(
        canonical_Omega_D_h2=CANONICAL_OMEGA_D_H2,
        f_grid=np.zeros((459, 6, len(q))),
        q_grid_GeV=q,
        a_chemical_endpoint=1.0e-8,
        a_kinetic_endpoint=1.0e-8,
        masses_GeV=MASSES_R26_GEV.copy(),
        degeneracy=DEGENERACIES.copy(),
        metadata={"species": list(SPECIES)},
        source_sha256="test-source-sha",
        distribution_at=lambda a: np.full((6, len(q)), 0.1),
        canonical_normalization=lambda rho_crit_h2_GeV4=8.0992e-47: 1.0,
    )
    report = run_six_state_class_startup_control(
        source,
        tmp_path / "class_startup",
        lmax=100,
        p_k_max_mpc_inv=0.5,
        momentum_bins=100,
        ncdm_lmax=4,
    )
    assert report["status"] == "PASS_SIX_STATE_CLASS_STARTUP_CONTROL"
    assert report["species_count"] == 6
    assert all(report["checks"].values())
    assert Path(report["output_npz"]).is_file()
    assert (tmp_path / "class_startup" / "DQG13_A31_SIX_STATE_CLASS_STARTUP_CONTROL.json").is_file()


def test_r3_descriptive_labels_do_not_permute_canonical_slots(tmp_path):
    import json
    from dqg_a31_sources import A31OccupationSource, COMMON_SCALE_R26

    a = np.linspace(1.0e-12, 1.0, 24)
    q = np.linspace(0.0, 2.0e-9, 128)
    f_grid = np.ones((len(a), 6, len(q)), dtype=float)
    t_grid = np.geomspace(1.0e-12, 1.0e-3, len(a))
    metadata = {
        "masses_GeV": (MASSES_R26_GEV / COMMON_SCALE_R26).tolist(),
        "degeneracies": DEGENERACIES.astype(int).tolist(),
        "species": ["0++", "2++", "0-+", "2-+", "1+-", "3++"],
    }
    source_path = tmp_path / "r3_source.npz"
    np.savez_compressed(
        source_path,
        a_grid=a,
        q_grid_GeV=q,
        f_grid=f_grid,
        T_D_grid_GeV=t_grid,
        metadata_json=np.asarray(json.dumps(metadata)),
    )
    source = A31OccupationSource.load(source_path)
    assert source.metadata["_species_registry_raw_labels"] == metadata["species"]
    assert source.metadata["_canonical_species_order"] == list(SPECIES)
    assert "ordered mass and degeneracy ledgers" in source.metadata["_species_registry_validation"]
    assert source.f_grid.shape == (len(a), 6, len(q))
    assert np.array_equal(source.degeneracy, DEGENERACIES)


def test_r3_rejects_permuted_canonical_species_labels(tmp_path):
    import json
    import pytest
    from dqg_a31_sources import A31OccupationSource, COMMON_SCALE_R26

    a = np.linspace(1.0e-12, 1.0, 24)
    q = np.linspace(0.0, 2.0e-9, 128)
    metadata = {
        "masses_GeV": (MASSES_R26_GEV / COMMON_SCALE_R26).tolist(),
        "degeneracies": DEGENERACIES.astype(int).tolist(),
        "species": [SPECIES[1], SPECIES[0], *SPECIES[2:]],
    }
    path = tmp_path / "r3_permuted.npz"
    np.savez_compressed(
        path,
        a_grid=a,
        q_grid_GeV=q,
        f_grid=np.ones((len(a), 6, len(q))),
        T_D_grid_GeV=np.geomspace(1.0e-12, 1.0e-3, len(a)),
        metadata_json=np.asarray(json.dumps(metadata)),
    )
    with pytest.raises(ValueError, match="different order"):
        A31OccupationSource.load(path)


def test_gr_vs_six_state_class_comparison_reports_cmb_and_pk(tmp_path):
    from dqg_test7_controls import compare_gr_and_six_state_class_controls

    ell = np.arange(1201)
    k = np.geomspace(1.0e-4, 2.0, 192)
    ref = np.ones_like(ell, dtype=float)
    model = ref * 1.01
    pk = 100.0 / (1.0 + k * k)
    gr = tmp_path / "gr.npz"
    six = tmp_path / "six.npz"
    np.savez(
        gr, ell=ell, cl_tt=ref, cl_ee=ref, cl_te=ref,
        cl_pp=ref, pk_k_Mpc_inv=k, pk_linear_Mpc3=pk,
    )
    np.savez(
        six, ell=ell, cl_tt=model, cl_ee=model, cl_te=model,
        cl_pp=model, pk_k_Mpc_inv=k, pk_linear_Mpc3=pk * 1.02,
    )
    report = compare_gr_and_six_state_class_controls(
        gr, six, tmp_path / "comparison.json"
    )
    assert report["status"] == "COMPARISON_COMPLETED"
    assert report["common_ell_count"] > 100
    assert np.isclose(report["CMB_lensed_spectrum_relative_RMS"]["TT"], 0.01)
    assert np.isclose(report["linear_matter_power_relative_RMS"], 0.02)
    assert (tmp_path / "comparison.json").is_file()
