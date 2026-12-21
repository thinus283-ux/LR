"""Restore the exact scalar lattice-anchor NPZ from its versioned array record."""
from __future__ import annotations
import argparse, base64, hashlib, json
from pathlib import Path
import numpy as np

EXPECTED_SHA256 = "250b4e7b56a9c0d3b036ab064b6b1c55b774b2313e5aaf3928f9f36d9c3b9f59"

def restore(record_path: Path, output_path: Path) -> str:
    record=json.loads(record_path.read_text(encoding="utf-8"))
    if record["schema"] != "DQG13_A31_GG_LATTICE_ANCHOR_ARRAYS_V1":
        raise ValueError("Unsupported anchor record schema")
    arrays={}
    for name in record["array_order"]:
        raw=base64.b64decode(record["arrays_float64_base64"][name], validate=True)
        arrays[name]=np.frombuffer(raw, dtype=record["dtype"]).reshape(record["shape"]).copy()
    np.savez_compressed(output_path, **arrays)
    digest=hashlib.sha256(output_path.read_bytes()).hexdigest()
    if digest != EXPECTED_SHA256 or digest != record["source_sha256"]:
        output_path.unlink(missing_ok=True)
        raise ValueError(f"Restored anchor digest mismatch: {digest}")
    return digest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--record",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    print(f"PASS {restore(a.record,a.output)}")

if __name__=="__main__":
    main()
