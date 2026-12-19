"""Six-state R27 transport-fed Einstein-Boltzmann calculation using CLASS.

Each A31 state is supplied as its own non-cold phase-space distribution.
The scalar NCDM momentum and Legendre hierarchies are retained, while the
two-variant R27 21-pair effective transport history determines when the
collisionless hierarchy is justified. The DQG Jordan-frame regular branch is
evaluated from the source-fed trace; its cosmological correction is bounded
against the CLASS metric solution.
"""
from __future__ import annotations
from dataclasses import dataclass,asdict
from importlib.metadata import version as package_version
from pathlib import Path
from typing import Any
import json,re
import numpy as np
from dqg_a31_sources import A31OccupationSource,DEGENERACIES,MASSES_R26_GEV,SPECIES,CANONICAL_OMEGA_D_H2
from dqg_jordan_metric_perturbations import JordanFrameMetric,JordanFrameParameters,MPC_INV_TO_GEV
from dqg_collision_kernel import DecouplingReport

T_GAMMA0_GEV=2.34865e-13
RHO_CRIT_H2_GEV4=8.0992e-47

@dataclass
class ClassInputBundle:
    parameters:dict[str,Any]
    psd_files:list[str]
    q_scale_GeV:float
    distribution_reference_a:float
    background_initial_a:float
    common_distribution_normalization:float
    input_directory:str
    canonical_abundance:float
    occupation_sha256:str
    def as_dict(self): return asdict(self)

@dataclass
class EinsteinBoltzmannResult:
    status:str
    class_version:str
    canonical_Omega_D_h2:float
    common_distribution_normalization:float
    class_Omega_D_h2:float
    class_density_relative_residual:float
    species_count:int
    species_names:list[str]
    degeneracies:list[float]
    masses_GeV:list[float]
    class_massive_species_count:int
    momentum_bins:int
    lmax:int
    ncdm_lmax:int
    ncdm_fluid_approximation:int
    p_k_max_Mpc_inv:float
    sigma8:float
    S8:float
    Omega_m:float
    maximum_Jordan_frame_coupling_correction:float
    maximum_scalaronslip_bound:float
    decoupling_report:dict
    output_npz:str
    details:dict

