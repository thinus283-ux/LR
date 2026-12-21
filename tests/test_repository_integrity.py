#!/usr/bin/env python3
"""Static integrity checks for the unified DQG 1.3.1 repository."""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_OMEGA_D_H2 = 0.1149967320


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_canonical_abundance() -> None:
    cfg_path = ROOT / "A31_MCMC/config/dqg13_a31_current_abundance.yaml"
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    value = float(cfg["params"]["omega_D_kin"]["value"])
    assert math.isclose(value, CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14)
    assert "omega_D_kin" not in cfg["sampler"]["mcmc"].get("params", {})


def test_source_manifest() -> None:
    path = ROOT / "A31_MCMC/source_archive/R3_EXECUTION_ARCHIVE_MANIFEST.json"
    manifest = read_json(path)
    assert math.isclose(
        float(manifest["canonical_abundance"]["Omega_D_h2"]),
        CANONICAL_OMEGA_D_H2,
        rel_tol=0.0,
        abs_tol=1e-14,
    )
    scripts = manifest["pre_common_rate_update_R3_execution_scripts"]
    assert {Path(item["path"]).name for item in scripts} == {
        "DQG13_R3_v1_execution.py",
        "DQG13_R3_v2_execution.py",
        "DQG13_R3_v3_execution.py",
    }
    for item in scripts:
        blob_sha = item["github_blob_sha"]
        assert len(blob_sha) == 40 and all(ch in "0123456789abcdef" for ch in blob_sha)

    arrays = manifest["r3_original_arrays"]
    assert {item["branch"] for item in arrays} == {"R3_v1", "R3_v2", "R3_v3"}
    for item in arrays:
        digest = item["sha256"]
        assert len(digest) == 64 and all(ch in "0123456789abcdef" for ch in digest)
        assert item["shape"][1] == 6

    matrix_ref = manifest["separate_matrix_reference"]
    assert matrix_ref["arrays"]["6_0"] == [72, 72]
    assert matrix_ref["arrays"]["10_0"] == [120, 120]
    assert "not substituted" in matrix_ref["note"]


def test_r3_source_syntax() -> None:
    source_dir = ROOT / "A31_MCMC/source_archive/R3_execution"
    for path in sorted(source_dir.glob("DQG13_R3_v*_execution.py")):
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def test_archive_verifier_syntax() -> None:
    for path in [
        ROOT / "A31_MCMC/source_archive/verify_dqg13_r3_archive.py",
        ROOT / "A31_MCMC/colab/run_a31_mcmc.py",
        ROOT / "A31_MCMC/source_archive/verify_dqg13_r3_archive.py",
    ]:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def test_observational_validation_index() -> None:
    path = ROOT / "DQG_1_3/OBSERVATIONAL_VALIDATION/README.md"
    content = path.read_text(encoding="utf-8")
    for phrase in ["CMB", "lensing", "matter-transfer", "SPARC", "Test 7"]:
        assert phrase.lower() in content.lower()
    assert not (ROOT / "PREDICTION_POLICY.md").exists()
    assert not (ROOT / "DARTA").exists()


def test_notebook_json_and_code_syntax() -> None:
    notebooks = [
        ROOT / "notebooks/DQG_1_3_Accepted_Inference_Record.ipynb",
        ROOT / "notebooks/DQG13_A31_Test_1_Bridge_Preflight_Result.ipynb",
        ROOT / "notebooks/DQG_1_3_R3_Source_Archive_Audit.ipynb",
        ROOT / "notebooks/DQG_R27_A31_Transport_Results_Audit.ipynb",
        ROOT / "notebooks/DQG_R3_Six_Species_Source_Audit.ipynb",
        ROOT / "notebooks/DQG13_R3_Original_Data_Integrity.ipynb",
        ROOT / "A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb",
        ROOT / "A31_MCMC/colab/DQG13_A31_Test_7.ipynb",
        ROOT / "A31_MCMC/colab/DQG13_A31_Test7_Run_All.ipynb",
        ROOT / "A31_MCMC/colab/DQG13_A31_Einstein_Boltzmann_Hierarchy_Results.ipynb",
        ROOT / "A31_MCMC/colab/DQG13_A31_Test_8_Coupled_Channel_Preflight.ipynb",
    ]
    for path in notebooks:
        nb = read_json(path)
        assert nb["nbformat"] == 4
        assert nb["cells"], f"No cells in {path}"
        for cell in nb["cells"]:
            if cell.get("cell_type") == "code":
                ast.parse("".join(cell.get("source", [])), filename=f"{path} cell")



