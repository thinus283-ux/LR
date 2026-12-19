"""Six-state R27 velocity-dependent transport rates and kinetic-decoupling gate."""
from __future__ import annotations
from dataclasses import dataclass,asdict
from pathlib import Path
import json
import numpy as np
from dqg_a31_sources import A31OccupationSource,A31R27TransportArchive,DEGENERACIES,CANONICAL_OMEGA_D_H2
from dqg_jordan_metric_perturbations import MPC_INV_TO_GEV

C_KM_S=299792.458
GEV_TO_GRAM=1.7826619216278976e-24
GEV_INV2_TO_CM2=0.3893793721e-27

@dataclass
class DecouplingReport:
    a_grid:list
    q_grid_GeV:list
    gamma_over_H:list
    weighted_q99_gamma_over_H:list
    weighted_mean_gamma_over_H:list
    kinetic_input_coverage_fraction:float
    kinetic_input_coverage_by_species:list
    source_kinetic_endpoint_a:float
    hierarchy_start_a:float
    gamma_over_H_at_source_endpoint_q99:float
    gamma_over_H_at_hierarchy_start_q99:float
    maximum_post_start_q99_gamma_over_H:float
    max_k_Mpc_inv:float
    k_over_conformal_H_at_hierarchy_start:float
    radiation_fraction_at_hierarchy_start:float
    superhorizon_reinitialization_error_bound:float
    collisionless_hierarchy_justified:bool
    canonical_Omega_D_h2:float
    source_sha256:str
    transport_sha256:str
    transport_variant:str
    details:dict
    def as_dict(self): return asdict(self)
    def write_json(self,path): Path(path).write_text(json.dumps(self.as_dict(),indent=2))

def _weighted_percentile(v,w,p):
    v=np.asarray(v,float).ravel(); w=np.asarray(w,float).ravel()
    m=np.isfinite(v)&np.isfinite(w)&(w>0)
    if not np.any(m): return 0.0
    v=v[m]; w=w[m]; order=np.argsort(v); v=v[order]; w=w[order]
    return float(np.interp(p,np.cumsum(w)/np.sum(w),v))

