"""Portable replay of the DQG R27 21-pair effective Yukawa transport source.

Recovered from the supplied canonical A31 transport-test PDF and run with the
recorded numerical parameters. This is an effective central-potential
calculation, not a first-principles spin-resolved SU(2) lattice amplitude.
"""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import spherical_jn, spherical_yn, eval_legendre
from numpy.polynomial.legendre import leggauss

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "generated"
OUT.mkdir(parents=True, exist_ok=True)

SPECIES = [
    "G0++_ground", "G0++_excited", "T2++_ground",
    "P0-+_ground", "U2-+_ground", "T2++_excited"
]
MASS = np.array([
    0.5473494001681721, 0.8868189431114144,
    0.7743379904882146, 0.8710397626584299,
    1.0158028936927563, 1.0451898097459165
], dtype=np.float64)
GDEG = np.array([1, 1, 5, 1, 5, 5], dtype=np.int64)
M0 = float(MASS[0])
PAIRS = [(i, j) for i in range(6) for j in range(i, 6)]
YUKAWA_VARIANTS = {
    "R26_2021_Yukawa": -231.0,
    "R26_2024_Yukawa": -17.6,
}
VELOCITIES_KMS = np.array(
    [1., 3., 10., 30., 100., 300., 1000., 3000., 10000., 17500.],
    dtype=np.float64,
)
C_KMS = 299792.458
GEV2_TO_CM2 = 0.3893793721e-27
GEV_TO_GRAM = 1.7826619216279e-24
R_MAX = 45.0
X_MIN = 1.0e-6
RTOL = 1.0e-9
MAX_STEP = 0.08
N_ANGLE = 601
L_MAX_LIMIT = 12

def reduced_mass(mi, mj):
    return mi * mj / (mi + mj)

def dimensionless_momentum(mi, mj, velocity_kms):
    mu = reduced_mass(mi, mj)
    return mu * (velocity_kms / C_KMS) / M0

def yukawa_potential(x, alpha_eff):
    return -alpha_eff * np.exp(-x) / x

def calculate_phase_shift(mi, mj, velocity_kms, ell, Y, r_max=R_MAX, rtol=RTOL):
    mu = reduced_mass(mi, mj)
    q = dimensionless_momentum(mi, mj, velocity_kms)
    eta = 2.0 * mu / M0
    alpha_eff = -Y / (4.0 * np.pi)
    if q <= 0:
        raise ValueError("Relative momentum must be positive.")
    c = -eta * alpha_eff / (2.0 * (ell + 1.0))
    u0 = X_MIN ** (ell + 1) * (1.0 + c * X_MIN)
    du0 = (
        (ell + 1.0) * X_MIN**ell
        + c * (ell + 2.0) * X_MIN ** (ell + 1)
    )

    def radial_rhs(x, y):
        U = yukawa_potential(x, alpha_eff)
        centrifugal = ell * (ell + 1.0) / x**2
        second_derivative = (centrifugal + eta * U - q**2) * y[0]
        return [y[1], second_derivative]

    solution = solve_ivp(
        radial_rhs, (X_MIN, r_max), [u0, du0],
        method="DOP853", rtol=rtol, atol=rtol * 0.01,
        max_step=MAX_STEP,
    )
    if not solution.success:
        raise RuntimeError(f"Radial integration failed: {solution.message}")
    u, du = solution.y[:, -1]
    z = q * r_max
    j = spherical_jn(ell, z)
    n = spherical_yn(ell, z)
    jp = spherical_jn(ell, z, derivative=True)
    np_ = spherical_yn(ell, z, derivative=True)
    j_hat, n_hat = z * j, z * n
    dj_hat = q * (j + z * jp)
    dn_hat = q * (n + z * np_)
    numerator = du * j_hat - u * dj_hat
    denominator = du * n_hat - u * dn_hat
    delta = np.arctan2(numerator, denominator)
    if not np.isfinite(delta):
        raise FloatingPointError("Non-finite partial-wave phase shift.")
    return float(delta), float(q), float(mu)

