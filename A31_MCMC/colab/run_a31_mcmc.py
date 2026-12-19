#!/usr/bin/env python3
"""Preflight and four-chain runner for DQG 1.3 A31 in Google Colab."""
from __future__ import annotations
import argparse, math, os, shutil, subprocess, sys
from pathlib import Path
import yaml

CANONICAL_OMEGA_D_H2 = 0.1149967320

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--repo-root", default="/content/LR/A31_MCMC")
    p.add_argument("--run-dir", required=True)
    p.add_argument("--packages-path", default="/content/packages")
    p.add_argument("--chains", type=int, default=4)
    p.add_argument("--execute", action="store_true")
    return p.parse_args()

def make_config(repo_root: Path, run_dir: Path, packages_path: Path) -> Path:
    src = repo_root / "config" / "dqg13_a31_fixed_density.yaml"
    info = yaml.safe_load(src.read_text(encoding="utf-8"))
    omega = float(info["params"]["omega_D_kin"]["value"])
    if not math.isclose(omega, CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14):
        raise RuntimeError(f"Unexpected DQG abundance in YAML: {omega:.12f}")
    info["packages_path"] = str(packages_path)
    info["output"] = str(run_dir / "dqg13_a31_fixed_density")
    info["force"] = False
    info["stop_at_error"] = True
    info["sampler"]["mcmc"]["Rminus1_stop"] = 0.03
    info["sampler"]["mcmc"]["max_samples"] = 40000
    run_dir.mkdir(parents=True, exist_ok=False)
    generated = run_dir / "dqg13_a31_fixed_density.runtime.yaml"
    generated.write_text(yaml.safe_dump(info, sort_keys=False, allow_unicode=True), encoding="utf-8")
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
            raise RuntimeError("omega_D_kin must remain fixed, not sampled")
        print("A31 likelihood preflight posterior:", logpost)
        print("Fixed Omega_D h^2:", f"{CANONICAL_OMEGA_D_H2:.10f}")
        print("MCMC sampled parameters:", ", ".join(sampled_keys))
        print("Derived values:", dict(zip(model.output_params, result.derived)))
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
            "A31 MCMC is held until the complete Drive source archive is committed. "
            "Run colab/A31_DRIVE_TO_GITHUB_SYNC.ipynb first."
        )
    archive_state = yaml.safe_load(archive_manifest.read_text(encoding="utf-8"))
    if not archive_state.get("production_integration_complete", False):
        raise RuntimeError(
            "The A31 source archive is present, but the physical six-species amplitudes, "
            "phase-space inputs, collision/transport source and cosmology implementation "
            "have not yet been connected to the production Cobaya/CAMB theory. "
            "Do not run MCMC with the current six-state moment bridge."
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
    run_preflight(config, source_dir)
    print("A31 likelihood preflight PASSED")
    if a.execute:
        run_mpi(config, a.chains, source_dir)
        print("Four-chain Cobaya execution returned.")

if __name__ == "__main__":
    main()
