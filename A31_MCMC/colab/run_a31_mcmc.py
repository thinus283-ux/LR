#!/usr/bin/env python3
"""Preflight and four-chain runner for DQG 1.3 A31 in Google Colab."""
from __future__ import annotations
import argparse, hashlib, json, math, os, shutil, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
import yaml

CANONICAL_OMEGA_D_H2 = 0.1149967320
A44_K32_GEV_MINUS5 = 2266.914804704392
A44_RELATIVE_ABUNDANCE_RESIDUAL = -9.752845637517273e-8

def write_run_manifest(run_dir: Path, status: str, **updates) -> None:
    path = run_dir / "run_manifest.json"
    payload = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    payload.update(updates)
    payload["status"] = status
    payload["updated_at_utc"] = datetime.now(timezone.utc).isoformat()
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--repo-root", default="/content/LR/A31_MCMC")
    p.add_argument("--run-dir", required=True)
    p.add_argument("--packages-path", default="/content/packages")
    p.add_argument("--chains", type=int, default=4)
    p.add_argument("--execute", action="store_true")
    return p.parse_args()

def make_config(repo_root: Path, run_dir: Path, packages_path: Path) -> Path:
    src = repo_root / "config" / "dqg13_a31_current_abundance.yaml"
    info = yaml.safe_load(src.read_text(encoding="utf-8"))
    omega = float(info["params"]["omega_D_kin"]["value"])
    if not math.isclose(omega, CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14):
        raise RuntimeError(
            f"Unexpected DQG 1.3 abundance in YAML: {omega:.12f}; "
            f"expected {CANONICAL_OMEGA_D_H2:.10f}"
        )
    if info["params"].get("omch2", {}).get("derived") is not True:
        raise RuntimeError("CAMB omch2 must be derived from the canonical DQG abundance.")
    theory_config = info["theory"]["dqg_six_species.DQGGlueballSixSpecies"]
    configured_k32 = float(theory_config["K32_GeV_minus5"])
    if not math.isclose(configured_k32, A44_K32_GEV_MINUS5, rel_tol=0.0, abs_tol=1e-9):
        raise RuntimeError("The A31 model K32 input does not match the current A44 common rate.")
    if "omega_D_kin" in info.get("sampler", {}).get("mcmc", {}).get("params", {}):
        raise RuntimeError("omega_D_kin is the canonical DQG abundance and must not be sampled.")
    info["packages_path"] = str(packages_path)
    info["output"] = str(run_dir / "dqg13_a31_canonical_abundance")
    info["force"] = False
    info["stop_at_error"] = True
    info["sampler"]["mcmc"]["Rminus1_stop"] = 0.03
    info["sampler"]["mcmc"]["max_samples"] = 40000
    run_dir.mkdir(parents=True, exist_ok=False)
    generated = run_dir / "dqg13_a31_canonical_abundance.runtime.yaml"
    generated.write_text(yaml.safe_dump(info, sort_keys=False, allow_unicode=True), encoding="utf-8")

    archive_manifest = repo_root / "source_archive" / "SOURCE_ARCHIVE_MANIFEST.json"
    run_record = {
        "theory": "Dark Quantum Gravity 1.3",
        "run_scope": "A31 six-state Cobaya/CAMB inference with the canonical A44 abundance",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "canonical_abundance": {
            "parameter": "omega_D_kin",
            "symbol": "Omega_D h^2",
            "value": CANONICAL_OMEGA_D_H2,
            "sampled": False,
        },
        "A44_rate_input": {
            "parameter": "K32_GeV_minus5",
            "value": A44_K32_GEV_MINUS5,
            "source": "source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json",
            "relative_abundance_residual": A44_RELATIVE_ABUNDANCE_RESIDUAL,
            "branch_fraction_sum": 1.0,
        },
        "CAMB_input": {
            "parameter": "omch2",
            "source": "derived from omega_D_kin",
            "expected_value": CANONICAL_OMEGA_D_H2,
        },
        "chain_count": 4,
        "accepted_chain_policy": "Do not resume, overwrite or mix either preserved accepted chain; retain each result with its linked abundance.",
        "source_config": str(src.relative_to(repo_root)),
        "A44_rate_record": "source_archive/R3_execution/A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json",
        "K32_GeV_minus5": A44_K32_GEV_MINUS5,
        "source_config_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
        "runtime_config": generated.name,
        "runtime_config_sha256": hashlib.sha256(generated.read_bytes()).hexdigest(),
        "source_archive_manifest_sha256": (
            hashlib.sha256(archive_manifest.read_bytes()).hexdigest()
            if archive_manifest.is_file() else None
        ),
        "status": "configuration_prepared",
    }
    (run_dir / "run_manifest.json").write_text(
        json.dumps(run_record, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return generated

def run_preflight(config_path: Path, source_dir: Path) -> None:
    sys.path.insert(0, str(source_dir))
    import dqg_six_species
    from cobaya.model import get_model
    print("Loaded theory module:", dqg_six_species.__file__)
    info = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    model = get_model(info)
    try:
        sampled_keys = list(model.parameterization.sampled_params())
        test_point = dict(zip(sampled_keys, model.prior.reference()))
        test_point.update({
            "ombh2": 0.02237,
            "cosmomc_theta": 0.0104092,
            "tau": 0.0544,
            "logA": 3.044,
            "ns": 0.9649,
        })
        if "A_planck" in sampled_keys:
            test_point["A_planck"] = 1.0
        result = model.logposterior(test_point)
        logpost = float(result.logpost)
        if not math.isfinite(logpost):
            raise RuntimeError(f"Preflight posterior is not finite: {logpost}")
        if "omega_D_kin" in sampled_keys:
            raise RuntimeError("omega_D_kin is the canonical abundance and is not sampled")
        derived = dict(zip(model.output_params, result.derived))
        if "omch2" not in derived:
            raise RuntimeError("The Cobaya bridge did not return the derived CAMB omch2 input.")
        camb_omch2 = float(derived["omch2"])
        if not math.isclose(
            camb_omch2, CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-12
        ):
            raise RuntimeError(
                f"CAMB omch2={camb_omch2:.12f} does not match the canonical "
                f"abundance {CANONICAL_OMEGA_D_H2:.10f}"
            )
        if "K32_A44" not in derived or "A44_relative_abundance_residual" not in derived:
            raise RuntimeError("The A31 Cobaya bridge did not export the current A44 rate link.")
        camb_k32 = float(derived["K32_A44"])
        abundance_residual = float(derived["A44_relative_abundance_residual"])
        if not math.isclose(camb_k32, A44_K32_GEV_MINUS5, rel_tol=0.0, abs_tol=1e-9):
            raise RuntimeError("The derived Cobaya K32 does not match the current A44 common rate.")
        if not math.isclose(
            abundance_residual, A44_RELATIVE_ABUNDANCE_RESIDUAL,
            rel_tol=0.0, abs_tol=1e-14
        ):
            raise RuntimeError("The derived A44 abundance residual does not match the archived solution.")
        print("A31 likelihood preflight posterior:", logpost)
        print("Canonical Omega_D h^2:", f"{CANONICAL_OMEGA_D_H2:.10f}")
        print("A44 common K32 [GeV^-5]:", f"{camb_k32:.12f}")
        print("A44 abundance consistency residual:", f"{abundance_residual:.12e}")
        print("CAMB omch2:", f"{camb_omch2:.10f}")
        print("MCMC sampled parameters:", ", ".join(sampled_keys))
        print("Derived values:", derived)
    finally:
        model.close()

def run_mpi(config_path: Path, chains: int, source_dir: Path) -> None:
    mpirun = shutil.which("mpirun")
    cobaya_run = shutil.which("cobaya-run")
    if not mpirun:
        raise RuntimeError("mpirun not found; run the OpenMPI setup cell first")
    if not cobaya_run:
        raise RuntimeError("cobaya-run not found after installing Cobaya")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(source_dir) + os.pathsep + env.get("PYTHONPATH", "")
    env["OMPI_ALLOW_RUN_AS_ROOT"] = "1"
    env["OMPI_ALLOW_RUN_AS_ROOT_CONFIRM"] = "1"
    cmd = [mpirun, "--allow-run-as-root", "--oversubscribe", "-np",
           str(chains), cobaya_run, str(config_path)]
    print("Launching:", " ".join(cmd))
    subprocess.run(cmd, check=True, env=env)

def main():
    a = parse_args()
    repo_root = Path(a.repo_root).resolve()
    archive_manifest = repo_root / "source_archive" / "SOURCE_ARCHIVE_MANIFEST.json"
    if not archive_manifest.is_file():
        raise RuntimeError(
            "A31 MCMC is held until the physical source archive and source manifest are present."
        )
    archive_state = yaml.safe_load(archive_manifest.read_text(encoding="utf-8"))
    if not archive_state.get("production_integration_complete", False):
        raise RuntimeError(
            "The A31 source archive is present, but the physical configuration-resolved amplitudes, "
            "phase-space inputs, collision/transport source and cosmology implementation "
            "have not yet been connected to the production Cobaya/CAMB theory. "
            "The current canonical-abundance configuration is ready, but production MCMC "
            "must wait for that physical source-fed integration."
        )
    source_dir = repo_root / "src"
    run_dir = Path(a.run_dir).resolve()
    packages_path = Path(a.packages_path).resolve()
    if not (source_dir / "dqg_six_species.py").is_file():
        raise FileNotFoundError(source_dir / "dqg_six_species.py")
    if a.chains != 4:
        raise ValueError("The production A31 run is configured for four chains")
    config = make_config(repo_root, run_dir, packages_path)
    print("Runtime YAML:", config)
    print("New run directory:", run_dir)
    print("Canonical Omega_D h^2:", f"{CANONICAL_OMEGA_D_H2:.10f}")
    print("Run manifest:", run_dir / "run_manifest.json")
    try:
        run_preflight(config, source_dir)
        write_run_manifest(run_dir, "preflight_passed")
        print("A31 likelihood preflight PASSED")
        if a.execute:
            write_run_manifest(run_dir, "running")
            run_mpi(config, a.chains, source_dir)
            write_run_manifest(run_dir, "completed")
            print("Four-chain Cobaya execution returned.")
        else:
            print("Preflight passed. No MCMC chain was started.")
    except Exception as exc:
        write_run_manifest(run_dir, "execution_error", error=str(exc))
        raise

if __name__ == "__main__":
    main()
