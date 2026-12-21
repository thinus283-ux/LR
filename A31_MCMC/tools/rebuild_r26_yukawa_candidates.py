"""Rebuild the two uploaded R26 Yukawa differential-grid candidates.

The numeric M2 arrays reproduce the supplied notebook formula and are checked
against the array-level SHA-256 digests calculated from the uploaded NPZ files.
Metadata is explicitly classified as a candidate and does not claim a
lattice-matched coupled-channel SU(2) extraction.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np

MASSES = np.array([0.547349400168, 0.886818943111, 0.774337990488,
                   0.871039762658, 1.015802893693, 1.045189809746], float)
DEGENERACIES = np.array([1., 1., 5., 1., 5., 5.])
PAIR_ORDER = [(i, j) for i in range(6) for j in range(i, 6)]
S_GRID = np.linspace(0.1, 50.0, 64)
COS_THETA = np.linspace(-1.0, 1.0, 48)
VARIANTS = {
    "R26_2021_Yukawa": {"alpha": 0.12, "mu": 0.35},
    "R26_2024_Yukawa": {"alpha": 0.18, "mu": 0.28},
}
EXPECTED_M2_SHA256 = {
    "R26_2021_Yukawa": "1bb99ee6fe0e5d9a2b30f66b2c3ac5f0d8b73e35caba2fa40435ea6a3cd126f4",
    "R26_2024_Yukawa": "e0c0a2a87d86abc486ca72b28d60b1c29576935973bf72e0d37dcaff3a026c7d",
}

def array_sha256(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()

def yukawa_born_amplitude(s, cos_theta, m_i, m_j, alpha, mu):
    q2 = (s - (m_i + m_j)**2) * (1.0 - cos_theta) / 2.0
    q2 = np.maximum(q2, 1e-8)
    return np.clip((4.0 * np.pi * alpha * mu / (q2 + mu**2))**2, 0.0, None)

def build(output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for variant, params in VARIANTS.items():
        m2 = np.zeros((21, 64, 48), dtype=float)
        for pair_index, (i, j) in enumerate(PAIR_ORDER):
            for s_index, s in enumerate(S_GRID):
                m2[pair_index, s_index] = yukawa_born_amplitude(
                    s, COS_THETA, MASSES[i], MASSES[j],
                    params["alpha"], params["mu"]
                )
        metadata = {
            "potential_variant": variant,
            "spin_averaged": True,
            "identical_final_state_factor_included": False,
            "canonical_pair_order": [list(pair) for pair in PAIR_ORDER],
            "masses_GeV": MASSES.tolist(),
            "degeneracies": DEGENERACIES.tolist(),
            "yukawa_alpha": params["alpha"],
            "yukawa_mu_GeV": params["mu"],
            "approximation": "Born-level scalar-Yukawa candidate",
            "note": "Reproduced from the uploaded notebook formula; not a lattice-matched coupled-channel physical amplitude archive."
        }
        path = output_dir / f"DQG_{variant}_differential_amplitudes.npz"
        np.savez_compressed(path, s_grid_GeV2=S_GRID,
                            cos_theta_grid=COS_THETA, M2=m2,
                            metadata_json=json.dumps(metadata))
        with np.load(path, allow_pickle=False) as data:
            assert data["M2"].shape == (21, 64, 48)
            assert np.isfinite(data["M2"]).all() and (data["M2"] >= 0).all()
            observed = array_sha256(data["M2"])
        if observed != EXPECTED_M2_SHA256[variant]:
            raise AssertionError(f"M2 array mismatch for {variant}: {observed}")
        written.append(path)
    return written

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("r26_yukawa_candidates"))
    args = parser.parse_args()
    for path in build(args.output_dir):
        print(f"PASS {path.name}: {path.stat().st_size} bytes")

if __name__ == "__main__":
    main()