def calculate_transport_cross_sections(
    mi, mj, i, j, velocity_kms, Y,
    r_max=R_MAX, rtol=RTOL
):
    mu_red = reduced_mass(mi, mj)
    q = dimensionless_momentum(mi, mj, velocity_kms)
    k_phys = mu_red * (velocity_kms / C_KMS)
    if k_phys <= 0:
        raise ValueError("Physical momentum must be positive.")
    lmax = min(L_MAX_LIMIT, max(0, int(q * r_max) + 6))
    identical = (i == j)
    allowed_l = (
        [ell for ell in range(lmax + 1) if ell % 2 == 0]
        if identical else list(range(lmax + 1))
    )
    mu_angle, weights = leggauss(N_ANGLE)
    amplitude_forward = np.zeros(N_ANGLE, dtype=np.complex128)
    amplitude_backward = np.zeros(N_ANGLE, dtype=np.complex128)
    for ell in allowed_l:
        delta, _, _ = calculate_phase_shift(
            mi, mj, velocity_kms, ell, Y,
            r_max=r_max, rtol=rtol,
        )
        coefficient = (
            (2.0 * ell + 1.0) * np.exp(1j * delta) * np.sin(delta)
        )
        amplitude_forward += coefficient * eval_legendre(ell, mu_angle)
        amplitude_backward += coefficient * eval_legendre(ell, -mu_angle)
    amplitude_forward /= k_phys
    amplitude_backward /= k_phys
    if identical:
        amplitude = amplitude_forward + amplitude_backward
        d_sigma_d_omega = 0.5 * np.abs(amplitude) ** 2
        transfer_weight = 1.0 - np.abs(mu_angle)
    else:
        d_sigma_d_omega = np.abs(amplitude_forward) ** 2
        transfer_weight = 1.0 - mu_angle
    sigma_total = 2.0 * np.pi * np.sum(weights * d_sigma_d_omega)
    sigma_T = 2.0 * np.pi * np.sum(weights * transfer_weight * d_sigma_d_omega)
    sigma_V = 2.0 * np.pi * np.sum(
        weights * (1.0 - mu_angle**2) * d_sigma_d_omega
    )
    if min(sigma_total, sigma_T, sigma_V) < 0:
        raise ValueError("Negative integrated cross-section.")
    mean_mass = 0.5 * (mi + mj)
    sigma_total_cm2 = sigma_total * GEV2_TO_CM2
    sigma_T_cm2 = sigma_T * GEV2_TO_CM2
    sigma_V_cm2 = sigma_V * GEV2_TO_CM2
    mean_mass_g = mean_mass * GEV_TO_GRAM
    mi_g = mi * GEV_TO_GRAM
    return {
        "sigma_total_GeV2": float(sigma_total),
        "sigma_T_GeV2": float(sigma_T),
        "sigma_V_GeV2": float(sigma_V),
        "sigma_total_cm2": float(sigma_total_cm2),
        "sigma_T_cm2": float(sigma_T_cm2),
        "sigma_V_cm2": float(sigma_V_cm2),
        "sigma_T_over_mean_mass_cm2_g": float(sigma_T_cm2 / mean_mass_g),
        "sigma_V_over_mean_mass_cm2_g": float(sigma_V_cm2 / mean_mass_g),
        "sigma_T_over_mi_cm2_g": float(sigma_T_cm2 / mi_g),
        "sigma_V_over_mi_cm2_g": float(sigma_V_cm2 / mi_g),
        "reduced_mass_GeV": float(mu_red),
        "l_max": int(max(allowed_l)),
        "partial_waves": allowed_l,
    }