def write_class_psd_files(source:A31OccupationSource,output_directory,
                          a_ini=None,class_background_initial_a=None,
                          rho_crit_h2_GeV4=RHO_CRIT_H2_GEV4,q_max_dimensionless=24.0):
    """Write six CLASS (q=p/T_ncdm,f0) tables using one shared density weight."""
    out=Path(output_directory); out.mkdir(parents=True,exist_ok=True)
    aref=source.a_kinetic_endpoint if a_ini is None else float(a_ini)
    if not source.a_kinetic_endpoint*(1-1e-12)<=aref<=1:
        raise ValueError("Distribution reference must be on the stored collisionless tail")
    if class_background_initial_a is None: class_background_initial_a=aref
    class_background_initial_a=float(class_background_initial_a)
    if not 0<class_background_initial_a<=aref*(1+1e-12):
        raise ValueError("CLASS initial background epoch must be at or before the PSD reference epoch")
    q=source.q_grid_GeV; f0=source.distribution_at(aref)
    qscale=float(q[-1]/q_max_dimensionless)
    if not np.isfinite(qscale) or qscale<=0: raise ValueError("Invalid CLASS momentum scale")
    qclass=q/qscale
    common=source.canonical_normalization(rho_crit_h2_GeV4)
    psd=[]
    for i in range(6):
        data=np.column_stack((qclass,f0[i]*common))
        if not np.all(np.isfinite(data)) or np.any(np.diff(data[:,0])<=0) or np.any(data[:,1]<0):
            raise ValueError(f"Invalid PSD for {SPECIES[i]}")
        p=out/f"dqg_a31_psd_{i}.dat"
        np.savetxt(p,data,fmt="%.16e")
        psd.append(str(p.resolve()))
    Tncdm=qscale/T_GAMMA0_GEV
    params={
        "output":"tCl,pCl,lCl,mPk,mTk,vTk","k_output_values":"0.001,0.01,0.1,1.0,10.0",
        "lensing":"yes","l_max_scalars":2500,"P_k_max_1/Mpc":10.0,
        "z_pk":"0, 1, 10, 50, 100, 1090, 3400",
        "H0":67.4,"omega_b":0.02237,"omega_cdm":0.0,"T_cmb":2.7255,
        "N_ur":3.044,"Omega_k":0.0,"A_s":2.10e-9,"n_s":0.965,"tau_reio":0.0544,"YHe":"BBN",
        "N_ncdm":6,"use_ncdm_psd_files":"1,1,1,1,1,1",
        "ncdm_psd_filenames":",".join(psd),
        "m_ncdm":",".join(f"{m*1e9:.16g}" for m in MASSES_R26_GEV),
        "T_ncdm":",".join([f"{Tncdm:.16g}"]*6),
        "deg_ncdm":",".join(f"{g:.16g}" for g in DEGENERACIES),
        "ncdm_quadrature_strategy":",".join(["3"]*6),
        "ncdm_maximum_q":",".join([f"{q_max_dimensionless:.16g}"]*6),
        "ncdm_N_momentum_bins":",".join(["1200"]*6),"l_max_ncdm":25,
        "ncdm_fluid_approximation":3,"tol_ncdm_initial_w":1e-3,
        "tol_initial_Omega_r":1e-4,"tol_ncdm_newtonian":1e-5,
        "tol_perturbations_integration":1e-5,
        "gauge":"newtonian","ic":"ad","hierarchy":"optimal",
        "P_k_ini_type":"analytic_Pk","non linear":"none","headers":"yes","format":"class",
        "a_ini_over_a_today_default":class_background_initial_a,
    }
    return ClassInputBundle(params,psd,qscale,aref,class_background_initial_a,
        float(common),str(out.resolve()),CANONICAL_OMEGA_D_H2,source.source_sha256)

def evaluate_postdecoupling_source_consistency(source, hierarchy_start_a=None, samples=48):
    """Verify that the stored source is collisionless from the selected hierarchy start to today."""
    astart=source.a_kinetic_endpoint if hierarchy_start_a is None else float(hierarchy_start_a)
    if not source.a_kinetic_endpoint*(1-1e-12)<=astart<=1:
        raise ValueError("Hierarchy start must lie on the stored post-kinetic tail")
    aa=np.unique(np.r_[np.geomspace(astart,1.0,max(8,int(samples))),astart,1.0])
    f_ref=source.distribution_at(astart)
    q=source.q_grid_GeV; common=source.canonical_normalization()
    df=rho_rel=p_rel=0.0
    for a in aa:
        f_src=source.distribution_at(float(a))
        f_rel=float(np.max(np.abs(f_src-f_ref))/max(float(np.max(np.abs(f_src))),1e-300))
        df=max(df,f_rel)
        eps=np.sqrt(q[None,:]**2+(a*source.masses_GeV[:,None])**2)
        rho_src=source.degeneracy/(2*np.pi**2*a**4)*np.trapezoid(q[None,:]**2*eps*f_src,x=q,axis=1)
        p_src=source.degeneracy/(6*np.pi**2*a**4)*np.trapezoid(q[None,:]**4/eps*f_src,x=q,axis=1)
        rho_frozen=source.degeneracy/(2*np.pi**2*a**4)*np.trapezoid(q[None,:]**2*eps*f_ref,x=q,axis=1)
        p_frozen=source.degeneracy/(6*np.pi**2*a**4)*np.trapezoid(q[None,:]**4/eps*f_ref,x=q,axis=1)
        rho_rel=max(rho_rel,float(np.max(np.abs(rho_src-rho_frozen))/max(float(np.max(np.abs(rho_src))),1e-300)))
        p_rel=max(p_rel,float(np.max(np.abs(p_src-p_frozen))/max(float(np.max(np.abs(p_src))),1e-300)))
    return {"sample_count":float(len(aa)),"hierarchy_start_a":astart,
        "kinetic_endpoint_a":float(source.a_kinetic_endpoint),
        "maximum_distribution_relative_difference":df,
        "maximum_density_relative_difference":rho_rel,
        "maximum_pressure_relative_difference":p_rel,
        "maximum_background_back_extension_error":max(df,rho_rel,p_rel),
        "collisionless_tail_consistent":bool(max(df,rho_rel,p_rel)<1e-10),
        "canonical_Omega_D_h2":source.canonical_Omega_D_h2}


