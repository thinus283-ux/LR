"""Canonical six-state A31 source and physical differential-amplitude readers."""
from __future__ import annotations
from dataclasses import dataclass
import hashlib, json, re
from pathlib import Path
from typing import Any
import numpy as np
from scipy.interpolate import RegularGridInterpolator

CANONICAL_OMEGA_D_H2 = 0.1149967320
SPECIES = ("G_0++_gs","Gstar_0++_ex1","T_2++_gs","P_0-+_gs","U_2-+_gs","Tstar_2++_ex1")
DEGENERACIES = np.asarray([1,1,5,1,5,5],float)
MASSES_R26_GEV = np.asarray([0.547349400168,0.886818943111,0.774337990488,0.871039762658,1.015802893693,1.045189809746])
COMMON_SCALE_R26 = 1.0946663982107

def sha256_file(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def _metadata(z):
    for key in ("metadata_json","metadata","meta_json","archive_metadata"):
        if key in z.files:
            a=np.asarray(z[key])
            if a.size==1 and a.dtype.kind in "US":
                try:
                    v=json.loads(str(a.reshape(-1)[0]))
                    if isinstance(v,dict): return v
                except (ValueError,TypeError): pass
    return {}

@dataclass
class A31OccupationSource:
    a_grid: np.ndarray
    q_grid_GeV: np.ndarray
    f_grid: np.ndarray
    T_D_grid_GeV: np.ndarray
    source_sha256: str
    source_path: str
    masses_GeV: np.ndarray
    degeneracy: np.ndarray
    canonical_Omega_D_h2: float
    common_scale: float
    metadata: dict

    @classmethod
    def load(cls,path,expected_sha256=None,canonical_Omega_D_h2=CANONICAL_OMEGA_D_H2):
        path=Path(path)
        if not path.is_file(): raise FileNotFoundError(path)
        digest=sha256_file(path)
        if expected_sha256 and digest.lower()!=expected_sha256.lower():
            raise ValueError(f"R3-v2 SHA-256 mismatch: {digest}")
        with np.load(path,allow_pickle=False) as z:
            req={"a_grid","q_grid_GeV","f_grid","T_D_grid_GeV"}
            miss=req-set(z.files)
            if miss: raise KeyError(f"R3-v2 source missing {sorted(miss)}")
            a=np.asarray(z["a_grid"],float); q=np.asarray(z["q_grid_GeV"],float)
            f=np.asarray(z["f_grid"],float); T=np.asarray(z["T_D_grid_GeV"],float)
            meta=_metadata(z)
        if f.shape!=(len(a),6,len(q)) or T.shape!=a.shape:
            raise ValueError("R3-v2 phase-space schema does not match (a,6,q)")
        if len(a)<20 or len(q)<100 or not np.all(np.isfinite(a)) or not np.all(np.isfinite(q)) or not np.all(np.isfinite(f)) or not np.all(np.isfinite(T)):
            raise ValueError("R3-v2 source grids are incomplete or non-finite")
        if np.any(np.diff(a)<=0) or np.any(np.diff(q)<=0) or np.any(f<0) or not np.isclose(a[-1],1,rtol=0,atol=1e-12):
            raise ValueError("R3-v2 source requires increasing grids, nonnegative f and a_today=1")
        if not np.isclose(canonical_Omega_D_h2,CANONICAL_OMEGA_D_H2,rtol=0,atol=1e-14):
            raise ValueError("Only the source-derived canonical abundance is accepted")
        if not meta: raise ValueError("R3-v2 metadata_json is required")
        if len(meta.get("masses_GeV",[]))!=6 or not np.allclose(np.asarray(meta["masses_GeV"],float)*COMMON_SCALE_R26,MASSES_R26_GEV,rtol=0,atol=3e-9):
            raise ValueError("R3 mass vector does not map to the R26 common-scale ledger")
        if not np.array_equal(np.asarray(meta.get("degeneracies",[]),float),DEGENERACIES):
            raise ValueError("R3 degeneracies do not match canonical A31 order")
        # Preserve the source's descriptive labels, but derive the actual
        # six CLASS slots from the ordered mass and degeneracy ledgers above.
        # R3 v2 carries legacy channel labels (for example "0++", "2++", ...)
        # that are not the Revision 27 A31 state names.  They are not used to
        # permute f_grid: the validated numerical ledgers define each slot.
        raw_species = meta.get("species")
        if raw_species is not None:
            if isinstance(raw_species, str):
                try:
                    decoded = json.loads(raw_species)
                except (ValueError, TypeError):
                    decoded = None
                raw_species = decoded if decoded is not None else [raw_species]
            if isinstance(raw_species, dict):
                for key in ("species", "states", "order", "registry",
                            "species_order", "state_order"):
                    if key in raw_species:
                        raw_species = raw_species[key]
                        break
                else:
                    raw_species = list(raw_species.values())
            if not isinstance(raw_species, (list, tuple)) or len(raw_species) != 6:
                raise ValueError(
                    "R3 species metadata must describe six ordered labels; "
                    f"received {type(raw_species).__name__}"
                )

            def _species_label(entry):
                if isinstance(entry, str) and entry.strip():
                    return entry.strip()
                if isinstance(entry, dict):
                    for field in ("symbol", "canonical_symbol", "species_symbol",
                                  "id", "name", "label", "state", "key"):
                        value = entry.get(field)
                        if isinstance(value, str) and value.strip():
                            return value.strip()
                return None

            labels = tuple(_species_label(entry) for entry in raw_species)
            if any(label is None for label in labels) or len(set(labels)) != 6:
                raise ValueError("R3 configuration metadata must contain six distinct readable labels")

            def _species_key(label):
                return re.sub(r"[^a-z0-9]+", "", str(label).strip().lower())

            observed = tuple(_species_key(label) for label in labels)
            canonical = tuple(_species_key(label) for label in SPECIES)
            if set(observed) == set(canonical) and observed != canonical:
                raise ValueError(
                    "R3 metadata contains the six canonical A31 names in a different "
                    f"order: {labels}; expected {SPECIES}"
                )

            meta["_species_registry_raw_labels"] = list(labels)
            meta["_canonical_species_order"] = list(SPECIES)
            meta["_species_registry_slot_source"] = (
                "ordered R3 mass ledger after COMMON_SCALE_R26 and ordered "
                "degeneracy ledger; both match the Revision 27 A31 registry"
            )
            meta["_species_registry_validation"] = (
                "canonical A31 labels verified"
                if observed == canonical
                else "source labels retained; canonical slots verified "
                     "by ordered mass and degeneracy ledgers"
            )
            # If metadata supplies structured species records, validate any
            # embedded mass and spin degeneracy against the same numerical slot.
            # Both the original R3 mass scale and the R26 common-scale mass are
            # accepted; no occupation array is permuted or rewritten.
            raw_masses = np.asarray(meta["masses_GeV"], float)
            for index, entry in enumerate(raw_species):
                if not isinstance(entry, dict):
                    continue
                embedded_mass = next(
                    (entry[key] for key in ("mass_GeV", "mass", "m_GeV", "m0_GeV")
                     if key in entry), None
                )
                embedded_deg = next(
                    (entry[key] for key in ("degeneracy", "g", "spin_degeneracy")
                     if key in entry), None
                )
                if embedded_mass is not None:
                    mass_value = float(embedded_mass)
                    if not (
                        np.isclose(mass_value, raw_masses[index], rtol=0, atol=3e-10)
                        or np.isclose(mass_value, MASSES_R26_GEV[index], rtol=0, atol=3e-10)
                    ):
                        raise ValueError(
                            f"R3 species record {index} mass conflicts with both "
                            "the R3 and R26 canonical ledgers"
                        )
                if embedded_deg is not None and not np.isclose(
                    float(embedded_deg), float(DEGENERACIES[index]), rtol=0, atol=0
                ):
                    raise ValueError(
                        f"R3 species record {index} degeneracy conflicts with the "
                        "canonical A31 registry"
                    )
        return cls(a,q*COMMON_SCALE_R26,f,T,digest,str(path),MASSES_R26_GEV.copy(),DEGENERACIES.copy(),float(canonical_Omega_D_h2),COMMON_SCALE_R26,meta)

    @property
    def chemical_endpoint_index(self):
        """Index of the R3 v2 A44 3-to-2 chemical freeze-out marker (x=M0/T_D=150).

        This boundary is supplied by the chemical-network run. It is not a
        calculation of elastic 2-to-2 kinetic decoupling.
        """
        m0_R3=float(self.masses_GeV[0]/self.common_scale)
        threshold=m0_R3/150.0
        hits=np.flatnonzero(self.T_D_grid_GeV<=threshold*(1.0+5e-10))
        if not len(hits):
            raise ValueError("R3 source does not contain its x=150 chemical freeze-out marker")
        index=int(hits[0])
        if index>=len(self.a_grid)-1:
            raise ValueError("R3 chemical endpoint leaves no post-chemistry phase-space tail")
        return index

    @property
    def a_chemical_endpoint(self):
        return float(self.a_grid[self.chemical_endpoint_index])

    @property
    def kinetic_endpoint_index(self):
        """Legacy compatibility alias; this is the chemical endpoint, not kinetic decoupling."""
        return self.chemical_endpoint_index

    @property
    def a_kinetic_endpoint(self):
        """Legacy alias for the R3 chemical-freezeout marker.

        Elastic kinetic decoupling is determined separately from the R27
        elastic transport history and must never be inferred from this alias.
        """
        return self.a_chemical_endpoint

    def distribution_at(self,a,q_GeV=None):
        if not np.isfinite(a) or a<=0: raise ValueError("a must be finite and positive")
        q=self.q_grid_GeV if q_GeV is None else np.asarray(q_GeV,float)
        if np.any(q<0) or not np.all(np.isfinite(q)): raise ValueError("q must be finite and nonnegative")
        xa=np.log(a); grid=np.log(self.a_grid)
        if xa<=grid[0]: lo=hi=0; t=0.0
        elif xa>=grid[-1]: lo=hi=len(grid)-1; t=0.0
        else:
            hi=int(np.searchsorted(grid,xa)); lo=hi-1; t=(xa-grid[lo])/(grid[hi]-grid[lo])
        out=np.empty((6,q.size),float)
        qf=q.reshape(-1)
        for i in range(6):
            f0=np.interp(qf,self.q_grid_GeV,self.f_grid[lo,i],left=self.f_grid[lo,i,0],right=0.0)
            if hi==lo: out[i]=f0
            else:
                f1=np.interp(qf,self.q_grid_GeV,self.f_grid[hi,i],left=self.f_grid[hi,i,0],right=0.0)
                out[i]=(1-t)*f0+t*f1
        return out.reshape((6,)+q.shape)

    def raw_species_moments(self,a):
        f=self.distribution_at(a); q=self.q_grid_GeV
        eps=np.sqrt(q[None,:]**2+(a*self.masses_GeV[:,None])**2)
        rho=self.degeneracy/(2*np.pi**2*a**4)*np.trapezoid(q[None,:]**2*eps*f,x=q,axis=1)
        p=self.degeneracy/(6*np.pi**2*a**4)*np.trapezoid(q[None,:]**4/eps*f,x=q,axis=1)
        return rho,p

    def canonical_normalization(self,rho_crit_h2_GeV4=8.0992e-47):
        rho,_=self.raw_species_moments(1.0); total=float(np.sum(rho))
        if not np.isfinite(total) or total<=0: raise FloatingPointError("Non-positive R3 present density")
        return self.canonical_Omega_D_h2*rho_crit_h2_GeV4/total

    def species_omega_h2(self,rho_crit_h2_GeV4=8.0992e-47):
        rho,_=self.raw_species_moments(1.0)
        values=rho*self.canonical_normalization(rho_crit_h2_GeV4)/rho_crit_h2_GeV4
        if not np.isclose(np.sum(values),self.canonical_Omega_D_h2,rtol=2e-13,atol=0): raise ArithmeticError("Six state densities do not sum to the canonical abundance")
        return values

    def moments(self,a):
        rho,p=self.raw_species_moments(a); w=self.canonical_normalization()
        ri=rho*w; pi=p*w
        return float(np.sum(ri)),float(np.sum(pi)),ri,pi

@dataclass
class PhysicalAmplitudeArchive:
    s_grid_GeV2: np.ndarray
    cos_theta_grid: np.ndarray
    M2: np.ndarray
    source_sha256: str
    source_path: str
    identical_factor_included: bool
    spin_averaged: bool
    pair_order: tuple
    metadata: dict
    _interpolators: tuple|None=None

    @classmethod
    def load(cls,path,expected_sha256=None):
        path=Path(path)
        if not path.is_file(): raise FileNotFoundError(path)
        digest=sha256_file(path)
        if expected_sha256 and digest.lower()!=expected_sha256.lower(): raise ValueError("Physical amplitude SHA-256 mismatch")
        with np.load(path,allow_pickle=False) as z:
            keys=list(z.files); meta=_metadata(z)
            arrays={k:np.asarray(z[k]) for k in keys if np.asarray(z[k]).dtype.kind in "fiu"}
            texts={k:np.asarray(z[k]) for k in keys if np.asarray(z[k]).dtype.kind in "US"}
            bools={k:np.asarray(z[k]) for k in keys if np.asarray(z[k]).dtype.kind=="b"}
        norm=lambda x:re.sub(r"[^a-z0-9]","",x.lower())
        sa={"sgrid","sgridgev2","mandelstamssgrid","mandelstamssgridgev2","mandelstamgrid","mandelstamgridgev2","mandelstamsquaredgridgev2"}
        ma={"costhetagrid","costhetagridvalues","costhetavals","cosinegrid","mugrid","angularcosinegrid","cosineofscatteringangle"}
        sk=[k for k in arrays if norm(k) in sa]; mk=[k for k in arrays if norm(k) in ma]
        if len(sk)!=1 or len(mk)!=1: raise ValueError(f"Amplitude file must uniquely declare s and cos(theta) grids; keys={keys}")
        s=np.asarray(arrays[sk[0]],float).reshape(-1); mu=np.asarray(arrays[mk[0]],float).reshape(-1)
        if len(s)<4 or len(mu)<4 or np.any(np.diff(s)<=0) or np.any(np.diff(mu)<=0) or np.min(s)<=0 or np.min(mu)<-1-1e-12 or np.max(mu)>1+1e-12:
            raise ValueError("Amplitude grids must be increasing and physical")
        shape=(21,len(s),len(mu)); blocks=[v for v in arrays.values() if v.shape==shape]
        if not blocks and len(s)!=len(mu):
            tr=[v for v in arrays.values() if v.shape==(21,len(mu),len(s))]
            if len(tr)==1: blocks=[np.transpose(tr[0],(0,2,1))]
        if len(blocks)==1:
            M2=np.asarray(blocks[0],float)
        else:
            named=[]
            for i in range(6):
                for j in range(i,6):
                    aliases={f"m2{i}{j}",f"mij{i}{j}",f"amp{i}{j}",f"amplitude{i}{j}"}
                    match=[v for k,v in arrays.items() if norm(k) in aliases]
                    if len(match)!=1 or match[0].shape!=(len(s),len(mu)):
                        raise ValueError("Expected 21 pair-resolved differential amplitude blocks")
                    named.append(np.asarray(match[0],float))
            M2=np.stack(named,axis=0)
        if not np.all(np.isfinite(M2)) or np.any(M2<0): raise ValueError("Amplitude blocks must be finite and nonnegative")
        pairs=tuple((i,j) for i in range(6) for j in range(i,6))
        meta_text=json.dumps(meta,sort_keys=True).lower()
        textvals=[str(v) for a in texts.values() for v in a.reshape(-1)]
        meta_text+=" "+" ".join(textvals)
        spin=meta.get("spin_averaged",meta.get("spin_average",meta.get("spin_average_declared",False)))
        if not spin: spin=("spin" in meta_text and ("average" in meta_text or "averaged" in meta_text))
        if not spin: raise ValueError("Amplitude metadata must declare spin averaging")
        identical=meta.get("identical_final_state_factor_included",meta.get("identical_final_state_factor_applied",None))
        if identical is None: identical=meta.get("identical_final_state_factor",None)
        if isinstance(identical,str):
            st=identical.strip().lower()
            if st in ("true","yes","included","applied","1/2","0.5"): identical=True
            elif st in ("false","no","not included","not applied","1","1.0"): identical=False
        if isinstance(identical,(int,float)) and not isinstance(identical,bool):
            if np.isclose(float(identical),0.5): identical=True
            elif np.isclose(float(identical),1.0): identical=False
            else: raise ValueError("Unrecognised identical-final-state factor")
        if identical is None:
            if "identical final state factor included" in meta_text: identical=True
            elif "identical final state factor not included" in meta_text: identical=False
            else: raise ValueError("Amplitude metadata must declare the identical-final-state factor")
        if isinstance(identical,(int,float)) and not isinstance(identical,bool):
            if np.isclose(float(identical),0.5): identical=True
            elif np.isclose(float(identical),1.0): identical=False
            else: raise ValueError("Unrecognised identical-final-state factor")
        raw=meta.get("canonical_pair_order",meta.get("pair_order"))
        if raw is None:
            for key in ("canonical_pair_order","pair_order","pair_indices"):
                if key in arrays: raw=arrays[key]; break
                if key in texts: raw=texts[key].reshape(-1)[0]; break
        if isinstance(raw,str):
            try: raw=json.loads(raw)
            except ValueError: raw=None
        if raw is not None:
            if isinstance(raw,str):
                try: raw=json.loads(raw)
                except ValueError: raw=None
            if raw is not None and tuple(tuple(int(y) for y in x) for x in raw)!=pairs:
                raise ValueError("Amplitude pair order is not canonical")
        if raw is None and "canonical unordered-pair order" not in meta_text and "canonical_pair_order" not in meta_text:
            raise ValueError("Amplitude metadata must declare canonical unordered-pair order")
        interps=tuple(RegularGridInterpolator((s,mu),M2[i],bounds_error=False,fill_value=0.0) for i in range(21))
        return cls(s,mu,M2,digest,str(path),bool(identical),True,pairs,meta,interps)

    def pair_index(self,i,j):
        if i>j: i,j=j,i
        if not(0<=i<6 and 0<=j<6): raise IndexError("Species index out of range")
        return self.pair_order.index((i,j))

    def amplitude_squared(self,pair_index,s_GeV2,cos_theta):
        s,mu=np.broadcast_arrays(np.asarray(s_GeV2,float),np.asarray(cos_theta,float))
        pts=np.column_stack((s.reshape(-1),mu.reshape(-1)))
        return self._interpolators[pair_index](pts).reshape(s.shape)

    def differential_cross_section(self,pair_index,s_GeV2,cos_theta,identical_pair=False):
        s,mu=np.broadcast_arrays(np.asarray(s_GeV2,float),np.asarray(cos_theta,float))
        fac=0.5 if identical_pair and not self.identical_factor_included else 1.0
        return fac*self.amplitude_squared(pair_index,s,mu)/np.maximum(64*np.pi**2*s,1e-300)

    def transport_moments(self,pair_index,s_GeV2,identical_pair=False,quadrature_order=64):
        nodes,weights=np.polynomial.legendre.leggauss(quadrature_order)
        s=np.asarray(s_GeV2,float); mu=np.broadcast_to(nodes,s.shape+(len(nodes),))
        ss=np.broadcast_to(s[...,None],mu.shape)
        ds=self.differential_cross_section(pair_index,ss,mu,identical_pair)
        domega=2*np.pi*weights
        sig0=np.sum(ds*domega,axis=-1)
        sigT=np.sum(ds*domega*(1-nodes),axis=-1)
        P2=0.5*(3*nodes**2-1)
        sigV=np.sum(ds*domega*(1-P2),axis=-1)
        return sig0,sigT,sigV


@dataclass
class A31R27TransportArchive:
    """Canonical R27 21-pair × 2-variant × 10-velocity transport table."""
    velocity_km_s: np.ndarray
    sigma_T_over_mean_mass_cm2_g: np.ndarray
    sigma_V_over_mean_mass_cm2_g: np.ndarray
    pair_order: tuple
    potential_variants: tuple
    masses_GeV: np.ndarray
    degeneracy: np.ndarray
    source_sha256: str
    source_path: str
    metadata: dict

    @classmethod
    def load(cls,path,expected_sha256=None):
        path=Path(path)
        if not path.is_file(): raise FileNotFoundError(path)
        digest=sha256_file(path)
        if expected_sha256 and digest.lower()!=expected_sha256.lower():
            raise ValueError("R27 transport SHA-256 mismatch")
        with np.load(path,allow_pickle=False) as z:
            required=("velocity_km_s","pair_i","pair_j","potential_variants",
                      "sigma_T_over_mean_mass_cm2_g","sigma_V_over_mean_mass_cm2_g",
                      "masses_GeV","degeneracy")
            missing=[k for k in required if k not in z.files]
            if missing: raise KeyError(f"R27 transport archive missing {missing}; keys={list(z.files)}")
            velocity=np.asarray(z["velocity_km_s"],float).reshape(-1)
            pi=np.asarray(z["pair_i"],int).reshape(-1)
            pj=np.asarray(z["pair_j"],int).reshape(-1)
            variants_raw=np.asarray(z["potential_variants"]).reshape(-1)
            if variants_raw.size==2:
                variants=tuple(str(x) for x in variants_raw)
            elif variants_raw.size==20:
                variant_grid=variants_raw.astype(str).reshape(2,10)
                if any(len(set(variant_grid[row].tolist()))!=1 for row in range(2)):
                    raise ValueError("R27 potential labels change within a variant velocity block")
                variants=tuple(str(x) for x in variant_grid[:,0])
            elif variants_raw.size==420:
                variant_rows=variants_raw.astype(str).reshape(21,2,10)
                for pair_index in range(21):
                    if any(len(set(variant_rows[pair_index,variant_index].tolist()))!=1 for variant_index in range(2)):
                        raise ValueError("R27 per-row potential labels change within a velocity block")
                    if tuple(variant_rows[pair_index,:,0].tolist())!=tuple(variant_rows[0,:,0].tolist()):
                        raise ValueError("R27 potential-variant ordering changes between species pairs")
                variants=tuple(str(x) for x in variant_rows[0,:,0])
            else:
                raise ValueError(f"R27 potential_variants must contain 2 labels or 420 row labels; found {variants_raw.size}")
            st_raw=np.asarray(z["sigma_T_over_mean_mass_cm2_g"],float)
            sv_raw=np.asarray(z["sigma_V_over_mean_mass_cm2_g"],float)
            masses=np.asarray(z["masses_GeV"],float).reshape(-1)
            degeneracy=np.asarray(z["degeneracy"],float).reshape(-1)
            meta=_metadata(z)
            keyset=set(z.files)
        expected_pairs=tuple((i,j) for i in range(6) for j in range(i,6))
        if velocity.size not in (10,20,420):
            raise ValueError(f"R27 velocity grid must contain 10 shared nodes, 20 variant nodes or 420 row values; got {velocity.shape}")
        if not np.all(np.isfinite(velocity)) or np.any(velocity<=0):
            raise ValueError("R27 velocity nodes must be finite and positive")
        if velocity.size==10:
            vgrid=velocity.copy()
        elif velocity.size==20:
            vrows=velocity.reshape(2,10)
            if not np.allclose(vrows[0],vrows[1],rtol=0,atol=1e-10):
                raise ValueError("R27 potential variants do not share one ten-node velocity grid")
            vgrid=vrows[0].copy()
        else:
            vrows=velocity.reshape(21,2,10)
            vgrid=vrows[0,0].copy()
            if not all(np.allclose(vrows[p,v],vgrid,rtol=0,atol=1e-10) for p in range(21) for v in range(2)):
                raise ValueError("R27 repeated velocity rows do not share one ten-node grid")
        if np.any(np.diff(vgrid)<=0):
            raise ValueError("R27 velocity nodes must be strictly increasing")
        if variants and len(set(variants))!=len(variants):
            raise ValueError("R27 potential variant labels must be unique")
        if len(variants)!=2:
            raise ValueError(f"R27 table must retain both named potential variants; found {variants}")
        if pi.size not in (21,420) or pj.size!=pi.size:
            raise ValueError("R27 pair_i/pair_j must describe 21 pairs or all 420 rows")
        if pi.size and pj.size and min(int(np.min(pi)),int(np.min(pj)))>=1 and max(int(np.max(pi)),int(np.max(pj)))==6:
            pi=pi-1; pj=pj-1
        if np.any((pi<0)|(pi>5)) or np.any((pj<0)|(pj>5)):
            raise ValueError("R27 pair indices must lie in the canonical six-state registry (zero-based or one-based)")
        if pi.size==21:
            raw_pairs=tuple((int(i),int(j)) for i,j in zip(pi,pj))
        else:
            pair_rows=np.column_stack((pi,pj)).reshape(21,2,10)
            for block in pair_rows.reshape(21,20,2):
                if not np.all(block==block[0]):
                    raise ValueError("R27 row-level pair indices are not grouped in pair × variant × velocity order")
            raw_pairs=tuple(tuple(map(int,pair_rows[k,0,0])) for k in range(21))
        canonical=tuple(tuple(sorted(pair)) for pair in raw_pairs)
        if len(set(canonical))!=21 or set(canonical)!=set(expected_pairs):
            raise ValueError("R27 data do not cover exactly the 21 canonical unordered species pairs")
        pair_reorder=np.asarray([canonical.index(pair) for pair in expected_pairs],int)

        def normalize_sigma(raw,name):
            a=np.asarray(raw,float)
            if a.shape==(21,2,10): out=a.copy()
            elif a.shape==(2,21,10): out=np.transpose(a,(1,0,2)).copy()
            elif a.shape==(21,10,2): out=np.transpose(a,(0,2,1)).copy()
            elif a.shape==(2,10,21): out=np.transpose(a,(2,0,1)).copy()
            elif a.shape==(10,21,2): out=np.transpose(a,(1,2,0)).copy()
            elif a.shape==(10,2,21): out=np.transpose(a,(2,1,0)).copy()
            elif a.size==420: out=a.reshape(21,2,10).copy()
            else:
                raise ValueError(f"{name} must encode 21 × 2 × 10 R27 rows; found {a.shape}")
            if not np.all(np.isfinite(out)) or np.any(out<0):
                raise ValueError(f"{name} must be finite and nonnegative")
            return out
        st=normalize_sigma(st_raw,"sigma_T_over_mean_mass_cm2_g")[pair_reorder]
        sv=normalize_sigma(sv_raw,"sigma_V_over_mean_mass_cm2_g")[pair_reorder]
        if pi.size==420:
            row_pairs=np.column_stack((pi,pj)).reshape(21,2,10)
            if not np.all(row_pairs==row_pairs[:,0:1,0:1]):
                raise ValueError("R27 pair row ordering is inconsistent with the transport data blocks")
        if masses.shape!=(6,) or np.any(~np.isfinite(masses)) or np.any(masses<=0):
            raise ValueError("R27 transport mass vector must contain six positive masses")
        if degeneracy.shape!=(6,) or not np.array_equal(degeneracy,DEGENERACIES):
            raise ValueError("R27 degeneracies do not match the canonical six-state registry")
        if "closure" not in keyset:
            raise ValueError("R27 transport archive must retain its closure record")
        return cls(vgrid,st,sv,expected_pairs,variants,masses,degeneracy,digest,str(path),meta)
