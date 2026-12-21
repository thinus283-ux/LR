import hashlib
from pathlib import Path
from A31_MCMC.tools.restore_scalar_lattice_anchor import restore

def test_scalar_lattice_anchor_restores_exact_original_npz(tmp_path):
    root = Path(__file__).resolve().parents[1]
    record = root / "source_archive" / "DQG13_A31_GG_LATTICE_ANCHOR_ARRAYS_2026-12-21.json"
    target = tmp_path / "DQG13_A31_GG_LATTICE_ANCHOR.npz"
    digest = restore(record, target)
    assert target.is_file()
    assert target.stat().st_size == 4737
    assert digest == "250b4e7b56a9c0d3b036ab064b6b1c55b774b2313e5aaf3928f9f36d9c3b9f59"
    assert hashlib.sha256(target.read_bytes()).hexdigest() == digest
