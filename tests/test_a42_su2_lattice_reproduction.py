import json
import subprocess
import sys
from pathlib import Path

def test_a42_published_lattice_reproduction_11_checks(tmp_path):
    root = Path(__file__).resolve().parents[1]
    script = root / "A31_MCMC" / "source_archive" / "A42_SU2_Lattice_2026-12-21" / "A42_SU2_Lattice_Reproduction.py"
    out = tmp_path / "a42"
    completed = subprocess.run(
        [sys.executable, str(script), "--output-dir", str(out)],
        check=True, capture_output=True, text=True
    )
    results = json.loads((out / "A42_SU2_Lattice_Validation.json").read_text())
    assert results["test_summary"] == {"passed": 11, "total": 11}
    assert all(item["passed"] for item in results["tests"])
    assert abs(results["active_scale_reproduction"]["yukawa"]["sigma_Lambda_minus2"] - 3.7195503343954757) < 2e-8
    assert abs(results["active_scale_reproduction"]["two_gaussian"]["sigma_Lambda_minus2"] - 17.976185287055028) < 2e-8
    assert results["convergence"]["max_relative_sigma_change"] < 1e-8
    assert "11" in completed.stdout
