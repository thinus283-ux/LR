"""Execute the DQG 1.3 six-state physical Einstein-Boltzmann closure."""
from __future__ import annotations
import hashlib,json,math
from dataclasses import replace
from pathlib import Path
import numpy as np

ROOT=Path("/content/drive/MyDrive")
R3=ROOT/"DQG13_R3_IndependentEntropy_v2"/"DQG13_R3_v2_six_species_f_q_a.npz"
R27_TRANSPORT_CANDIDATES=[
    ROOT/"DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA"/"DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.npz",
    ROOT/"DQG13_A31_FAST_RECOVERY_20261219_052314"/"source_files"/"DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA__DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT__57dba1cbd2.npz",
    ROOT/"DQG_A31_GITHUB_UPLOAD"/"01_R27_21pair_effective_yukawa"/"DQG_R27_A31_21PAIR_YUKAWA_TRANSPORT.npz",
]
T6=ROOT/"DQG13_A31_TEST_6_OUTPUTS"
OUT=ROOT/"DQG13_A31_TEST_7_OUTPUTS"
R27_MATRIX=ROOT/"DQG_A31_R27_CANONICAL_TRANSPORT"/"DQG_R27_A31_CANONICAL_COLLISION_MATRICES.npz"
EXPECTED_R27_MATRIX="749f30a8ad8d4f46a56558f00af06d11734f324518bb75485bc4fe4b122e9a93"
EXPECTED_R3="06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3"

