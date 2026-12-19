"""Momentum-resolved A31 elastic rates and kinetic-decoupling gate."""
from __future__ import annotations
from dataclasses import dataclass,asdict
from pathlib import Path
import json
import numpy as np
from dqg_a31_sources import A31OccupationSource,PhysicalAmplitudeArchive,DEGENERACIES,CANONICAL_OMEGA_D_H2
from dqg_jordan_metric_perturbations import MPC_INV_TO_GEV

@dataclass
class DecouplingReport:
    a_grid:list
    q_grid_GeV:list
    gamma_over_H:list
    weighted_q99_gamma_over_H:list
    weighted_mean_gamma_over_H:list
    amplitude_coverage_fraction:float
    amplitude_coverage_by_species:list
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
    amplitude_sha256:str
    details:dict
    def as_dict(self): return asdict(self)
    def write_json(self,path): Path(path).write_text(json.dumps(self.as_dict(),indent=2))

def _weighted_percentile(v,w,p):
    v=np.asarray(v,float).ravel(); w=np.asarray(w,float).ravel()
    m=np.isfinite(v)&np.isfinite(w)&(w>0)
    if not np.any(m): return 0.0
    v=v[m]; w=w[m]; order=np.argsort(v); v=v[order]; w=w[order]
    return float(np.interp(p,np.cumsum(w)/np.sum(w),v))

class A31PhysicalCollisionRates:
    """Evaluate all 21 differential-amplitude blocks over the six-state bath."""
    def __init__(self,source:A31OccupationSource,amplitudes:PhysicalAmplitudeArchive,
                 H0_km_s_Mpc=67.4,omega_b_h2=0.02237,T_cmb_K=2.7255,N_eff=3.044):
        self.source=source; self.amplitudes=amplitudes
        self.H0=float(H0_km_s_Mpc); self.h=self.H0/100
        self.omega_b=float(omega_b_h2)/self.h**2
        og=2.4728e-5*(T_cmb_K/2.7255)**4
        self.omega_r=og*(1+0.22710731766*N_eff)/self.h**2
        self.omega_D=CANONICAL_OMEGA_D_H2/self.h**2
        self.omega_lambda=1-self.omega_b-self.omega_r-self.omega_D
        if self.omega_lambda<=0: raise ValueError("Flat reference background has non-positive vacuum density")
        self.H0_Mpc_inv=self.H0/299792.458
        self.sigma_tables=[]
        for pi,(i,j) in enumerate(amplitudes.pair_order):
            s0,sT,sV=amplitudes.transport_moments(pi,amplitudes.s_grid_GeV2,identical_pair=(i==j),quadrature_order=64)
            table=sV if i==j else sT
            if not np.all(np.isfinite(table)) or np.any(table<0): raise FloatingPointError(f"Invalid physical transport pair {(i,j)}")
            self.sigma_tables.append(table)

    def sigma_T(self,i,j,s):
        idx=self.amplitudes.pair_index(i,j)
        return np.interp(np.asarray(s,float),self.amplitudes.s_grid_GeV2,self.sigma_tables[idx],left=0.0,right=0.0)

    def H_Mpc_inv(self,a):
        rho,_,_,_=self.source.moments(a); rho0,_,_,_=self.source.moments(1.0)
        shape=rho/rho0
        e2=self.omega_r/a**4+self.omega_b/a**3+self.omega_D*shape+self.omega_lambda
        return self.H0_Mpc_inv*np.sqrt(e2)

    def rate_at(self,a,q_nodes_GeV,q_weights_GeV,mu_order=20):
        q=np.asarray(q_nodes_GeV,float); qw=np.asarray(q_weights_GeV,float)
        if q.ndim!=1 or q.shape!=qw.shape or np.any(q<=0) or np.any(qw<=0): raise ValueError("q nodes and weights must be positive vectors")
        f=self.source.distribution_at(a,q); p=q/a
        mu,muw=np.polynomial.legendre.leggauss(mu_order); wm=0.5*muw
        gamma=np.zeros((6,len(q)))
        total_i=np.zeros(6); covered_i=np.zeros(6)
        for i in range(6):
            mi=self.source.masses_GeV[i]; E1=np.sqrt(p*p+mi*mi)
            for j in range(6):
                mj=self.source.masses_GeV[j]; E2=np.sqrt(p*p+mj*mj)
                sig_for_pair=self.sigma_T(i,j,np.asarray([mi*mi+mj*mj+2*mi*mj]))
                # Use per test particle q1; integrate every partner momentum q2 and angle.
                for n,(p1,e1) in enumerate(zip(p,E1)):
                    dot=e1*E2[:,None]-p1*p[:,None]*mu[None,:]
                    s=mi*mi+mj*mj+2*dot
                    vm=np.sqrt(np.maximum(dot*dot-mi*mi*mj*mj,0))/np.maximum(e1*E2[:,None],1e-300)
                    sig=self.sigma_T(i,j,s)
                    inside=(s>=self.amplitudes.s_grid_GeV2[0])&(s<=self.amplitudes.s_grid_GeV2[-1])
                    partner=DEGENERACIES[j]*q*q*qw*f[j]/(2*np.pi**2*a**3)
                    gamma[i,n]+=np.sum(partner[:,None]*wm[None,:]*vm*sig)
                    flux=DEGENERACIES[i]*q[n]**2*qw[n]*f[i,n]*partner[:,None]*wm[None,:]*vm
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
            Hconf=astart*self.H_Mpc_inv(astart)
            kh=max_k_Mpc_inv/Hconf
            e2=self.omega_r/astart**4+self.omega_b/astart**3+self.omega_D*self._rho_shape_ratio(astart)+self.omega_lambda
            radfrac=(self.omega_r/astart**4)/e2
        mask=aa<=astart*(1+1e-12)
        csp=np.min(np.asarray(coverage_species)[mask],axis=0) if np.any(mask) else np.zeros(6)
        coverage=float(np.min(csp))
        passed=(chosen is not None and start_rate<endpoint_limit and maxpost<endpoint_limit and coverage>=coverage_limit and kh<1e-2 and radfrac>=0.9999 and np.all(np.isfinite(rates)))
        return DecouplingReport(
            aa.tolist(),q.tolist(),rates.tolist(),q99.tolist(),means,
            coverage,csp.tolist(),float(akd),astart,endpoint_q99,start_rate,maxpost,
            float(max_k_Mpc_inv),float(kh),float(radfrac),float(kh**2) if np.isfinite(kh) else float("inf"),
            bool(passed),CANONICAL_OMEGA_D_H2,self.source.source_sha256,self.amplitudes.source_sha256,
            {"pair_count":21,"species_count":6,"endpoint_limit":endpoint_limit,
             "coverage_limit":coverage_limit,"amplitude_coverage_by_species":csp.tolist(),
             "no_occupation_rescaling":True,"no_mcmc":True})
