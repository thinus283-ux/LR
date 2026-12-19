"""DQG 1.3 Jordan-frame scalaron and metric-constraint closure.

Implements the R+R^2 trace response, the Higgs-curvature contribution to the
effective Ricci coefficient, and the regular vacuum branch R=4 Lambda.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import NamedTuple
import math
import numpy as np

MPC_INV_TO_GEV=6.394e-39
GEV_TO_MPC_INV=1.0/MPC_INV_TO_GEV

@dataclass(frozen=True)
class JordanFrameParameters:
    reduced_planck_mass_GeV: float=2.435e18
    scalaron_mass_GeV: float=3.0e13
    zeta: float=-245.330646335
    higgs_vev_GeV: float=246.22
    @property
    def higgs_X_GeV2(self): return 0.5*self.higgs_vev_GeV**2
    def __post_init__(self):
        if min(self.reduced_planck_mass_GeV,self.scalaron_mass_GeV,self.higgs_vev_GeV)<=0 or not np.isfinite(self.zeta):
            raise ValueError("Invalid Jordan-frame action parameters")

class MetricPotentials(NamedTuple):
    phi:float
    psi:float
    phi_prime_Mpc_inv:float
    delta_F:float
    effective_planck_mass2_GeV2:float
    scalaron_mass_eff_GeV:float
    constraint_energy_residual:float

class JordanFrameMetric:
    """Regular-branch Newtonian-gauge response for the DQG parent action."""
    def __init__(self,parameters=None): self.p=parameters or JordanFrameParameters()
    def f_of_R(self,R_GeV2,Lambda_GeV2=0.0):
        m2=self.p.scalaron_mass_GeV**2
        return float(R_GeV2+R_GeV2**2/(6*m2)-2*Lambda_GeV2)
    def F_of_R(self,R_GeV2):
        return float(1+R_GeV2/(3*self.p.scalaron_mass_GeV**2))
    def f_RR(self): return 1/(3*self.p.scalaron_mass_GeV**2)
    def scalaron_mass_squared(self,R_GeV2):
        val=(self.F_of_R(R_GeV2)/self.f_RR()-R_GeV2)/3
        if not np.isfinite(val) or val<=0: raise FloatingPointError("Regular scalaron branch requires positive mass squared")
        return float(val)
    def vacuum_trace_residual(self,R_GeV2,Lambda_GeV2):
        return float(self.F_of_R(R_GeV2)*R_GeV2-2*self.f_of_R(R_GeV2,Lambda_GeV2))
    def effective_planck_mass_squared(self,R_GeV2,X_GeV2=None):
        X=self.p.higgs_X_GeV2 if X_GeV2 is None else float(X_GeV2)
        m2=self.p.reduced_planck_mass_GeV**2*self.F_of_R(R_GeV2)+2*self.p.zeta*X
        if not np.isfinite(m2) or m2<=0: raise FloatingPointError("Jordan effective Planck coefficient is not positive")
        return float(m2)
    def scalaron_quasistatic_response(self,k_Mpc_inv,a,delta_rho_GeV4,
                                      delta_pressure_GeV4=0.0,R_background_GeV2=0.0,
                                      delta_X_GeV2=0.0):
        if k_Mpc_inv<=0 or a<=0 or not np.isfinite(k_Mpc_inv+a): raise ValueError("k and a must be finite and positive")
        kp=(k_Mpc_inv*MPC_INV_TO_GEV)/a
        me2=self.scalaron_mass_squared(R_background_GeV2)
        delta_T=-float(delta_rho_GeV4)+3*float(delta_pressure_GeV4)
        denom=3*self.p.reduced_planck_mass_GeV**2*(kp**2+me2)
        # Linearized trace: (Box-m_chi^2)delta F = delta T/(3 M_Pl^2).
        return float(-delta_T/denom+2*self.p.zeta*delta_X_GeV2/self.p.reduced_planck_mass_GeV**2)
    def solve_constraints(self,*,k_Mpc_inv,a,conformal_H_Mpc_inv,R_background_GeV2,
                          delta_rho_GeV4,momentum_density_Mpc_inv_GeV4,
                          anisotropic_stress_GeV4,delta_pressure_GeV4=0.0,
                          delta_X_GeV2=0.0,X_background_GeV2=None):
        vals=(k_Mpc_inv,a,conformal_H_Mpc_inv,R_background_GeV2,delta_rho_GeV4,
              momentum_density_Mpc_inv_GeV4,anisotropic_stress_GeV4,delta_pressure_GeV4,delta_X_GeV2)
        if not all(np.isfinite(x) for x in vals) or min(k_Mpc_inv,a,conformal_H_Mpc_inv)<=0:
            raise ValueError("Metric constraint inputs must be finite, with k,a,H positive")
        Me2=self.effective_planck_mass_squared(R_background_GeV2,X_background_GeV2)
        F=self.F_of_R(R_background_GeV2)
        k=k_Mpc_inv*MPC_INV_TO_GEV; H=conformal_H_Mpc_inv*MPC_INV_TO_GEV
        dF=self.scalaron_quasistatic_response(k_Mpc_inv,a,delta_rho_GeV4,delta_pressure_GeV4,R_background_GeV2,delta_X_GeV2)
        momentum_combo=a*a*momentum_density_Mpc_inv_GeV4*MPC_INV_TO_GEV/(2*Me2*k*k)
        phi=(-a*a*delta_rho_GeV4/(2*Me2)-3*H*momentum_combo)/(k*k)
        slip=dF/F+3*a*a*anisotropic_stress_GeV4/(2*Me2*k*k)
        psi=phi-slip
        phi_prime=momentum_combo-H*psi
        lhs=k*k*phi+3*H*momentum_combo
        rhs=-a*a*delta_rho_GeV4/(2*Me2)
        resid=abs(lhs-rhs)/max(abs(lhs),abs(rhs),1e-300)
        return MetricPotentials(float(phi),float(psi),float(phi_prime/MPC_INV_TO_GEV),
            float(dF),float(Me2),math.sqrt(self.scalaron_mass_squared(R_background_GeV2)),float(resid))
