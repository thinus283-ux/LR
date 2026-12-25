#!/usr/bin/env python3
"""Audit supplied DQG 1.3.1 A31 inputs and build a separately labelled transport table.

The two differential-amplitude files are spin-averaged Born-level scalar-Yukawa
inputs. The output is not physical lattice-matched SU(2)_D scattering.
Original R3 and amplitude inputs are read-only.
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import RegularGridInterpolator

OMEGA_D_H2 = 0.1149967320
K32_CURRENT = 2.266914804704392e3
MASS_R3 = np.array([0.500014800,0.810127126,0.707373490,0.795712524,0.927956586,0.954802131])
MASS_R26 = np.array([0.547349400168,0.886818943111,0.774337990488,0.871039762658,1.015802893693,1.045189809746])
DEGENERACY = np.array([1,1,5,1,5,5])
PAIRS = [(i,j) for i in range(6) for j in range(i,6)]
PAIR_ORDER = PAIRS
SPECIES = ["G_0++_gs","Gstar_0++_ex1","T_2++_gs","P_0-+_gs","U_2-+_gs","Tstar_2++_ex1"]
C_KMS = 299792.458
GEV2_TO_CM2 = 0.3893793721e-27
GEV_TO_GRAM = 1.7826619216278976e-24

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()

def metadata(z):
    for k in ("metadata_json","metadata","meta_json","archive_metadata"):
        if k in z.files:
            a=np.asarray(z[k])
            if a.size==1 and a.dtype.kind in "US":
                try:
                    v=json.loads(str(a.reshape(-1)[0]))
                    if isinstance(v,dict): return v
                except (ValueError,TypeError): pass
    return {}

def audit_r3(path: Path) -> dict:
    with np.load(path,allow_pickle=False) as z:
        required={"a_grid","q_grid_GeV","f_grid","metadata_json"}
        missing=required-set(z.files)
        if missing: raise ValueError(f"{path.name}: missing {sorted(missing)}")
        a=np.asarray(z["a_grid"],float); q=np.asarray(z["q_grid_GeV"],float)
        f=np.asarray(z["f_grid"],float); meta=metadata(z)
    if f.shape!=(len(a),6,len(q)): raise ValueError(f"{path.name}: invalid (a,6,q) shape {f.shape}")
    if not all(np.isfinite(x).all() for x in (a,q,f)): raise ValueError(f"{path.name}: non-finite values")
    if np.any(f<0) or np.any(np.diff(a)<=0) or np.any(np.diff(q)<=0): raise ValueError(f"{path.name}: occupation/grid check failed")
    m=np.asarray(meta.get("masses_GeV",[]),float); g=np.asarray(meta.get("degeneracies",[]),int)
    if m.shape!=(6,) or not np.allclose(MASS_R26/m,(MASS_R26/m)[0],rtol=0,atol=3e-9): raise ValueError(f"{path.name}: R3/R26 common-scale mismatch")
    if g.shape!=(6,) or not np.array_equal(g,DEGENERACY): raise ValueError(f"{path.name}: degeneracy mismatch")
    return {"file":path.name,"bytes":path.stat().st_size,"sha256":sha256(path),"shape_f_grid":list(f.shape),
            "all_numeric_arrays_finite":True,"occupations_nonnegative":True,"species_order":meta.get("species",SPECIES),
            "masses_R3_GeV":m.tolist(),"masses_R26_GeV":MASS_R26.tolist(),
            "common_scale_R26_over_R3":float((MASS_R26/m)[0]),"degeneracies":g.tolist(),
            "recorded_K32_GeV_minus5":float(meta.get("K32_GeV_minus5",np.nan)),
            "interpretation":"Preserved historical source array; recorded K32 belongs to its generating run. Its raw Omega_i_h2 sum is not used as the DQG 1.3.1 abundance."}

def velocity_from_s(mi,mj,s):
    den=float(s-mi*mi-mj*mj)
    if den<=0: return 0.0
    ratio=2*mi*mj/den
    return float(C_KMS*np.sqrt(max(0.0,1.0-ratio*ratio)))

def invariant_s(mi,mj,v):
    b=np.asarray(v,float)/C_KMS
    if np.any(b<0) or np.any(b>=1): raise ValueError("relative velocity must lie in [0,c)")
    return mi*mi+mj*mj+2*mi*mj/np.sqrt(1-b*b)

def build_born_transport(paths,velocity_nodes=192,angular_gauss_per_interval=2):
    if len(paths)!=2: raise ValueError("exactly two differential-amplitude archives are required")
    loaded=[]
    for p in paths:
        with np.load(p,allow_pickle=False) as z:
            meta=metadata(z); s=np.asarray(z["s_grid_GeV2"],float); mu=np.asarray(z["cos_theta_grid"],float); m2=np.asarray(z["M2"],float)
        if s.ndim!=1 or mu.ndim!=1 or m2.shape!=(21,len(s),len(mu)): raise ValueError(f"{p.name}: expected 21 x Ns x Nmu M2")
        if np.any(np.diff(s)<=0) or np.any(np.diff(mu)<=0) or np.any(mu<-1) or np.any(mu>1): raise ValueError(f"{p.name}: invalid grids")
        if not np.isfinite(m2).all() or np.any(m2<0): raise ValueError(f"{p.name}: M2 must be finite/nonnegative")
        if meta.get("spin_averaged") is not True: raise ValueError(f"{p.name}: spin averaging not declared")
        if meta.get("canonical_pair_order")!=[list(x) for x in PAIRS]: raise ValueError(f"{p.name}: pair order mismatch")
        if not np.allclose(np.asarray(meta.get("masses_GeV",[]),float),MASS_R26,rtol=0,atol=3e-12): raise ValueError(f"{p.name}: mass ledger mismatch")
        if not np.array_equal(np.asarray(meta.get("degeneracies",[]),int),DEGENERACY): raise ValueError(f"{p.name}: degeneracy mismatch")
        if meta.get("identical_final_state_factor_included") is not False: raise ValueError(f"{p.name}: identical-pair convention not declared")
        loaded.append((p,meta,s,mu,m2))
    s_hi=min(float(x[2][-1]) for x in loaded)
    vmax=min(velocity_from_s(MASS_R26[i],MASS_R26[j],s_hi) for i,j in PAIRS)
    v=np.geomspace(1.0,vmax*(1-1e-8),int(velocity_nodes))
    if angular_gauss_per_interval not in (2,3): raise ValueError("angular_gauss_per_interval must be 2 or 3")
    gx,gw=leggauss(angular_gauss_per_interval); mus=[]; weights=[]
    for lo,hi in zip(loaded[0][3][:-1],loaded[0][3][1:]):
        half=.5*(hi-lo); mid=.5*(hi+lo)
        mus.extend((mid+half*gx).tolist()); weights.extend((half*gw).tolist())
    mus=np.asarray(mus); weights=np.asarray(weights)
    st=np.empty((21,2,len(v))); sv2=np.empty_like(st); svL=np.empty_like(st); s0=np.empty_like(st)
    for iv,(_,_,s,mu,m2) in enumerate(loaded):
        interp=[RegularGridInterpolator((s,mu),m2[k],bounds_error=True) for k in range(21)]
        for ip,(i,j) in enumerate(PAIRS):
            ss=invariant_s(MASS_R26[i],MASS_R26[j],v)
            if ss.min()<s[0] or ss.max()>s[-1]: raise ValueError("velocity grid leaves measured invariant-energy domain")
            pts=np.stack(np.broadcast_arrays(ss[:,None],mus[None,:]),axis=-1).reshape(-1,2)
            mval=interp[ip](pts).reshape(len(v),len(mus))
            identical=.5 if i==j else 1.0
            ds=identical*mval/(64*np.pi**2*ss[:,None])
            dOmega=2*np.pi*weights[None,:]
            mean=.5*(MASS_R26[i]+MASS_R26[j]); conv=GEV2_TO_CM2/(mean*GEV_TO_GRAM)
            s0[ip,iv]=np.sum(ds*dOmega,axis=1)*conv
            st[ip,iv]=np.sum(ds*dOmega*(1-mus[None,:]),axis=1)*conv
            sv2[ip,iv]=np.sum(ds*dOmega*(1-mus[None,:]**2),axis=1)*conv
            p2=.5*(3*mus**2-1)
            svL[ip,iv]=np.sum(ds*dOmega*(1-p2[None,:]),axis=1)*conv
    meta={"input_kind":"spin-averaged Born-level scalar-Yukawa differential amplitude table",
          "physical_lattice_status":"not lattice matched; Born-level Yukawa inputs only",
          "potential_variants":[x[1].get("potential_variant") for x in loaded],
          "source_files":[x[0].name for x in loaded],"source_sha256":[sha256(x[0]) for x in loaded],
          "pair_count":21,"velocity_node_count":len(v),"velocity_domain_km_s":[float(v[0]),float(v[-1])],
          "masses_R26_GeV":MASS_R26.tolist(),"degeneracies":DEGENERACY.tolist(),
          "angular_rule":"Gauss quadrature on every piecewise-linear angular interval",
          "identical_pair_factor":"one factor of 1/2 applied; absent in source metadata",
          "sigma_V_sin2_weight":"1-cos(theta)^2; R27 Test 2 convention",
          "sigma_V_legendre_weight":"1-P2(cos(theta)); exactly 3/2 times sin2 convention",
          "units":"cm^2/g divided by pair mean rest mass","physical_lattice_matched":False,
          "Omega_D_h2":OMEGA_D_H2,"abundance_origin":"DQG 1.2 source-fed six-configuration A44 kinetic result",
          "R3_abundance_sum_used":False}
    arrays={"velocity_km_s":v,"pair_i":np.array([i for i,j in PAIRS]),"pair_j":np.array([j for i,j in PAIRS]),
            "potential_variants":np.asarray(meta["potential_variants"]),"masses_GeV":MASS_R26,"degeneracy":DEGENERACY,
            "sigma_total_over_mean_mass_cm2_g":s0,"sigma_T_over_mean_mass_cm2_g":st,
            "sigma_V_sin2_over_mean_mass_cm2_g":sv2,"sigma_V_legendre_over_mean_mass_cm2_g":svL,
            "metadata_json":np.asarray(json.dumps(meta,sort_keys=True))}
    return meta,arrays

def audit_collision_matrix(path):
    with np.load(path,allow_pickle=False) as z: arr={k:np.asarray(z[k]) for k in z.files}
    required={"collision_matrix_N6","collision_matrix_N10","invariant_basis_N6","invariant_basis_N10","streaming_matrix_N6","streaming_matrix_N10","collision_gram_N6","collision_gram_N10"}
    return {"file":path.name,"bytes":path.stat().st_size,"sha256":sha256(path),"array_shapes":{k:list(x.shape) for k,x in arr.items()},
            "all_numeric_arrays_finite":all(np.isfinite(x).all() for x in arr.values() if np.issubdtype(x.dtype,np.number)),
            "matches_current_R27_collision_schema":required.issubset(arr),
            "classification":"Apex 6.89 post-chemistry elastic-matrix reference; not the current R27 A31 collision archive"}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input-dir",type=Path,required=True); ap.add_argument("--output-dir",type=Path,required=True)
    ap.add_argument("--velocity-nodes",type=int,default=192); ap.add_argument("--angular-gauss-per-interval",type=int,default=2); args=ap.parse_args()
    root=args.input_dir; out=args.output_dir; out.mkdir(parents=True,exist_ok=True)
    r3=[audit_r3(root/n) for n in ("DQG13_R3_A31_six_species_f_q_a.npz","DQG13_R3_v2_six_species_f_q_a.npz","DQG13_R3_v3_moment_projected_f_q_a.npz")]
    amp=[root/"DQG_R26_2021_Yukawa_differential_amplitudes.npz",root/"DQG_R26_2024_Yukawa_differential_amplitudes.npz"]
    md,arrays=build_born_transport(amp,args.velocity_nodes,args.angular_gauss_per_interval)
    transport=out/"DQG13_A31_BORN_AMPLITUDE_DERIVED_TRANSPORT_2026-12-21.npz"; np.savez_compressed(transport,**arrays)
    collision=audit_collision_matrix(root/"collision_matrices688.npz")
    pdf=root/"21 gun's transport test and canonical A31_.pdf"
    report={"title":"DQG 1.3.1 A31 supplied-input integration audit","date":"2026-12-21",
      "abundance":{"Omega_D_h2":OMEGA_D_H2,"origin":"DQG 1.2 source-fed A44 six-configuration effective kinetic solution","current_A44_K32_GeV_minus5":K32_CURRENT,"BDF_Radau_agreement":9.9e-10,"R3_Omega_i_sums_used":False},
      "R3_inputs":r3,"derived_transport":{"file":transport.name,"sha256":sha256(transport),"bytes":transport.stat().st_size,"metadata":md},
      "collision_matrix_input":collision,"R27_transport_pdf":{"file":pdf.name,"sha256":sha256(pdf),"bytes":pdf.stat().st_size,"scope":"effective central spin-independent Yukawa transport"},
      "physical_scattering":{"basis":"39 L=0 channels in 10 JPC blocks","physical_NBS_archives_present":0,"physical_NBS_archives_required":10,"two_body_blocks_required":5,"multiparticle_first_blocks":["1-+","1++","3-+","3++","4-+"]},
      "R4_R5":{"GR_CLASS_control":"PASS in recorded Test 7 scope","full_physical_collision_metric_hierarchy":"not executed","source_selected_transfer_functions":"not supplied","physical_transfer_seeded_live_baryon_halos":"not executed"},
      "preservation":{"canonical_abundance_changed":False,"original_R3_arrays_modified":False,"accepted_MCMC_modified":False}}
    rp=out/"DQG13_A31_SUPPLIED_INPUT_INTEGRATION_AUDIT_2026-12-21.json"; rp.write_text(json.dumps(report,indent=2,sort_keys=True)+chr(10))
    print(json.dumps({"status":"AUDIT_COMPLETE","report":str(rp),"derived_transport":str(transport)},indent=2))

if __name__=="__main__": main()
