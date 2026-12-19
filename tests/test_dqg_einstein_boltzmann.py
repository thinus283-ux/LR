"""Numerical-contract tests for the DQG 1.3 six-state Einstein-Boltzmann solver."""
from __future__ import annotations
import ast,json,tempfile,zipfile
from pathlib import Path
import numpy as np
from dqg_a31_sources import A31OccupationSource,PhysicalAmplitudeArchive,A31R27TransportArchive,CANONICAL_OMEGA_D_H2,COMMON_SCALE_R26,DEGENERACIES,MASSES_R26_GEV
from dqg_jordan_metric_perturbations import JordanFrameMetric,JordanFrameParameters
from dqg_collision_kernel import A31R27CollisionRates
from dqg_class_eb import write_class_psd_files,jordan_limit_bound,evaluate_jordan_trace_on_class_transfer_snapshots,evaluate_postdecoupling_source_consistency

def synthetic_inputs(tmp):
    a=np.geomspace(1e-8,1.0,459); q=np.linspace(0,2e-9,161)
    MASS0_R3=float(MASSES_R26_GEV[0]/COMMON_SCALE_R26)
    x=q[None,:]/3e-10; shape=np.exp(-x*x)
    weights=np.asarray([1,.7,.5,.4,.3,.2])[:,None]
    f=np.asarray([.2*(max(ai,1e-8)/1e-8)**(-.1)*shape*weights for ai in a])
    f[359:]=f[358]
    meta={"masses_GeV":(MASSES_R26_GEV/COMMON_SCALE_R26).tolist(),
          "degeneracies":DEGENERACIES.astype(int).tolist(),
          "species":["G_0++_gs","Gstar_0++_ex1","T_2++_gs","P_0-+_gs","U_2-+_gs","Tstar_2++_ex1"]}
    occ=tmp/"occupation.npz"
    Tchem=MASS0_R3/150.0
    Tearly=np.geomspace(MASS0_R3/10.0,Tchem,360)
    Tlate=Tchem*(a[360:]/a[359])**-2
    Tgrid=np.r_[Tearly,Tlate]
    np.savez_compressed(occ,a_grid=a,q_grid_GeV=q,f_grid=f,T_D_grid_GeV=Tgrid,metadata_json=np.asarray(json.dumps(meta)))
    s=np.linspace(1.05,6,128); mu=np.linspace(-1,1,33)
    pairs=[[i,j] for i in range(6) for j in range(i,6)]
    amp_meta={"spin_averaged":True,"identical_final_state_factor_included":True,"canonical_pair_order":pairs}
    amp=tmp/"amplitudes.npz"
    np.savez_compressed(amp,s_grid_GeV2=s,cos_theta_grid=mu,M2_ij=np.full((21,len(s),len(mu)),1e-3),metadata_json=np.asarray(json.dumps(amp_meta)))
    tr=tmp/"r27_transport.npz"
    velocity=np.geomspace(1.0,17500.0,10)
    pairs=np.asarray([[i,j] for i in range(6) for j in range(i,6)],int)
    sigmaT=np.broadcast_to((0.20+0.001*np.arange(21))[:,None,None],(21,2,10)).copy()
    sigmaV=np.broadcast_to((0.16+0.001*np.arange(21))[:,None,None],(21,2,10)).copy()
    pairs=pairs[::-1].copy(); sigmaT=sigmaT[::-1].copy(); sigmaV=sigmaV[::-1].copy()
    np.savez_compressed(tr,velocity_km_s=velocity,pair_i=pairs[:,0],pair_j=pairs[:,1],
        potential_variants=np.asarray(["Yukawa_A","Yukawa_B"]),
        sigma_T_over_mean_mass_cm2_g=sigmaT,sigma_V_over_mean_mass_cm2_g=sigmaV,
        sigma_total_GeV2=np.full((21,2,10),1e-3),
        masses_GeV=MASSES_R26_GEV,degeneracy=DEGENERACIES,
        species_names=np.asarray(["G","Gstar","T","P","U","Tstar"]),
        closure=np.asarray("R27 21x2x10 transport grid"))
    return occ,amp,tr