class A31R27CollisionRates:
    """Evaluate the exact R27 21-pair × variant velocity-dependent transport grid.

    For identical-state pairs the viscosity cross-section is used; for mixed
    pairs the momentum-transfer cross-section is used. Values are converted
    from sigma/m in cm^2 g^-1 to sigma in GeV^-2 using the pair mean rest mass.
    The relativistic invariant relative speed selects the stored velocity node.
    """
    def __init__(self,source:A31OccupationSource,transport:A31R27TransportArchive,
                 variant_index=0,H0_km_s_Mpc=67.4,omega_b_h2=0.02237,
                 T_cmb_K=2.7255,N_eff=3.044):
        self.source=source; self.transport=transport
        self.variant_index=int(variant_index)
        if self.variant_index not in (0,1): raise IndexError("R27 variant index must be 0 or 1")
        self.variant=transport.potential_variants[self.variant_index]
        self.H0=float(H0_km_s_Mpc); self.h=self.H0/100
        self.omega_b=float(omega_b_h2)/self.h**2
        og=2.4728e-5*(T_cmb_K/2.7255)**4
        self.omega_r=og*(1+0.22710731766*N_eff)/self.h**2
        self.omega_D=CANONICAL_OMEGA_D_H2/self.h**2
        self.omega_lambda=1-self.omega_b-self.omega_r-self.omega_D
        if self.omega_lambda<=0: raise ValueError("Flat reference background has non-positive vacuum density")
        self.H0_Mpc_inv=self.H0/299792.458
        self.pair_index={pair:n for n,pair in enumerate(transport.pair_order)}
        mass_match_R26=np.allclose(transport.masses_GeV,source.masses_GeV,rtol=0,atol=3e-8)
        mass_match_R3=np.allclose(transport.masses_GeV*source.common_scale,source.masses_GeV,rtol=0,atol=3e-8)
        if not (mass_match_R26 or mass_match_R3):
            raise ValueError("R27 transport masses match neither the R26 mass ledger nor the R3 masses under the canonical common scale")
        self.transport_mass_convention="R26" if mass_match_R26 else "R3 mapped by the canonical common scale"
        if not np.array_equal(transport.degeneracy,source.degeneracy):
            raise ValueError("R27 transport degeneracies do not match the canonical six-state source")

    def H_Mpc_inv(self,a):
        rho,_,_,_=self.source.moments(a); rho0,_,_,_=self.source.moments(1.0)
        shape=rho/rho0
        e2=self.omega_r/a**4+self.omega_b/a**3+self.omega_D*shape+self.omega_lambda
        return self.H0_Mpc_inv*np.sqrt(e2)

    @staticmethod
    def _edge_hold_transport(table_velocity_km_s, table_sigma, vrel_km_s):
        """Interpolate measured nodes and hold endpoint values outside the grid.

        Endpoint holding is used only to form a finite diagnostic rate estimate.
        It is NOT treated as measured coverage: rate_at separately records the
        collision-flux fraction whose relative velocities lie inside the
        original R27 tabulation. The production gate remains closed whenever
        that in-grid fraction is below the declared coverage threshold.
        """
        velocity=np.asarray(table_velocity_km_s,float)
        values=np.asarray(table_sigma,float)
        query=np.asarray(vrel_km_s,float)
        if velocity.ndim!=1 or values.shape!=velocity.shape or velocity.size<2:
            raise ValueError("R27 transport interpolation requires matching one-dimensional velocity and cross-section arrays")
        if not np.all(np.isfinite(velocity)) or not np.all(np.isfinite(values)):
            raise ValueError("R27 transport interpolation received non-finite data")
        if np.any(np.diff(velocity)<=0) or np.any(values<0):
            raise ValueError("R27 transport nodes must increase and cross sections must be nonnegative")
        return np.interp(query,velocity,values,left=float(values[0]),right=float(values[-1]))

    def sigma_transport_GeV2(self,i,j,vrel_km_s):
        pair=(min(i,j),max(i,j))
        index=self.pair_index[pair]
        table=(self.transport.sigma_V_over_mean_mass_cm2_g[index,self.variant_index]
               if i==j else self.transport.sigma_T_over_mean_mass_cm2_g[index,self.variant_index])
        sigma_over_mass=self._edge_hold_transport(self.transport.velocity_km_s,table,vrel_km_s)
        mean_mass_GeV=0.5*(self.source.masses_GeV[i]+self.source.masses_GeV[j])
        return sigma_over_mass*mean_mass_GeV*GEV_TO_GRAM/GEV_INV2_TO_CM2

    def rate_at(self,a,q_nodes_GeV,q_weights_GeV,mu_order=20):
        q=np.asarray(q_nodes_GeV,float); qw=np.asarray(q_weights_GeV,float)
        if q.ndim!=1 or q.shape!=qw.shape or np.any(q<=0) or np.any(qw<=0):
            raise ValueError("q nodes and weights must be positive vectors")
        f=self.source.distribution_at(a,q); p=q/a
        mu,muw=np.polynomial.legendre.leggauss(mu_order); wm=0.5*muw
        gamma=np.zeros((6,len(q)))
        total_i=np.zeros(6); covered_i=np.zeros(6)
        vmin=float(self.transport.velocity_km_s[0]); vmax=float(self.transport.velocity_km_s[-1])
        for i in range(6):
            mi=self.source.masses_GeV[i]; E1=np.sqrt(p*p+mi*mi)
            for j in range(6):
                mj=self.source.masses_GeV[j]; E2=np.sqrt(p*p+mj*mj)
                pair_index=self.pair_index[(min(i,j),max(i,j))]
                table=(self.transport.sigma_V_over_mean_mass_cm2_g[pair_index,self.variant_index]
                       if i==j else self.transport.sigma_T_over_mean_mass_cm2_g[pair_index,self.variant_index])
                mean_mass_GeV=0.5*(mi+mj)
                conversion=mean_mass_GeV*GEV_TO_GRAM/GEV_INV2_TO_CM2
                partner=DEGENERACIES[j]*q*q*qw*f[j]/(2*np.pi**2*a**3)
                for n,(p1,e1) in enumerate(zip(p,E1)):
                    dot=e1*E2[:,None]-p1*p[:,None]*mu[None,:]
                    dot=np.maximum(dot,mi*mj)
                    vrel=C_KM_S*np.sqrt(np.maximum(1-(mi*mj/dot)**2,0.0))
                    vm=np.sqrt(np.maximum(dot*dot-mi*mi*mj*mj,0))/np.maximum(e1*E2[:,None],1e-300)
                    # Never map out-of-grid velocities to zero cross section:
                    # that creates a false collisionless epoch. Endpoint-hold
                    # gives a finite diagnostic estimate; the flux-weighted
                    # in-grid fraction below remains the strict production gate.
                    sigma_over_mass=self._edge_hold_transport(
                        self.transport.velocity_km_s,table,vrel)
                    sigma=sigma_over_mass*conversion
                    inside=(vrel>=vmin)&(vrel<=vmax)
                    gamma[i,n]+=np.sum(partner[:,None]*wm[None,:]*vm*sigma)
                    # Weight coverage by the actual collision contribution
                    # (relative flux × cross section), not by particle flux alone.
                    flux=(DEGENERACIES[i]*q[n]**2*qw[n]*f[i,n]
                          *partner[:,None]*wm[None,:]*vm*sigma)
                    total_i[i]+=float(np.sum(flux))
                    covered_i[i]+=float(np.sum(flux*inside))
        gamma_over_H=gamma/(self.H_Mpc_inv(a)*MPC_INV_TO_GEV)
        coverage_by=np.divide(covered_i,total_i,out=np.zeros(6),where=total_i>0)
        coverage=float(np.min(coverage_by))
        return gamma_over_H,coverage,coverage_by

    def _rho_shape_ratio(self,a):
        return self.source.moments(a)[0]/self.source.moments(1.0)[0]

    def compute_report(self,n_a=48,n_q=24,mu_order=20,max_k_Mpc_inv=0.2,
                       endpoint_limit=0.1,coverage_limit=0.98):
        a0=float(self.source.a_grid[0]); akd=self.source.a_kinetic_endpoint
        vmin=float(self.transport.velocity_km_s[0]); vmax=float(self.transport.velocity_km_s[-1])
        aa=np.unique(np.concatenate((np.geomspace(a0,akd,max(12,n_a//2)),
            np.geomspace(akd,1.0,max(24,n_a//2)),[akd])))
        qfull=self.source.q_grid_GeV
        qmin=max(float(qfull[1]),float(qfull[-1])*1e-7); qmax=float(qfull[-1])
        x,w=np.polynomial.legendre.leggauss(n_q); t=.5*(x+1)
        q=qmin*(qmax/qmin)**t; qw=.5*w*q*np.log(qmax/qmin)
        allrate=[]; q99=[]; means=[]; coverage_history=[]; coverage_species=[]
        for a in aa:
            ratio,cov,csp=self.rate_at(float(a),q,qw,mu_order)
            f=self.source.distribution_at(float(a),q)
            weights=DEGENERACIES[:,None]*q[None,:]**2*qw[None,:]*f
            per=np.asarray([_weighted_percentile(ratio[i],weights[i],.99) for i in range(6)])
            allrate.append(ratio); q99.append(float(np.max(per)))
            means.append(float(np.sum(ratio*weights)/max(np.sum(weights),1e-300)))
            coverage_history.append(cov); coverage_species.append(csp)
        rates=np.asarray(allrate); q99=np.asarray(q99)
        endpoint_q99=float(np.interp(np.log(akd),np.log(aa),q99))
        post=np.flatnonzero(aa>=akd*(1-1e-12))
        chosen=None
        for idx in post:
            if np.all(q99[idx:]<endpoint_limit): chosen=int(idx); break
        if chosen is None:
            astart=float(aa[-1]); start_rate=float(q99[-1]); maxpost=float(np.max(q99[post])) if len(post) else start_rate
            kh=float("inf"); radfrac=0.0
        else:
            astart=float(aa[chosen]); start_rate=float(q99[chosen]); maxpost=float(np.max(q99[chosen:]))
            Hconf=astart*self.H0_Mpc_inv*np.sqrt(
                self.omega_r/astart**4+self.omega_b/astart**3+
                self.omega_D*self._rho_shape_ratio(astart)+self.omega_lambda)
            kh=max_k_Mpc_inv/Hconf
            e2=self.omega_r/astart**4+self.omega_b/astart**3+self.omega_D*self._rho_shape_ratio(astart)+self.omega_lambda
            radfrac=(self.omega_r/astart**4)/e2
        mask=aa<=astart*(1+1e-12)
        csp=np.min(np.asarray(coverage_species)[mask],axis=0) if np.any(mask) else np.zeros(6)
        coverage=float(np.min(csp))
        passed=(chosen is not None and start_rate<endpoint_limit and maxpost<endpoint_limit and
                coverage>=coverage_limit and kh<1e-2 and radfrac>=0.9999 and np.all(np.isfinite(rates)))
        return DecouplingReport(
            aa.tolist(),q.tolist(),rates.tolist(),q99.tolist(),means,
            coverage,csp.tolist(),float(akd),astart,endpoint_q99,start_rate,maxpost,
            float(max_k_Mpc_inv),float(kh),float(radfrac),float(kh**2) if np.isfinite(kh) else float("inf"),
            bool(passed),CANONICAL_OMEGA_D_H2,self.source.source_sha256,
            self.transport.source_sha256,self.variant,
            {"pair_count":21,"species_count":6,"variant_count":2,"velocity_node_count":10,
             "transport_variant_index":self.variant_index,"transport_variant":self.variant,
             "kinetic_input_kind":"R27 effective Yukawa transport moments",
             "identical_pair_moment":"sigma_V","mixed_pair_moment":"sigma_T",
             "coverage_by_species":csp.tolist(),"coverage_by_species_history":np.asarray(coverage_species).tolist(),
             "a_grid_for_coverage_history":aa.tolist(),"relative_velocity_domain_km_s":[vmin,vmax],
             "per_mass_cross_section_converted_with_pair_mean_mass":True,
             "transport_mass_convention":self.transport_mass_convention,
             "velocity_interpolation_policy":"linear interpolation inside R27 nodes; constant endpoint hold outside for diagnostic rates only",
             "velocity_coverage_policy":"coverage is the cross-section-weighted collision-rate fraction inside the original tabulated interval; extrapolated contributions never count as covered",
             "edge_extrapolation_is_physical_input":False,
             "edge_extrapolated_flux_fraction_by_species":(1.0-np.asarray(csp,float)).tolist(),
             "full_collision_operator_injected_into_metric_hierarchy":False,
             "no_occupation_rescaling":True,"no_mcmc":True})