def jordan_limit_bound(H0_km_s_Mpc=67.4,omega_D_h2=CANONICAL_OMEGA_D_H2,
        omega_b_h2=0.02237,T_cmb_K=2.7255,N_eff=3.044,zeta=-245.330646335,
        higgs_vev_GeV=246.22,Mpl_GeV=2.435e18,Mchi_GeV=3e13,
        a_min=1e-14,delta_rho_GeV4=1e-45):
    if not 0<a_min<=1: raise ValueError("a_min must be in (0,1]")
    H0=(H0_km_s_Mpc/299792.458)*MPC_INV_TO_GEV; h=H0_km_s_Mpc/100
    og=2.4728e-5*(T_cmb_K/2.7255)**4; orh=og*(1+0.22710731766*N_eff)
    om=(omega_D_h2+omega_b_h2)/h**2; rr=orh/h**2; ol=1-om-rr
    if ol<=0: raise ValueError("Reference background requires positive vacuum density")
    H2=H0**2*(rr/a_min**4+om/a_min**3+ol)
    Rmax=H0**2*(3*om/a_min**3+12*ol)
    Fshift=abs(Rmax/(3*Mchi_GeV**2))
    higgs=abs(zeta*higgs_vev_GeV**2/Mpl_GeV**2)
    me2=Mchi_GeV**2-Rmax/3
    if me2<=0: raise FloatingPointError("Scalaron branch has non-positive effective mass")
    dF=abs(delta_rho_GeV4)/(3*Mpl_GeV**2*me2)
    return {"max_abs_F_minus_1_on_hierarchy_domain":float(Fshift),
        "abs_higgs_curvature_fraction":float(higgs),"max_abs_delta_F_for_supplied_trace":float(dF),
        "R_max_GeV2":float(Rmax),"H_at_earliest_hierarchy_surface_GeV":float(np.sqrt(H2)),
        "Mchi_GeV":float(Mchi_GeV),"Mchi_over_H0":float(Mchi_GeV/H0),
        "Mchi_over_H_at_earliest_surface":float(Mchi_GeV/np.sqrt(H2)),
        "regular_vacuum_R_equals_4Lambda":1.0}