def test_runner_uses_exact_r27_transport_paths():
    import importlib.util
    runner=Path(__file__).resolve().parents[1]/"A31_MCMC/colab/DQG13_A31_Test_7_Run.py"
    ast.parse(runner.read_text(encoding="utf-8"),filename=str(runner))
    spec=importlib.util.spec_from_file_location("dqg_test7_run",runner)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    assert module.R27_TRANSPORT_CANDIDATES[0].as_posix().endswith(
        "DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA/DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.npz")
    assert not hasattr(module,"_walk_index")
    assert not hasattr(module,"locate_amplitude")
    runner_text=runner.read_text(encoding="utf-8")
    assert "common_start=float(source.a_chemical_endpoint)" in runner_text
    assert "COLLISIONALLY_COUPLED_MODE_EVOLUTION_REQUIRED" in runner_text

def test_runner_builds_common_report_before_gate_checks():
    """Regression test for the Test 7 unbound 'fine' report path."""
    runner=Path(__file__).resolve().parents[1]/"A31_MCMC/colab/DQG13_A31_Test_7_Run.py"
    tree=ast.parse(runner.read_text(encoding="utf-8"),filename=str(runner))
    main=next(node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name=="main")
    fine_assignments=[
        node.lineno for node in ast.walk(main)
        if isinstance(node,ast.Assign)
        and any(isinstance(target,ast.Name) and target.id=="fine" for target in node.targets)
    ]
    fine_loads=[
        node.lineno for node in ast.walk(main)
        if isinstance(node,ast.Name) and node.id=="fine" and isinstance(node.ctx,ast.Load)
    ]
    assert fine_assignments, "Test 7 must construct its conservative common-start report"
    assert fine_loads, "Test 7 must consume its conservative common-start report"
    assert min(fine_assignments) < min(fine_loads), (
        "Test 7 reads the conservative report before assigning it"
    )
    runner_text=runner.read_text(encoding="utf-8")
    assert "common_start=float(source.a_chemical_endpoint)" in runner_text, (
        "R3 chemical endpoint must be used as the initial collisional-perturbation surface"
    )


