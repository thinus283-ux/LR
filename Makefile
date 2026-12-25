PYTHON ?= python
OUT_DIR ?= DQG_CMB_RELEASE_PLOTS
REF_OUT_DIR ?= DQG_1_3/OBSERVATIONAL_VALIDATION/CMB/FIGURES
TEST_MODULES = tests/test_theory_coherence.py tests/test_colab_physical_eb_run_all.py tests/test_scale_by_scale_evidence.py tests/test_dqg_coupled_channels.py tests/test_dqg_published_lattice_anchor.py tests/test_dqg_physical_transport.py tests/test_dqg_collisional_kinetics.py tests/test_dqg_test7_controls.py tests/test_dqg_a44_abundance_rate_solution.py tests/test_dqg_multistream_gravity.py tests/test_a42_su2_lattice_reproduction.py A31_MCMC/tests/test_supplied_2026_12_21.py A31_MCMC/tests/test_r26_yukawa_candidates.py tests/test_dqg_cosmological_multistream.py tests/test_unified_variational_identities.py tests/test_yang_mills_uniform_gap_certificate.py

.PHONY: install-check-deps verify verify-release reproduce-a44 plot-cmb plot-cmb-reference

install-check-deps:
	$(PYTHON) -m pip install --disable-pip-version-check -r requirements-ci.txt

verify:
	$(PYTHON) tests/test_repository_integrity.py
	$(PYTHON) -m compileall -q A31_MCMC scripts tests
	PYTHONPATH=A31_MCMC/src $(PYTHON) tests/test_dqg_einstein_boltzmann.py
	PYTHONPATH=A31_MCMC/src $(PYTHON) -m pytest -q $(TEST_MODULES)
	$(PYTHON) scripts/dqg_release.py verify


# Unified read-only release audit. The existing verify target remains unchanged.
verify-release: verify

# Explicit opt-in reproduction; this does not run during verify.
reproduce-a44:
	$(PYTHON) scripts/dqg_release.py reproduce a44

# Usage: make plot-cmb BUNDLE=/path/to/DQG13_A31_SPECTRA_BUNDLE.zip
plot-cmb:
	@test -n "$(BUNDLE)" || (echo "Set BUNDLE=/path/to/DQG13_A31_SPECTRA_BUNDLE.zip" && exit 2)
	$(PYTHON) scripts/dqg_release.py plot-cmb --bundle "$(BUNDLE)" --out-dir "$(OUT_DIR)" $(PLOT_ARGS)

# Rebuild committed reference/control SVGs from the exact CSV source files.
plot-cmb-reference:
	$(PYTHON) scripts/plot_cmb_reference_tables.py --out-dir "$(REF_OUT_DIR)"