def test_single_canonical_abundance_and_r3_diagnostics() -> None:
    source = read_json(ROOT / "A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json")
    canonical = source["canonical_source_fed_abundance"]
    assert math.isclose(float(canonical["Omega_D_h2"]), CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14)
    assert canonical["sampled"] is False

    diagnostics = source["r3_diagnostics"]
    assert diagnostics["role"] == "A44 effective kinetic-equilibrium diagnostics"
    assert diagnostics["physical_source_fed_spectrum"] is False
    assert diagnostics["averaged"] is False
    assert diagnostics["rescaled"] is False
    assert diagnostics["branches"] == ["v1", "v2", "v3"]
    assert "values" not in diagnostics
    assert "Omega" not in diagnostics

    audit = (ROOT / "A31_MCMC/source_archive/R3_NUMERICAL_AUDIT_2026-12-19.md").read_text(encoding="utf-8")
    assert "not represented as the physical source-fed spectrum" in audit
    assert "not averaged" in audit
    assert "No occupation array is rescaled" in audit
    assert "0.1149967320" in audit


def test_a31_registry_and_common_scale_alignment() -> None:
    registry = read_json(
        ROOT / "A31_MCMC/source_archive/R3_execution/"
        "DQG_1_3_A31_Canonical_Registry_2026-12-11.json"
    )
    common = read_json(ROOT / "A31_MCMC/source_archive/R26_COMMON_SCALE_A31_LEDGER.json")
    source_path = ROOT / "A31_MCMC/src/dqg_six_species.py"
    tree = ast.parse(source_path.read_text(encoding="utf-8"), filename=str(source_path))
    assignments = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    assignments[target.id] = node.value

    states = ast.literal_eval(assignments["GLUEBALL_STATES"])
    assert states == [item["symbol"] for item in registry["species"]]
    degeneracies_node = assignments["GLUEBALL_G"]
    assert isinstance(degeneracies_node, ast.Call)
    degeneracies = ast.literal_eval(degeneracies_node.args[0])
    expected_degeneracies = [int(item["degeneracy"]) for item in registry["species"]]
    assert [int(x) for x in degeneracies] == expected_degeneracies
    assert expected_degeneracies == [1, 1, 5, 1, 5, 5]

    masses_node = assignments["GLUEBALL_MASSES_GEV"]
    assert isinstance(masses_node, ast.Call)
    masses = [float(x) for x in ast.literal_eval(masses_node.args[0])]
    expected = [float(x["mass_R26_common_scale_GeV"]) for x in common["canonical_A31_order"]]
    assert len(masses) == 6
    for actual, reference in zip(masses, expected):
        assert math.isclose(actual, reference, rel_tol=0.0, abs_tol=1e-12)

    lambda_node = assignments["GLUEBALL_LAMBDAD_GEV"]
    lambda_value = ast.literal_eval(lambda_node)
    ratio = float(ast.literal_eval(assignments["GLUEBALL_M0_OVER_LAMBDAD"]))
    m0 = float(common["common_scale"]["m0_GeV"])
    assert math.isclose(
        ratio * lambda_value,
        m0,
        rel_tol=0.0,
        abs_tol=1e-12,
    )


def test_current_inference_uses_one_canonical_abundance() -> None:
    path = ROOT / "notebooks/DQG_1_3_Accepted_Inference_Record.ipynb"
    nb = read_json(path)
    source = "\\n".join("".join(cell.get("source", [])) for cell in nb["cells"])
    assert "CANONICAL_DQG13_OMEGA_D_H2 = 0.1149967320" in source
    assert "HISTORICAL" in source.upper()
    assert "0.019160" in source
    assert "0.023271" in source
    manifest = read_json(ROOT / "A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json")
    records = manifest["accepted_inference_records"]
    assert len(records) == 2
    assert math.isclose(float(records[0]["Omega_D_h2"]), CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14)
    assert records[1]["abundance_link"] == "reference-chain provenance; not a separate current DQG abundance"
    assert "Omega_D_h2" not in records[1]
    assert records[0]["R_minus_1"] == 0.019160
    assert records[1]["R_minus_1"] == 0.023271


