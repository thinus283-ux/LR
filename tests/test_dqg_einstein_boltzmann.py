"""Numerical-contract tests for the DQG 1.3 six-state Einstein-Boltzmann solver."""
from __future__ import annotations
import ast,json,tempfile,zipfile
from pathlib import Path
import numpy as np
from dqg_a31_sources import A31OccupationSource,PhysicalAmplitudeArchive,CANONICAL_OMEGA_D_H2,COMMON_SCALE_R26,DEGENERACIES,MASSES_R26_GEV
from dqg_jordan_metric_perturbations import JordanFrameMetric,JordanFrameParameters
from dqg_collision_kernel import A31PhysicalCollisionRates
from dqg_class_eb import write_class_psd_files,jordan_limit_bound,evaluate_jordan_trace_on_class_transfer_snapshots,evaluate_postdecoupling_source_consistency

def synthetic_inputs(tmp):
    a=np.geomspace(1e-8,1.0,459); q=np.linspace(0,2e-9,161)
    x=q[None,:]/3e-10; shape=np.exp(-x*x)
    weights=np.asarray([1,.7,.5,.4,.3,.2])[:,None]
    f=np.asarray([.2*(max(ai,1e-8)/1e-8)**(-.1)*shape*weights for ai in a])
    f[359:]=f[358]
    meta={"masses_GeV":(MASSES_R26_GEV/COMMON_SCALE_R26).tolist(),
          "degeneracies":DEGENERACIES.astype(int).tolist(),
          "species":["G_0++_gs","Gstar_0++_ex1","T_2++_gs","P_0-+_gs","U_2-+_gs","Tstar_2++_ex1"]}
    occ=tmp/"occupation.npz"
    np.savez_compressed(occ,a_grid=a,q_grid_GeV=q,f_grid=f,T_D_grid_GeV=np.geomspace(1e-3,1e-12,len(a)),metadata_json=np.asarray(json.dumps(meta)))
    s=np.linspace(1.05,6,128); mu=np.linspace(-1,1,33)
    pairs=[[i,j] for i in range(6) for j in range(i,6)]
    amp_meta={"spin_averaged":True,"identical_final_state_factor_included":True,"canonical_pair_order":pairs}
    amp=tmp/"amplitudes.npz"
    np.savez_compressed(amp,s_grid_GeV2=s,cos_theta_grid=mu,M2_ij=np.full((21,len(s),len(mu)),1e-3),metadata_json=np.asarray(json.dumps(amp_meta)))
    return occ,amp

def test_shortlist_index_resolves_source_paths():
    from pathlib import Path
    import importlib.util
    runner=Path(__file__).resolve().parents[1]/"A31_MCMC/colab/DQG13_A31_Test_7_Run.py"
    ast.parse(runner.read_text(encoding="utf-8"),filename=str(runner))
    spec=importlib.util.spec_from_file_location("dqg_test7_run",runner)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    with tempfile.TemporaryDirectory(prefix="dqg_index_") as td:
        root=Path(td); target=root/"physical_A31_21pair_amplitudes.npz"
        target.write_bytes(b"synthetic archive path marker")
        index=root/"shortlist.zip"
        payload={"physical_elastic_amplitudes":{
            "file_name":target.name,"path":str(target),
            "metadata":{"spin_averaged":True,"canonical_pair_order":"21 unordered pairs"}}}
        with zipfile.ZipFile(index,"w",compression=zipfile.ZIP_DEFLATED) as z:
            z.writestr("A31_PRODUCTION_SHORTLIST.json",json.dumps(payload))
            z.writestr("A31_PRODUCTION_SHORTLIST.txt",f"physical amplitude file: {target}")
        refs,text=module._candidate_files_from_index(index)
        relevant=[x for x in refs if str(x["value"]).endswith(".npz") or x.get("relevant")]
        assert relevant
        assert any(str(target) in x["value"] for x in relevant)

