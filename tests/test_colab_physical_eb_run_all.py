from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "A31_MCMC/colab/DQG13_A31_Test7_Run_All.ipynb"


def cells_text() -> tuple[str, str]:
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    all_text = []
    code_text = []
    for cell in notebook["cells"]:
        source = cell.get("source", [])
        value = source if isinstance(source, str) else "".join(source)
        all_text.append(value)
        if cell.get("cell_type") == "code":
            code_text.append(value)
    return "\n".join(all_text), "\n".join(code_text)


def test_colab_run_all_has_drive_input_and_output_contract() -> None:
    all_text, code = cells_text()
    for required in [
        "Runtime → Run all",
        "DQG13_A31_PHYSICAL_EB_INPUTS",
        "DQG13_A31_HALQCD_NBS_INPUTS",
        "DQG13_A31_TEST7_PHYSICAL_OUTPUTS",
        "DQG13_A31_SPECTRA_BUNDLE.zip",
    ]:
        assert required in all_text
    assert "REPOSITORY_SOURCE_COMMIT" in code
    assert "rev-parse" in code


def test_nbs_stage_covers_canonical_21_pair_basis_and_ten_jpc_blocks() -> None:
    _, code = cells_text()
    for required in [
        "CANONICAL_PAIR_ORDER",
        "len(CANONICAL_PAIR_ORDER) == 21",
        "len(CHANNELS) == 39",
        "len(JPC_BLOCKS) == 10",
        "solve_nbs_block_archive",
        "SINGLE_PARTICLE_RESIDUES_REMOVED",
        "MULTIPARTICLE_FIRST_BLOCKS",
    ]:
        assert required in code
    assert "physical_21_pair_differential_amplitudes_generated': False" in code


def test_amplitude_candidates_are_admitted_only_by_physical_provenance() -> None:
    all_text, code = cells_text()
    assert "DifferentialAmplitudeArchive.load(" in code
    assert "require_physical=True" in code
    assert "R26_2021_Yukawa" in code
    assert "R26_2024_Yukawa" in code
    assert "Born-level candidate" in all_text
    assert "AWAITING_SOURCE_VALIDATED_PHYSICAL_ARCHIVE" in code


def test_spectra_bundle_exports_all_requested_observables() -> None:
    _, code = cells_text()
    for required in [
        "'cl_tt'",
        "'cl_te'",
        "'cl_ee'",
        "'cl_pp'",
        "'pk_k_Mpc_inv'",
        "'pk_linear_Mpc3'",
        "CMB_TT_TE_EE_LENSING.csv",
        "linear_Pk.csv",
        "SPECTRA_BUNDLE_MANIFEST.json",
        "DQG13_A31_SPECTRA_BUNDLE.zip",
    ]:
        assert required in code


def test_postdecoupling_spectra_are_not_promoted_to_full_interacting_closure() -> None:
    _, code = cells_text()
    for required in [
        "'full_q_grid_physical_collision_history': False",
        "'full_collisional_mode_time_evolution': False",
        "'bidirectional_Jordan_metric_visible_sector_feedback': False",
        "'full_interacting_Einstein_Boltzmann_closure': False",
        "'accepted_MCMC_modified': False",
        "'new_MCMC_started': False",
        "'original_R3_arrays_modified': False",
        "'original_R27_arrays_modified': False",
    ]:
        assert required in code


def test_nbs_stage_never_promotes_synthetic_controls_into_physical_amplitudes() -> None:
    _, code = cells_text()
    assert "unitary_s_matrix_from_reactance" in code
    assert "physical_21_pair_differential_amplitudes_generated': False" in code
    assert "SEPARATE_SPIN_AND_PARTIAL_WAVE_PROJECTION_REQUIRED" in code