def test_production_manifest_is_fail_closed_not_a_failed_chain() -> None:
    manifest = read_json(ROOT / "A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json")
    assert manifest["production_integration_complete"] is False
    assert manifest["current_bridge"]["source_fed_spectrum_connected"] is False
    assert manifest["preservation"]["accepted_MCMC_chains_modified"] is False
    assert manifest["preservation"]["new_MCMC_chain_started"] is False
    runner = (ROOT / "A31_MCMC/colab/run_a31_mcmc.py").read_text(encoding="utf-8")
    assert "production_integration_complete" in runner
    assert "physical source-fed integration" in runner


def test_public_repository_landing_page_is_dqg_focused() -> None:
    root = (ROOT / "README.md").read_text(encoding="utf-8")
    assert root.startswith("# Dark Quantum Gravity 1.3")
    assert "SIEP" not in root
    assert "DARTA" not in root
    assert "PREDICTION_POLICY" not in root



def test_archive_verifier_reports_only_the_canonical_abundance() -> None:
    path = ROOT / "A31_MCMC/source_archive/verify_dqg13_r3_archive.py"
    content = path.read_text(encoding="utf-8")
    assert "Omega_D_h2_from_saved_species_sum" not in content
    assert "0.1149967320" in content


def test_bridge_preflight_is_read_only() -> None:
    path = ROOT / "A31_MCMC/colab/DQG13_A31_Bridge_Preflight.ipynb"
    nb = read_json(path)
    text = "\\n".join("".join(cell.get("source", [])) for cell in nb["cells"])
    assert "0.1149967320" in text
    assert "GLUEBALL_MASSES_GEV" in text
    assert "GLUEBALL_STATES" in text
    assert "MCMC" in text
    assert "--execute" not in text


def test_test1_record_contains_supplied_output() -> None:
    nb = read_json(ROOT / "notebooks/DQG13_A31_Test_1_Bridge_Preflight_Result.ipynb")
    assert nb["cells"][1]["execution_count"] == 1
    outputs = nb["cells"][1].get("outputs", [])
    text = "\\n".join("".join(x.get("text", [])) for x in outputs)
    assert "ALL PREFLIGHT ASSERTIONS PASSED" in text
    assert "0.1149967320" in text


def test_dqg_einstein_boltzmann_numerical_contracts() -> None:
    source_dir = ROOT / "A31_MCMC/src"
    env = os.environ.copy()
    env["PYTHONPATH"] = str(source_dir) + os.pathsep + env.get("PYTHONPATH", "")
    subprocess.run(
        [sys.executable, str(ROOT / "tests/test_dqg_einstein_boltzmann.py")],
        cwd=ROOT, env=env, check=True,
    )



def test_one_active_test7_and_meta_theory() -> None:
    colab = ROOT / "A31_MCMC/colab"
    active = sorted(
        path.name for path in colab.iterdir()
        if path.is_file() and path.suffix == ".ipynb"
        and ("DQG13_A31_Test_7" in path.name or "DQG13_A31_Test7" in path.name)
    )
    assert active == [
        "DQG13_A31_Einstein_Boltzmann_Hierarchy_Results.ipynb",
        "DQG13_A31_Test7_Run_All.ipynb",
        "DQG13_A31_Test_7.ipynb",
    ]
    assert not (colab / "archive" / "source_selected_solver_reference.ipynb").exists()
    assert not (colab / "archive" / "registry_fix_development_reference.ipynb").exists()
    assert not (ROOT / "notebooks/archive/kinetic_closure_preflight_reference.ipynb").exists()
    meta = (ROOT / "DQG_1_3/META_THEORY.md").read_text(encoding="utf-8")
    for phrase in [
        "one parent action", "one dynamical Jordan-frame metric",
        "one pure", "Quantum Thread", "A44", "R27",
        "TT", "TE", "EE", "BBN", "0.1149967320"
    ]:
        assert phrase.lower() in meta.lower()
    assert "PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE" in meta


def test_unified_gauge_stress_energy_and_quantum_thread_chapter() -> None:
    chapter = (ROOT / "DQG_1_3/GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md").read_text(encoding="utf-8")
    meta = (ROOT / "DQG_1_3/META_THEORY.md").read_text(encoding="utf-8")
    root = (ROOT / "README.md").read_text(encoding="utf-8")
    for phrase in [
        "trace anomaly", "A_0(0)=1", "spin-two", "retarded",
        "posterior", "fibre-force", "0.1149967320"
    ]:
        assert phrase.lower() in chapter.lower()
    assert "GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md" in meta
    assert "GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md" in root
    assert "0.1149967320" in chapter
    assert "mass gap" not in meta.lower()
    assert "mass gap" not in root.lower()