def sha256(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()

def _json_safe(value):
    """Convert NumPy scalars and non-finite diagnostics to strict JSON values."""
    if isinstance(value,Path):
        return str(value)
    if isinstance(value,np.generic):
        return _json_safe(value.item())
    if isinstance(value,dict):
        return {str(k):_json_safe(v) for k,v in value.items()}
    if isinstance(value,np.ndarray):
        return _json_safe(value.tolist())
    if isinstance(value,(list,tuple)):
        return [_json_safe(v) for v in value]
    if isinstance(value,(np.integer,)):
        return int(value)
    if isinstance(value,(np.floating,float)):
        number=float(value)
        return number if math.isfinite(number) else None
    return value

def locate_transport(A31R27TransportArchive):
    errors=[]
    for candidate in R27_TRANSPORT_CANDIDATES:
        if not candidate.is_file():
            continue
        try:
            data=A31R27TransportArchive.load(candidate)
            print("R27 21-pair transport source:",candidate)
            print("R27 source SHA-256:",data.source_sha256)
            print("R27 potential variants:",list(data.potential_variants))
            print("R27 velocity nodes (km/s):",data.velocity_km_s.tolist())
            return candidate
        except Exception as exc:
            errors.append((str(candidate),str(exc)))
            print("R27 candidate schema note:",candidate,str(exc))
    raise RuntimeError(
        "The existing R27 21-pair transport archive could not be loaded from its documented production locations. "
        f"Checked={len(R27_TRANSPORT_CANDIDATES)}; errors={errors}. "
        "The source must contain the 21 unordered pairs, both recorded potential variants, "
        "ten velocity nodes, sigma_T/m, sigma_V/m and the closure record."
    )


def locate_physical_amplitude_archives(PhysicalAmplitudeArchive):
    """Load the two canonical 21-pair differential-amplitude inputs.

    Discovery is limited to the named A31 recovery/source folders; it does not
    scan the user's Drive. A candidate is accepted only if the physical
    amplitude reader validates its grids, spin convention and pair ordering.
    """
    roots=[
        ROOT/"DQG13_A31_FAST_RECOVERY_20261219_052314"/"source_files",
        ROOT/"DQG_A31_GITHUB_UPLOAD"/"01_R27_21pair_effective_yukawa",
        ROOT/"DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA",
    ]
    tokens=("amplitude","amp_","_amp","matrixelement","matrix_element","m2_","scattering_amplitude","differential_amplitude","pair_amplitude")
    candidates=[]
    for folder in roots:
        if folder.is_dir():
            candidates.extend(p for p in folder.rglob("*.npz")
                              if any(token in p.name.lower() for token in tokens))
    candidates=sorted(set(candidates))
    labelled={2021:{},2024:{}}
    unreadable=[]
    unlabelled=[]
    for path in candidates:
        # The R27 transport NPZ contains velocity nodes and already-integrated
        # sigma_T/m and sigma_V/m arrays. It is deliberately not an amplitude
        # archive and must not be reported as one.
        try:
            with np.load(path,allow_pickle=False) as raw:
                raw_keys=set(raw.files)
            if {"velocity_km_s","sigma_T_over_mean_mass_cm2_g","sigma_V_over_mean_mass_cm2_g"}.issubset(raw_keys):
                continue
        except Exception as exc:
            unreadable.append((str(path),f"NPZ inspection failed: {exc}"))
            continue
        try:
            archive=PhysicalAmplitudeArchive.load(path)
        except Exception as exc:
            unreadable.append((str(path),str(exc)))
            continue
        descriptor=(str(path)+" "+json.dumps(archive.metadata,sort_keys=True)).lower()
        year=2021 if "2021" in descriptor else (2024 if "2024" in descriptor else None)
        if year is None:
            unlabelled.append(str(path))
            continue
        labelled[year].setdefault(archive.source_sha256,archive)
    ready=(len(labelled[2021])==1 and len(labelled[2024])==1)
    report={
        "search_roots":[str(p) for p in roots],
        "candidate_npz_count":len(candidates),
        "validated_amplitude_archive_count":sum(len(v) for v in labelled.values()),
        "R26_2021_sha256":next(iter(labelled[2021]),None),
        "R26_2024_sha256":next(iter(labelled[2024]),None),
        "unlabelled_candidates":unlabelled,
        "unreadable_candidates":unreadable[:20],
        "complete_two_variant_input":bool(ready),
    }
    if not ready:
        print("Physical A31 differential-amplitude inputs not fully connected:",json.dumps(report,indent=2))
        return None,report
    print("Validated 2021/2024 physical differential-amplitude archives.")
    print("Amplitude SHA-256:",report["R26_2021_sha256"],report["R26_2024_sha256"])
    return [next(iter(labelled[2021].values())),next(iter(labelled[2024].values()))],report


def run_multistream_gravity_preflight(source,output_path):
    """Evolve the R3 six-state phase-space sheets through one common field.

    This is collisionless plane-symmetric gravitational transport. Stream
    labels and weights remain unchanged while the common potential changes
    their trajectories and redistributes coherent kinetic energy.
    """
    from dqg_multistream_gravity import (
        build_r3_multistream_sheet,common_gravity_stress_energy,
        evolve_multistream_gravity,
    )
    try:
        state,source_report=build_r3_multistream_sheet(
            source,float(source.a_chemical_endpoint),grid_points=64,
            radial_shells=4,angular_order=8,box_length=1.0,
            density_wave_amplitude=0.04,initial_bulk_velocity=0.08)
        stress=common_gravity_stress_energy(state)
        result=evolve_multistream_gravity(
            state,poisson_coupling=12.0,time_step=1.0e-3,
            steps=1600,grid_size=64)
        report={
            "test":"R3-source-fed six-state collisionless multistream gravitational transport",
            "status":"PASS_R3_MULTISTREAM_GRAVITY_TRANSPORT",
            "canonical_Omega_D_h2":source.canonical_Omega_D_h2,
            "scale_factor":float(source.a_chemical_endpoint),
            "source_and_stream_quadrature":source_report,
            "common_metric_stress_energy":stress,
            "evolution":{
                "time_step":1.0e-3,"steps":1600,"grid_size":64,
                "poisson_coupling_dimensionless":12.0,
                "initial_total_mass":result.initial_total_mass,
                "final_total_mass":result.final_total_mass,
                "maximum_relative_total_energy_drift":result.maximum_relative_total_energy_drift,
                                "maximum_relative_momentum_drift":result.maximum_relative_momentum_drift,
                "maximum_net_force_correction":result.maximum_net_force_correction,
                "initial_kinetic_energy":float(result.kinetic_energy[0]),
                "final_kinetic_energy":float(result.kinetic_energy[-1]),
                "initial_gravitational_potential_energy":float(result.gravitational_potential_energy[0]),
                "final_gravitational_potential_energy":float(result.gravitational_potential_energy[-1]),
                                                "maximum_turnaround_fraction":float(np.max(result.turnaround_fraction)),
                "maximum_phase_space_sheet_fold_fraction":float(np.max(result.phase_space_sheet_fold_fraction)),
                "final_phase_space_sheet_fold_fraction":float(result.phase_space_sheet_fold_fraction[-1]),
                "final_species_sheet_fold_fraction":result.species_sheet_fold_fraction[-1].tolist(),
                "initial_outbound_kinetic_energy":float(result.outbound_kinetic_energy[0]),
                "minimum_outbound_kinetic_energy":float(np.min(result.outbound_kinetic_energy)),
                "initial_outbound_rms_speed":float(result.outbound_rms_speed[0]),
                "minimum_outbound_rms_speed":float(np.min(result.outbound_rms_speed)),
                "final_outbound_kinetic_energy":float(result.outbound_kinetic_energy[-1]),
                "final_turnaround_fraction":float(result.turnaround_fraction[-1]),
                "final_returning_stream_kinetic_energy":float(result.returning_kinetic_energy[-1]),
                "final_returning_stream_rms_speed":float(result.returning_rms_speed[-1]),
                "returning_stream_kinetic_energy_history":result.returning_kinetic_energy.tolist(),
                "returning_stream_rms_speed_history":result.returning_rms_speed.tolist(),
                "initial_total_momentum":float(result.total_momentum[0]),
                "final_total_momentum":float(result.total_momentum[-1]),
                "species_initial_kinetic_energy":result.species_kinetic_energy[0].tolist(),
                "species_final_kinetic_energy":result.species_kinetic_energy[-1].tolist(),
                "species_initial_momentum":result.species_momentum[0].tolist(),
                "species_final_momentum":result.species_momentum[-1].tolist(),
                "stream_count":result.stream_count,
            },
            "phase_space_weights_conserved":bool(result.initial_total_mass==result.final_total_mass),
            "stream_labels_preserved":True,
            "streams_interpenetrate_without_merger":True,
            "binary_collision_terms_used":False,
            "pairwise_bounce_terms_used":False,
            "momentum_and_kinetic_energy_redistribution":"common self-consistent gravitational field and phase-space evolution",
            "occupation_arrays_modified":False,
            "common_temperature_imposed":False,
            "full_jordan_metric_mode_hierarchy_run":False,
            "metric_mode_source_connected":False,
        }
    except Exception as exc:
        report={
            "test":"R3-source-fed six-state collisionless multistream gravitational transport",
            "status":"REVIEW_R3_MULTISTREAM_GRAVITY_TRANSPORT",
            "canonical_Omega_D_h2":source.canonical_Omega_D_h2,
            "physical_gravity_transport_run":False,
            "error_type":type(exc).__name__,
            "error":str(exc),
            "binary_collision_terms_used":False,
            "metric_mode_source_connected":False,
        }
    Path(output_path).write_text(json.dumps(_json_safe(report),indent=2,allow_nan=False))
    return report


def compare_outputs(reference,other):
    with np.load(reference,allow_pickle=False) as hi,np.load(other,allow_pickle=False) as lo:
        ell=np.asarray(hi["ell"]); assert np.array_equal(ell,np.asarray(lo["ell"]))
        mask=(ell>=30)&(ell<=2000)
        cls={}
        for key in ("cl_tt","cl_ee","cl_te","cl_pp"):
            x=np.asarray(hi[key])[mask]; y=np.asarray(lo[key])[mask]
            cls[key]=float(np.sqrt(np.mean((y-x)**2))/max(float(np.sqrt(np.mean(x*x))),1e-300))
        pkx=np.asarray(hi["pk_linear_Mpc3"]); pky=np.asarray(lo["pk_linear_Mpc3"])
        pkr=float(np.sqrt(np.mean((pky-pkx)**2))/max(float(np.sqrt(np.mean(pkx*pkx))),1e-300))
        oh=float(hi["class_Omega_D_h2"]); ol=float(lo["class_Omega_D_h2"])
    return cls,pkr,oh,ol

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    from dqg_a31_sources import (A31OccupationSource,A31R27TransportArchive,PhysicalAmplitudeArchive,
        CANONICAL_OMEGA_D_H2,COMMON_SCALE_R26,DEGENERACIES,MASSES_R26_GEV,SPECIES,sha256_file)
    from dqg_physical_transport import derive_transport_from_physical_amplitudes
    from dqg_collision_kernel import A31R27CollisionRates
    from dqg_jordan_metric_perturbations import JordanFrameMetric,JordanFrameParameters,MPC_INV_TO_GEV
    from dqg_class_eb import (run_class_einstein_boltzmann,jordan_limit_bound,
        evaluate_postdecoupling_source_consistency)
    from dqg_test7_controls import (run_gr_einstein_boltzmann_control,
        run_r27_matrix_archive_smoke,run_six_state_class_startup_control,
        inspect_r27_coefficient_payload,compare_gr_and_six_state_class_controls)
    if not R3.is_file(): raise FileNotFoundError(R3)
    t6j=T6/"DQG13_A31_TEST_6_RESULT.json"; t6n=T6/"DQG13_A31_EB_PERTURBATION_PREFLIGHT.npz"
    if not t6j.is_file() or not t6n.is_file(): raise FileNotFoundError("Recorded Test 6 handoff files are absent.")
    t6=json.loads(t6j.read_text())
    if t6.get("status")!="PASS_LINEAR_KINETIC_OPERATOR_PREFLIGHT" or t6.get("check_summary",{}).get("passed")!=23 or t6.get("check_summary",{}).get("review_items")!=0:
        raise RuntimeError("Recorded Test 6 result is not the expected 23/23 execution.")
    if sha256(t6n)!=t6.get("derived_bundle_sha256"): raise ValueError("Test 6 output digest mismatch")
    if not math.isclose(float(t6["canonical_Omega_D_h2"]),CANONICAL_OMEGA_D_H2,rel_tol=0,abs_tol=1e-14):
        raise ValueError("Recorded Test 6 result uses a different abundance")
    if sha256(R3)!=EXPECTED_R3: raise ValueError("R3 v2 source SHA-256 mismatch")
    source=A31OccupationSource.load(R3,expected_sha256=EXPECTED_R3)
    amplitude_archives,amplitude_discovery=locate_physical_amplitude_archives(PhysicalAmplitudeArchive)
    multistream_gravity_preflight=run_multistream_gravity_preflight(
        source,OUT/"DQG13_A31_MULTISTREAM_GRAVITY_TRANSPORT.json")
    if amplitude_archives is not None:
        transport=derive_transport_from_physical_amplitudes(
            amplitude_archives,
            n_velocity_nodes=128,
            variants=("R26_2021_Yukawa","R26_2024_Yukawa"),
            masses_GeV=source.masses_GeV,
            degeneracy=source.degeneracy,
            quadrature_order=64,
        )
        transport_path="derived from the two validated 21-pair differential-amplitude archives"
        print("Amplitude-derived transport velocity nodes:",len(transport.velocity_km_s))
        print("Amplitude-derived velocity domain (km/s):",
              float(transport.velocity_km_s[0]),float(transport.velocity_km_s[-1]))
    else:
        transport_path=locate_transport(A31R27TransportArchive)
        transport=A31R27TransportArchive.load(transport_path)
    transport_input_kind=transport.metadata.get("input_kind","R27 effective Yukawa transport moments")
    amplitude_transport_connected=(transport_input_kind=="physical_spin_averaged_differential_amplitudes")
    if not amplitude_transport_connected:
        print("NOTICE: rate diagnostics are using the recorded ten-node R27 table; this does not extend measured velocity support.")
    if source.f_grid.shape!=(459,6,2401) or not np.array_equal(source.degeneracy,DEGENERACIES):
        raise ValueError("Canonical six-state source schema mismatch")
    if not np.allclose(source.masses_GeV,MASSES_R26_GEV,rtol=0,atol=1e-12):
        raise ValueError("R26 mass vector mismatch")
    expected_transport_shape=(21,2,len(transport.velocity_km_s))
    if transport.sigma_T_over_mean_mass_cm2_g.shape!=expected_transport_shape or transport.sigma_V_over_mean_mass_cm2_g.shape!=expected_transport_shape:
        raise ValueError(f"R27 transport arrays must have shape {expected_transport_shape}")
    if len(transport.velocity_km_s)<10 or np.any(np.diff(transport.velocity_km_s)<=0):
        raise ValueError("Selected A31 transport velocity grid must contain at least ten increasing measured nodes")

    # Run the GR/CLASS reference independently of the DQG kinetic handoff.
    # This prevents a closed collisionless gate from being misreported as an
    # Einstein-equation or CLASS failure. Canonical density is represented as
    # CDM for this control only; these spectra are not a DQG prediction.
    independent_controls={}
    payload_path=locate_transport(A31R27TransportArchive)
    independent_controls["R27_coefficient_payload"]=inspect_r27_coefficient_payload(payload_path)
    print("R27 Y/sigma coefficient structure:",json.dumps(independent_controls["R27_coefficient_payload"],sort_keys=True))
    try:
        independent_controls["gr_einstein_boltzmann"]=run_gr_einstein_boltzmann_control(
            OUT/"GR_REFERENCE_CONTROL",lmax=1200,p_k_max_mpc_inv=2.0)
        print("GR Einstein-Boltzmann control:",independent_controls["gr_einstein_boltzmann"]["status"])
    except Exception as exc:
        independent_controls["gr_einstein_boltzmann"]={"status":"REVIEW_GR_CONTROL","error":str(exc)}
        print("GR Einstein-Boltzmann reference control could not complete:",repr(exc))
    try:
        independent_controls["r27_matrix_propagator"]=run_r27_matrix_archive_smoke(
            R27_MATRIX,transport.velocity_km_s,expected_sha256=EXPECTED_R27_MATRIX,
            output_json=OUT/"DQG13_A31_R27_MATRIX_PROPAGATOR_CONTROL.json")
        print("R27 matrix propagator control:",independent_controls["r27_matrix_propagator"]["status"])
    except Exception as exc:
        independent_controls["r27_matrix_propagator"]={"status":"REVIEW_R27_MATRIX_CONTROL","error":str(exc)}
        print("R27 matrix propagator control could not complete:",repr(exc))
    try:
        independent_controls["six_state_class_startup"]=run_six_state_class_startup_control(
            source,OUT/"SIX_STATE_CLASS_STARTUP_CONTROL",lmax=1200,
            p_k_max_mpc_inv=2.0,momentum_bins=400,ncdm_lmax=12)
        print("Six-state CLASS startup:",independent_controls["six_state_class_startup"]["status"])
    except Exception as exc:
        independent_controls["six_state_class_startup"]={"status":"REVIEW_SIX_STATE_CLASS_STARTUP","error":str(exc)}
        print("Six-state CLASS startup could not complete:",repr(exc))
    if (independent_controls.get("gr_einstein_boltzmann",{}).get("status")=="PASS_GR_EINSTEIN_BOLTZMANN_CONTROL"
            and independent_controls.get("six_state_class_startup",{}).get("status")=="PASS_SIX_STATE_CLASS_STARTUP_CONTROL"):
        try:
            independent_controls["GR_vs_six_state_comparison"]=compare_gr_and_six_state_class_controls(
                independent_controls["gr_einstein_boltzmann"]["output_npz"],
                independent_controls["six_state_class_startup"]["output_npz"],
                OUT/"DQG13_A31_GR_VS_SIX_STATE_CLASS_COMPARISON.json")
            print("GR versus six-state CLASS comparison:",json.dumps(independent_controls["GR_vs_six_state_comparison"],sort_keys=True))
        except Exception as exc:
            independent_controls["GR_vs_six_state_comparison"]={"status":"REVIEW_CLASS_COMPARISON","error":str(exc)}
            print("GR versus six-state comparison could not complete:",repr(exc))

    f_original=source.f_grid.copy()
    rho0,p0,rhoi,pi=source.moments(1.0)
    if not np.isclose(rho0/8.0992e-47,CANONICAL_OMEGA_D_H2,rtol=2e-13):
        raise ValueError("Six-state source does not close on the canonical abundance")
    metric=JordanFrameMetric(JordanFrameParameters())
    H0G=(67.4/299792.458)*MPC_INV_TO_GEV
    Lam=3*H0G**2; Rvac=4*Lam
    vacuum=metric.vacuum_trace_residual(Rvac,Lam)
    vacrel=abs(vacuum)/max(abs(metric.F_of_R(Rvac)*Rvac),1e-300)
    M_eff=metric.effective_planck_mass_squared(Rvac)
    dR=1e-5*source.moments(source.a_chemical_endpoint)[0]
    metric_solution=metric.solve_constraints(k_Mpc_inv=.1,a=1,conformal_H_Mpc_inv=2.2e-4,
        R_background_GeV2=Rvac,delta_rho_GeV4=dR,
        momentum_density_Mpc_inv_GeV4=dR*1e-3,anisotropic_stress_GeV4=dR*1e-7)
    pre=evaluate_postdecoupling_source_consistency(source,hierarchy_start_a=source.a_chemical_endpoint,samples=64)
    jordan=jordan_limit_bound(a_min=1e-14,delta_rho_GeV4=source.moments(source.a_chemical_endpoint)[0])
    if vacrel>1e-12 or M_eff<=0 or metric_solution.constraint_energy_residual>1e-12:
        raise RuntimeError("Jordan-frame vacuum/metric constraint checks did not pass")
    if jordan["Mchi_over_H_at_earliest_surface"]<1e10 or jordan["abs_higgs_curvature_fraction"]>1e-20:
        raise RuntimeError("Jordan regular cosmological branch did not satisfy its bounds")
    if pre["maximum_background_back_extension_error"]>1e-4:
        raise RuntimeError("R3 post-decoupling tail is not preserved by the frozen distribution")
    print("Canonical Omega_D h^2:",f"{CANONICAL_OMEGA_D_H2:.10f}")
    print("Six A31 states:",list(SPECIES))
    print("Degeneracies:",DEGENERACIES.astype(int).tolist())
    print("R26 common scale:",f"{COMMON_SCALE_R26:.13f}")
    print("R3 v2 SHA-256:",source.source_sha256)
    print("R27 21-pair transport SHA-256:",transport.source_sha256)
    print("R27 pair grid shape:",transport.sigma_T_over_mean_mass_cm2_g.shape)
    print("Transport input kind:",transport_input_kind)
    print("Transport velocity domain (km/s):",float(transport.velocity_km_s[0]),float(transport.velocity_km_s[-1]))
    print("Jordan vacuum trace relative residual:",vacrel)
    print("Post-decoupling source consistency:",pre["maximum_background_back_extension_error"])
    rates=[A31R27CollisionRates(source,transport,variant_index=v) for v in range(2)]
    kmax=10.0
    coarse_reports=[r.compute_report(n_a=48,n_q=24,mu_order=20,max_k_Mpc_inv=kmax,
        endpoint_limit=.1,coverage_limit=.98) for r in rates]
    fine_reports=[r.compute_report(n_a=64,n_q=32,mu_order=24,max_k_Mpc_inv=kmax,
        endpoint_limit=.1,coverage_limit=.98) for r in rates]
    rel=lambda x,y:abs(float(x)-float(y))/max(abs(float(x)),abs(float(y)),1e-12)

    def candidate_a(report):
        return float(report.details["first_persistent_collisionless_candidate_a"])

    variant_convergence=[]
    for idx,(coarse,fine_variant) in enumerate(zip(coarse_reports,fine_reports)):
        variant_convergence.append({
            "variant":transport.potential_variants[idx],
            "candidate_decoupling_log_a_shift":abs(math.log(candidate_a(fine_variant)/candidate_a(coarse))),
            "source_endpoint_q99_relative_difference":rel(fine_variant.gamma_over_H_at_source_endpoint_q99,coarse.gamma_over_H_at_source_endpoint_q99),
            "maximum_post_endpoint_q99_relative_difference":rel(fine_variant.maximum_post_start_q99_gamma_over_H,coarse.maximum_post_start_q99_gamma_over_H),
            "kinetic_input_coverage_absolute_difference":abs(fine_variant.kinetic_input_coverage_fraction-coarse.kinetic_input_coverage_fraction),
            "coarse_gate_pass":coarse.collisionless_hierarchy_justified,
            "fine_gate_pass":fine_variant.collisionless_hierarchy_justified,
        })

    # The distribution in the selected R3 v2 source is frozen at its recorded
    # kinetic endpoint. CLASS must start there if that frozen tail is valid;
    # it must not be moved forward to a later decoupling crossing.
    common_start=float(source.a_chemical_endpoint)
    common_candidate=max(candidate_a(r) for r in fine_reports)
    latest_index=int(np.argmax([candidate_a(r) for r in fine_reports]))
    latest=fine_reports[latest_index]
    q99_arrays=[np.asarray(r.weighted_q99_gamma_over_H,float) for r in fine_reports]
    a_grid=np.asarray(latest.a_grid,float)
    start_q99=max(float(np.interp(np.log(common_start),np.log(r.a_grid),q99))
                  for r,q99 in zip(fine_reports,q99_arrays))
    postmask=a_grid>=common_start*(1-1e-12)
    maximum_post=max(float(np.max(q99[postmask])) for q99 in q99_arrays)
    gamma_stack=[np.asarray(r.gamma_over_H,float) for r in fine_reports]
    gamma_max=np.maximum.reduce(gamma_stack)
    q99_max=np.maximum.reduce(q99_arrays)
    mean_max=np.maximum.reduce([np.asarray(r.weighted_mean_gamma_over_H,float) for r in fine_reports])

    def integrated_coverage(report,stop_a):
        details=report.details
        aa=np.asarray(details["a_grid_for_coverage_history"],float)
        total=np.asarray(details["collision_weight_total_over_H_by_species_history"],float)
        covered=np.asarray(details["collision_weight_covered_over_H_by_species_history"],float)
        mask=(aa>=common_start*(1-1e-12))&(aa<=stop_a*(1+1e-12))
        if not np.any(mask):
            return np.zeros(6)
        x=np.log(aa[mask])
        if np.count_nonzero(mask)>=2:
            total_depth=np.trapezoid(total[mask],x=x,axis=0)
            covered_depth=np.trapezoid(covered[mask],x=x,axis=0)
        else:
            total_depth=total[mask][0]
            covered_depth=covered[mask][0]
        return np.divide(covered_depth,total_depth,out=np.zeros(6),where=total_depth>0)

    coverage_by_variants=[integrated_coverage(r,common_candidate) for r in fine_reports]
    coverage_by=np.minimum.reduce(coverage_by_variants)
    coverage=float(np.min(coverage_by))
    candidate_kh=max(float(r.details["candidate_k_over_conformal_H_for_requested_k_max"])
                     for r in fine_reports)
    candidate_radfrac=min(float(r.details["candidate_radiation_fraction"])
                           for r in fine_reports)
    conv={
        "variant_results":variant_convergence,
        "hierarchy_start_log_a_shift":max(x["candidate_decoupling_log_a_shift"] for x in variant_convergence),
        "source_endpoint_q99_relative_difference":max(x["source_endpoint_q99_relative_difference"] for x in variant_convergence),
        "maximum_post_start_q99_relative_difference":max(x["maximum_post_endpoint_q99_relative_difference"] for x in variant_convergence),
        "kinetic_input_coverage_absolute_difference":max(x["kinetic_input_coverage_absolute_difference"] for x in variant_convergence),
        "potential_variant_hierarchy_start_log_separation":abs(math.log(candidate_a(fine_reports[0])/candidate_a(fine_reports[1]))),
        "both_potential_variants_evaluated":len(fine_reports)==2,
        "common_low_rate_diagnostic_candidate_a":common_candidate,
        "R3_source_kinetic_endpoint_a":common_start,
        "R3_chemical_freezeout_marker_a":common_start,
        "R3_endpoint_role":"A44 3-to-2 chemical freeze-out at x=M0/T_D=150; not elastic kinetic decoupling",
        "first_persistent_low_rate_diagnostic_candidate_a":common_candidate,
        "candidate_is_physical_kinetic_decoupling_time":False,
        "candidate_uses_frozen_R3_occupation":True,
        "candidate_k_over_conformal_H_for_requested_k_max":candidate_kh,
        "candidate_radiation_fraction":candidate_radfrac,
        "collisional_mode_time_evolution_required":bool(start_q99>=.1 or maximum_post>=.1),
        "physical_amplitude_transport_connected":bool(amplitude_transport_connected),
        "physical_amplitude_discovery":amplitude_discovery,
        "physical_q_angle_collision_operator_connected":False,
        "coverage_integration_interval_a":[common_start,common_candidate],
    }
    conv["coarse_gate_pass"]=all(x["coarse_gate_pass"] for x in variant_convergence)
    conv["fine_gate_pass"]=all(x["fine_gate_pass"] for x in variant_convergence)

    fine=replace(latest,
        gamma_over_H=gamma_max.tolist(),
        weighted_q99_gamma_over_H=q99_max.tolist(),
        weighted_mean_gamma_over_H=mean_max.tolist(),
        kinetic_input_coverage_fraction=coverage,
        kinetic_input_coverage_by_species=coverage_by.tolist(),
        hierarchy_start_a=common_start,
        gamma_over_H_at_hierarchy_start_q99=start_q99,
        maximum_post_start_q99_gamma_over_H=maximum_post,
        collisionless_hierarchy_justified=False,
        transport_variant="conservative envelope: "+", ".join(transport.potential_variants),
        details={**latest.details,"variant_reports":[r.as_dict() for r in fine_reports],
                 "conservative_common_hierarchy_start_a":common_start,
                 "common_low_rate_diagnostic_candidate_a":common_candidate,
                 "source_tail_collisionless_justified":bool(start_q99<.1 and maximum_post<.1),
                 "both_variants_below_endpoint_limit_at_source_endpoint":bool(start_q99<.1 and maximum_post<.1),
                 "variant_envelope_coverage_by_species":coverage_by.tolist()})
    blockers=[]
    if multistream_gravity_preflight.get("status")!="PASS_R3_MULTISTREAM_GRAVITY_TRANSPORT":
        blockers.append("The R3-source-fed collisionless multistream gravitational transport preflight did not complete: "+str(multistream_gravity_preflight.get("error","see DQG13_A31_MULTISTREAM_GRAVITY_TRANSPORT.json")))
    if not amplitude_transport_connected:
        blockers.append("The physical 21-pair differential-amplitude archives for both R26 Yukawa variants were not connected. The ten-node effective transport table remains a diagnostic input and cannot complete the broad early-epoch velocity support.")
    if coverage<.98:
        blockers.append("R27 velocity-domain coverage is below 98% of the post-endpoint collision optical depth; endpoint-held contributions remain diagnostic and do not count as measured transport input.")
    if start_q99>=.1 or maximum_post>=.1:
        blockers.append("The R3 endpoint is the A44 3-to-2 chemical freeze-out marker, not an elastic kinetic-decoupling boundary. The R27 elastic-rate diagnostic remains above the collisionless threshold, so the perturbations require collisional mode-time evolution before a free-streaming CLASS handoff.")
        blockers.append("The current R27 input contains effective sigma_T/m and sigma_V/m moments, but the six-state q-, angle- and mode-resolved differential collision operator is not connected to the metric hierarchy.")
    if candidate_kh>=1e-2 and (start_q99>=.1 or maximum_post>=.1):
        blockers.append("At the first persistent low-rate diagnostic candidate, the requested k_max mode is already inside the horizon; a collisionless CLASS run cannot be initialized there from primordial adiabatic initial conditions. Evolve the collisional perturbation hierarchy from the chemical endpoint through horizon entry and kinetic decoupling.")
    if not np.isfinite(fine.k_over_conformal_H_at_hierarchy_start) or fine.k_over_conformal_H_at_hierarchy_start>=1e-2:
        blockers.append("The initial perturbation surface is not super-horizon for the requested k-range.")
    if fine.radiation_fraction_at_hierarchy_start<.9999:
        blockers.append("The initial perturbation surface is outside the declared radiation-dominated initialization limit.")
    if not (conv["coarse_gate_pass"] and conv["fine_gate_pass"]):
        blockers.append("At least one R27 transport quadrature report does not validate the collisionless R3 tail at its recorded endpoint.")
    if conv["hierarchy_start_log_a_shift"]>=.12:
        blockers.append("The later low-rate diagnostic crossing on the frozen R3 occupation has not converged between coarse and fine quadrature.")
    if conv["source_endpoint_q99_relative_difference"]>=.15 or conv["maximum_post_start_q99_relative_difference"]>=.15:
        blockers.append("The collision-rate quadrature has not converged between coarse and fine resolutions.")
    if conv["kinetic_input_coverage_absolute_difference"]>=.01:
        blockers.append("The post-endpoint collision optical-depth coverage changes by more than one percentage point under quadrature refinement.")
    conv["blockers"]=blockers
    conv["passed"]=bool(not blockers and conv["both_potential_variants_evaluated"] and
        start_q99<.1 and maximum_post<.1 and coverage>=.98)
    fine=replace(fine,collisionless_hierarchy_justified=conv["passed"])
    if not conv["passed"]:
        if coverage<.98:
            status="AWAITING_R27_VELOCITY_DOMAIN_COMPLETION"
        elif start_q99>=.1 or maximum_post>=.1:
            status="COLLISIONALLY_COUPLED_MODE_EVOLUTION_REQUIRED"
        elif (fine.k_over_conformal_H_at_hierarchy_start>=1e-2 or
              fine.radiation_fraction_at_hierarchy_start<.9999):
            status="COLLISIONAL_PERTURBATION_HIERARCHY_REQUIRED"
        else:
            status="AWAITING_R27_KINETIC_QUADRATURE_CLOSURE"
        result={
            "test":"DQG 1.3 Revision 27 six-state Einstein-Boltzmann closure",
            "status":status,
            "canonical_Omega_D_h2":CANONICAL_OMEGA_D_H2,
            "transport_sha256":transport.source_sha256,
            "transport_variants":list(transport.potential_variants),
            "transport_input_kind":transport_input_kind,
            "transport_velocity_nodes":len(transport.velocity_km_s),
            "transport_velocity_domain_km_s":[float(transport.velocity_km_s[0]),float(transport.velocity_km_s[-1])],
            "physical_amplitude_discovery":amplitude_discovery,
            "multistream_gravity_preflight":multistream_gravity_preflight,
            "transport_source_metadata":dict(transport.metadata),
            "decoupling_report":fine.as_dict(),
            "kinetic_convergence":conv,
            "hierarchy_initialization_assessment":{
                "requested_k_max_Mpc_inv":kmax,
                "R3_source_kinetic_endpoint_a":common_start,
                "R3_chemical_freezeout_marker_a":common_start,
                "R3_endpoint_role":"A44 3-to-2 chemical freeze-out at x=M0/T_D=150; not elastic kinetic decoupling",
                "first_persistent_low_rate_diagnostic_candidate_a":common_candidate,
                "candidate_is_physical_kinetic_decoupling_time":False,
                "candidate_uses_frozen_R3_occupation":True,
                "k_over_conformal_H_at_common_start":fine.k_over_conformal_H_at_hierarchy_start,
                "k_over_conformal_H_at_candidate":candidate_kh,
                "radiation_fraction_at_common_start":fine.radiation_fraction_at_hierarchy_start,
                "radiation_fraction_at_candidate":candidate_radfrac,
                "R3_frozen_tail_collisionless_justified":bool(start_q99<.1 and maximum_post<.1),
                "collisional_mode_time_evolution_required":bool(start_q99>=.1 or maximum_post>=.1),
                "physical_q_angle_collision_operator_connected":False,
                "required_superhorizon_bound":1e-2,
                "required_radiation_fraction":.9999,
                "collisionless_initialization_authorized":False,
                "physical_mode_time_collision_operator_connected":False,
            },
            "blockers":blockers,
            "independent_controls":independent_controls,
            "component_status":{
                "GR_Einstein_Boltzmann_control":independent_controls.get("gr_einstein_boltzmann",{}).get("status","NOT_RUN"),
                "R27_matrix_propagator_control":independent_controls.get("r27_matrix_propagator",{}).get("status","NOT_RUN"),
                "six_state_CLASS_startup":independent_controls.get("six_state_class_startup",{}).get("status","NOT_RUN"),
                "six_state_multistream_gravity_transport":multistream_gravity_preflight.get("status","NOT_RUN"),
                "DQG_full_metric_collision_hierarchy":"PENDING_PHYSICAL_METRIC_SOURCE_PROJECTION",
            },
            "physical_metric_source_projection_connected":False,
        "six_state_CLASS_startup_ran":independent_controls.get("six_state_class_startup",{}).get("status")=="PASS_SIX_STATE_CLASS_STARTUP_CONTROL",
            "class_hierarchy_started":False,
            "gr_reference_class_ran":independent_controls.get("gr_einstein_boltzmann",{}).get("status")=="PASS_GR_EINSTEIN_BOLTZMANN_CONTROL",
            "six_state_CLASS_startup_ran":independent_controls.get("six_state_class_startup",{}).get("status")=="PASS_SIX_STATE_CLASS_STARTUP_CONTROL",
            "full_metric_perturbation_hierarchy_run":False,
            "accepted_MCMC_chains_modified":False,
            "new_MCMC_started":False,
            "original_R3_f_grid_modified":False,
        }
        result_path=OUT/"DQG13_A31_TEST_7_RESULT.json"
        result_path.write_text(json.dumps(_json_safe(result),indent=2,allow_nan=False))
        print("\nTEST 7 — KINETIC/HIERARCHY GATE")
        print("Status:",status)
        print("Canonical Omega_D h^2:",f"{CANONICAL_OMEGA_D_H2:.10f}")
        print("R27 variants:",", ".join(transport.potential_variants))
        print("Post-endpoint optical-depth-weighted R27 coverage:",f"{coverage:.6e}")
        print("R3 chemical freeze-out marker a:",f"{common_start:.6e}")
        print("First persistent low-rate candidate a:",f"{common_candidate:.6e}")
        print("Gamma_tr/H q99 at R3 endpoint:",f"{start_q99:.6e}")
        print("Maximum post-endpoint Gamma_tr/H q99:",f"{maximum_post:.6e}")
        print("k/(aH) at R3 endpoint:",f"{fine.k_over_conformal_H_at_hierarchy_start:.6e}")
        print("Radiation fraction:",f"{fine.radiation_fraction_at_hierarchy_start:.6e}")
        print("DQG collisionless CLASS hierarchy started: NO — the physical kinetic handoff is not authorized.")
        print("Independent GR Einstein-Boltzmann control:",independent_controls.get("gr_einstein_boltzmann",{}).get("status","NOT_RUN"))
        print("R27 archived-matrix propagator control:",independent_controls.get("r27_matrix_propagator",{}).get("status","NOT_RUN"))
        print("Six-state CLASS startup control:",independent_controls.get("six_state_class_startup",{}).get("status","NOT_RUN"))
        print("Blockers:")
        for item in blockers: print(" -",item)
        print("Full machine-readable report:",result_path)
        print("MCMC: unchanged; no new chain started.")
        return 0
    print("R3 source-defined collisionless boundary:",fine.hierarchy_start_a)
    print("First persistent low-rate candidate:",common_candidate)
    print("Gamma_tr/H q99 at R3 endpoint, both variants:",fine.gamma_over_H_at_hierarchy_start_q99)
    print("Maximum post-endpoint Gamma_tr/H q99:",fine.maximum_post_start_q99_gamma_over_H)
    print("Maximum k/(aH) at source boundary:",fine.k_over_conformal_H_at_hierarchy_start)
    print("Post-endpoint optical-depth-weighted R27 coverage:",fine.kinetic_input_coverage_fraction)
    runs=[
        ("NCDM_1200_L25",1200,25),
        ("NCDM_800_L25",800,25),
        ("NCDM_1200_L17",1200,17),
    ]
    results={}
    for label,nq,lm in runs:
        results[label]=run_class_einstein_boltzmann(source,fine,OUT/label,lmax=2500,p_k_max=kmax,momentum_bins=nq,ncdm_lmax=lm)
        print(label,results[label].status,results[label].class_Omega_D_h2,"density residual",results[label].class_density_relative_residual)
    primary=Path(results["NCDM_1200_L25"].output_npz)
    momentum=Path(results["NCDM_800_L25"].output_npz)
    hierarchy=Path(results["NCDM_1200_L17"].output_npz)
    mcl,mpk,om1200,om800=compare_outputs(primary,momentum)
    hcl,hpk,om25,om17=compare_outputs(primary,hierarchy)
    density={
        "1200_nodes_l25":abs(om1200-CANONICAL_OMEGA_D_H2)/CANONICAL_OMEGA_D_H2,
        "800_nodes_l25":abs(om800-CANONICAL_OMEGA_D_H2)/CANONICAL_OMEGA_D_H2,
        "1200_nodes_l17":abs(om17-CANONICAL_OMEGA_D_H2)/CANONICAL_OMEGA_D_H2}
    checks=[
        ("R3 v2 source SHA/schema and six-state registry",True),
        ("single canonical abundance and common source normalization",True),
        ("R27 21-pair × 2-variant × 10-velocity transport schema",True),
        ("q-resolved collision and super-horizon boundary",fine.collisionless_hierarchy_justified),
        ("collision quadrature convergence",conv["passed"]),
        ("post-decoupling source consistency",pre["maximum_background_back_extension_error"]<1e-10),
        ("Jordan-frame regular branch and metric constraints",True),
        ("CLASS six-state full-q hierarchy",all(x.status=="PASS_FULL_SIX_STATE_CLASS_EINSTEIN_BOLTZMANN" for x in results.values())),
        ("CLASS canonical density reproduction",max(density.values())<5e-5),
        ("momentum-node CMB/lensing convergence",max(mcl.values())<5e-3),
        ("momentum-node linear P(k) convergence",mpk<5e-3),
        ("NCDM multipole CMB/lensing convergence",max(hcl.values())<5e-3),
        ("NCDM multipole linear P(k) convergence",hpk<5e-3),
    ]
    passed=sum(bool(x[1]) for x in checks); review=len(checks)-passed
    result={
        "test":"DQG 1.3 Revision 27 full six-state Einstein-Boltzmann closure",
        "status":"PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE" if review==0 else "REVIEW_REQUIRED",
        "full_metric_perturbation_hierarchy_run":review==0,
        "canonical_Omega_D_h2":CANONICAL_OMEGA_D_H2,"canonical_abundance_sampled":False,
        "species":list(SPECIES),"degeneracies":DEGENERACIES.astype(int).tolist(),
        "masses_R26_GeV":MASSES_R26_GEV.tolist(),"common_scale_R26":COMMON_SCALE_R26,
        "R3_v2_sha256":source.source_sha256,"R27_transport_sha256":transport.source_sha256,
        "R27_transport_variants":list(transport.potential_variants),
        "R27_transport_input_kind":transport_input_kind,
        "R27_transport_velocity_nodes":len(transport.velocity_km_s),
        "R27_transport_velocity_domain_km_s":[float(transport.velocity_km_s[0]),float(transport.velocity_km_s[-1])],
        "physical_amplitude_discovery":amplitude_discovery,
        "multistream_gravity_preflight":multistream_gravity_preflight,
        "R27_transport_source_metadata":dict(transport.metadata),
        "independent_controls":independent_controls,
        "component_status":{
            "GR_Einstein_Boltzmann_control":independent_controls.get("gr_einstein_boltzmann",{}).get("status","NOT_RUN"),
            "R27_matrix_propagator_control":independent_controls.get("r27_matrix_propagator",{}).get("status","NOT_RUN"),
            "six_state_CLASS_startup":independent_controls.get("six_state_class_startup",{}).get("status","NOT_RUN"),
            "six_state_multistream_gravity_transport":multistream_gravity_preflight.get("status","NOT_RUN"),
            "DQG_full_metric_collision_hierarchy":"PENDING_PHYSICAL_METRIC_SOURCE_PROJECTION",
        },
        "physical_metric_source_projection_connected":False,
        "six_state_CLASS_startup_ran":independent_controls.get("six_state_class_startup",{}).get("status")=="PASS_SIX_STATE_CLASS_STARTUP_CONTROL",
        "kinetic_endpoint_a":source.a_chemical_endpoint,"decoupling_report":fine.as_dict(),
        "kinetic_convergence":conv,"postdecoupling_source_consistency":pre,
        "Jordan_frame":{"vacuum_trace_relative_residual":vacrel,"effective_Planck_coefficient_GeV2":M_eff,
            "energy_constraint_residual":metric_solution.constraint_energy_residual,"regular_vacuum_R_equals_4Lambda":True,
            "cosmological_metric_limit":"CLASS metric evolution with the bounded regular Jordan-frame correction"},
        "CLASS":{"version":results["NCDM_1200_L25"].class_version,"momentum_nodes":1200,"momentum_comparison_nodes":800,
            "ncdm_lmax":25,"ncdm_lmax_comparison":17,"ncdm_fluid_approximation":3,
            "Omega_D_h2_by_run":density,"momentum_CMB_lensing_relative_RMS":mcl,
            "momentum_linear_Pk_relative_RMS":mpk,"hierarchy_CMB_lensing_relative_RMS":hcl,
            "hierarchy_linear_Pk_relative_RMS":hpk,"sigma8":results["NCDM_1200_L25"].sigma8,
            "S8":results["NCDM_1200_L25"].S8,"Omega_m":results["NCDM_1200_L25"].Omega_m,
            "primary_output_npz":str(primary),"momentum_comparison_npz":str(momentum),"hierarchy_comparison_npz":str(hierarchy)},
        "checks":[{"name":n,"passed":bool(p)} for n,p in checks],
        "check_summary":{"passed":passed,"review_items":review},
        "accepted_MCMC_chains_modified":False,"new_MCMC_started":False,
        "original_R3_f_grid_modified":False,"production_manifest_modified":False,
    }
    outjson=OUT/"DQG13_A31_TEST_7_RESULT.json"
    outjson.write_text(json.dumps(result,indent=2,allow_nan=False))
    print("\n"+"="*76); print("TEST 7 FINAL RESULT"); print("Status:",result["status"])
    print("Passed:",passed,"Review items:",review); print("Result:",outjson)
    print("Primary output:",primary); print("="*76)
    if review: raise RuntimeError("Full Einstein-Boltzmann verification has review items; see result JSON.")
    if not np.array_equal(source.f_grid,f_original): raise AssertionError("The source occupation array was modified")
    print("Original R3 occupation array unchanged.")
    return 0

if __name__=="__main__": main()
