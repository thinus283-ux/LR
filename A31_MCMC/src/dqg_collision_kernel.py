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

    def rate_at(self,a,q_nodes_GeV,q_weights_GeV,mu_order=20,return_integrals=False):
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
        if return_integrals:
            return gamma_over_H,coverage,coverage_by,total_i,covered_i
        return gamma_over_H,coverage,coverage_by

    def _rho_shape_ratio(self,a):
        return self.source.moments(a)[0]/self.source.moments(1.0)[0]

    def compute_report(self,n_a=48,n_q=24,mu_order=20,max_k_Mpc_inv=0.2,
                       endpoint_limit=0.1,coverage_limit=0.98):
        """Check elastic transport after the R3 chemical freeze-out marker.

        R3 v2 ends its A44 3-to-2 chemical network at x=M0/T_D=150 and then
        stores a fixed-comoving-q background tail. That marker is not an
        independently computed elastic 2-to-2 kinetic-decoupling epoch.
        R27 elastic rates therefore determine a separate later kinetic
        decoupling candidate. If the candidate is late, perturbation modes
        must be evolved with a physical collisional operator through horizon
        entry before any collisionless CLASS handoff is allowed.

        Velocity coverage is reported as the collision-event-weighted fraction
        of the R27 optical-depth integral over the post-endpoint interval up to
        the first persistent low-rate crossing. Taking the minimum of the
        instantaneous coverage at every epoch would force zero whenever the
        thermal distribution lies outside the finite tabulated velocity band,
        even when those epochs contribute negligible collision depth.
        """
        a0=float(self.source.a_grid[0]); a_chem=self.source.a_chemical_endpoint
        vmin=float(self.transport.velocity_km_s[0]); vmax=float(self.transport.velocity_km_s[-1])
        aa=np.unique(np.concatenate((np.geomspace(a0,a_chem,max(12,n_a//2)),
            np.geomspace(a_chem,1.0,max(24,n_a//2)),[a_chem])))
        qfull=self.source.q_grid_GeV
        qmin=max(float(qfull[1]),float(qfull[-1])*1e-7); qmax=float(qfull[-1])
        x,w=np.polynomial.legendre.leggauss(n_q); t=.5*(x+1)
        q=qmin*(qmax/qmin)**t; qw=.5*w*q*np.log(qmax/qmin)
        allrate=[]; q99=[]; means=[]; coverage_history=[]
        total_collision_weight=[]; covered_collision_weight=[]
        for a in aa:
            ratio,cov,csp,total_i,covered_i=self.rate_at(
                float(a),q,qw,mu_order,return_integrals=True)
            f=self.source.distribution_at(float(a),q)
            weights=DEGENERACIES[:,None]*q[None,:]**2*qw[None,:]*f
            per=np.asarray([_weighted_percentile(ratio[i],weights[i],.99) for i in range(6)])
            allrate.append(ratio); q99.append(float(np.max(per)))
            means.append(float(np.sum(ratio*weights)/max(np.sum(weights),1e-300)))
            coverage_history.append(csp)
            total_collision_weight.append(total_i)
            covered_collision_weight.append(covered_i)

        rates=np.asarray(allrate); q99=np.asarray(q99)
        coverage_history=np.asarray(coverage_history,float)
        total_collision_weight=np.asarray(total_collision_weight,float)
        covered_collision_weight=np.asarray(covered_collision_weight,float)
        source_index=int(np.argmin(np.abs(aa-a_chem)))
        if not np.isclose(aa[source_index],a_chem,rtol=0,atol=1e-14):
            raise ArithmeticError("R3 kinetic endpoint is absent from the collision-rate grid")
        post=np.flatnonzero(aa>=a_chem*(1-1e-12))
        if not len(post):
            raise ArithmeticError("The collision-rate grid contains no post-endpoint samples")

        candidate_index=None
        for idx in post:
            if np.all(q99[idx:]<endpoint_limit):
                candidate_index=int(idx)
                break
        candidate_found=candidate_index is not None
        if candidate_index is None:
            candidate_index=len(aa)-1
        candidate_a=float(aa[candidate_index])
        candidate_q99=float(q99[candidate_index])
        endpoint_q99=float(q99[source_index])
        maximum_post=float(np.max(q99[post]))

        # Evaluate the later elastic-decoupling candidate against the requested
        # k range. If it is sub-horizon, a collisionless CLASS run cannot be
        # initialized there from primordial adiabatic initial conditions.
        candidate_e2=(
            self.omega_r/candidate_a**4+self.omega_b/candidate_a**3+
            self.omega_D*self._rho_shape_ratio(candidate_a)+self.omega_lambda)
        candidate_Hconf=candidate_a*self.H0_Mpc_inv*np.sqrt(candidate_e2)
        candidate_kh=float(max_k_Mpc_inv/candidate_Hconf)
        candidate_radfrac=float((self.omega_r/candidate_a**4)/candidate_e2)

        # This is the initial surface for collisional perturbation evolution,
        # not an assertion that the particles are already collisionless.
        hierarchy_start=float(a_chem)
        Hconf=hierarchy_start*self.H0_Mpc_inv*np.sqrt(
            self.omega_r/hierarchy_start**4+self.omega_b/hierarchy_start**3+
            self.omega_D*self._rho_shape_ratio(hierarchy_start)+self.omega_lambda)
        kh=float(max_k_Mpc_inv/Hconf)
        e2=self.omega_r/hierarchy_start**4+self.omega_b/hierarchy_start**3+\
           self.omega_D*self._rho_shape_ratio(hierarchy_start)+self.omega_lambda
        radfrac=float((self.omega_r/hierarchy_start**4)/e2)

        # Integrate collision-event weights in d ln(a), dividing by H. The
        # numerator contains only events whose relative speeds lie in the
        # original R27 table; endpoint-held diagnostic contributions remain
        # in the denominator and never count as measured coverage.
        tail_mask=(aa>=a_chem*(1-1e-12))&(aa<=candidate_a*(1+1e-12))
        tail_a=aa[tail_mask]
        H_GeV=np.asarray([self.H_Mpc_inv(float(a))*MPC_INV_TO_GEV for a in tail_a])
        total_over_H=total_collision_weight[tail_mask]/H_GeV[:,None]
        covered_over_H=covered_collision_weight[tail_mask]/H_GeV[:,None]
        if len(tail_a)>=2:
            tau_total=np.trapezoid(total_over_H,x=np.log(tail_a),axis=0)
            tau_covered=np.trapezoid(covered_over_H,x=np.log(tail_a),axis=0)
        else:
            tau_total=total_over_H[0]
            tau_covered=covered_over_H[0]
        coverage_by=np.divide(tau_covered,tau_total,out=np.zeros(6),where=tau_total>0)
        coverage=float(np.min(coverage_by))
        minimum_instantaneous_coverage=np.min(coverage_history[tail_mask],axis=0)
        collisionless_tail_justified=bool(
            endpoint_q99<endpoint_limit and maximum_post<endpoint_limit)
        passed=bool(
            candidate_found and collisionless_tail_justified and
            coverage>=coverage_limit and kh<1e-2 and radfrac>=0.9999 and
            np.all(np.isfinite(rates)))

        return DecouplingReport(
            aa.tolist(),q.tolist(),rates.tolist(),q99.tolist(),means,
            coverage,coverage_by.tolist(),float(a_chem),hierarchy_start,
            endpoint_q99,endpoint_q99,maximum_post,
            float(max_k_Mpc_inv),kh,radfrac,float(kh**2),
            passed,CANONICAL_OMEGA_D_H2,self.source.source_sha256,
            self.transport.source_sha256,self.variant,
            {"pair_count":21,"species_count":6,"variant_count":2,"velocity_node_count":int(len(self.transport.velocity_km_s)),
             "transport_variant_index":self.variant_index,"transport_variant":self.variant,
             "kinetic_input_kind":self.transport.metadata.get("input_kind","R27 effective Yukawa transport moments"),
             "identical_pair_moment":"sigma_V","mixed_pair_moment":"sigma_T",
             "coverage_by_species":coverage_by.tolist(),
             "coverage_by_species_history":coverage_history.tolist(),
             "minimum_instantaneous_coverage_by_species":minimum_instantaneous_coverage.tolist(),
             "a_grid_for_coverage_history":aa.tolist(),
             "collision_weight_total_over_H_by_species_history":(total_collision_weight/np.asarray(
                 [self.H_Mpc_inv(float(a))*MPC_INV_TO_GEV for a in aa])[:,None]).tolist(),
             "collision_weight_covered_over_H_by_species_history":(covered_collision_weight/np.asarray(
                 [self.H_Mpc_inv(float(a))*MPC_INV_TO_GEV for a in aa])[:,None]).tolist(),
             "collision_optical_depth_total_by_species":np.asarray(tau_total,float).tolist(),
             "collision_optical_depth_covered_by_species":np.asarray(tau_covered,float).tolist(),
             "coverage_integration_interval_a":[float(a_chem),candidate_a],
             "coverage_integration_method":"collision-event-weighted integral in d ln(a), post-R3-endpoint only",
             "relative_velocity_domain_km_s":[vmin,vmax],
             "transport_source_metadata":dict(self.transport.metadata),
             "per_mass_cross_section_converted_with_pair_mean_mass":True,
             "transport_mass_convention":self.transport_mass_convention,
             "velocity_interpolation_policy":"linear interpolation inside the selected source velocity nodes; constant endpoint hold outside for diagnostic rates only",
             "velocity_coverage_policy":"post-endpoint coverage is the collision-event-weighted fraction of the integrated R27 collision depth supported by the original tabulated interval; edge-held contributions are excluded from the covered numerator",
             "edge_extrapolation_is_physical_input":False,
             "edge_extrapolated_flux_fraction_by_species":(1.0-coverage_by).tolist(),
             "source_tail_collisionless_justified":collisionless_tail_justified,
             "source_tail_collisionless_threshold":float(endpoint_limit),
             "source_endpoint_gamma_over_H_q99":endpoint_q99,
             "maximum_post_endpoint_gamma_over_H_q99":maximum_post,
             "first_persistent_collisionless_candidate_a":candidate_a,
             "first_persistent_collisionless_candidate_found":bool(candidate_found),
             "first_persistent_low_rate_diagnostic_candidate_a":candidate_a,
             "candidate_gamma_over_H_q99":candidate_q99,
             "first_persistent_low_rate_diagnostic_candidate_a":candidate_a,
             "candidate_is_physical_kinetic_decoupling_time":False,
             "candidate_uses_frozen_R3_occupation":True,
             "candidate_k_over_conformal_H_for_requested_k_max":candidate_kh,
             "candidate_radiation_fraction":candidate_radfrac,
             "candidate_is_superhorizon_for_requested_k_range":bool(candidate_kh<1e-2),
             "r3_endpoint_type":"A44 3-to-2 chemical freeze-out marker at x=M0/T_D=150",
             "r3_endpoint_is_elastic_kinetic_decoupling":False,
             "hierarchy_start_role":"initial surface for collisional perturbation evolution; not a collisionless CLASS start",
             "r27_transport_role":"elastic 2-to-2 effective transport moments",
             "full_q_angle_collision_operator_available_in_runner":False,
             "full_collision_operator_injected_into_metric_hierarchy":False,
             "no_occupation_rescaling":True,"no_mcmc":True})