def test_ctp_derivation_and_r0_r5_closure_scope() -> None:
    chapter_path = ROOT / "DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md"
    chapter = chapter_path.read_text(encoding="utf-8")
    meta = (ROOT / "DQG_1_3/META_THEORY.md").read_text(encoding="utf-8")
    register = (ROOT / "DQG_1_3/EXECUTION_RECORDS/R0_R5_CTP_UV_EXECUTION_REGISTER.md").read_text(encoding="utf-8")
    current = (ROOT / "DQG_1_3/REVISION_27_CURRENT_INTEGRATION.md").read_text(encoding="utf-8")
    root = (ROOT / "README.md").read_text(encoding="utf-8")

    for phrase in [
        "Z[g^+,g^-]", "S_{\\rm IF}", "Keldysh", "2PI",
        "Kadanoff", "Sigma", "D_R", "N^{AB}",
        "R0", "R1–R2", "R3", "R4", "R5",
        "0.1149967320", "Test 7"
    ]:
        assert phrase.lower() in chapter.lower(), phrase

    assert "CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md" in meta
    assert "CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md" in root
    assert "CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md" in register
    assert "CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md" in current
    assert "The CTP/2PI derivation defines the common initial density operator" in chapter
    assert "The six finite-band CTP configurations and their action-matched ledger provide the executed primordial reference" in chapter
    assert "Test 7 defines the physical six-state collisional mode-time hierarchy" in chapter
    assert "executed R0 calculation is closed within its documented H96/K24 finite-band" in chapter
    assert "S_J=-" in chapter
    assert "Scale-dependent effective action and gauge identities" in chapter
    assert "modified Slavnov–Taylor identity" in chapter
    assert "effective average action" in chapter
    assert "equal-time covariances" in chapter
    assert "a^3(t_0)" in chapter
    assert "C_{1,\\alpha}^{3\\leftrightarrow2}" in chapter
    assert "R4" in chapter and "Test 7" in chapter


def test_a44_common_rate_solution_and_source_alignment() -> None:
    expected_k32 = 2266.914804704392
    expected_omega = CANONICAL_OMEGA_D_H2
    rate_path = ROOT / "A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json"
    rate = read_json(rate_path)
    assert math.isclose(
        float(rate["canonical_abundance"]["Omega_D_h2"]),
        expected_omega, rel_tol=0.0, abs_tol=1e-14
    )
    assert math.isclose(
        float(rate["A44_rate"]["common_K32_GeV_minus5"]),
        expected_k32, rel_tol=0.0, abs_tol=1e-9
    )
    assert "Omega_D_h2" not in rate["moment_system_result"]
    assert "Omega_i_h2" not in rate["moment_system_result"]
    assert math.isclose(
        float(rate["moment_system_result"]["relative_residual_to_canonical"]),
        -9.752845637517273e-8, rel_tol=0.0, abs_tol=1e-12
    )
    assert math.isclose(
        float(rate["A44_rate"]["reduction_percent"]),
        81.36777518894456, rel_tol=0.0, abs_tol=1e-10
    )
    assert math.isclose(float(rate["A44_rate"]["branch_fraction_sum"]), 1.0, rel_tol=0.0, abs_tol=2e-15)
    assert rate["method"]["density_rescaling"] is False
    assert rate["method"]["mcmc_started_or_modified"] is False
    assert "common K32 is registered" in rate["scope"]["full_q_dependent_R3_distribution_run_with_updated_K32"]

    source_dir = ROOT / "A31_MCMC/source_archive/R3_execution"
    source_names = [
        "DQG13_R3_v1_execution.py",
        "DQG13_R3_v2_execution.py",
        "DQG13_R3_v3_execution.py",
    ]
    for name in source_names:
        source = (source_dir / name).read_text(encoding="utf-8")
        assert "2.2669148047e3" in source, f"{name} does not use the current common K32"
    config = yaml.safe_load((ROOT / "A31_MCMC/config/dqg13_a31_current_abundance.yaml").read_text(encoding="utf-8"))
    assert math.isclose(float(config["params"]["omega_D_kin"]["value"]), expected_omega, rel_tol=0.0, abs_tol=1e-14)


