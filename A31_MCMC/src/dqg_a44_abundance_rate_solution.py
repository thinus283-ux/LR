#!/usr/bin/env python3
"""Solve the common A44 3<->2 coefficient for the DQG 1.3 canonical abundance.

This reproduces the R3 v3 six-species moment equations up to x=m0/TD=150.
It solves for K32 directly in the reaction rates; it never rescales the final
six-state density vector. The full momentum-projected distribution remains a
separate output path and can consume the same returned coefficient.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import kve

MASS = np.array([
    0.500014800, 0.810127126, 0.707373490,
    0.795712524, 0.927956586, 0.954802131,
], dtype=float)
GDEG = np.array([1, 1, 5, 1, 5, 5], dtype=float)
BRANCH = np.array([
    0.297767, 0.380706, 0.181516, 0.132798,
    0.005254, 0.000208, 0.001751,
], dtype=float)
CHANNELS = [(0, 0), (0, 1), (0, 2), (2, 2), (2, 2), (2, 2), (0, 5)]
STOICH = np.zeros((6, 7), dtype=float)
for a, (i, j) in enumerate(CHANNELS):
    STOICH[0, a] -= 3.0
    STOICH[i, a] += 1.0
    STOICH[j, a] += 1.0

K32_PREVIOUS = 1.2166635105e4       # GeV^-5
OMEGA_CANONICAL = 0.1149967320
OMEGA_R3_V3_ARCHIVE_SUM = 0.10934910404967757  # old f_grid diagnostic, not canonical
XI_DSM = 1.88358e-8
MPL_GEV = 1.22089e19
T_CMB0_GEV = 2.34865e-13
RHO_CRIT0_H2 = 8.0992e-47
X_INITIAL = 10.0
X_FINAL = 150.0
T_TAB = np.array([1e-6, 1e-3, 1e-2, 1e-1, 2e-1, 5e-1, 1.0, 5.0, 100.0])
GS_TAB = np.array([3.91, 10.75, 10.75, 17.25, 30.0, 61.75, 75.75, 86.25, 106.75])
GR_TAB = np.array([3.36, 10.75, 10.75, 17.25, 30.0, 61.75, 75.75, 86.25, 106.75])


def interp_g(temperature: float, table: np.ndarray) -> float:
    t = max(float(temperature), float(T_TAB[0]))
    return float(np.interp(np.log10(t), np.log10(T_TAB), table))


def sm_entropy(temperature: float) -> float:
    return (2.0 * np.pi**2 / 45.0) * interp_g(temperature, GS_TAB) * temperature**3


def sm_rho(temperature: float) -> float:
    return (np.pi**2 / 30.0) * interp_g(temperature, GR_TAB) * temperature**4


def invert_sm_entropy(entropy: float) -> float:
    if not np.isfinite(entropy) or entropy <= 0.0:
        raise FloatingPointError("Visible-sector entropy must be finite and positive.")
    temperature = (45.0 * entropy / (2.0 * np.pi**2 * 10.75)) ** (1.0 / 3.0)
    for _ in range(80):
        candidate = (45.0 * entropy / (2.0 * np.pi**2 * interp_g(temperature, GS_TAB))) ** (1.0 / 3.0)
        if abs(candidate / temperature - 1.0) < 2e-13:
            temperature = candidate
            break
        temperature = candidate
    return temperature


def thermal_moments(temperature: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    if not np.isfinite(temperature) or temperature <= 0.0:
        raise FloatingPointError("Dark-sector temperature must be finite and positive.")
    x = MASS / temperature
    k0, k1, k2, k3 = (kve(0, x), kve(1, x), kve(2, x), kve(3, x))
    if np.any(~np.isfinite(k2)) or np.any(k2 <= 0.0):
        raise FloatingPointError("Invalid scaled Bessel K2 values.")
    neq = GDEG * MASS**2 * temperature * k2 * np.exp(-x) / (2.0 * np.pi**2)
    ratio = k1 / k2
    mean_energy = MASS * ratio + 3.0 * temperature
    k1p = k1 - 0.5 * (k0 + k2)
    k2p = k2 - 0.5 * (k1 + k3)
    ratio_p = (k1p * k2 - k1 * k2p) / (k2 * k2)
    heat_capacity = 3.0 - x * x * ratio_p
    if np.any(neq <= 0.0) or np.any(heat_capacity <= 0.0) or np.any(~np.isfinite(heat_capacity)):
        raise FloatingPointError("Invalid equilibrium density or heat capacity.")
    return neq, mean_energy, heat_capacity


def integrate_abundance(
    k32: float,
    *,
    rtol: float = 2e-8,
    atol: float = 1e-10,
    keep_solution: bool = False,
) -> dict:
    if not np.isfinite(k32) or k32 <= 0.0:
        raise ValueError("K32 must be finite and positive.")
    k_channels = k32 * BRANCH
    td0 = MASS[0] / X_INITIAL
    n0, ebar0, _ = thermal_moments(td0)
    dark_entropy0 = float(np.sum(n0 * (ebar0 / td0 + 1.0)))
    sm_entropy0 = dark_entropy0 / XI_DSM
    a_initial = (sm_entropy(T_CMB0_GEV) / sm_entropy0) ** (1.0 / 3.0)

    def background(u: float, y: np.ndarray) -> dict:
        logn = np.asarray(y[:6], dtype=float)
        temperature = float(np.exp(y[6]))
        n = np.exp(logn)
        neq, ebar, cv = thermal_moments(temperature)
        logz = logn - np.log(neq)
        rho_d = float(np.sum(n * ebar))
        pressure_d = float(np.sum(n) * temperature)
        sm_s = sm_entropy0 * np.exp(-3.0 * float(u))
        sm_t = invert_sm_entropy(sm_s)
        rho_sm = sm_rho(sm_t)
        hubble = float(np.sqrt((8.0 * np.pi / (3.0 * MPL_GEV**2)) * (rho_sm + rho_d)))
        gamma = np.empty(7)
        affinity = np.empty(7)
        for a, (i, j) in enumerate(CHANNELS):
            lf = 3.0 * logz[0]
            lr = logz[i] + logz[j]
            affinity[a] = lf - lr
            forward = np.exp(np.clip(lf, -700.0, 700.0))
            reverse = np.exp(np.clip(lr, -700.0, 700.0))
            gamma[a] = k_channels[a] * neq[0]**3 * (forward - reverse)
        reaction_source = STOICH @ gamma
        entropy_production = float(np.sum(gamma * affinity))
        return {
            "T": temperature, "n": n, "neq": neq, "ebar": ebar, "cv": cv,
            "logz": logz, "rho_d": rho_d, "pressure_d": pressure_d,
            "hubble": hubble, "gamma": gamma, "affinity": affinity,
            "reaction_source": reaction_source, "entropy_production": entropy_production,
        }

    def rhs(u: float, y: np.ndarray) -> np.ndarray:
        b = background(u, y)
        dn_du = -3.0 * b["n"] + b["reaction_source"] / b["hubble"]
        dT_du = (
            -3.0 * (b["rho_d"] + b["pressure_d"]) - float(np.dot(b["ebar"], dn_du))
        ) / float(np.dot(b["n"], b["cv"]))
        return np.r_[dn_du / b["n"], dT_du / b["T"]]

    def chemical_endpoint(u: float, y: np.ndarray) -> float:
        return float(y[6] - np.log(MASS[0] / X_FINAL))

    chemical_endpoint.terminal = True
    chemical_endpoint.direction = -1
    y0 = np.r_[np.log(n0), np.log(td0)]
    sol = solve_ivp(
        rhs, (0.0, 30.0), y0, method="BDF",
        rtol=rtol, atol=atol, max_step=0.035,
        events=chemical_endpoint, dense_output=True,
    )
    if not sol.success or len(sol.t_events[0]) != 1 or sol.sol is None:
        raise RuntimeError(f"A44 moment integration did not reach x=150: {sol.message}")
    u_end = float(sol.t_events[0][0])
    y_end = sol.sol(u_end)
    n_end = np.exp(y_end[:6])
    a_end = float(a_initial * np.exp(u_end))
    omega_i = MASS * n_end * a_end**3 / RHO_CRIT0_H2
    omega_total = float(np.sum(omega_i))

    # Largest positive relaxation eigenvalue of the linearized A44 chemistry.
    def gamma_chem_over_h(u: float) -> float:
        b = background(u, sol.sol(u))
        relaxation = STOICH @ np.diag(k_channels * b["neq"][0]**3) @ STOICH.T
        relaxation = relaxation / b["n"][:, None]
        eigenvalues = np.linalg.eigvals(relaxation / b["hubble"])
        return float(np.max(np.real(eigenvalues)))

    us = np.linspace(0.0, u_end, 101)
    ratios = np.array([gamma_chem_over_h(float(u)) for u in us])
    crossing_x = None
    crossing = np.where(ratios < 1.0)[0]
    if len(crossing):
        k = int(crossing[0])
        if k > 0:
            u_cross = brentq(lambda u: gamma_chem_over_h(u) - 1.0, float(us[k-1]), float(us[k]))
            crossing_x = float(MASS[0] / np.exp(sol.sol(u_cross)[6]))

    sigma = np.array([
        background(float(u), sol.sol(float(u)))["entropy_production"] for u in us
    ])
    out = {
        "K32_GeV_minus5": float(k32),
        "Omega_i_h2": omega_i.tolist(),
        "Omega_D_h2": omega_total,
        "canonical_Omega_D_h2": OMEGA_CANONICAL,
        "relative_abundance_residual": float((omega_total - OMEGA_CANONICAL) / OMEGA_CANONICAL),
        "a_initial": float(a_initial),
        "a_x150": a_end,
        "chemical_freezeout_x_Gamma_over_H_1": crossing_x,
        "minimum_sampled_chemical_entropy_production": float(np.min(sigma)),
        "branch_fraction_sum": float(np.sum(BRANCH)),
        "solver": {"method": "BDF", "rtol": rtol, "atol": atol, "max_step_ln_a": 0.035},
    }
    if keep_solution:
        out["_solution"] = sol
        out["_background"] = background
        out["_gamma_chem_over_h"] = gamma_chem_over_h
        out["_u_end"] = u_end
    return out


def solve_common_k32() -> dict:
    if not np.isclose(np.sum(BRANCH), 1.0, rtol=0.0, atol=2e-12):
        raise ArithmeticError("A44 branching fractions do not sum to one.")
    baseline = integrate_abundance(K32_PREVIOUS)
    target = OMEGA_CANONICAL
    lower, upper = 0.10 * K32_PREVIOUS, 0.75 * K32_PREVIOUS
    f_lower = integrate_abundance(lower)["Omega_D_h2"] - target
    f_upper = integrate_abundance(upper)["Omega_D_h2"] - target
    if f_lower * f_upper >= 0.0:
        raise RuntimeError("K32 root is not bracketed by the registered interval.")
    k32 = brentq(
        lambda value: integrate_abundance(float(value))["Omega_D_h2"] - target,
        lower, upper, xtol=1e-5, rtol=2e-5,
    )
    final = integrate_abundance(float(k32), rtol=5e-10, atol=2e-12)
    final["K32_previous_GeV_minus5"] = K32_PREVIOUS
    final["K32_ratio_to_previous"] = float(k32 / K32_PREVIOUS)
    final["K32_reduction_percent"] = float(100.0 * (1.0 - k32 / K32_PREVIOUS))
    final["baseline_Omega_D_h2_from_same_moment_solver"] = baseline["Omega_D_h2"]
    final["archived_R3_v3_distribution_sum_diagnostic"] = OMEGA_R3_V3_ARCHIVE_SUM
    final["baseline_vs_archived_distribution_relative_difference"] = float(
        (baseline["Omega_D_h2"] - OMEGA_R3_V3_ARCHIVE_SUM) / OMEGA_R3_V3_ARCHIVE_SUM
    )
    return final


if __name__ == "__main__":
    result = solve_common_k32()
    result["status"] = "ABUNDANCE_CONSISTENT_A44_K32_SOLUTION"
    out_path = Path(__file__).resolve().parents[1] / "source_archive" / "R3_execution" / "A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json"
    out_path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, allow_nan=False))
