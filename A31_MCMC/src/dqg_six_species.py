"""DQG 1.3 six-state Cobaya theory bridge.

The state order, degeneracies and common-scale masses are the Revision 27
A31 registry. This module remains the recovered aggregate moment-shape
bridge; it does not claim to load the physical R3 occupation NPZ arrays or
the 21-pair transport tables. The production runner is fail-closed until
those source inputs are connected.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from cobaya.theory import Theory

# Canonical A31 order and R26 common-scale masses (GeV).
# The six configurations belong to one secluded SU(2)_D sector.
GLUEBALL_STATES = [
    "G_0++_gs",
    "Gstar_0++_ex1",
    "T_2++_gs",
    "P_0-+_gs",
    "U_2-+_gs",
    "Tstar_2++_ex1",
]
GLUEBALL_MASSES_GEV = np.array(
    [
        0.547349400168,
        0.886818943111,
        0.774337990488,
        0.871039762658,
        1.015802893693,
        1.045189809746,
    ],
    dtype=float,
)
GLUEBALL_G = np.array([1.0, 1.0, 5.0, 1.0, 5.0, 5.0], dtype=float)
GLUEBALL_M0_OVER_LAMBDAD = 6.35
GLUEBALL_LAMBDAD_GEV = 0.08619675593196852
GLUEBALL_M_RATIO = GLUEBALL_MASSES_GEV / GLUEBALL_MASSES_GEV[0]

# Canonical DQG 1.3 A44 rate and abundance.
CANONICAL_OMEGA_D_H2 = 0.1149967320
A44_K32_GEV_MINUS5 = 2266.914804704392
A44_MOMENT_OMEGA_D_H2 = 0.11499672078454624
A44_RELATIVE_ABUNDANCE_RESIDUAL = -9.752845637517273e-8
A44_RATE_RECORD = Path(__file__).resolve().parents[1] / "source_archive" / "R3_execution" / "A44_ABUNDANCE_RATE_SOLUTION_2026-12-19.json"
RHO_CRIT_H2_GEV4 = 8.0992e-47


class SixSpeciesGlueballSolver:
    """Aggregate canonical A31 moments in the nonrelativistic transition."""

    def __init__(
        self,
        m0_over_LambdaD: float = GLUEBALL_M0_OVER_LAMBDAD,
        LambdaD_GeV: float = GLUEBALL_LAMBDAD_GEV,
    ) -> None:
        self.m0_over_LambdaD = float(m0_over_LambdaD)
        self.LambdaD_GeV = float(LambdaD_GeV)
        if not np.isfinite(self.m0_over_LambdaD) or self.m0_over_LambdaD <= 0:
            raise ValueError("m0_over_LambdaD must be finite and positive")
        if not np.isfinite(self.LambdaD_GeV) or self.LambdaD_GeV <= 0:
            raise ValueError("LambdaD_GeV must be finite and positive")

        self.m0_GeV = self.m0_over_LambdaD * self.LambdaD_GeV
        self.masses_GeV = self.m0_GeV * GLUEBALL_M_RATIO
        if not np.allclose(
            self.masses_GeV,
            GLUEBALL_MASSES_GEV,
            rtol=0.0,
            atol=2e-10,
        ):
            raise ValueError(
                "The supplied confinement scale does not reproduce the "
                "Revision 27 A31 common-scale mass vector."
            )

        self.x_star = self._solve_x_star(1.0 / 1091.0, 4.00e-18)

    def _shape_F0(self, x: float, x_star: float) -> float:
        u = x / x_star
        weight = np.sum(GLUEBALL_G * (GLUEBALL_M_RATIO**4))
        return float(weight * (u**1.5) * np.exp(-(u**2)))

    def _solve_x_star(self, a_rec: float, target_w_rec: float) -> float:
        def residual(log10_xs: float) -> float:
            xs = 10.0**log10_xs
            w_val = self.equation_of_state(a_rec, x_star_override=xs)
            return np.log10(w_val) - np.log10(target_w_rec)

        return float(10.0 ** brentq(residual, -15.0, -3.0))

    def equation_of_state(self, a: float, x_star_override: float | None = None) -> float:
        if not np.isfinite(a) or a <= 0:
            raise ValueError("Scale factor must be finite and positive")
        xs = self.x_star if x_star_override is None else float(x_star_override)
        if not np.isfinite(xs) or xs <= 0:
            raise ValueError("x_star must be finite and positive")
        xmax = 12.0 * xs

        def int_rho(x: float) -> float:
            return (x**2) * np.sqrt(x**2 + a**2) * self._shape_F0(x, xs)

        def int_pressure(x: float) -> float:
            return (x**4 / np.sqrt(x**2 + a**2)) * self._shape_F0(x, xs)

        rho_unnorm, _ = quad(int_rho, 0.0, xmax, epsabs=0.0, epsrel=1e-10, limit=200)
        pressure_unnorm, _ = quad(
            int_pressure, 0.0, xmax, epsabs=0.0, epsrel=1e-10, limit=200
        )
        if not np.isfinite(rho_unnorm) or rho_unnorm <= 0:
            raise FloatingPointError("Non-positive or non-finite six-state density moment")
        return float(pressure_unnorm / (3.0 * rho_unnorm))

    def delta_neff_at_1MeV(self, omega_D_h2: float) -> float:
        if not np.isfinite(omega_D_h2) or omega_D_h2 <= 0:
            raise ValueError("omega_D_h2 must be finite and positive")
        T0_GeV = 2.34865e-13
        a_1MeV = T0_GeV / 1.0e-3
        w_1MeV = self.equation_of_state(a_1MeV)
        rho_D_1MeV = (omega_D_h2 * RHO_CRIT_H2_GEV4) / (a_1MeV**3)
        rho_nu_1MeV = (
            (7.0 / 8.0)
            * ((4.0 / 11.0) ** (4.0 / 3.0))
            * (np.pi**2 / 15.0)
            * (1.0e-3**4)
        )
        return float((3.0 * w_1MeV * rho_D_1MeV) / rho_nu_1MeV)

    def free_streaming_wavenumber(self) -> float:
        a_eq = 1.0 / 3400.0
        w_eq = self.equation_of_state(a_eq)
        v_eq = np.sqrt(3.0 * w_eq)
        return float(0.0103 / max(v_eq, 1e-30))


class DQGGlueballSixSpecies(Theory):
    """Cobaya mapping for the recovered aggregate six-state DQG bridge."""

    params = {
        "omega_D_kin": None,
        "omch2": {"derived": True},
        "nnu": {"derived": True},
        "wD_rec": {"derived": True},
        "delta_Neff_D": {"derived": True},
        "log10_k_fs": {"derived": True},
        "K32_A44": {"derived": True},
        "A44_relative_abundance_residual": {"derived": True},
    }

    m0_over_LambdaD: float = GLUEBALL_M0_OVER_LAMBDAD
    LambdaD_GeV: float = GLUEBALL_LAMBDAD_GEV
    K32_GeV_minus5: float = A44_K32_GEV_MINUS5

    def initialize(self) -> None:
        self.K32_GeV_minus5 = float(self.K32_GeV_minus5)
        if not math.isfinite(self.K32_GeV_minus5) or self.K32_GeV_minus5 <= 0.0:
            raise ValueError("The A44 common K32 rate must be finite and positive.")
        if not math.isclose(
            self.K32_GeV_minus5, A44_K32_GEV_MINUS5, rel_tol=0.0, abs_tol=1e-9
        ):
            raise ValueError("The Cobaya A31 bridge and current A44 K32 record do not match.")
        if not A44_RATE_RECORD.is_file():
            raise FileNotFoundError(f"Current A44 K32 record is missing: {A44_RATE_RECORD}")
        rate_record = json.loads(A44_RATE_RECORD.read_text(encoding="utf-8"))
        rate = rate_record["A44_rate"]
        moment = rate_record["moment_system_result"]
        from dqg_a44_abundance_rate_solution import integrate_abundance
        computed_moment = integrate_abundance(
            self.K32_GeV_minus5, rtol=5e-10, atol=2e-12
        )
        recorded_k32 = float(rate["common_K32_GeV_minus5"])
        recorded_canonical = float(rate_record["canonical_abundance"]["Omega_D_h2"])
        recorded_moment = float(moment["Omega_D_h2"])
        recorded_residual = float(moment["relative_residual_to_canonical"])
        if not math.isclose(recorded_k32, self.K32_GeV_minus5, rel_tol=0.0, abs_tol=1e-9):
            raise ValueError("A44 archive K32 does not match the A31 Cobaya model input.")
        if not math.isclose(recorded_canonical, CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14):
            raise ValueError("A44 archive does not use the canonical DQG 1.3 abundance.")
        if not math.isclose(recorded_moment, A44_MOMENT_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-12):
            raise ValueError("A44 moment-system result does not match its recorded solution.")
        if not math.isclose(recorded_residual, A44_RELATIVE_ABUNDANCE_RESIDUAL, rel_tol=0.0, abs_tol=1e-14):
            raise ValueError("A44 abundance-consistency residual does not match the recorded solution.")
        computed_moment_omega = float(computed_moment["Omega_D_h2"])
        computed_residual = float(computed_moment["relative_abundance_residual"])
        if not math.isclose(
            computed_moment_omega, recorded_moment, rel_tol=0.0, abs_tol=2e-9
        ):
            raise ValueError("The A31 runtime A44 moment result does not match the archived solution.")
        if not math.isclose(
            computed_residual, recorded_residual, rel_tol=0.0, abs_tol=2e-8
        ):
            raise ValueError("The A31 runtime A44 abundance residual does not match the archived solution.")
        if abs(computed_residual) >= 2.0e-7:
            raise ValueError("The A44 rate solution does not reproduce the canonical abundance within its declared tolerance.")
        self.a44_moment_abundance = computed_moment_omega
        self.a44_relative_abundance_residual = computed_residual
        self.a44_branch_fraction_sum = float(rate["branch_fraction_sum"])
        if not math.isclose(self.a44_branch_fraction_sum, 1.0, rel_tol=0.0, abs_tol=2e-12):
            raise ValueError("A44 branching fractions do not sum to unity.")
        self.solver = SixSpeciesGlueballSolver(
            m0_over_LambdaD=self.m0_over_LambdaD,
            LambdaD_GeV=self.LambdaD_GeV,
        )

    def calculate(self, state, want_derived=True, **params_values_dict) -> None:
        omega_D = float(self.provider.get_param("omega_D_kin"))
        if not math.isclose(omega_D, CANONICAL_OMEGA_D_H2, rel_tol=0.0, abs_tol=1e-14):
            raise ValueError("The DQG abundance does not match the canonical A44-linked value.")
        w_rec = self.solver.equation_of_state(1.0 / 1091.0)
        delta_neff = self.solver.delta_neff_at_1MeV(omega_D)
        k_fs = self.solver.free_streaming_wavenumber()

        state["derived"] = {
            "omch2": omega_D,
            "nnu": 3.044 + delta_neff,
            "wD_rec": w_rec,
            "delta_Neff_D": delta_neff,
            "log10_k_fs": np.log10(k_fs),
            "K32_A44": self.K32_GeV_minus5,
            "A44_relative_abundance_residual": self.a44_relative_abundance_residual,
        }