def test_current_a31_configuration_is_the_only_model_entrypoint() -> None:
    current = ROOT / "A31_MCMC/config/dqg13_a31_current_abundance.yaml"
    legacy_name = "dqg13_a31_" + "fixed_density.yaml"
    assert current.is_file()
    assert not (ROOT / "A31_MCMC/config" / legacy_name).exists()
    extensions = {".md", ".py", ".yaml", ".yml", ".json", ".ipynb"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in extensions:
            continue
        if ".git" in path.parts:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        assert legacy_name not in content, f"Stale A31 configuration reference in {path}"


def test_a31_cobaya_bridge_uses_the_current_a44_k32() -> None:
    config = yaml.safe_load(
        (ROOT / "A31_MCMC/config/dqg13_a31_current_abundance.yaml").read_text(encoding="utf-8")
    )
    theory = config["theory"]["dqg_six_species.DQGGlueballSixSpecies"]
    rate = read_json(ROOT / "A31_MCMC/source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json")
    assert math.isclose(
        float(theory["K32_GeV_minus5"]),
        2266.914804704392,
        rel_tol=0.0,
        abs_tol=1e-9,
    )
    assert config["params"]["K32_A44"]["derived"] is True
    assert config["params"]["A44_relative_abundance_residual"]["derived"] is True
    assert math.isclose(
        float(rate["A44_rate"]["common_K32_GeV_minus5"]),
        float(theory["K32_GeV_minus5"]),
        rel_tol=0.0,
        abs_tol=1e-9,
    )
    bridge = (ROOT / "A31_MCMC/src/dqg_six_species.py").read_text(encoding="utf-8")
    runner = (ROOT / "A31_MCMC/colab/run_a31_mcmc.py").read_text(encoding="utf-8")
    notebook = read_json(ROOT / "A31_MCMC/colab/DQG13_A31_MCMC.ipynb")
    source_text = "\\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])
    assert "A44_RATE_RECORD" in bridge
    assert "integrate_abundance(" in bridge
    assert '"K32_A44": self.K32_GeV_minus5' in bridge
    assert '"A44_relative_abundance_residual": self.a44_relative_abundance_residual' in bridge
    assert "A44_rate_input" in runner
    assert "K32_GeV_minus5" in source_text
    manifest = read_json(ROOT / "A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json")
    current_link = manifest["accepted_inference_records"][0]["current_theory_rate_link"]
    assert math.isclose(float(current_link["K32_GeV_minus5"]), 2266.914804704392, rel_tol=0.0, abs_tol=1e-9)
    assert math.isclose(float(current_link["canonical_Omega_D_h2"]), CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14)


def test_current_r3_script_manifest_matches_git_blobs() -> None:
    path = ROOT / "A31_MCMC/source_archive/R3_EXECUTION_ARCHIVE_MANIFEST.json"
    manifest = read_json(path)
    assert len(manifest["pre_common_rate_update_R3_execution_scripts"]) == 3
    current = manifest["current_R3_execution_scripts"]
    assert len(current) == 3
    for item in current:
        source_path = ROOT / item["path"]
        data = source_path.read_bytes()
        git_blob_sha = hashlib.sha1(
            b"blob " + str(len(data)).encode("ascii") + bytes([0]) + data
        ).hexdigest()
        assert item["github_blob_sha"] == git_blob_sha
        assert item["bytes"] == len(data)
        assert math.isclose(float(item["K32_GeV_minus5"]), 2266.9148047, rel_tol=0.0, abs_tol=1e-10)

    source_manifest = read_json(ROOT / "A31_MCMC/source_archive/SOURCE_ARCHIVE_MANIFEST.json")
    rate = source_manifest["a44_common_rate_solution"]
    assert math.isclose(float(rate["canonical_Omega_D_h2"]), CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14)
    assert math.isclose(float(rate["K32_GeV_minus5"]), 2266.914804704392, rel_tol=0.0, abs_tol=1e-9)
    assert rate["full_q_dependent_R3_projection_reexecuted"] is False


def test_test7_notebook_pins_revision_27_source_commit() -> None:
    path = ROOT / "A31_MCMC/colab/DQG13_A31_Test_7.ipynb"
    notebook = read_json(path)
    cells = []
    for cell in notebook["cells"]:
        source = cell.get("source", [])
        cells.append(source if isinstance(source, str) else "".join(source))
    source_text = "\\n".join(cells)
    expected_commit = "2f5b7a4b0a843f197ec79f022bf65887994e6b2c"
    assert f"SOURCE_COMMIT = '{expected_commit}'" in source_text
    assert "checkout', '--detach', SOURCE_COMMIT" in source_text
    assert "rev-parse', 'HEAD'" in source_text
    assert "dqg-1.3-conserving-collisional-modes" not in source_text


def test_ci_dependency_lock_is_complete_and_exact() -> None:
    path = ROOT / "requirements-ci.txt"
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    expected = {
        "numpy==2.4.6",
        "scipy==1.17.1",
        "PyYAML==6.0.5",
        "requests==2.34.2",
        "pytest==9.2.0",
        "charset-normalizer==3.5.3",
        "idna==3.22",
        "urllib3==2.8.1",
        "certifi==2026.11.20",
        "iniconfig==2.3.1",
        "packaging==26.4",
        "pluggy==1.7.0",
        "Pygments==2.21.0",
    }
    assert set(lines) == expected
    assert all("==" in line for line in lines)
    makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
    assert "-r requirements-ci.txt" in makefile


def test_multistream_gravity_transport_is_part_of_revision_27_verification() -> None:
    module = ROOT / "A31_MCMC/src/dqg_multistream_gravity.py"
    source = module.read_text(encoding="utf-8")
    assert "def solve_periodic_self_gravity(" in source
    assert "def evolve_multistream_gravity(" in source
    assert "def build_r3_multistream_sheet(" in source
    assert "binary_collision_terms_used=False" in source
    assert "common gravitational field is recalculated from" in source.lower()
    assert "def _phase_space_sheet_folds(" in source
    assert "velocity_dispersion_stress_tensor_Piij" in source
    assert "maximum_net_force_correction" in source
    makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
    assert "tests/test_dqg_multistream_gravity.py" in makefile
    assert "tests/test_dqg_multistream_collisions.py" not in makefile

def main() -> None:
    checks = [
        ("canonical abundance", test_canonical_abundance),
        ("current inference uses one canonical abundance", test_current_inference_uses_one_canonical_abundance),
        ("single canonical abundance and R3 diagnostics", test_single_canonical_abundance_and_r3_diagnostics),
        ("A44 common rate solution and source alignment", test_a44_common_rate_solution_and_source_alignment),
        ("single current A31 configuration entry point", test_current_a31_configuration_is_the_only_model_entrypoint),
        ("A31 Cobaya model is connected to A44 K32", test_a31_cobaya_bridge_uses_the_current_a44_k32),
        ("current R3 source hashes and archive manifest", test_current_r3_script_manifest_matches_git_blobs),
        ("canonical A31 registry and common scale", test_a31_registry_and_common_scale_alignment),
        ("production source fail-closed policy", test_production_manifest_is_fail_closed_not_a_failed_chain),
        ("DQG-focused public repository landing page", test_public_repository_landing_page_is_dqg_focused),
        ("one canonical abundance in archive verifier", test_archive_verifier_reports_only_the_canonical_abundance),
        ("A31 bridge preflight is read-only", test_bridge_preflight_is_read_only),
        ("R3 source manifest", test_source_manifest),
        ("R3 Python source syntax", test_r3_source_syntax),
        ("R3 archive verifier syntax", test_archive_verifier_syntax),
        ("DQG observational validation index", test_observational_validation_index),
        ("notebook structure and code syntax", test_notebook_json_and_code_syntax),
        ("DQG Einstein-Boltzmann numerical contracts", test_dqg_einstein_boltzmann_numerical_contracts),
        ("Test 1 recorded Colab output", test_test1_record_contains_supplied_output),
        ("one active Test 7 and integrated meta-theory", test_one_active_test7_and_meta_theory),
        ("Test 7 pins the Revision 27 source commit", test_test7_notebook_pins_revision_27_source_commit),
        ("CI dependencies are fully version-pinned", test_ci_dependency_lock_is_complete_and_exact),
        ("collisionless multistream gravity transport is tested", test_multistream_gravity_transport_is_part_of_revision_27_verification),
        ("unified gauge stress-energy and Quantum Thread chapter", test_unified_gauge_stress_energy_and_quantum_thread_chapter),
        ("CTP derivation and R0-R5 closure scope", test_ctp_derivation_and_r0_r5_closure_scope),
    ]
    for name, check in checks:
        check()
        print(f"PASS: {name}")
    print(f"All {len(checks)} repository-integrity checks passed.")


if __name__ == "__main__":
    main()


def test_test7_json_serializer_converts_numpy_boolean_scalars() -> None:
    import numpy as np

    runner_path = ROOT / "A31_MCMC/colab/DQG13_A31_Test_7_Run.py"
    spec = importlib.util.spec_from_file_location("dqg_test7_runner_json_check", runner_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    assert module._json_safe(np.bool_(True)) is True
    assert module._json_safe(np.bool_(False)) is False
