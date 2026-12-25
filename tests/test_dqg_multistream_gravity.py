"""Collisionless six-state multistream gravitational transport tests."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np

SRC = Path(__file__).resolve().parents[1] / "A31_MCMC" / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dqg_multistream_gravity import (
    MultistreamSheetState,
    build_r3_multistream_sheet,
    common_gravity_stress_energy,
    evolve_multistream_gravity,
    solve_periodic_self_gravity,
)
from dqg_a31_sources import MASSES_R26_GEV


def test_zero_gravity_streams_pass_through_without_bounce_or_merger():
    state = MultistreamSheetState(
        position=np.array([0.20, 0.80]),
        velocity_x=np.array([0.45, -0.45]),
        transverse_speed_squared=np.zeros(2),
        mass_weight=np.array([0.5, 0.5]),
        species_index=np.array([0, 5]),
        stream_index=np.array([0, 1]),
        initial_velocity_x=np.array([0.45, -0.45]),
        box_length=1.0,
    )
    result = evolve_multistream_gravity(
        state, poisson_coupling=0.0, time_step=0.01, steps=20, grid_size=64,
    )
    assert np.allclose(result.final_state.velocity_x, state.velocity_x)
    assert np.allclose(result.final_state.position, np.mod(state.position + 0.2 * state.velocity_x, 1.0))
    assert np.array_equal(result.final_state.stream_index, state.stream_index)
    assert np.array_equal(result.final_state.species_index, state.species_index)
    assert np.array_equal(result.final_state.mass_weight, state.mass_weight)
    assert result.binary_collision_terms_used is False
    assert result.final_total_mass == result.initial_total_mass
    assert result.maximum_relative_total_energy_drift < 1e-13


def test_one_common_gravity_field_acts_on_one_particles_six_configurations():
    x = np.linspace(0.0, 1.0, 256, endpoint=False) + 0.5 / 256
    perturbation = 0.25
    k = 2.0 * np.pi
    positions = np.mod(x - perturbation / k * np.sin(k * x), 1.0)
    velocity = 0.20 * np.sin(k * x)
    position = np.tile(positions, 6)
    velocity_x = np.tile(velocity, 6)
    species = np.repeat(np.arange(6), x.size)
    weights = np.repeat(np.full(x.size, 1.0 / (6 * x.size)), 6)
    state = MultistreamSheetState(
        position=position,
        velocity_x=velocity_x,
        transverse_speed_squared=np.zeros_like(position),
        mass_weight=weights,
        species_index=species,
        stream_index=np.repeat(np.arange(6), x.size),
        initial_velocity_x=velocity_x.copy(),
        box_length=1.0,
        lagrangian_position=np.tile(x, 6),
    )
    field = solve_periodic_self_gravity(
        position, weights, box_length=1.0, grid_size=128, poisson_coupling=12.0,
    )
    # The field is sourced from all species together; identical positions
    # receive the same acceleration independent of species label.
    assert np.all(np.isfinite(field.acceleration))
    assert np.max(np.abs(field.acceleration)) > 0.0
    initial_stress = common_gravity_stress_energy(state)
    assert initial_stress["single_common_gravity_source"] is True
    assert initial_stress["species_count"] == 6
    assert initial_stress["summed_once"] is True
    dispersion = np.asarray(initial_stress["velocity_dispersion_stress_tensor_Piij"])
    kinetic_stress = np.asarray(initial_stress["kinetic_stress_tensor_Tij"])
    bulk_stress = np.zeros((3, 3), dtype=float)
    bulk_stress[0, 0] = initial_stress["aggregate_mass_weight"] * initial_stress["bulk_velocity_x"] ** 2
    assert np.all(np.linalg.eigvalsh(dispersion) >= -1e-14)
    assert np.allclose(kinetic_stress, bulk_stress + dispersion, rtol=2e-14, atol=1e-14)
    assert np.isclose(
        initial_stress["total_energy_density_T00"],
        initial_stress["rest_mass_energy_density"] + initial_stress["kinetic_energy_density"],
        rtol=2e-15,
    )
    assert np.allclose(
        np.sum(initial_stress["species_kinetic_stress_tensor_Tij"], axis=0),
        initial_stress["kinetic_stress_tensor_Tij"],
        rtol=2e-15, atol=0.0,
    )
    assert np.isclose(np.sum(initial_stress["species_mass_weight"]), 1.0)

    result = evolve_multistream_gravity(
        state, poisson_coupling=12.0, time_step=0.001,
        steps=3000, grid_size=128,
    )
    assert result.final_total_mass == result.initial_total_mass
    assert result.maximum_relative_momentum_drift < 2e-7
    assert result.maximum_relative_total_energy_drift < 3e-2
    assert result.binary_collision_terms_used is False
    assert result.stream_count == 6
    assert np.all(np.isfinite(result.species_kinetic_energy))
    assert np.all(np.isfinite(result.species_momentum))
    assert np.max(result.turnaround_fraction) > 0.0
    assert np.max(result.phase_space_sheet_fold_fraction) > 0.0
    assert np.all(np.isfinite(result.species_sheet_fold_fraction))
    assert np.max(result.returning_kinetic_energy) > 0.0
    assert np.max(result.returning_rms_speed) > 0.0
    assert np.min(result.outbound_rms_speed) < result.outbound_rms_speed[0]
    assert np.min(result.outbound_kinetic_energy) < result.outbound_kinetic_energy[0]


def test_r3_stream_builder_preserves_species_distributions_and_mass_weights():
    q = np.linspace(0.0, 0.16, 1201)
    masses = MASSES_R26_GEV.copy()
    temperature = 1.0e-3
    epsilon = np.sqrt(q[None, :] ** 2 + masses[:, None] ** 2)
    f = np.exp(-(epsilon - masses[:, None]) / temperature)

    source = SimpleNamespace(
        q_grid_GeV=q,
        a_grid=np.array([0.1, 0.5, 1.0]),
        masses_GeV=masses,
        degeneracy=np.array([1, 1, 5, 1, 5, 5], dtype=float),
        canonical_normalization=lambda: 1.7,
        distribution_at=lambda a, momentum: f,
        source_sha256="a" * 64,
        canonical_Omega_D_h2=0.1149967320,
    )
    state, report = build_r3_multistream_sheet(
        source, 0.5, grid_points=48, radial_shells=4,
        angular_order=8, density_wave_amplitude=0.03,
        initial_bulk_velocity=0.04,
    )
    assert report["total_stream_count"] == 6 * 4 * 8
    assert state.position.size == 6 * 4 * 8 * 48
    assert report["binary_collision_terms_used"] is False
    assert report["common_temperature_imposed"] is False
    assert report["occupation_arrays_modified"] is False
    assert report["canonical_Omega_D_h2"] == 0.1149967320
    assert np.all(state.mass_weight > 0)
    assert np.isclose(np.sum(state.mass_weight), report["total_phase_space_mass_weight"])
    assert np.all(state.velocity_x ** 2 + state.transverse_speed_squared < 1.0)
    # The R3 distributions set their own dispersions; the code imposes no
    # common-temperature relationship across the six internal configurations.
    assert len(report["species_R3_mean_speed_squared"]) == 6
    assert len(report["species_R3_rms_speed_c"]) == 6
    assert report["species_R3_rms_speed_c"][5] < report["species_R3_rms_speed_c"][0]


def test_gravitational_field_energy_accounts_for_kinetic_energy_changes():
    x = np.linspace(0.0, 1.0, 128, endpoint=False) + 0.5 / 128
    k = 2.0 * np.pi
    position = np.mod(x - 0.18 / k * np.sin(k * x), 1.0)
    velocity = -0.16 * np.sin(k * x)
    state = MultistreamSheetState(
        position=position,
        velocity_x=velocity,
        transverse_speed_squared=np.zeros_like(x),
        mass_weight=np.full(x.size, 1.0 / x.size),
        species_index=np.zeros(x.size, dtype=int),
        stream_index=np.zeros(x.size, dtype=int),
        initial_velocity_x=velocity.copy(),
        box_length=1.0,
    )
    result = evolve_multistream_gravity(
        state, poisson_coupling=10.0, time_step=0.001,
        steps=600, grid_size=128,
    )
    assert np.any(np.abs(result.species_kinetic_energy[-1] - result.species_kinetic_energy[0]) > 0)
    assert np.any(np.abs(result.gravitational_potential_energy - result.gravitational_potential_energy[0]) > 0)
    assert result.maximum_relative_total_energy_drift < 3e-2
    assert result.maximum_relative_momentum_drift < 2e-7

def test_test7_runner_emits_r3_gravitational_multistream_report(tmp_path):
    import importlib.util

    runner = Path(__file__).resolve().parents[1] / "A31_MCMC/colab/DQG13_A31_Test_7_Run.py"
    spec = importlib.util.spec_from_file_location("dqg_test7_gravity_runner", runner)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    q = np.linspace(0.0, 0.16, 1201)
    masses = MASSES_R26_GEV.copy()
    epsilon = np.sqrt(q[None, :] ** 2 + masses[:, None] ** 2)
    occupations = np.exp(-(epsilon - masses[:, None]) / 1.0e-3)
    source = SimpleNamespace(
        a_chemical_endpoint=0.5,
        canonical_Omega_D_h2=0.1149967320,
        source_sha256="b" * 64,
        q_grid_GeV=q,
        a_grid=np.array([0.1, 0.5, 1.0]),
        masses_GeV=masses,
        degeneracy=np.array([1, 1, 5, 1, 5, 5], dtype=float),
        canonical_normalization=lambda: 1.0,
        distribution_at=lambda a, momentum: occupations,
    )
    output = tmp_path / "multistream_gravity.json"
    report = module.run_multistream_gravity_preflight(source, output)
    assert report["status"] == "PASS_R3_MULTISTREAM_GRAVITY_TRANSPORT"
    assert report["canonical_Omega_D_h2"] == 0.1149967320
    assert report["binary_collision_terms_used"] is False
    assert report["streams_interpenetrate_without_merger"] is True
    assert report["phase_space_weights_conserved"] is True
    assert report["common_temperature_imposed"] is False
    assert report["evolution"]["stream_count"] == 192
    assert report["evolution"]["maximum_turnaround_fraction"] > 0.0
    assert report["evolution"]["minimum_outbound_rms_speed"] < report["evolution"]["initial_outbound_rms_speed"]
    assert report["evolution"]["minimum_outbound_kinetic_energy"] < report["evolution"]["initial_outbound_kinetic_energy"]
    assert report["evolution"]["final_returning_stream_kinetic_energy"] > 0.0
    assert report["evolution"]["final_returning_stream_kinetic_energy"] > 0.0
    assert report["evolution"]["final_returning_stream_rms_speed"] > 0.0
    assert report["evolution"]["final_total_mass"] == report["evolution"]["initial_total_mass"]
    saved = json.loads(output.read_text(encoding="utf-8"))
    assert saved["status"] == report["status"]

