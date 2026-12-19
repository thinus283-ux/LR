"""Independent Test 7 controls for GR/CLASS and the canonical R27 matrix archive.

These controls deliberately separate:
  * the GR Einstein--Boltzmann engine (CLASS) from DQG's collisional closure;
  * a propagation test on the actual R27 matrices from the physical metric-source
    projection that is required for the complete coupled DQG hierarchy.

Passing either control is not labelled as a full DQG Einstein--Boltzmann pass.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

CANONICAL_OMEGA_D_H2 = 0.1149967320
EXPECTED_R27_MATRIX_SHA256 = (
    "749f30a8ad8d4f46a56558f00af06d11734f324518bb75485bc4fe4b122e9a93"
)


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def run_r27_matrix_archive_smoke(
    matrix_path: str | Path,
    velocity_km_s: np.ndarray,
    expected_sha256: str = EXPECTED_R27_MATRIX_SHA256,
    output_json: str | Path | None = None,
) -> dict:
    """Load the original R27 matrices and integrate all four matrix branches.

    The initial condition contains one exact archived collision invariant plus
    one most-damped eigenmode. With zero streaming and a constant unit
    Gamma/H, the expected norm is analytic. This exercises the real archive
    through the production BDF propagator without inventing a cosmological
    metric source or claiming a full Einstein--Boltzmann solution.
    """
    from dqg_collisional_kinetics import (
        A31CollisionalModeEvolution,
        CollisionMatrixArchive,
    )

    path = Path(matrix_path)
    if not path.is_file():
        raise FileNotFoundError(f"Canonical R27 collision matrix archive not found: {path}")
    digest = _sha256(path)
    if expected_sha256 and digest.lower() != expected_sha256.lower():
        raise ValueError(
            "Canonical R27 collision matrix SHA-256 mismatch: "
            f"expected {expected_sha256}, found {digest}"
        )

    velocity = np.asarray(velocity_km_s, dtype=float).reshape(-1)
    archive = CollisionMatrixArchive.load(
        path, velocity, expected_sha256=expected_sha256
    )
    # Use an actual stored node, not an interpolated or extrapolated velocity.
    node_index = min(4, velocity.size - 1)
    selected_velocity = float(velocity[node_index])
    a = np.geomspace(1.0e-6, 1.0e-2, 48)
    gamma = np.ones_like(a)
    k_over_aH = np.zeros_like(a)
    records = []

    for resolution, dimension in ((6, 72), (10, 120)):
        for variant in (0, 1):
            collision, _, invariant_basis = archive.matrices(
                variant, selected_velocity, resolution
            )
            eigenvalues, eigenvectors = np.linalg.eigh(collision)
            damped_index = int(np.argmin(eigenvalues))
            damping_eigenvalue = float(eigenvalues[damped_index])
            if not np.isfinite(damping_eigenvalue) or damping_eigenvalue >= -1.0e-12:
                raise FloatingPointError(
                    f"R27 N{resolution} variant {variant} has no damped direction"
                )

            invariant = invariant_basis[:, 0]
            invariant_norm = float(np.linalg.norm(invariant))
            if invariant_norm <= 0 or not np.isfinite(invariant_norm):
                raise FloatingPointError(
                    f"R27 N{resolution} has a degenerate first invariant direction"
                )
            invariant = invariant / invariant_norm
            damped = eigenvectors[:, damped_index]
            # A symmetric collision operator's nonzero eigenspace is
            # orthogonal to its null/invariant subspace.
            overlap = float(
                np.linalg.norm(invariant_basis.T @ damped)
                / max(np.linalg.norm(invariant_basis, "fro"), 1.0e-300)
            )
            if overlap > 2.0e-7:
                raise ArithmeticError(
                    f"R27 N{resolution} damped eigenmode is not orthogonal "
                    f"to the ten-dimensional invariant subspace ({overlap:.3e})"
                )

            initial = invariant + damped
            result = A31CollisionalModeEvolution(
                archive, variant_index=variant, resolution=resolution
            ).evolve(
                a_grid=a,
                k_over_aH=k_over_aH,
                gamma_over_H=gamma,
                effective_velocity_km_s=np.full_like(a, selected_velocity),
                initial_state=initial,
                metric_source=None,
                rtol=1.0e-9,
                atol=1.0e-12,
                max_step=0.025,
            )

            delta_ln_a = float(np.log(a[-1] / a[0]))
            expected_norm = float(
                np.sqrt(
                    (1.0 + np.exp(2.0 * damping_eigenvalue * delta_ln_a))
                    / 2.0
                )
            )
            observed_norm = float(result.final_norm / result.initial_norm)
            norm_relative_error = abs(observed_norm - expected_norm) / max(
                expected_norm, 1.0e-300
            )
            invariant_residual = float(
                np.linalg.norm(invariant_basis.T @ collision)
                / max(
                    np.linalg.norm(invariant_basis, "fro")
                    * np.linalg.norm(collision, "fro"),
                    1.0e-300,
                )
            )
            passed = bool(
                result.solver_message.lower().startswith("the solver successfully reached")
                and np.all(np.isfinite(result.state))
                and result.max_invariant_drift < 2.0e-6
                and result.max_collision_invariant_residual < 2.0e-7
                and result.maximum_collision_entropy_production <= 1.0e-10
                and norm_relative_error < 2.0e-6
                and invariant_residual < 2.0e-8
            )
            records.append(
                {
                    "resolution": resolution,
                    "dimension": dimension,
                    "variant_index": variant,
                    "variant": (
                        "R26_2021_Yukawa" if variant == 0 else "R26_2024_Yukawa"
                    ),
                    "velocity_km_s": selected_velocity,
                    "damping_eigenvalue": damping_eigenvalue,
                    "invariant_overlap": overlap,
                    "matrix_invariant_residual": invariant_residual,
                    "integrated_invariant_drift": result.max_invariant_drift,
                    "collision_entropy_production_max": (
                        result.maximum_collision_entropy_production
                    ),
                    "analytic_norm_relative_error": norm_relative_error,
                    "passed": passed,
                }
            )

    report = {
        "status": (
            "PASS_R27_ARCHIVE_COLLISION_PROPAGATOR_CONTROL"
            if all(item["passed"] for item in records)
            else "FAIL_R27_ARCHIVE_COLLISION_PROPAGATOR_CONTROL"
        ),
        "source_sha256": digest,
        "source_path": str(path.resolve()),
        "velocity_nodes_km_s": velocity.tolist(),
        "selected_measured_velocity_km_s": selected_velocity,
        "branches_executed": len(records),
        "branches_passed": sum(bool(item["passed"]) for item in records),
        "branches": records,
        "scope": (
            "Actual archived R27 matrix propagation with analytic damping and "
            "ten-invariant conservation checks; not a cosmological mode or "
            "metric-source calculation."
        ),
    }
    if output_json is not None:
        out = Path(output_json)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
    if report["status"] != "PASS_R27_ARCHIVE_COLLISION_PROPAGATOR_CONTROL":
        raise RuntimeError(
            "The original R27 matrix archive failed the integrated propagator "
            "control. Inspect the per-branch report."
        )
    return report


def run_gr_einstein_boltzmann_control(
    output_directory: str | Path,
    lmax: int = 1200,
    p_k_max_mpc_inv: float = 2.0,
) -> dict:
    """Run a standalone flat-GR CLASS reference with the canonical density.

    In this control only, Omega_D h^2 is represented by CDM. The purpose is to
    test the GR Einstein--Boltzmann engine independently of DQG's collisional
    perturbation closure. Its output must not be used as DQG's predicted CMB.
    """
    from importlib.metadata import PackageNotFoundError, version

    try:
        from classy import Class
    except Exception as exc:
        raise RuntimeError(
            "CLASS Python interface is unavailable for the independent GR control"
        ) from exc

    out = Path(output_directory)
    out.mkdir(parents=True, exist_ok=True)
    lmax = int(lmax)
    p_k_max_mpc_inv = float(p_k_max_mpc_inv)
    if lmax < 100 or lmax > 2500:
        raise ValueError("GR control lmax must be in [100, 2500]")
    if not np.isfinite(p_k_max_mpc_inv) or p_k_max_mpc_inv <= 0:
        raise ValueError("GR control P(k) maximum must be finite and positive")

    try:
        class_version = version("classy")
    except PackageNotFoundError:
        class_version = "version-unavailable"

    parameters = {
        "output": "tCl,pCl,lCl,mPk",
        "lensing": "yes",
        "l_max_scalars": lmax,
        "P_k_max_1/Mpc": p_k_max_mpc_inv,
        "z_pk": "0,1,10",
        "H0": 67.4,
        "omega_b": 0.02237,
        "omega_cdm": CANONICAL_OMEGA_D_H2,
        "T_cmb": 2.7255,
        "N_ur": 3.044,
        "Omega_k": 0.0,
        "A_s": 2.10e-9,
        "n_s": 0.965,
        "tau_reio": 0.0544,
        "YHe": "BBN",
        "non linear": "none",
        "root": str((out / "dqg13_gr_reference").resolve()),
        "write_parameters": "yes",
    }

    cosmo = Class()
    try:
        cosmo.set(parameters)
        cosmo.compute()
        spectra = cosmo.lensed_cl(lmax)
        ell = np.asarray(spectra["ell"], dtype=int)
        fields = {
            key: np.asarray(spectra[key], dtype=float)
            for key in ("tt", "ee", "te", "pp")
        }
        k = np.geomspace(1.0e-4, p_k_max_mpc_inv, 192)
        pk = np.asarray([cosmo.pk_lin(float(value), 0.0) for value in k])
        background = cosmo.get_background()
        z = np.asarray(background["z"], dtype=float)
        H = np.asarray(background["H [1/Mpc]"], dtype=float)
        h = float(cosmo.h())
        omega_m = float(cosmo.Omega_m())
        sigma8 = float(cosmo.sigma8())
        h0_recovered = float(cosmo.Hubble(0.0)) * 299792.458
        checks = {
            "spectra_finite": all(
                value.ndim == 1
                and value.shape == ell.shape
                and np.all(np.isfinite(value))
                for value in fields.values()
            ),
            "matter_power_finite_positive": bool(
                pk.shape == k.shape and np.all(np.isfinite(pk)) and np.all(pk > 0)
            ),
            "background_finite": bool(
                z.ndim == 1
                and H.shape == z.shape
                and np.all(np.isfinite(z))
                and np.all(np.isfinite(H))
                and np.all(H > 0)
            ),
            "reference_parameters_recovered": bool(
                np.isclose(h, 0.674, rtol=2.0e-5)
                and np.isclose(h0_recovered, 67.4, rtol=2.0e-4)
                and 0.0 < omega_m < 1.0
                and np.isfinite(sigma8)
                and sigma8 > 0.0
            ),
        }
        if not all(checks.values()):
            raise ArithmeticError(f"GR Einstein--Boltzmann control checks failed: {checks}")

        output_npz = out / "DQG13_A31_GR_EINSTEIN_BOLTZMANN_CONTROL.npz"
        np.savez_compressed(
            output_npz,
            ell=ell,
            cl_tt=fields["tt"],
            cl_ee=fields["ee"],
            cl_te=fields["te"],
            cl_pp=fields["pp"],
            pk_k_Mpc_inv=k,
            pk_linear_Mpc3=pk,
            background_z=z,
            background_H_Mpc_inv=H,
            canonical_Omega_D_h2=np.asarray(CANONICAL_OMEGA_D_H2),
            reference_omega_cdm_h2=np.asarray(CANONICAL_OMEGA_D_H2),
            class_version=np.asarray(class_version),
        )
        report = {
            "status": "PASS_GR_EINSTEIN_BOLTZMANN_CONTROL",
            "class_version": class_version,
            "canonical_Omega_D_h2": CANONICAL_OMEGA_D_H2,
            "reference_omega_cdm_h2": CANONICAL_OMEGA_D_H2,
            "reference_interpretation": (
                "Flat-GR control only: the canonical DQG dark density is represented "
                "as CDM to test CLASS/Einstein-Boltzmann execution. These spectra are "
                "not the DQG interacting-dark-sector prediction."
            ),
            "lmax": lmax,
            "p_k_max_Mpc_inv": p_k_max_mpc_inv,
            "omega_m": omega_m,
            "sigma8": sigma8,
            "H0_km_s_Mpc": h0_recovered,
            "checks": checks,
            "output_npz": str(output_npz.resolve()),
        }
    finally:
        cosmo.struct_cleanup()
        cosmo.empty()

    (out / "DQG13_A31_GR_EINSTEIN_BOLTZMANN_CONTROL.json").write_text(
        json.dumps(report, indent=2, allow_nan=False), encoding="utf-8"
    )
    return report
