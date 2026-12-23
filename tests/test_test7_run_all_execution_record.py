from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "A31_MCMC/source_archive/DQG13_A31_TEST7_RUN_ALL_EXECUTION_2026-12-23.json"


def load_record() -> dict:
    return json.loads(RECORD.read_text(encoding="utf-8"))


def test_test7_run_all_record_preserves_observed_regression_counts() -> None:
    record = load_record()
    regression = record["software_regression"]
    assert regression["total_collected"] == 17
    assert regression["passed"] == 14
    assert regression["skipped"] == 3
    assert regression["failed"] == 0
    assert regression["skip_reasons_reported_in_console_output"] is False


def test_test7_run_all_record_preserves_canonical_sources_and_controls() -> None:
    record = load_record()
    assert record["canonical_parameters"]["Omega_D_h2"] == 0.1149967320
    assert record["canonical_parameters"]["abundance_modified"] is False
    assert record["base_source_inputs"]["ready"] is True
    assert record["independent_controls"]["test6_handoff"] == "PASS_23_OF_23_ZERO_REVIEW_ITEMS"
    assert record["independent_controls"]["r27_matrix_propagator"] == "PASS_R27_ARCHIVE_COLLISION_PROPAGATOR_CONTROL"
    basis = record["independent_controls"]["coupled_channel_basis"]
    assert (basis["unordered_pair_count"], basis["s_wave_channel_count"], basis["jpc_block_count"]) == (21, 39, 10)


def test_test7_run_all_record_keeps_physical_amplitudes_fail_closed() -> None:
    record = load_record()
    assert record["overall_status"] == "AWAITING_SOURCE_VALIDATED_PHYSICAL_21_PAIR_AMPLITUDES"
    for variant in record["physical_amplitude_admission"]["variants"].values():
        assert variant["candidate_file_found"] is True
        assert variant["admitted"] is False
        assert variant["rejection_reason"] == "Amplitude metadata must explicitly declare spin averaging"
    downstream = record["downstream_execution"]
    assert downstream["physical_collision_calculation_started"] is False
    assert downstream["class_handoff_run"] is False
    assert downstream["spectra_bundle_exported"] is False


def test_test7_run_all_record_preserves_existing_research_outputs() -> None:
    preserve = load_record()["preservation"]
    assert preserve["mcmc_executed"] is False
    assert preserve["accepted_chain_modified"] is False
    assert preserve["original_r3_arrays_modified"] is False
    assert preserve["original_r27_archives_modified"] is False
    assert preserve["canonical_abundance_adjusted"] is False
    assert preserve["sparc_results_modified"] is False
