from pathlib import Path
import numpy as np
from A31_MCMC.tools.rebuild_r26_yukawa_candidates import EXPECTED_M2_SHA256, array_sha256, build

def test_rebuilt_candidate_grids_match_uploaded_M2_payloads(tmp_path):
    paths = build(tmp_path)
    assert len(paths) == 2
    for path in paths:
        variant = "R26_2021_Yukawa" if "2021" in path.name else "R26_2024_Yukawa"
        with np.load(path, allow_pickle=False) as data:
            assert data["s_grid_GeV2"].shape == (64,)
            assert data["cos_theta_grid"].shape == (48,)
            assert data["M2"].shape == (21, 64, 48)
            assert array_sha256(data["M2"]) == EXPECTED_M2_SHA256[variant]
            assert np.isfinite(data["M2"]).all()
            assert np.all(data["M2"] >= 0.0)
