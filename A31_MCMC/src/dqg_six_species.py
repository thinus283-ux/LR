"""Six-state DQG cosmology bridge used by the recovered Cobaya MCMC source.

The module preserves the solver equations and state definitions found in the
DQG six-species MCMC notebook.  The dark-sector density is fixed in the YAML
and checked here against the project-wide canonical value.
"""

from __future__ import annotations

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from cobaya.theory import Theory


CANONICAL_OMEGA_D_H2 = 0.1149967320
BASELINE_N_EFF = 3.044
RHO_CRIT_H2_GEV4 = 8.0992e-47
T0_GEV = 2.34865e-13

# Pure-SU(2) glueball tower: 0++, 2++, 0-+, 2-+, 1+-, 3++.
GLUEBALL_STATES = ("0++", "2++", "0-+", "2-+", "1+-", "3++")
GLUEBALL_G = np.array([1.0, 5.0, 1.0, 5.0, 3.0, 7.0], dtype=float)
GLUEBALL_M_RATIO = np.array([1.00, 1.44, 1.50, 1.85, 1.90, 2.25], dtype=float)


class SixSpeciesGlueballSolver:
    """Aggregate the six glueball states into the model's common F0(x) shape."""

    def __init__(self, m0_over_LambdaD: float = 6.35,
                 LambdaD_GeV: float = 3.0e13) -> None:
        self.m0_over_LambdaD = float(m0_over_LambdaD)
        self.LambdaD_GeV = float(LambdaD_GeV)
        self.m0_GeV = self.m0_over_LambdaD * self.LambdaD_GeV
        self.masses_GeV = self.m0_GeV * GLUEBALL_M_RATIO
        self.x_star = self._solve_x_star(1.0 / 1091.0, 4.00e-18)

    @staticmethod
    def _shape_F0(x: float, x_star: float) -> float:
        u = x / x_star
        weight = float(np.sum(GLUEBALL_G * (GLUEBALL_M_RATIO ** 4)))
        return weight * (u ** 1.5) * np.exp(-(u ** 2))

    def _solve_x_star(self, a_rec: float, target_w_rec: float) -> float:
        def residual(log10_xs: float) -> float:
            xs = 10.0 ** log10_xs
            w_val = self.equation_of_state(a_rec, x_star_override=xs)
            if not np.isfinite(w_val) or w_val <= 0.0:
                raise ValueError("The six-state equation-of-state integral is not positive and finite.")
            return np.log10(w_val) - np.log10(target_w_rec)

        return 10.0 ** brentq(residual, -15.0, -3.0)

    def equation_of_state(self, a: float,
                          x_star_override: float | None = None) -> float:
        a = float(a)
        if not np.isfinite(a) or a <= 0.0:
            raise ValueError("Scale factor a must be positive and finite.")

        xs = self.x_star if x_star_override is None else float(x_star_override)
        xmax = 12.0 * xs

        def int_rho(x: float) -> float:
            return (x ** 2) * np.sqrt(x ** 2 + a ** 2) * self._shape_F0(x, xs)

        def int_pressure(x: float) -> float:
            return ((x ** 4) / np.sqrt(x ** 2 + a ** 2)) * self._shape_F0(x, xs)

        rho_unnorm, _ = quad(int_rho, 0.0, xmax, epsabs=0.0,
                             epsrel=1e-10, limit=200)
        pressure_unnorm, _ = quad(int_pressure, 0.0, xmax, epsabs=0.0,
                                  epsrel=1e-10, limit=200)
        if not np.isfinite(rho_unnorm) or rho_unnorm <= 0.0:
            raise ValueError("The six-state energy-density integral is not positive and finite.")
        return float(pressure_unnorm / (3.0 * rho_unnorm))

    def delta_neff_at_1MeV(self, omega_D_h2: float) -> float:
        a_1Mev = T0_GEV / 1.0e-3
        w_1MeV = self.equation_of_state(a_1Mev)
        rho_D_1MeV = (float(omega_D_h2) * RHO_CRIT_H2_GEV4) / (a_1Mev ** 3)
        rho_nu_1MeV = (
            (7.0 / 8.0)
            * ((4.0 / 11.0) ** (4.0 / 3.0))
            * (np.pi ** 2 / 15.0)
            * (1.0e-3 ** 4)
        )
        return float((3.0 * w_1MeV * rho_D_1MeV) / rho_nu_1MeV)

    def free_streaming_wavenumber(self) -> float:
        a_eq = 1.0 / 3400.0
        w_eq = self.equation_of_state(a_eq)
        v_eq = np.sqrt(3.0 * w_eq)
        return float(0.0103 / max(v_eq, 1e-30))


class DQGGlueballSixSpecies(Theory):
    """Cobaya bridge from the six-state DQG model to CAMB background inputs."""

    params = {
        "omega_D_kin": None,
        "omch2": {"derived": True},
        "nnu": {"derived": True},
        "wD_rec": {"derived": True},
        "delta_Neff_D": {"derived": True},
        "log10_k_fs": {"derived": True},
    }

    m0_over_LambdaD: float = 6.35
    LambdaD_GeV: float = 3.0e13

    def initialize(self) -> None:
        self.solver = SixSpeciesGlueballSolver(
            m0_over_LambdaD=self.m0_over_LambdaD,
            LambdaD_GeV=self.LambdaD_GeV,
        )

    def calculate(self, state, want_derived=True, **params_values_dict) -> None:
        omega_D = float(self.provider.get_param("omega_D_kin"))
        if not np.isclose(omega_D, CANONICAL_OMEGA_D_H2, rtol=0.0, atol=5e-13):
            raise ValueError(
                "omega_D_kin must equal the DQG canonical value "
                f"{CANONICAL_OMEGA_D_H2:.10f}; received {omega_D:.12f}."
            )

        w_rec = self.solver.equation_of_state(1.0 / 1091.0)
        delta_neff = self.solver.delta_neff_at_1MeV(omega_D)
        k_fs = self.solver.free_streaming_wavenumber()

        state["derived"] = {
            "omch2": omega_D,
            "nnu": BASELINE_N_EFF + delta_neff,
            "wD_rec": w_rec,
            "delta_Neff_D": delta_neff,
            "log10_k_fs": np.log10(k_fs),
        }
