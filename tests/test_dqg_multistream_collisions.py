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
    assert result.total_internal_heating_GeV5 >= 0.0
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
