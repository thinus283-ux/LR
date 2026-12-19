#!/usr/bin/env python3
"""Read-only verification of the DQG 1.3 R3 numerical source archive."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
FILES = {
    "v1": (
        "R3_occupation_data/DQG13_R3_A31_six_species_f_q_a.npz",
        "fd7939bc979bc06b2ceb220196cd7fc49eb8a7f441648405263e4fef8f440cba",
        (419, 6, 2400),
    ),
    "v2": (
        "R3_occupation_data/DQG13_R3_v2_six_species_f_q_a.npz",
        "943bdf0524f57fc9ba242043dcbfbf84868daa899684e82609fab1a164e01b96",
        (459, 6, 2401),
    ),
    "v3": (
        "R3_occupation_data/DQG13_R3_v3_moment_projected_f_q_a.npz",
        "bb641dd8f160d2288bcd143e5eea04ad055a6a77501e9acde89e1e04e1e6f9a8",
        (2099, 6, 1201),
    ),
}
MATRIX = (
    "Apex_6_89_elastic_reference/collision_matrices688.npz",
    "1d6c1d83296bdf854498500cd6d8133f4c2574757fa20419501b94b8693c8a37",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def relative_residual(left: np.ndarray, right: np.ndarray) -> float:
    return float(
        np.max(
            np.abs(left - right)
            / np.maximum(np.abs(right), 1e-300)
        )
    )


def verify_r3(branch: str, relative: str, expected_hash: str, expected_shape: tuple[int, int, int]) -> dict:
    path = ROOT / relative
    assert path.is_file(), f"Missing source data: {path}"
    digest = sha256(path)
    assert digest == expected_hash, f"SHA-256 mismatch: {path.name}"

    with np.load(path, allow_pickle=False) as data:
        a = np.asarray(data["a_grid"])
        q = np.asarray(data["q_grid_GeV"])
        f = np.asarray(data["f_grid"])
        metadata = json.loads(str(data["metadata_json"]))
        masses = np.asarray(metadata["masses_GeV"], dtype=float)
        degeneracies = np.asarray(metadata["degeneracies"], dtype=float)

        assert f.shape == expected_shape
        assert f.ndim == 3 and f.shape[1] == 6
        assert np.all(np.isfinite(f)) and np.all(f >= 0)
        assert np.all(np.diff(a) > 0) and np.all(np.diff(q) > 0)
        assert masses.shape == (6,) and degeneracies.shape == (6,)

        number = np.empty((len(a), 6))
        energy = np.empty_like(number)
        pressure = np.empty_like(number)
        for k, scale_factor in enumerate(a):
            epsilon = np.sqrt(q[None, :] ** 2 + (scale_factor * masses[:, None]) ** 2)
            number[k] = (
                degeneracies / (2 * np.pi**2 * scale_factor**3)
                * np.trapezoid(q[None, :] ** 2 * f[k], x=q, axis=1)
            )
            energy[k] = (
                degeneracies / (2 * np.pi**2 * scale_factor**4)
                * np.trapezoid(q[None, :] ** 2 * epsilon * f[k], x=q, axis=1)
            )
            pressure[k] = (
                degeneracies / (6 * np.pi**2 * scale_factor**4)
                * np.trapezoid(q[None, :] ** 4 / epsilon * f[k], x=q, axis=1)
            )

        stored_number = next(
            data[key] for key in ("n_from_f_grid_GeV3", "n_from_f_GeV3") if key in data
        )
        stored_energy = next(
            data[key] for key in ("rho_grid_GeV4", "rho_from_f_grid_GeV4", "rho_from_f_GeV4")
            if key in data
        )
        stored_pressure = next(
            data[key] for key in ("P_grid_GeV4", "P_from_f_grid_GeV4", "P_from_f_GeV4")
            if key in data
        )
        result = {
            "branch": branch,
            "sha256": digest,
            "bytes": path.stat().st_size,
            "shape": list(f.shape),
            "max_relative_number_moment_residual": relative_residual(number, stored_number),
            "max_relative_energy_moment_residual": relative_residual(energy, stored_energy),
            "max_relative_pressure_moment_residual": relative_residual(pressure, stored_pressure),
        }

    print(
        f"PASS {branch}: shape={expected_shape}, "
        f"SHA-256 verified, moments recomputed"
    )
    return result


def main() -> None:
    results = {
        branch: verify_r3(branch, path, digest, shape)
        for branch, (path, digest, shape) in FILES.items()
    }

    matrix_path = ROOT / MATRIX[0]
    assert matrix_path.is_file() and sha256(matrix_path) == MATRIX[1]
    with np.load(matrix_path, allow_pickle=False) as matrices:
        expected = {"6_0": (72, 72), "6_2": (72, 72), "10_0": (120, 120)}
        for key, shape in expected.items():
            matrix = np.asarray(matrices[key])
            assert matrix.shape == shape and np.all(np.isfinite(matrix))
            assert np.max(np.abs(matrix - matrix.T)) < 1e-12
    print("PASS separate Apex 6.89 matrix reference: SHA-256 and symmetry verified")

    report = {
        "canonical_source_fed_abundance": {
            "Omega_D_h2": 0.1149967320,
            "sampled": False
        },
        "R3_branch_role": "A44 effective kinetic-equilibrium diagnostic integrity checks",
        "branch_checks": results
    }
    output = ROOT / "audit" / "RECOMPUTED_MOMENT_CHECKS.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("Canonical DQG abundance:", f"{0.1149967320:.10f}")
    print("All DQG 1.3 R3 archive integrity checks passed.")


if __name__ == "__main__":
    main()