def run_all():
    with tempfile.TemporaryDirectory(prefix="dqg13_eb_") as td:
        tmp=Path(td); occ,amp=synthetic_inputs(tmp)
        src=A31OccupationSource.load(occ)
        assert src.f_grid.shape==(459,6,161)
        assert np.array_equal(src.degeneracy,DEGENERACIES)
        assert np.allclose(src.q_grid_GeV,np.linspace(0,2e-9,161)*COMMON_SCALE_R26)
        saved=src.f_grid.copy()
        rho,p,rhoi,pi=src.moments(1.0)
        assert np.isclose(rho/8.0992e-47,CANONICAL_OMEGA_D_H2,rtol=1e-12)
        assert np.all(rhoi>0) and np.all(pi>=0) and np.array_equal(saved,src.f_grid)
        norm=src.canonical_normalization()
        assert norm>0 and np.isclose(np.sum(src.species_omega_h2()),CANONICAL_OMEGA_D_H2,rtol=2e-13)
        amps=PhysicalAmplitudeArchive.load(amp)
        assert amps.M2.shape==(21,128,33) and len(amps.pair_order)==21
        sig0,sigT,sigV=amps.transport_moments(0,np.asarray([2.,3.]),quadrature_order=20)
        assert np.all(sig0>0) and np.all(sigT>0) and np.all(sigV>0)
        rates=A31PhysicalCollisionRates(src,amps)
        qn=np.geomspace(src.q_grid_GeV[2],src.q_grid_GeV[-1],8); qw=np.gradient(qn)
        ratio,cov,csp=rates.rate_at(1e-6,qn,qw,mu_order=8)
        assert ratio.shape==(6,8) and csp.shape==(6,) and np.all(np.isfinite(ratio)) and np.all(ratio>=0)
        assert 0<=cov<=1 and np.all((csp>=0)&(csp<=1))
        report=rates.compute_report(n_a=12,n_q=8,mu_order=8,max_k_Mpc_inv=.2,endpoint_limit=.1,coverage_limit=.98)
        assert len(report.amplitude_coverage_by_species)==6
        assert report.source_kinetic_endpoint_a==src.a_kinetic_endpoint
        assert report.hierarchy_start_a>=report.source_kinetic_endpoint_a
        bundle=write_class_psd_files(src,tmp/"class_psd",a_ini=src.a_kinetic_endpoint,
            class_background_initial_a=src.a_kinetic_endpoint)
        assert len(bundle.psd_files)==6 and bundle.common_distribution_normalization>0
        assert np.isclose(bundle.canonical_abundance,CANONICAL_OMEGA_D_H2)
        assert np.array_equal(np.asarray(bundle.parameters["deg_ncdm"].split(","),float),DEGENERACIES)
        assert int(bundle.parameters["N_ncdm"])==6
        assert int(bundle.parameters["l_max_ncdm"])==25
        assert int(bundle.parameters["ncdm_fluid_approximation"])==3
        assert bundle.parameters["gauge"]=="newtonian" and bundle.parameters["ic"]=="ad"
        assert "omega_ncdm" not in bundle.parameters
        for i,path in enumerate(bundle.psd_files):
            d=np.loadtxt(path); expected=src.distribution_at(src.a_kinetic_endpoint)[i]
            assert d.shape==(len(src.q_grid_GeV),2) and np.all(np.diff(d[:,0])>0) and np.all(d[:,1]>=0)
            assert np.allclose(d[:,1],expected*norm,rtol=1e-14,atol=0)
        assert np.isclose(bundle.distribution_reference_a,src.a_kinetic_endpoint)
        assert np.isclose(bundle.background_initial_a,src.a_kinetic_endpoint)
        assert float(bundle.parameters["tol_ncdm_initial_w"])<=1e-3
        compatibility=evaluate_postdecoupling_source_consistency(src,hierarchy_start_a=src.a_kinetic_endpoint,samples=18)
        assert compatibility["sample_count"]>=18 and compatibility["maximum_background_back_extension_error"]<1e-10
        test_shortlist_index_resolves_source_paths()
        snapshots=[]; kh=np.asarray([.001,.01,.1,1.,10.])
        for a in np.geomspace(src.a_kinetic_endpoint,1,5):
            tr={"k (h/Mpc)":kh,"phi":np.full_like(kh,1e-5),"psi":np.full_like(kh,1e-5),"d_b":np.full_like(kh,1e-5)}
            for i in range(6): tr[f"d_ncdm[{i}]"]=np.full_like(kh,1e-5*(i+1))
            snapshots.append({"a":float(a),"z":1/float(a)-1,"transfer":tr})
        jr=evaluate_jordan_trace_on_class_transfer_snapshots(src,snapshots)
        assert jr["mode_sample_count"]==25 and jr["maximum_delta_F_to_metric_potential_ratio"]<1e-20
        assert jr["six_A31_species_present"]==1.0
    metric=JordanFrameMetric(JordanFrameParameters()); lam=1e-84
    assert abs(metric.vacuum_trace_residual(4*lam,lam))<1e-115
    assert np.isclose(metric.scalaron_mass_squared(4*lam),metric.p.scalaron_mass_GeV**2,rtol=1e-14)
    pot=metric.solve_constraints(k_Mpc_inv=.1,a=1,conformal_H_Mpc_inv=2.2e-4,
        R_background_GeV2=0,delta_rho_GeV4=0,momentum_density_Mpc_inv_GeV4=0,anisotropic_stress_GeV4=0)
    assert pot.phi==0 and pot.psi==0 and pot.constraint_energy_residual==0
    assert jordan_limit_bound()["abs_higgs_curvature_fraction"]<1e-20
    print("DQG 1.3 Einstein-Boltzmann unit checks: PASS")
    return 0

if __name__=="__main__": raise SystemExit(run_all())