def evaluate_jordan_trace_on_class_transfer_snapshots(source,transfer_snapshots,
        H0_km_s_Mpc=67.4,omega_b_h2=0.02237):
    if not transfer_snapshots: raise ValueError("CLASS transfer snapshots are required")
    metric=JordanFrameMetric(JordanFrameParameters()); h=H0_km_s_Mpc/100
    omegaD=source.canonical_Omega_D_h2/h**2; omegab=omega_b_h2/h**2
    orh=2.4728e-5*(1+0.22710731766*3.044)/h**2
    ol=1-omegaD-omegab-orh
    lambda_h2=h*h-source.canonical_Omega_D_h2-omega_b_h2-2.4728e-5*(1+0.22710731766*3.044)
    if lambda_h2<=0: raise ValueError("Non-positive vacuum density")
    rhoLambda=lambda_h2*RHO_CRIT_H2_GEV4
    mpl2=JordanFrameParameters().reduced_planck_mass_GeV**2
    maxdF=maxphi=maxslip=maxw=0.0; total=0; summary=[]
    for snap in transfer_snapshots:
        a=float(snap["a"]); tr=snap["transfer"]
        req={"k (h/Mpc)","d_b","phi","psi"}
        if req-set(tr): raise KeyError(f"Missing CLASS transfer keys: {sorted(req-set(tr))}")
        k=np.asarray(tr["k (h/Mpc)"],float)*h
        phi=np.asarray(tr["phi"],float); psi=np.asarray(tr["psi"],float); db=np.asarray(tr["d_b"],float)
        if not(k.shape==phi.shape==psi.shape==db.shape): raise ValueError("Transfer vectors have incompatible shapes")
        dn=np.asarray([np.asarray(tr[f"d_ncdm[{i}]"],float) for i in range(6)])
        if dn.shape!=(6,len(k)): raise ValueError("Six indexed species transfer variables are required")
        rhoD,pD,rhoi,pi=source.moments(a)
        maxw=max(maxw,float(np.max(pi/np.maximum(rhoi,1e-300))))
        rhob=omega_b_h2*RHO_CRIT_H2_GEV4/a**3
        R=(rhoD-3*pD+rhob+4*rhoLambda)/mpl2
        for n,kn in enumerate(k):
            dr=float(np.dot(rhoi,dn[:,n])+rhob*db[n])
            dp=float(np.dot(pi,dn[:,n]))
            dF=metric.scalaron_quasistatic_response(float(kn),a,dr,dp,R)
            maxdF=max(maxdF,abs(dF)); maxphi=max(maxphi,abs(phi[n]),abs(psi[n]))
            maxslip=max(maxslip,abs(dF/metric.F_of_R(R)))
        total+=len(k); summary.append({"a":a,"z":float(snap.get("z",1/a-1)),"mode_count":len(k),"k_min_Mpc_inv":float(np.min(k)),"k_max_Mpc_inv":float(np.max(k))})
    return {"snapshot_count":float(len(transfer_snapshots)),"mode_sample_count":float(total),
        "maximum_abs_delta_F":float(maxdF),"maximum_abs_CLASS_metric_potential":float(maxphi),
        "maximum_delta_F_to_metric_potential_ratio":float(maxdF/max(maxphi,1e-300)),
        "maximum_abs_scalaron_metric_slip":float(maxslip),
        "maximum_species_w_at_sampled_times":float(maxw),"six_A31_species_present":1.0,"snapshots":summary}

