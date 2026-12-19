from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "A31_MCMC" / "src"))

import dqg_a44_abundance_rate_solution as a44


def test_common_a44_registry_is_normalized_and_positive():
    assert np.isclose(np.sum(a44.BRANCH), 1.0, rtol=0.0, atol=2e-12)
    assert np.all(a44.MASS > 0.0)
    assert np.all(a44.GDEG > 0.0)
    assert a44.OMEGA_CANONICAL == 0.1149967320


def test_all_three_r3_runners_use_one_common_a44_coefficient():
    expected = "2.2669148047e3"
    paths = [
        ROOT / "A31_MCMC/source_archive/R3_execution/DQG13_R3_v1_execution.py",
        ROOT / "A31_MCMC/source_archive/R3_execution/DQG13_R3_v2_execution.py",
        ROOT / "A31_MCMC/source_archive/R3_execution/DQG13_R3_v3_execution.py",
    ]
    for path in paths:
        assert expected in path.read_text(encoding="utf-8")


def test_common_a44_rate_solution_closes_the_single_abundance():
    result = a44.solve_common_k32()
    assert np.isclose(result["K32_GeV_minus5"], 2.2669148047e3, rtol=2e-5)
    assert abs(result["relative_abundance_residual"]) < 2e-6
    assert np.isclose(result["branch_fraction_sum"], 1.0, atol=2e-12)
    assert result["minimum_sampled_chemical_entropy_production"] >= -1e-12
    assert 20.0 < result["chemical_freezeout_x_Gamma_over_H_1"] < 25.0
