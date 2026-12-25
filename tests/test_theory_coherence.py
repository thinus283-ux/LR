from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CORE_DOCS = [
    ROOT / "README.md",
    ROOT / "DQG_1_3/README.md",
    ROOT / "DQG_1_3/META_THEORY.md",
    ROOT / "DQG_1_3/SCALE_BY_SCALE_COSMOLOGICAL_AND_GRAVITATIONAL_BENCHMARKS.md",
    ROOT / "DQG_1_3/REVISION_27_CURRENT_INTEGRATION.md",
    ROOT / "DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md",
    ROOT / "DQG_1_3/GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md",
    ROOT / "DQG_1_3/QUANTUM_THREAD_CAUSAL_RESPONSE.md",
    ROOT / "A31_MCMC/README.md",
]

def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def test_primary_documents_present_one_coherent_theory():
    documents = {path.relative_to(ROOT).as_posix(): read(path) for path in CORE_DOCS}
    for name, content in documents.items():
        assert "reconstruction" not in content.lower(), name
    meta = documents["DQG_1_3/META_THEORY.md"]
    assert "one parent action" in meta.lower()
    assert "one dynamical spacetime metric" in meta.lower()
    assert "one pure" in meta.lower()
    assert "six internal mass/quantum-number configurations" in meta.lower()
    assert "0.1149967320" in meta
    assert "one canonical abundance" in meta.lower()
    assert "PASS_FULL_EINSTEIN_BOLTZMANN_CLOSURE" in meta

def test_parent_action_is_shared_across_theory_chapters():
    paths = [
        ROOT / "DQG_1_3/META_THEORY.md",
        ROOT / "DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md",
        ROOT / "DQG_1_3/QUANTUM_THREAD_CAUSAL_RESPONSE.md",
    ]
    for path in paths:
        content = read(path)
        assert r"S_{\rm DQG}" in content
        assert r"\frac{R^2}{6M_\chi^2}" in content
        assert r"\zeta R X" in content
        assert r"SU(2)_D" in content

def test_quantum_thread_uses_one_retarded_dressed_operator():
    paths = [
        ROOT / "DQG_1_3/META_THEORY.md",
        ROOT / "DQG_1_3/GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md",
        ROOT / "DQG_1_3/QUANTUM_THREAD_CAUSAL_RESPONSE.md",
    ]
    for path in paths:
        content = read(path)
        assert r"\mathcal K^R_{\rm parent}" in content
        assert r"\Pi^R_{\rm CTP}" in content
        assert r"\chi^R_{\rm DQG}" in content

def test_canonical_abundance_is_consistent_across_entry_points():
    for path in CORE_DOCS:
        content = read(path)
        if "META_THEORY" in path.name or path.name == "README.md":
            assert "0.1149967320" in content, path
    meta = read(ROOT / "DQG_1_3/META_THEORY.md")
    a31 = read(ROOT / "A31_MCMC/README.md")
    assert "2.266914804704392" in meta
    assert "2.266914804704392" in a31
    assert "0.1149967320" in meta
    assert "0.1149967320" in a31


def test_nonminimal_higgs_curvature_response_is_counted_once():
    paths = [
        ROOT / "DQG_1_3/META_THEORY.md",
        ROOT / "DQG_1_3/GAUGE_STRESS_ENERGY_AND_QUANTUM_THREAD.md",
        ROOT / "DQG_1_3/QUANTUM_THREAD_CAUSAL_RESPONSE.md",
    ]
    for path in paths:
        content = read(path)
        assert "Single-counting convention" in content
        assert r"\zeta RX" in content
        assert r"\mathcal K^R_{\rm parent}" in content
        assert r"\Pi^R_{\rm CTP}" in content
    ctp = read(ROOT / "DQG_1_3/CTP_2PI_DERIVATION_AND_R0_R5_CLOSURE.md")
    assert r"\mathcal O_{\mu\nu}=T_{\mu\nu}" in ctp
    assert "single-counting convention" in ctp
    assert "contact contribution is not repeated" in ctp


def test_completed_research_evidence_register_is_preserved():
    evidence_path = ROOT / "DQG_1_3/COMPLETED_RESEARCH_AND_NUMERICAL_EVIDENCE.md"
    assert evidence_path.exists()
    evidence = read(evidence_path)
    for required in [
        "0.1149967320",
        "2.266914804704392",
        "27/27 spectrum/threshold checks",
        "18/18 configured integration checks passed",
        "23/23 checks passed",
        "17/17 regression tests",
        "11/11 checks passed",
        "0.019160",
        "0.802656",
        "8,983.7487",
        "3.5026",
    ]:
        assert required in evidence, required
    assert "reconstruction" not in evidence.lower()
