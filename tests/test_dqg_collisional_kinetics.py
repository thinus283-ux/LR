"""Numerical contracts for the R27 conserving collisional moment evolution."""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
import pytest

SRC = Path(__file__).resolve().parents[1] / "A31_MCMC" / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dqg_collisional_kinetics import CollisionMatrixArchive, A31CollisionalModeEvolution
from dqg_test7_controls import run_r27_matrix_archive_smoke


VELOCITY = np.geomspace(1.0, 17500.0, 10)


def _matrix_block(dimension: int):
    q = np.zeros((dimension, 10), dtype=float)
    q[:10, :] = np.eye(10)
    projector = np.eye(dimension) - q @ q.T
    collision = np.broadcast_to(-projector, (2, 10, dimension, dimension)).copy()
    gram = np.broadcast_to(projector, (2, 10, dimension, dimension)).copy()
    streaming = np.zeros((dimension, dimension), dtype=float)
    for index in range(10, dimension - 1, 2):
        streaming[index, index + 1] = 1.0
        streaming[index + 1, index] = -1.0
    return collision, q, streaming, gram


def _archive(path):
    k6, q6, s6, g6 = _matrix_block(72)
    k10, q10, s10, g10 = _matrix_block(120)
    np.savez_compressed(
        path,
        collision_matrix_N6=k6,
        collision_matrix_N10=k10,
        invariant_basis_N6=q6,
        invariant_basis_N10=q10,
        streaming_matrix_N6=s6,
        streaming_matrix_N10=s10,
        collision_gram_N6=g6,
        collision_gram_N10=g10,
    )
    return CollisionMatrixArchive.load(path, VELOCITY)


@pytest.mark.parametrize("resolution,dimension", [(6, 72), (10, 120)])
@pytest.mark.parametrize("variant", [0, 1])
def test_collision_evolution_conserves_invariants_and_damps(tmp_path, resolution, dimension, variant):
    archive = _archive(tmp_path / "r27_matrices.npz")
    velocity = 100.0
    K, _, Q = archive.matrices(variant, velocity, resolution)
    assert K.shape == (dimension, dimension)
    assert Q.shape == (dimension, 10)
    assert np.linalg.norm(Q.T @ K) < 1e-12
    _, S_stored, _ = archive.matrices(variant, velocity, resolution)
    S_raw = archive.streaming_N6 if resolution == 6 else archive.streaming_N10
    assert np.array_equal(S_stored, S_raw)
    assert np.isclose(np.linalg.eigvalsh(K)[0], -1.0, atol=2e-12)

    y0 = np.zeros(dimension)
    y0[:10] = 1.0
    y0[10] = 1.0
    evolution = A31CollisionalModeEvolution(archive, variant, resolution)
    a = np.geomspace(1e-8, 1.0, 24)
    result = evolution.evolve(
        a, np.zeros_like(a), np.full_like(a, 8.0),
        np.full_like(a, velocity), y0,
    )
    assert result.max_invariant_drift < 2e-7
    assert result.max_collision_invariant_residual < 2e-12
    assert result.maximum_collision_entropy_production <= 1e-10
    assert result.final_norm < result.initial_norm
    assert np.all(np.isfinite(result.state))


@pytest.mark.parametrize("resolution,dimension", [(6, 72), (10, 120)])
def test_collision_free_streaming_preserves_norm(tmp_path, resolution, dimension):
    archive = _archive(tmp_path / "r27_matrices.npz")
    y0 = np.zeros(dimension)
    y0[10] = 1.0
    y0[11] = -0.25
    a = np.geomspace(1e-7, 1.0, 18)
    result = A31CollisionalModeEvolution(archive, 0, resolution).evolve(
        a, np.full_like(a, 0.7), np.zeros_like(a),
        np.full_like(a, 300.0), y0,
    )
    assert abs(result.final_norm - result.initial_norm) < 3e-6


def test_metric_source_is_integrated_as_a_supplied_moment_vector(tmp_path):
    archive = _archive(tmp_path / "r27_matrices.npz")
    dimension = 120
    a = np.geomspace(1e-7, 1.0, 20)
    y0 = np.zeros(dimension)
    y0[0] = 1.0
    source = np.zeros((len(a), dimension))
    source[:, 0] = 0.01
    result = A31CollisionalModeEvolution(archive, 1, 10).evolve(
        a, np.zeros_like(a), np.full_like(a, 2.0),
        np.full_like(a, 1000.0), y0, metric_source=source,
    )
    assert np.all(np.isfinite(result.state))
    assert result.state[-1, 0] > result.state[0, 0]


def test_matrix_velocity_domain_is_fail_closed(tmp_path):
    archive = _archive(tmp_path / "r27_matrices.npz")
    with pytest.raises(ValueError, match="outside the measured R27 domain"):
        archive.matrices(0, 17500.01, 10)


def test_bad_collision_generator_is_rejected(tmp_path):
    path = tmp_path / "bad_matrices.npz"
    k6, q6, s6, g6 = _matrix_block(72)
    k10, q10, s10, g10 = _matrix_block(120)
    k10[0, 0, 10, 10] = 1.0
    np.savez_compressed(
        path,
        collision_matrix_N6=k6,
        collision_matrix_N10=k10,
        invariant_basis_N6=q6,
        invariant_basis_N10=q10,
        streaming_matrix_N6=s6,
        streaming_matrix_N10=s10,
        collision_gram_N6=g6,
        collision_gram_N10=g10,
    )
    with pytest.raises(ValueError, match="growing direction"):
        CollisionMatrixArchive.load(path, VELOCITY)


def test_collision_relaxation_tracks_transport_rate_history(tmp_path):
    archive = _archive(tmp_path / "r27_matrices.npz")
    dimension = 120
    a = np.geomspace(1e-6, 1.0, 32)
    y0 = np.zeros(dimension)
    y0[10] = 1.0
    velocity = np.full_like(a, 100.0)
    gamma = np.full_like(a, 3.0)
    result = A31CollisionalModeEvolution(archive, 0, 10).evolve(
        a, np.zeros_like(a), gamma, velocity, y0,
    )
    expected = np.exp(-3.0 * np.log(a[-1] / a[0]))
    assert np.isclose(result.final_norm, expected, rtol=2e-5, atol=1e-12)
    assert result.maximum_collision_entropy_production < 0.0


def test_integrated_r27_archive_propagator_control_uses_real_npz(tmp_path):
    path = tmp_path / "canonical_r27.npz"
    _archive(path)
    report = run_r27_matrix_archive_smoke(
        path, VELOCITY, expected_sha256=None,
        output_json=tmp_path / "matrix_control.json",
    )
    assert report["status"] == "PASS_R27_ARCHIVE_COLLISION_PROPAGATOR_CONTROL"
    assert report["branches_executed"] == 4
    assert report["branches_passed"] == 4
    assert all(branch["passed"] for branch in report["branches"])
    assert (tmp_path / "matrix_control.json").is_file()
