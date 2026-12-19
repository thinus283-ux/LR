"""Execute the DQG 1.3 six-state physical Einstein-Boltzmann closure."""
from __future__ import annotations
import hashlib,json,math,zipfile,os,re
from pathlib import Path
import numpy as np

ROOT=Path("/content/drive/MyDrive")
R3=ROOT/"DQG13_R3_IndependentEntropy_v2"/"DQG13_R3_v2_six_species_f_q_a.npz"
SHORTLISTS=[ROOT/"DQG13_A31_FAST_RECOVERY_20261219_052314"/"DQG13_A31_PRODUCTION_SHORTLIST.zip",
            ROOT/"DQG13_A31_PRODUCTION_SHORTLIST.zip"]
T6=ROOT/"DQG13_A31_TEST_6_OUTPUTS"
OUT=ROOT/"DQG13_A31_TEST_7_OUTPUTS"
EXPECTED_R3="06a743d8755744e19f71d5993ea8e65b370eb3e78508dedbd219822aa06ef3f3"

def sha256(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()

def _walk_index(value,context=""):
    """Collect NPZ/ZIP paths and source references from shortlist metadata."""
    found=[]
    tokens=("amplitude","elastic","matrix_element","differential","scattering","mij","21pair","21_pair")
    if isinstance(value,dict):
        for key,val in value.items():
            label=f"{context}/{key}"
            if isinstance(val,(dict,list)):
                found.extend(_walk_index(val,label))
            elif isinstance(val,str):
                low=(label+" "+val).lower()
                if val.lower().endswith((".npz",".zip")) or any(t in low for t in tokens):
                    found.append({"context":label,"value":val,"relevant":any(t in low for t in tokens)})
    elif isinstance(value,list):
        for i,val in enumerate(value):
            found.extend(_walk_index(val,f"{context}[{i}]"))
    elif isinstance(value,str):
        low=(context+" "+value).lower()
        if value.lower().endswith((".npz",".zip")) or any(t in low for t in tokens):
            found.append({"context":context,"value":value,"relevant":any(t in low for t in tokens)})
    return found

def _candidate_files_from_index(shortlist_zip):
    import io
    refs=[]; text_parts=[]
    with zipfile.ZipFile(shortlist_zip,"r") as z:
        for member in z.infolist():
            if member.is_dir(): continue
            raw=z.read(member)
            if member.filename.lower().endswith(".json"):
                try:
                    data=json.loads(raw.decode("utf-8"))
                    refs.extend(_walk_index(data,member.filename))
                    text_parts.append(json.dumps(data,ensure_ascii=False))
                except Exception as exc:
                    print("JSON index parse note:",member.filename,str(exc))
            elif member.filename.lower().endswith((".txt",".md",".csv")):
                text_parts.append(raw.decode("utf-8",errors="replace"))
    # Extract any literal NPZ/ZIP paths from free text as a second path.
    combined="\n".join(text_parts)
    for match in re.findall(r"""(?i)([A-Za-z0-9_./\\\\ -]+\.(?:npz|zip))""",combined):
        refs.append({"context":"shortlist text","value":match.strip(),"relevant":True})
    return refs,combined

def _resolve_drive_reference(value):
    raw=str(value).strip().strip("\"'")
    if not raw: return None
    p=Path(raw)
    candidates=[]
    if p.is_absolute(): candidates.append(p)
    else:
        candidates.extend([ROOT/raw,ROOT/"DQG13_A31_FAST_RECOVERY_20261219_052314"/raw])
        # JSON indexes often store Drive-relative paths with leading MyDrive/.
        if raw.lower().startswith("mydrive/"): candidates.append(Path("/content/drive")/raw)
        name=Path(raw).name
        if name and name not in (".",".."):
            candidates.append(ROOT/name)
    for candidate in candidates:
        try:
            if candidate.is_file(): return candidate
        except OSError:
            pass
    return None

def locate_amplitude(PhysicalAmplitudeArchive):
    override=Path(AMPLITUDE_NPZ_PATH.strip()) if AMPLITUDE_NPZ_PATH.strip() else None
    if override is not None:
        if not override.is_file(): raise FileNotFoundError(override)
        return override
    zpath=next((p for p in SHORTLISTS if p.is_file()),None)
    if zpath is None: raise FileNotFoundError("A31 production shortlist ZIP not found.")
    print("Production shortlist:",zpath)
    refs,index_text=_candidate_files_from_index(zpath)
    relevant=[x for x in refs if x.get("relevant") or str(x.get("value","")).lower().endswith(".npz")]
    print("Index references inspected:",len(refs))
    print("Relevant amplitude/source references:",len(relevant))
    for item in relevant[:80]:
        print(" INDEX:",item["context"],"->",item["value"])
    candidates=[]; provenance={}
    for item in relevant:
        value=str(item.get("value",""))
        resolved=_resolve_drive_reference(value)
        if resolved is not None and resolved.suffix.lower()==".npz":
            candidates.append(resolved); provenance[str(resolved)]=item
        elif resolved is not None and resolved.suffix.lower()==".zip":
            with zipfile.ZipFile(resolved,"r") as inner:
                for member in inner.infolist():
                    if not member.is_dir() and member.filename.lower().endswith(".npz"):
                        target=OUT/f"indexed_{len(candidates)}_{Path(member.filename).name}"
                        target.write_bytes(inner.read(member)); candidates.append(target)
                        provenance[str(target)]={"context":item["context"],"value":f"{resolved}::{member.filename}"}
    # Search the index's recovery directory and named source folders for NPZs
    # whose paths were omitted from a JSON field but whose archive names are diagnostic.
    search_roots=[zpath.parent,ROOT/"DQG13_A31_FAST_RECOVERY_20261219_052314",
        ROOT/"DQG_A31_R27_21PAIR_EFFECTIVE_YUKAWA",ROOT/"DQG_A31_R27_CANONICAL_TRANSPORT",
        ROOT/"DQG13_R3_IndependentEntropy_v2"]
    # Include only top-level A31-named directories. Avoid scanning unrelated Drive data.
    try: search_roots.extend([p for p in ROOT.glob("*A31*") if p.is_dir()])
    except OSError: pass
    seen={str(p.resolve()) for p in candidates if p.exists()}
    inspected_archives=set()
    for sr in dict.fromkeys(search_roots):
        if not sr.exists(): continue
        try:
            for p in sr.rglob("*.npz"):
                sp=str(p.resolve())
                if sp in seen: continue
                low=(str(p.parent)+" "+p.name).lower()
                if any(t in low for t in ("amplitude","elastic","matrix_element","differential","scattering","21pair","21_pair","mij")):
                    candidates.append(p); provenance[sp]={"context":"A31 source inventory","value":sp}
                    seen.add(sp)
            for zp in sr.rglob("*.zip"):
                zkey=str(zp.resolve())
                if zkey in inspected_archives: continue
                inspected_archives.add(zkey)
                try:
                    with zipfile.ZipFile(zp,"r") as archive:
                        for member in archive.infolist():
                            if not member.is_dir() and member.filename.lower().endswith(".npz"):
                                low=(str(zp)+" "+member.filename).lower()
                                if not any(t in low for t in ("amplitude","elastic","matrix_element","differential","scattering","21pair","21_pair","mij")):
                                    continue
                                target=OUT/f"inventory_{len(candidates)}_{Path(member.filename).name}"
                                target.write_bytes(archive.read(member))
                                candidates.append(target)
                                provenance[str(target)]={"context":"A31 nested archive inventory","value":f"{zp}::{member.filename}"}
                except (OSError,zipfile.BadZipFile) as exc:
                    print("Archive inventory note:",zp,str(exc))
        except (OSError,PermissionError) as exc:
            print("Inventory note:",sr,str(exc))
    # Some manifest entries use a file id or an opaque key; print their related
    # record text so the physical NPZ can be matched without guessing.
    if not candidates:
        print("No exact NPZ path resolved. Relevant shortlist excerpts:")
        for line in index_text.splitlines():
            low=line.lower()
            if any(t in low for t in ("amplitude","elastic","matrix_element","differential","scattering","mij","21 pair","21_pair",".npz")):
                print(line[:1800])
    valid=[]; failures=[]
    for i,p in enumerate(dict.fromkeys(candidates)):
        try:
            amp=PhysicalAmplitudeArchive.load(p)
            print("Valid physical 21-pair amplitude archive:",p,"SHA-256:",amp.source_sha256)
            valid.append(p)
        except Exception as exc:
            failures.append((str(p),str(exc)))
            print("Candidate rejected:",p,str(exc))
    if len(valid)!=1:
        raise RuntimeError(
            "Physical amplitude resolution did not identify exactly one schema-valid archive. "
            f"Resolved candidates={len(candidates)}; valid archives={len(valid)}; "
            f"candidate errors={failures[:40]}. The 420-row Yukawa transport table is not accepted here."
        )
    return valid[0]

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
    from dqg_a31_sources import (A31OccupationSource,PhysicalAmplitudeArchive,CANONICAL_OMEGA_D_H2,
        COMMON_SCALE_R26,DEGENERACIES,MASSES_R26_GEV,SPECIES,sha256_file)
    from dqg_collision_kernel import A31PhysicalCollisionRates
    from dqg_jordan_metric_perturbations import JordanFrameMetric,JordanFrameParameters,MPC_INV_TO_GEV
    from dqg_class_eb import (run_class_einstein_boltzmann,jordan_limit_bound,
        evaluate_postdecoupling_source_consistency)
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
    amp_path=locate_amplitude(PhysicalAmplitudeArchive)
    source=A31OccupationSource.load(R3,expected_sha256=EXPECTED_R3)
    amps=PhysicalAmplitudeArchive.load(amp_path)
    if source.f_grid.shape!=(459,6,2401) or not np.array_equal(source.degeneracy,DEGENERACIES):
        raise ValueError("Canonical six-state source schema mismatch")
    if not np.allclose(source.masses_GeV,MASSES_R26_GEV,rtol=0,atol=1e-12):
        raise ValueError("R26 mass vector mismatch")
    if amps.M2.shape[0]!=21: raise ValueError("Physical differential amplitude must contain 21 pairs")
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
    dR=1e-5*source.moments(source.a_kinetic_endpoint)[0]
    metric_solution=metric.solve_constraints(k_Mpc_inv=.1,a=1,conformal_H_Mpc_inv=2.2e-4,
        R_background_GeV2=Rvac,delta_rho_GeV4=dR,
        momentum_density_Mpc_inv_GeV4=dR*1e-3,anisotropic_stress_GeV4=dR*1e-7)
    pre=evaluate_postdecoupling_source_consistency(source,hierarchy_start_a=source.a_kinetic_endpoint,samples=64)
    jordan=jordan_limit_bound(a_min=1e-14,delta_rho_GeV4=source.moments(source.a_kinetic_endpoint)[0])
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
    print("21-pair amplitude SHA-256:",amps.source_sha256)
    print("Jordan vacuum trace relative residual:",vacrel)
    print("Post-decoupling source consistency:",pre["maximum_background_back_extension_error"])
    rates=A31PhysicalCollisionRates(source,amps)
    kmax=10.0
    coarse=rates.compute_report(n_a=48,n_q=24,mu_order=20,max_k_Mpc_inv=kmax,endpoint_limit=.1,coverage_limit=.98)
    fine=rates.compute_report(n_a=64,n_q=32,mu_order=24,max_k_Mpc_inv=kmax,endpoint_limit=.1,coverage_limit=.98)
    rel=lambda x,y:abs(float(x)-float(y))/max(abs(float(x)),abs(float(y)),1e-12)
    conv={
        "hierarchy_start_log_a_shift":abs(math.log(fine.hierarchy_start_a/coarse.hierarchy_start_a)),
        "source_endpoint_q99_relative_difference":rel(fine.gamma_over_H_at_source_endpoint_q99,coarse.gamma_over_H_at_source_endpoint_q99),
        "maximum_post_start_q99_relative_difference":rel(fine.maximum_post_start_q99_gamma_over_H,coarse.maximum_post_start_q99_gamma_over_H),
        "amplitude_coverage_absolute_difference":abs(fine.amplitude_coverage_fraction-coarse.amplitude_coverage_fraction),
        "coarse_gate_pass":coarse.collisionless_hierarchy_justified,
        "fine_gate_pass":fine.collisionless_hierarchy_justified,
    }
    conv["passed"]=bool(conv["hierarchy_start_log_a_shift"]<.12 and conv["source_endpoint_q99_relative_difference"]<.15
        and conv["maximum_post_start_q99_relative_difference"]<.15 and conv["amplitude_coverage_absolute_difference"]<.01
        and conv["coarse_gate_pass"] and conv["fine_gate_pass"])
    if not conv["passed"]:
        result={"status":"AWAITING_KINETIC_QUADRATURE_CONVERGENCE","canonical_Omega_D_h2":CANONICAL_OMEGA_D_H2,
            "decoupling_report":fine.as_dict(),"kinetic_convergence":conv,"full_metric_perturbation_hierarchy_run":False,
            "accepted_MCMC_chains_modified":False,"new_MCMC_started":False}
        (OUT/"DQG13_A31_TEST_7_RESULT.json").write_text(json.dumps(result,indent=2))
        print(json.dumps(result,indent=2)); return 0
    print("Kinetic boundary:",fine.hierarchy_start_a)
    print("Gamma_tr/H q99 at boundary:",fine.gamma_over_H_at_hierarchy_start_q99)
    print("Maximum k/(aH) at boundary:",fine.k_over_conformal_H_at_hierarchy_start)
    print("Amplitude coverage:",fine.amplitude_coverage_fraction)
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
        ("physical 21-pair differential-amplitude schema",True),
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
        "R3_v2_sha256":source.source_sha256,"physical_amplitude_sha256":amps.source_sha256,
        "kinetic_endpoint_a":source.a_kinetic_endpoint,"decoupling_report":fine.as_dict(),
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

# Colab notebook sets this to the explicit path, if needed.
AMPLITUDE_NPZ_PATH=os.environ.get("DQG_A31_AMPLITUDE_NPZ_PATH","")
if __name__=="__main__": main()
