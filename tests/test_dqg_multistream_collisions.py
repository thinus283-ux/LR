"""Exact two-body event and six-state multistream exchange tests."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

SRC = Path(__file__).resolve().parents[1] / "A31_MCMC" / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dqg_a31_sources import PhysicalAmplitudeArchive, MASSES_R26_GEV
from dqg_multistream_collisions import (
    A31MultistreamCollisionKernel,
    MultistreamPopulation,
    common_temperature_rms_speed_c,
    common_metric_gravity_sources,
    isotropic_source_streams,
    multistream_stress_energy,
    pair_scattering_moment,
)


def _amplitude_archive(path):
    s = np.linspace(1.0, 8.0, 256)
    mu = np.linspace(-1.0, 1.0, 65)
    pairs = [[i, j] for i in range(6) for j in range(i, 6)]
    # Even in cos(theta), as required for identical-state final channels.
    angular = 1.0 + 0.2 * mu * mu
    m2 = np.empty((21, len(s), len(mu)))
    for pair in range(21):
        m2[pair] = (1.0 + 0.01 * pair) * angular[None, :]
    metadata = {
        "spin_averaged": True,
        "identical_final_state_factor_included": True,
        "canonical_pair_order": pairs,
        "potential_variant": "unit-test",
    }
    np.savez_compressed(
        path,
        s_grid_GeV2=s,
        cos_theta_grid=mu,
        M2_ij=m2,
        metadata_json=np.asarray(json.dumps(metadata)),
    )
    return PhysicalAmplitudeArchive.load(path)


def test_common_temperature_heavier_species_have_lower_rms_speed():
    temperature = 1.0e-3
    light = common_temperature_rms_speed_c(temperature, float(MASSES_R26_GEV[0]))
    heavy = common_temperature_rms_speed_c(temperature, float(MASSES_R26_GEV[-1]))
    assert 0.0 < heavy < light < 1.0
    assert np.isclose(
        heavy / light,
        np.sqrt(MASSES_R26_GEV[0] / MASSES_R26_GEV[-1]),
        rtol=1e-14,
    )


def test_pair_event_conserves_four_momentum_and_reduces_streaming(tmp_path):
    amplitudes = _amplitude_archive(tmp_path / "amplitudes.npz")
    event = pair_scattering_moment(
        amplitudes, 0, 0,
        (0.015, 0.0, 0.0),
        (-0.015, 0.0, 0.0),
        angular_order=80,
    )
    assert event.sigma_total_GeV2 > 0.0
    assert event.moller_speed_c > 0.0
    assert event.energy_momentum_residual < 2e-10
    pa = np.asarray(event.delta_momentum_a_GeV)
    pb = np.asarray(event.delta_momentum_b_GeV)
    assert np.linalg.norm(pa + pb) < 1e-11
    # For equal-mass counter-streams, the mean impulse opposes each stream.
    assert pa[0] < 0.0
    assert pb[0] > 0.0
    stress_change = (np.asarray(event.delta_stress_a_GeV3)
                     + np.asarray(event.delta_stress_b_GeV3))
    assert np.allclose(stress_change, stress_change.T, rtol=1e-12, atol=1e-14)
    assert stress_change[1, 1] > 0.0 and stress_change[2, 2] > 0.0
    assert stress_change[0, 0] < 0.0
    assert abs(np.trace(stress_change)) < 2e-10 * max(np.linalg.norm(stress_change), 1e-30)


def test_multistream_population_exchange_conserves_energy_and_momentum(tmp_path):
    amplitudes = _amplitude_archive(tmp_path / "amplitudes.npz")
    kernel = A31MultistreamCollisionKernel(amplitudes, angular_order=80)
    populations = [
        MultistreamPopulation(0, 2.0e-5, (0.015, 0.0, 0.0), "light +"),
        MultistreamPopulation(0, 2.0e-5, (-0.015, 0.0, 0.0), "light -"),
        MultistreamPopulation(5, 1.0e-5, (0.0, 0.012, 0.0), "heavy +"),
        MultistreamPopulation(5, 1.0e-5, (0.0, -0.012, 0.0), "heavy -"),
    ]
    result = kernel.evaluate(populations)
    assert result.total_event_rate_GeV4 > 0.0
    assert result.energy_conservation_residual < 2e-10
    assert result.momentum_conservation_residual < 2e-10
    assert np.linalg.norm(np.sum(result.species_momentum_source_GeV5, axis=0)) < 1e-18
    assert abs(np.sum(result.species_energy_source_GeV5)) < 1e-18
    assert result.total_internal_heating_GeV5 > 0.0
    assert np.all(np.isfinite(result.population_stress_source_GeV5))
    assert np.all(np.isfinite(result.species_stress_source_GeV5))
    assert np.all(np.isfinite(result.population_energy_source_GeV5))
    assert np.all(np.isfinite(result.population_momentum_source_GeV5))
    assert len(result.pair_records) > 0


def test_same_stream_with_zero_relative_speed_has_no_collision(tmp_path):
    amplitudes = _amplitude_archive(tmp_path / "amplitudes.npz")
    kernel = A31MultistreamCollisionKernel(amplitudes, angular_order=32)
    populations = [
        MultistreamPopulation(2, 1.0e-5, (0.0, 0.0, 0.0), "stream A"),
        MultistreamPopulation(2, 1.0e-5, (0.0, 0.0, 0.0), "stream B"),
    ]
    result = kernel.evaluate(populations)
    assert result.total_event_rate_GeV4 == 0.0
    assert result.total_internal_heating_GeV5 == 0.0
    assert result.energy_conservation_residual == 0.0
    assert result.momentum_conservation_residual == 0.0


def test_r3_occupation_is_discretized_into_number_preserving_velocity_streams():
    q = np.linspace(0.0, 0.20, 2401)
    scale_factor = 1.0
    temperature = 2.0e-3
    masses = MASSES_R26_GEV.copy()
    degeneracy = np.array([1, 1, 5, 1, 5, 5], dtype=float)
    epsilon = np.sqrt(q[None, :]**2 + masses[:, None]**2)
    occupations = np.exp(-(epsilon - masses[:, None]) / temperature)

    class Source:
        a_grid = np.array([0.5, 1.0])
        q_grid_GeV = q
        masses_GeV = masses
        degeneracy = np.array([1, 1, 5, 1, 5, 5], dtype=float)

        @staticmethod
        def distribution_at(a, momentum):
            assert a == scale_factor
            assert np.array_equal(momentum, q)
            return occupations

    Source.canonical_normalization = staticmethod(lambda: 2.5)
    populations, diagnostics = isotropic_source_streams(
        Source(), scale_factor, radial_shells=24,
    )
    assert len(populations) == 6 * 24 * 6
    assert diagnostics["occupation_arrays_modified"] is False
    assert diagnostics["common_temperature_assumed"] is False
    assert max(diagnostics["species_mean_speed_squared_relative_error"]) < 0.03

    directions = np.asarray([p.velocity_c for p in populations]).reshape(6, 24, 6, 3)
    densities = np.asarray([p.number_density_GeV3 for p in populations]).reshape(6, 24, 6)
    for species in range(6):
        n_discrete = float(np.sum(densities[species]))
        assert np.isclose(
            n_discrete,
            diagnostics["species_number_density_GeV3"][species],
            rtol=2e-14,
        )
        assert np.linalg.norm(np.sum(directions[species] * densities[species, :, :, None], axis=(0, 1))) < 1e-25
    assert (
        diagnostics["species_stream_mean_speed_squared"][5]
        < diagnostics["species_stream_mean_speed_squared"][0]
    )


def test_common_metric_gravity_acts_on_every_stream_without_stream_merger():
    populations = [
        MultistreamPopulation(0, 2.0e-5, (0.015, 0.0, 0.0), "light +"),
        MultistreamPopulation(5, 1.0e-5, (-0.015, 0.0, 0.0), "heavy -"),
    ]
    acceleration = np.array([2.0e-9, -1.0e-9, 0.5e-9])
    gravity = common_metric_gravity_sources(populations, acceleration)
    stress = multistream_stress_energy(populations)
    assert stress.energy_density_GeV4 > 0.0
    assert np.all(np.isfinite(stress.stress_tensor_GeV4))
    for index, population in enumerate(populations):
        species = population.species_index
        energy = float(MASSES_R26_GEV[species]) / np.sqrt(
            1.0 - np.dot(population.velocity_c, population.velocity_c)
        )
        density = population.number_density_GeV3
        recovered_acceleration = gravity.population_momentum_source_GeV5[index] / (density * energy)
        assert np.allclose(recovered_acceleration, acceleration, rtol=2e-14, atol=0.0)
    assert np.linalg.norm(gravity.population_momentum_source_GeV5[0]) > 0.0
    assert np.linalg.norm(gravity.population_momentum_source_GeV5[1]) > 0.0

def test_test7_runner_connects_r3_source_to_both_physical_amplitude_variants(tmp_path):
    import importlib.util
    from types import SimpleNamespace

    runner = Path(__file__).resolve().parents[1] / "A31_MCMC/colab/DQG13_A31_Test_7_Run.py"
    spec = importlib.util.spec_from_file_location("dqg_test7_runner", runner)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    q = np.linspace(0.0, 0.08, 241)
    masses = MASSES_R26_GEV.copy()
    epsilon = np.sqrt(q[None, :]**2 + masses[:, None]**2)
    occupations = np.exp(-(epsilon - masses[:, None]) / 2.0e-3)
    source = SimpleNamespace(
        a_chemical_endpoint=0.5,
        canonical_Omega_D_h2=0.1149967320,
        source_sha256="a" * 64,
        q_grid_GeV=q,
        a_grid=np.array([0.1, 0.5, 1.0]),
        masses_GeV=masses,
        degeneracy=np.array([1, 1, 5, 1, 5, 5], dtype=float),
        canonical_normalization=lambda: 1.0,
        distribution_at=lambda a, momentum: occupations,
    )
    amplitudes = _amplitude_archive(tmp_path / "amplitudes.npz")
    report_path = tmp_path / "multistream_report.json"
    report = module.run_multistream_background_collision_preflight(
        source, [amplitudes, amplitudes], report_path,
    )
    assert report["status"] == "PASS_R3_SOURCE_MULTISTREAM_COLLISION_MOMENTS"
    assert report["canonical_Omega_D_h2"] == 0.1149967320
    assert report["stream_quadrature"]["population_count"] == 144
    assert len(report["potential_variants"]) == 2
    stress_energy = report["one_aggregate_dark_sector_stress_energy"]
    assert stress_energy["species_count"] == 6
    assert stress_energy["summed_once"] is True
    assert stress_energy["energy_density_GeV4"] > 0.0
    assert np.all(np.isfinite(stress_energy["stress_tensor_GeV4"]))
    assert report["total_energy_conservation_residual"] < 2e-10
    assert report["total_momentum_conservation_residual"] < 2e-10
    assert report["metric_mode_source_connected"] is False
    saved = json.loads(report_path.read_text(encoding="utf-8"))
    assert saved["status"] == report["status"]


def test_multistream_kernel_rejects_nonphysical_populations(tmp_path):
    amplitudes = _amplitude_archive(tmp_path / "amplitudes.npz")
    kernel = A31MultistreamCollisionKernel(amplitudes)
    with pytest.raises(ValueError, match="subluminal"):
        kernel.evaluate([
            MultistreamPopulation(0, 1.0, (1.0, 0.0, 0.0)),
            MultistreamPopulation(1, 1.0, (0.0, 0.0, 0.0)),
        ])
    with pytest.raises(ValueError, match="number density"):
        kernel.evaluate([
            MultistreamPopulation(0, -1.0, (0.01, 0.0, 0.0)),
            MultistreamPopulation(1, 1.0, (-0.01, 0.0, 0.0)),
        ])