def run_all():
    with tempfile.TemporaryDirectory(prefix="dqg13_eb_") as td:
        tmp=Path(td); occ,amp,tr=synthetic_inputs(tmp)
        src=A31OccupationSource.load(occ)
        assert src.f_grid.shape==(459,6,161)
        assert src.chemical_endpoint_index==359
        assert np.isclose(src.a_chemical_endpoint,src.a_grid[359])
        assert np.isclose(src.a_kinetic_endpoint,src.a_chemical_endpoint)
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
        r27=A31R27TransportArchive.load(tr)
        assert r27.sigma_T_over_mean_mass_cm2_g.shape==(21,2,10)
        assert r27.sigma_V_over_mean_mass_cm2_g.shape==(21,2,10)
        assert r27.potential_variants==("Yukawa_A","Yukawa_B")
        assert len(r27.pair_order)==21
        assert r27.pair_order[0]==(0,0) and np.allclose(r27.sigma_T_over_mean_mass_cm2_g[0],0.20)
        assert np.array_equal(r27.velocity_km_s,np.geomspace(1.0,17500.0,10))
        qn=np.geomspace(src.q_grid_GeV[2],src.q_grid_GeV[-1],8); qw=np.gradient(qn)
        for variant in range(2):
            rates=A31R27CollisionRates(src,r27,variant_index=variant)
            ratio,cov,csp=rates.rate_at(1e-6,qn,qw,mu_order=8)
            assert ratio.shape==(6,8) and csp.shape==(6,) and np.all(np.isfinite(ratio)) and np.all(ratio>=0)
            assert 0<=cov<=1 and np.all((csp>=0)&(csp<=1))
            assert np.all(rates.sigma_transport_GeV2(0,1,qn*0+1000)>0)
            # Out-of-grid velocities must never be assigned a false zero rate.
            # Edge holding is a diagnostic continuation only; domain coverage
            # remains separately measured and is still a strict production gate.
            edge_probe=rates.sigma_transport_GeV2(0,1,np.asarray([0.1,1.0,17500.0,35000.0]))
            assert np.all(np.isfinite(edge_probe)) and np.all(edge_probe>0)
            assert np.isclose(edge_probe[0],edge_probe[1],rtol=1e-14)
            assert np.isclose(edge_probe[-1],edge_probe[-2],rtol=1e-14)
            report=rates.compute_report(n_a=12,n_q=8,mu_order=8,max_k_Mpc_inv=.2,
                endpoint_limit=.1,coverage_limit=.98)
            assert report.details["edge_extrapolation_is_physical_input"] is False
            assert report.details["r3_endpoint_is_elastic_kinetic_decoupling"] is False
            assert report.details["candidate_is_physical_kinetic_decoupling_time"] is False
            assert report.details["candidate_uses_frozen_R3_occupation"] is True
            assert report.details["r3_endpoint_type"].startswith("A44 3-to-2 chemical freeze-out")
            assert report.details["full_q_angle_collision_operator_available_in_runner"] is False
            assert np.isfinite(report.details["candidate_k_over_conformal_H_for_requested_k_max"])
            assert "collision-event-weighted fraction" in report.details["velocity_coverage_policy"]
            assert report.details["coverage_integration_method"].startswith("collision-event-weighted integral")
            assert np.isclose(report.hierarchy_start_a,src.a_chemical_endpoint,rtol=0,atol=1e-14)
            assert "first_persistent_collisionless_candidate_a" in report.details
            assert report.transport_sha256==r27.source_sha256
            assert report.transport_variant==r27.potential_variants[variant]
            assert report.source_kinetic_endpoint_a==src.a_chemical_endpoint
            coverage_history=np.asarray(report.details["coverage_by_species_history"])
            assert coverage_history.shape==(len(report.a_grid),6)
            total_history=np.asarray(report.details["collision_weight_total_over_H_by_species_history"])
            covered_history=np.asarray(report.details["collision_weight_covered_over_H_by_species_history"])
            history_a=np.asarray(report.details["a_grid_for_coverage_history"])
            stop=float(report.details["first_persistent_collisionless_candidate_a"])
            interval=(history_a>=src.a_chemical_endpoint*(1-1e-12))&(history_a<=stop*(1+1e-12))
            xx=np.log(history_a[interval])
            if np.count_nonzero(interval)>=2:
                total_depth=np.trapezoid(total_history[interval],x=xx,axis=0)
                covered_depth=np.trapezoid(covered_history[interval],x=xx,axis=0)
            else:
                total_depth=total_history[interval][0]
                covered_depth=covered_history[interval][0]
            expected_coverage=np.divide(covered_depth,total_depth,out=np.zeros(6),where=total_depth>0)
            assert np.allclose(expected_coverage,report.kinetic_input_coverage_by_species,rtol=2e-12,atol=1e-14)
        bundle=write_class_psd_files(src,tmp/"class_psd",a_ini=src.a_chemical_endpoint,
            class_background_initial_a=src.a_chemical_endpoint)
        assert len(bundle.psd_files)==6 and bundle.common_distribution_normalization>0
        assert np.isclose(bundle.canonical_abundance,CANONICAL_OMEGA_D_H2)
        assert np.array_equal(np.asarray(bundle.parameters["deg_ncdm"].split(","),float),DEGENERACIES)
        assert int(bundle.parameters["N_ncdm"])==6
        assert int(bundle.parameters["l_max_ncdm"])==25
        assert int(bundle.parameters["ncdm_fluid_approximation"])==3
        assert bundle.parameters["gauge"]=="newtonian" and bundle.parameters["ic"]=="ad"
        assert "omega_ncdm" not in bundle.parameters
        for i,path in enumerate(bundle.psd_files):
            d=np.loadtxt(path); expected=src.distribution_at(src.a_chemical_endpoint)[i]
            assert d.shape==(len(src.q_grid_GeV),2) and np.all(np.diff(d[:,0])>0) and np.all(d[:,1]>=0)
            assert np.allclose(d[:,1],expected*norm,rtol=1e-14,atol=0)
        assert np.isclose(bundle.distribution_reference_a,src.a_chemical_endpoint)
        assert np.isclose(bundle.background_initial_a,src.a_chemical_endpoint)
        assert float(bundle.parameters["tol_ncdm_initial_w"])<=1e-3
        compatibility=evaluate_postdecoupling_source_consistency(src,hierarchy_start_a=src.a_chemical_endpoint,samples=18)
        assert compatibility["sample_count"]>=18 and compatibility["maximum_background_back_extension_error"]<1e-10
        test_runner_uses_exact_r27_transport_paths()
        test_runner_builds_common_report_before_gate_checks()
        class_source=(Path(__file__).resolve().parents[1]/"A31_MCMC/src/dqg_class_eb.py").read_text(encoding="utf-8")
        assert '"background_compatibility":post' in class_source
        assert '"background_compatibility":pre' not in class_source
        snapshots=[]; kh=np.asarray([.001,.01,.1,1.,10.])
        for a in np.geomspace(src.a_chemical_endpoint,1,5):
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
    print("DQG 1.3 R27 transport-fed Einstein-Boltzmann unit checks: PASS")
    return 0

if __name__=="__main__": raise SystemExit(run_all())
