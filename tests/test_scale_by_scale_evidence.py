from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "DQG_1_3/OBSERVATIONAL_VALIDATION/SCALE_BY_SCALE_EVIDENCE_2026-12-23.json"


def evidence() -> dict:
    return json.loads(RECORD.read_text(encoding="utf-8"))


def test_dqg_global_parameter_budget_remains_four() -> None:
    record = evidence()
    budget = record["theory_input_budget"]
    assert budget["core_global_inputs"] == 4
    assert set(budget["inputs"]) == {
        "M_chi_GeV",
        "zeta",
        "gD_at_Mchi",
        "LambdaD_GeV",
    }
    outputs = budget["derived_or_nonperturbative_outputs_not_independent_inputs"]
    assert "Omega_D_h2" in outputs
    assert "K32_GeV_minus5" in outputs
    assert "sigma_event_over_m0_cm2_g" in outputs
    assert "m0_over_LambdaD" in outputs


def test_abundance_is_supported_by_two_independent_grid_checks() -> None:
    record = evidence()["abundance"]
    native = record["r3_v2_direct_native_q_grid_Omega_D_h2"]
    doubled = record["r3_v2_direct_doubled_q_grid_Omega_D_h2"]
    canonical = record["canonical_source_fed_Omega_D_h2"]
    measured_grid_difference = abs(native - doubled) / native
    measured_canonical_difference = abs(native / canonical - 1.0)
    assert math.isclose(
        measured_grid_difference,
        record["relative_native_vs_doubled_grid_difference"],
        rel_tol=1e-10,
        abs_tol=1e-18,
    )
    assert math.isclose(
        measured_canonical_difference,
        record["relative_native_vs_canonical_difference"],
        rel_tol=1e-10,
        abs_tol=1e-15,
    )
    assert record["occupation_array_rescaling_applied"] is False
    assert record["accepted_mcmc_modified"] is False


def test_pdg_2025_bbn_pulls_recompute_from_recorded_values() -> None:
    record = evidence()["bbn"]
    prediction = record["repository_primat_outputs"]
    observed = record["pdg_2025_observational_reference"]
    pulls = record["observational_only_pulls"]
    d_pull = (
        prediction["D_over_H"] - observed["D_over_H"]
    ) / observed["D_over_H_sigma"]
    y_pull = (prediction["Yp"] - observed["Yp"]) / observed["Yp_sigma"]
    assert math.isclose(d_pull, pulls["D_over_H_sigma"], rel_tol=0.0, abs_tol=1e-12)
    assert math.isclose(y_pull, pulls["Yp_sigma"], rel_tol=0.0, abs_tol=1e-12)
    assert record["note"].startswith("one-dimensional observational pulls only")


def test_cmb_reference_parity_is_not_labelled_as_physical_spectra() -> None:
    record = evidence()
    cmb = record["cmb_reference"]
    assert cmb["multipoles"] == 2501
    assert cmb["matter_transfer_samples"] == 240
    assert max(cmb["rms_relative_difference_pct"].values()) < 0.05
    assert cmb["maximum_difference_each_listed_spectrum_pct"] < 0.11
    status = record["physical_einstein_boltzmann"]
    assert status["solver_software_core"] == "COMPLETE"
    assert status["embedded_regression_tests"] == "17/17 passed"
    assert status["full_physical_21_pair_source_amplitude_fed_history"] == "not recorded as executed"
    assert status["full_interacting_TT_TE_EE_lensing_Pk"] == "not recorded as executed"


def test_sparc_reduced_statistic_and_parameter_layers_are_consistent() -> None:
    record = evidence()["sparc_175"]
    assert record["galaxies"] == 175
    assert record["radii"] == 3391
    dof = record["nominal_degrees_of_freedom"]
    assert record["radii"] - dof == 875
    assert dof == record["radii"] - 5 * record["galaxies"]
    recovered_chi2 = record["nominal_reduced_data_statistic"] * dof
    assert abs(recovered_chi2 - record["current_DQG_data_chi2"]) < 1e-3
    assert record["matched_fit_effective_coordinates_per_galaxy"] == 5
    assert record["DQG_per_galaxy_microphysical_dark_sector_inputs"] == 0
    assert record["NFW_per_galaxy_halo_coordinates"] == 2


def test_scorecard_preserves_comparator_tradeoffs() -> None:
    record = evidence()["sparc_175"]
    dqg = record["current_DQG_data_chi2"]
    nfw = record["recorded_NFW_comparator"]
    mond = record["recorded_simple_MOND_comparator"]
    assert dqg < nfw["data_chi2"]
    assert dqg < mond["data_chi2"]
    assert record["pooled_RMS_km_s"] > nfw["pooled_RMS_km_s"]
    assert record["pooled_RMS_km_s"] < mond["pooled_RMS_km_s"]
    assert "not freshly refit" in nfw["provenance"]


def test_main_theory_does_not_reintroduce_fine_tuning_language() -> None:
    for relpath in [
        "README.md",
        "DQG_1_3/META_THEORY.md",
        "DQG_1_3/SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md",
    ]:
        text = (ROOT / relpath).read_text(encoding="utf-8").lower()
        assert "fine-tun" not in text
        assert "fine tun" not in text
