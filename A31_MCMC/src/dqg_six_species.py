"""DQG six-species Cobaya theory bridge recovered from the production notebook.

The cosmological density is supplied by the Cobaya parameter omega_D_kin.
For the DQG 1.3 A31 fixed-density run, the YAML fixes it to 0.1149967320.
"""

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from cobaya.theory import Theory

GLUEBALL_STATES = ["0++", "2++", "0-+", "2-+", "1+-", "3++"]
GLUEBALL_G = np.array([1.0, 5.0, 1.0, 5.0, 3.0, 7.0], dtype=float)
GLUEBALL_M_RATIO = np.array([1.00, 1.44, 1.50, 1.85, 1.90, 2.25], dtype=float)
RHO_CRIT_H2_GEV4 = 8.0992e-47


class SixSpeciesGlueballSolver:
    """Six-state collisionless phase-space moment solver from the recovered code."""

    def __init__(self, m0_over_LambdaD=6.35, LambdaD_GeV=3.0e13):
        self.m0_over_LambdaD = float(m0_over_LambdaD)
        self.LambdaD_GeV = float(LambdaD_GeV)
        self.m0_GeV = self.m0_over_LambdaD * self.LambdaD_GeV
        self.masses_GeV = self.m0_GeV * GLUEBALL_M_RATIO
        self.x_star = self._solve_x_star(1.0 / 1091.0, 4.00e-18)

    @staticmethod
    def _shape_F0(x, x_star):
        u = x / x_star
        weight = np.sum(GLUEBALL_G * (GLUEBALL_M_RATIO ** 4))
        return weight * (u ** 1.5) * np.exp(-(u ** 2))

    def _solve_x_star(self, a_rec, target_w_rec):
        def residual(log10_xs):
            xs = 10.0 ** log10_xs
            w_val = self.equation_of_state(a_rec, x_star_override=xs)
            return np.log10(w_val) - np.log10(target_w_rec)

        return 10.0 ** brentq(residual, -15.0, -3.0)

    def equation_of_state(self, a, x_star_override=None):
        xs = self.x_star if x_star_override is None else float(x_star_override)
        xmax = 12.0 * xs

        def int_rho(x):
            return (x ** 2) * np.sqrt(x ** 2 + a ** 2) * self._shape_F0(x, xs)

        def int_pressure(x):
            return ((x ** 4) / np.sqrt(x ** 2 + a ** 2)) * self._shape_F0(x, xs)

        rho_unnorm, _ = quad(
            int_rho, 0.0, xmax, epsabs=0.0, epsrel=1e-10, limit=200
        )
        pressure_unnorm, _ = quad(
            int_pressure, 0.0, xmax, epsabs=0.0, epsrel=1e-10, limit=200
        )
        if not np.isfinite(rho_unnorm) or rho_unnorm <= 0.0:
            raise FloatingPointError("Six-species energy moment is non-positive or non-finite")
        return pressure_unnorm / (3.0 * rho_unnorm)

    def delta_neff_at_1MeV(self, omega_D_h2):
        omega_D_h2 = float(omega_D_h2)
        if not np.isfinite(omega_D_h2) or omega_D_h2 <= 0:
            raise ValueError("omega_D_h2 must be a finite positive number")
        T0_GeV = 2.34865e-13
        a_1MeV = T0_GeV / 1.0e-3
        w_1MeV = self.equation_of_state(a_1MeV)
        rho_D_1MeV = (omega_D_h2 * RHO_CRIT_H2_GEV4) / (a_1MeV ** 3)
        rho_nu_1MeV = (
            (7.0 / 8.0)
            * ((4.0 / 11.0) ** (4.0 / 3.0))
            * (np.pi ** 2 / 15.0)
            * (1.0e-3 ** 4)
        )
        return (3.0 * w_1MeV * rho_D_1MeV) / rho_nu_1MeV

    def free_streaming_wavenumber(self):
        a_eq = 1.0 / 3400.0
        w_eq = self.equation_of_state(a_eq)
        v_eq = np.sqrt(3.0 * w_eq)
        return 0.0103 / max(v_eq, 1e-30)


class DQGGlueballSixSpecies(Theory):
    """Cobaya bridge routing DQG density and effective radiation to CAMB."""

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

    def initialize(self):
        self.solver = SixSpeciesGlueballSolver(
            m0_over_LambdaD=self.m0_over_LambdaD,
            LambdaD_GeV=self.LambdaD_GeV,
        )

    def calculate(self, state, want_derived=True, **params_values_dict):
        omega_D = float(self.provider.get_param("omega_D_kin"))
        w_rec = self.solver.equation_of_state(1.0 / 1091.0)
        d_neff = self.solver.delta_neff_at_1MeV(omega_D)
        k_fs = self.solver.free_streaming_wavenumber()

        state["derived"] = {
            "omch2": omega_D,
            "nnu": 3.044 + d_neff,
            "wD_rec": w_rec,
            "delta_Neff_D": d_neff,
            "log10_k_fs": np.log10(k_fs),
        }
