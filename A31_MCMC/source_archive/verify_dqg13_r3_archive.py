#!/usr/bin/env python3
"""Read-only verification of the DQG 1.3 R3 numerical data archive."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
FILES = {
 "v1": ("R3_occupation_data/DQG13_R3_A31_six_species_f_q_a.npz","fd7939bc979bc06b2ceb220196cd7fc49eb8a7f441648405263e4fef8f440cba",(419,6,2400)),
 "v2": ("R3_occupation_data/DQG13_R3_v2_six_species_f_q_a.npz","943bdf0524f57fc9ba242043dcbfbf84868daa899684e82609fab1a164e01b96",(459,6,2401)),
 "v3": ("R3_occupation_data/DQG13_R3_v3_moment_projected_f_q_a.npz","bb641dd8f160d2288bcd143e5eea04ad055a6a77501e9acde89e1e04e1e6f9a8",(2099,6,1201)),
}
def sha256(path):
 h=hashlib.sha256()
 with path.open("rb") as f:
  for block in iter(lambda:f.read(8*1024*1024),b""): h.update(block)
 return h.hexdigest()

def main():
 for branch,(rel,digest,shape) in FILES.items():
  p=ROOT/rel
  assert p.is_file() and sha256(p)==digest, f"Missing or hash mismatch: {p}"
  with np.load(p,allow_pickle=False) as d:
   a=d["a_grid"]; q=d["q_grid_GeV"]; f=d["f_grid"]
   assert f.shape==shape and np.all(np.isfinite(f)) and np.all(f>=0)
   assert np.all(np.diff(a)>0) and np.all(np.diff(q)>0)
  print(f"PASS {branch}: {shape}, SHA-256 verified")
 matrix=ROOT/"Apex_6_89_elastic_reference/collision_matrices688.npz"
 assert sha256(matrix)=="1d6c1d83296bdf854498500cd6d8133f4c2574757fa20419501b94b8693c8a37"
 with np.load(matrix,allow_pickle=False) as d:
  for key,shape in {"6_0":(72,72),"6_2":(72,72),"10_0":(120,120)}.items():
   x=d[key]; assert x.shape==shape and np.all(np.isfinite(x)) and np.max(np.abs(x-x.T))<1e-12
 print("PASS Apex 6.89 elastic reference matrices.")
if __name__=="__main__": main()