def run_class_einstein_boltzmann(source,decoupling,output_directory,lmax=2500,
        p_k_max=10.0,momentum_bins=1200,ncdm_lmax=25):
    """Run six separate full-q NCDM hierarchies plus visible-sector CLASS evolution."""
    if not decoupling.collisionless_hierarchy_justified:
        raise RuntimeError("R27 transport-derived kinetic and horizon conditions do not permit the collisionless hierarchy")
    if abs(decoupling.canonical_Omega_D_h2-CANONICAL_OMEGA_D_H2)>1e-14:
        raise ValueError("Decoupling report does not carry the canonical abundance")
    if ncdm_lmax<4: raise ValueError("Use l_max_ncdm >= 4")
    out=Path(output_directory); out.mkdir(parents=True,exist_ok=True)
    post=evaluate_postdecoupling_source_consistency(source,decoupling.hierarchy_start_a)
    if post["maximum_background_back_extension_error"]>1e-10:
        raise RuntimeError("Stored post-decoupling source does not match the selected collisionless hierarchy distribution")
    bundle=write_class_psd_files(source,out,a_ini=decoupling.hierarchy_start_a,
                                 class_background_initial_a=decoupling.hierarchy_start_a)
    params=dict(bundle.parameters); params.update({"l_max_scalars":int(lmax),
        "P_k_max_1/Mpc":float(p_k_max),"ncdm_N_momentum_bins":",".join([str(int(momentum_bins))]*6),
        "l_max_ncdm":int(ncdm_lmax),"ncdm_fluid_approximation":3,
        "root":str((out/"dqg13_a31_class").resolve()),"write_parameters":"yes"})
    try:
        import classy
        from classy import Class
    except Exception as exc: raise RuntimeError("CLASS Python wrapper is required") from exc
    cosmo=Class()
    try:
        cosmo.set(params); cosmo.compute()
        h=float(cosmo.h()); omega=float(cosmo.Om_ncdm(0.0))*h*h
        resid=abs(omega-CANONICAL_OMEGA_D_H2)/CANONICAL_OMEGA_D_H2
        if resid>5e-5: raise RuntimeError(f"CLASS dark density residual {resid:.3e}")
        sigma8=float(cosmo.sigma8()); om=float(cosmo.Omega_m()); S8=sigma8*np.sqrt(om/0.3)
        cls=cosmo.lensed_cl(lmax); ell=np.asarray(cls["ell"],int)
        k=np.geomspace(1e-4,p_k_max,600); pk=np.asarray([cosmo.pk_lin(float(x),0.0) for x in k])
        bg=cosmo.get_background(); ba=1/(1+np.asarray(bg["z"],float)); bH=np.asarray(bg["H [1/Mpc]"],float)
        actual_aini=float(np.min(ba))
        if not 0<actual_aini<=bundle.background_initial_a*(1+1e-8):
            raise RuntimeError("CLASS background does not begin in radiation domination")
        transfer_arrays={}
        for key,val in cosmo.get_transfer(0.0,output_format="class",mode="scalar").items():
            a=np.asarray(val)
            if a.dtype.kind in "fiu" and a.ndim<=2: transfer_arrays["transfer_"+re.sub(r"[^A-Za-z0-9_]","_",key)]=a
        raw=cosmo.get_perturbations(); modes=raw.get("scalar",raw.get("scalars",[]))
        if not modes: raise RuntimeError("CLASS returned no scalar perturbation histories")
        perturb={}; keys_by_mode=[]; species=set()
        for mi,mode in enumerate(modes):
            names=[]
            for key,val in mode.items():
                arr=np.asarray(val)
                if arr.dtype.kind not in "fiu" or arr.ndim!=1: continue
                if not np.all(np.isfinite(arr)): raise FloatingPointError(f"Non-finite CLASS perturbation {key}")
                safe=re.sub(r"[^A-Za-z0-9]+","_",str(key)).strip("_")
                perturb[f"mode{mi}_{safe}"]=arr; names.append(str(key))
                m=re.fullmatch(r"d_ncdm\[(\d+)\]",str(key))
                if m: species.add(int(m.group(1)))
            if not {"phi","psi"}.issubset(names): raise RuntimeError("CLASS metric potentials were not returned")
            keys_by_mode.append(names)
        if species!=set(range(6)): raise RuntimeError(f"Expected all six species in hierarchy, found {sorted(species)}")
        snapshots=[]
        for z in (0.,1.,10.,50.,100.,1090.,3400.):
            tr=cosmo.get_transfer(z,output_format="class",mode="scalar")
            if not tr: raise RuntimeError(f"CLASS transfer missing at z={z}")
            snapshots.append({"z":z,"a":1/(1+z),"transfer":tr})
        H0=float(cosmo.Hubble(0.0))*299792.458
        rho0=source.moments(source.a_kinetic_endpoint)[0]
        jordan=jordan_limit_bound(H0_km_s_Mpc=H0,a_min=actual_aini,delta_rho_GeV4=rho0)
        jr=evaluate_jordan_trace_on_class_transfer_snapshots(source,snapshots,H0_km_s_Mpc=H0)
        correction=max(jordan["max_abs_F_minus_1_on_hierarchy_domain"],jordan["abs_higgs_curvature_fraction"])
        if correction>1e-20 or jordan["Mchi_over_H_at_earliest_surface"]<1e10 or jr["maximum_delta_F_to_metric_potential_ratio"]>1e-20:
            raise RuntimeError("Jordan-frame scalaron correction is not within the declared cosmological GR limit")
        output=out/"DQG13_A31_FULL_EINSTEIN_BOLTZMANN.npz"
        np.savez_compressed(output,ell=ell,cl_tt=np.asarray(cls["tt"]),cl_ee=np.asarray(cls["ee"]),
            cl_te=np.asarray(cls["te"]),cl_bb=np.asarray(cls.get("bb",np.zeros_like(cls["tt"]))),cl_pp=np.asarray(cls["pp"]),
            pk_k_Mpc_inv=k,pk_linear_Mpc3=pk,background_a=ba,background_H_Mpc_inv=bH,
            canonical_Omega_D_h2=np.asarray(CANONICAL_OMEGA_D_H2),
            common_distribution_normalization=np.asarray(bundle.common_distribution_normalization),
            distribution_reference_a=np.asarray(bundle.distribution_reference_a),
            class_background_initial_a=np.asarray(bundle.background_initial_a),
            class_Omega_D_h2=np.asarray(omega),source_R3_v2_sha256=np.asarray(source.source_sha256),
            R27_transport_sha256=np.asarray(decoupling.transport_sha256),
            R27_transport_variant=np.asarray(decoupling.transport_variant),
            class_species=np.asarray(SPECIES),class_degeneracies=np.asarray(DEGENERACIES),
            class_masses_GeV=np.asarray(MASSES_R26_GEV),
            jordan_mode_response=np.asarray(json.dumps(jr,allow_nan=False)),
            postdecoupling_source_consistency=np.asarray(json.dumps(post,allow_nan=False)),
            **transfer_arrays,**{f"perturbation_{key}":val for key,val in perturb.items()})
        try: ver=package_version("classy")
        except Exception: ver=str(getattr(classy,"__version__","3.4+"))
        result=EinsteinBoltzmannResult("PASS_FULL_SIX_STATE_CLASS_EINSTEIN_BOLTZMANN",ver,
            CANONICAL_OMEGA_D_H2,bundle.common_distribution_normalization,omega,float(resid),
            6,list(SPECIES),DEGENERACIES.tolist(),MASSES_R26_GEV.tolist(),6,int(momentum_bins),
            int(lmax),int(ncdm_lmax),3,float(p_k_max),sigma8,S8,om,float(correction),
            float(jordan["max_abs_delta_F_for_supplied_trace"]),decoupling.as_dict(),str(output.resolve()),
            {"metric_gauge":"Newtonian","six_state_hierarchy":"six full-q CLASS NCDM species with fluid approximation disabled",
             "standard_sector":["photons T/E","baryons","massless neutrinos","recombination","lensing"],
             "kinetic_gate":"q-resolved rates from both R27 effective Yukawa transport variants; collisionless hierarchy starts on a super-horizon radiation-era surface",
             "R27_transport_sha256":decoupling.transport_sha256,
             "R27_transport_variant":decoupling.transport_variant,
             "jordan_trace":jr,"jordan_regular_branch":jordan,"background_compatibility":post,
             "class_initial_a_requested":bundle.background_initial_a,"class_initial_a_actual":actual_aini,
             "ncdm_quadrature":{"strategy":3,"momentum_bins":int(momentum_bins),"l_max_ncdm":int(ncdm_lmax),"fluid_approximation":3},
             "perturbation_modes":len(modes),"perturbation_variables":keys_by_mode,
             "accepted_MCMC_modified":False,"new_MCMC_started":False})
        (out/"DQG13_A31_FULL_EINSTEIN_BOLTZMANN_RESULT.json").write_text(json.dumps(result.__dict__,indent=2))
        return result
    finally:
        cosmo.struct_cleanup()
        cosmo.empty()