def main():
    all_rows = []
    shape = (len(YUKAWA_VARIANTS), len(VELOCITIES_KMS), len(PAIRS))
    sigma_T_table = np.zeros(shape)
    sigma_V_table = np.zeros(shape)
    sigma_total_table = np.zeros(shape)
    variant_names = list(YUKAWA_VARIANTS)
    for iv, (variant, Y) in enumerate(YUKAWA_VARIANTS.items()):
        alpha_eff = -Y / (4.0 * np.pi)
        for ivelo, velocity in enumerate(VELOCITIES_KMS):
            for ipair, (i, j) in enumerate(PAIRS):
                mi, mj = MASS[i], MASS[j]
                result = calculate_transport_cross_sections(
                    mi, mj, i, j, velocity, Y
                )
                sigma_T_table[iv, ivelo, ipair] = result["sigma_T_over_mean_mass_cm2_g"]
                sigma_V_table[iv, ivelo, ipair] = result["sigma_V_over_mean_mass_cm2_g"]
                sigma_total_table[iv, ivelo, ipair] = result["sigma_total_GeV2"]
                all_rows.append({
                    "potential_variant": variant,
                    "Y_coefficient": Y,
                    "alpha_eff": alpha_eff,
                    "m_phi_GeV": M0,
                    "velocity_km_s": float(velocity),
                    "i": i, "j": j,
                    "species_i": SPECIES[i], "species_j": SPECIES[j],
                    "g_i": int(GDEG[i]), "g_j": int(GDEG[j]),
                    "mass_i_GeV": float(mi), "mass_j_GeV": float(mj),
                    "reduced_mass_GeV": result["reduced_mass_GeV"],
                    "l_max": result["l_max"],
                    "sigma_total_GeV2": result["sigma_total_GeV2"],
                    "sigma_T_GeV2": result["sigma_T_GeV2"],
                    "sigma_V_GeV2": result["sigma_V_GeV2"],
                    "sigma_T_over_mean_mass_cm2_g": result["sigma_T_over_mean_mass_cm2_g"],
                    "sigma_V_over_mean_mass_cm2_g": result["sigma_V_over_mean_mass_cm2_g"],
                    "closure": "R26 Yukawa effective-potential closure",
                })
            print(f"{variant}: {velocity:8.1f} km/s complete")

    reference_values = {
        "R26_2021_Yukawa": 0.3640046018,
        "R26_2024_Yukawa": 1.6856944156,
    }
    scalar_checks = []
    for iv, variant in enumerate(variant_names):
        row = all_rows[iv * len(VELOCITIES_KMS) * len(PAIRS)]
        sigma_total_cm2 = row["sigma_total_GeV2"] * GEV2_TO_CM2
        calculated = sigma_total_cm2 / (M0 * GEV_TO_GRAM)
        expected = reference_values[variant]
        relative_error = abs(calculated / expected - 1.0)
        if relative_error >= 5.0e-5:
            raise ArithmeticError(f"{variant} scalar reference reproduction failed")
        scalar_checks.append({
            "variant": variant, "calculated": calculated,
            "reference": expected, "relative_error": relative_error,
        })

    convergence_results = []
    for variant, Y in YUKAWA_VARIANTS.items():
        for velocity in [1.0, 1000.0, 17500.0]:
            base = calculate_transport_cross_sections(
                MASS[0], MASS[0], 0, 0, velocity, Y,
                r_max=45.0, rtol=1.0e-9,
            )
            refined = calculate_transport_cross_sections(
                MASS[0], MASS[0], 0, 0, velocity, Y,
                r_max=50.0, rtol=2.0e-10,
            )
            residual_T = abs(refined["sigma_T_GeV2"] / base["sigma_T_GeV2"] - 1.0)
            residual_V = abs(refined["sigma_V_GeV2"] / base["sigma_V_GeV2"] - 1.0)
            convergence_results.append({
                "potential": variant, "velocity_km_s": velocity,
                "sigma_T_refinement_residual": residual_T,
                "sigma_V_refinement_residual": residual_V,
            })

    csv_path = OUT / "DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(all_rows[0].keys()))
        writer.writeheader()
        writer.writerows(all_rows)

    npz_path = OUT / "DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.npz"
    np.savez_compressed(
        npz_path,
        velocity_km_s=VELOCITIES_KMS,
        pair_i=np.array([p[0] for p in PAIRS], dtype=np.int64),
        pair_j=np.array([p[1] for p in PAIRS], dtype=np.int64),
        pair_labels=np.array([f"{i}-{j}" for i, j in PAIRS]),
        species_names=np.array(SPECIES),
        masses_GeV=MASS,
        degeneracy=GDEG,
        potential_variants=np.array(variant_names),
        Y_coefficients=np.array([YUKAWA_VARIANTS[v] for v in variant_names]),
        sigma_T_over_mean_mass_cm2_g=sigma_T_table,
        sigma_V_over_mean_mass_cm2_g=sigma_V_table,
        sigma_total_GeV2=sigma_total_table,
        closure=np.array("R26_Yukawa_effective_potential"),
    )
    summary = {
        "edition": "DQG 1.3 Revision 27",
        "test": "A31 21-pair Yukawa effective-potential transport",
        "species_count": len(SPECIES), "pair_count": len(PAIRS),
        "pair_order": [[int(i), int(j)] for i, j in PAIRS],
        "species": SPECIES, "masses_GeV": MASS.tolist(),
        "degeneracies": GDEG.tolist(),
        "velocities_km_s": VELOCITIES_KMS.tolist(),
        "potential_variants": YUKAWA_VARIANTS,
        "m_phi_GeV": M0, "rows_written": len(all_rows),
        "sigma_T_array_shape": list(sigma_T_table.shape),
        "sigma_V_array_shape": list(sigma_V_table.shape),
        "scalar_reference_checks": scalar_checks,
        "radial_convergence": convergence_results,
        "csv_output": str(csv_path), "npz_output": str(npz_path),
        "closure_scope": (
            "Effective central Yukawa potential; spin-independent pair "
            "interaction; symmetric-boson self-pair channel."
        ),
        "not_a_claim": (
            "This table is not a first-principles spin-resolved SU(2) "
            "differential amplitude extraction."
        ),
    }
    summary_path = OUT / "DQG_R27_A31_21PAIR_SUMMARY.json"
    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "pairs": len(PAIRS), "variants": len(variant_names),
        "velocities": len(VELOCITIES_KMS), "rows": len(all_rows),
        "scalar_reference_checks": scalar_checks,
        "radial_convergence": convergence_results,
        "npz": str(npz_path), "csv": str(csv_path),
    }, indent=2))

if __name__ == "__main__":
    main()
