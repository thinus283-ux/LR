"""Conserving six-state collisional mode evolution for DQG 1.3.

The R27 archive supplies a symmetric dissipative collision generator, its
ten-dimensional invariant subspace, and an antisymmetric streaming matrix.
This module evolves linear kinetic moments in ln(a): the supplied transport
history sets the collision time scale and k/(aH) sets the streaming scale.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import hashlib
import numpy as np
from scipy.integrate import solve_ivp


@dataclass(frozen=True)
class CollisionMatrixArchive:
    velocity_km_s: np.ndarray
    collision_N6: np.ndarray
    collision_N10: np.ndarray
    invariants_N6: np.ndarray
    invariants_N10: np.ndarray
    streaming_N6: np.ndarray
    streaming_N10: np.ndarray
    gram_N6: np.ndarray
    gram_N10: np.ndarray
    source_sha256: str
    source_path: str

    @classmethod
    def load(cls, path, velocity_km_s, expected_sha256=None, tolerance=2e-8):
        path = Path(path)
        if not path.is_file():
            raise FileNotFoundError(path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if expected_sha256 and digest.lower() != expected_sha256.lower():
            raise ValueError("R27 canonical collision-matrix SHA-256 mismatch")
        with np.load(path, allow_pickle=False) as z:
            required = {
                "collision_matrix_N6", "collision_matrix_N10",
                "invariant_basis_N6", "invariant_basis_N10",
                "streaming_matrix_N6", "streaming_matrix_N10",
                "collision_gram_N6", "collision_gram_N10",
            }
            missing = sorted(required - set(z.files))
            if missing:
                raise KeyError(f"R27 collision archive is missing {missing}")
            arrays = {k: np.asarray(z[k], dtype=float) for k in required}
        k6, k10 = arrays["collision_matrix_N6"], arrays["collision_matrix_N10"]
        q6, q10 = arrays["invariant_basis_N6"], arrays["invariant_basis_N10"]
        s6, s10 = arrays["streaming_matrix_N6"], arrays["streaming_matrix_N10"]
        g6, g10 = arrays["collision_gram_N6"], arrays["collision_gram_N10"]
        v = np.asarray(velocity_km_s, dtype=float).reshape(-1)
        if v.size != 10 or np.any(~np.isfinite(v)) or np.any(v <= 0) or np.any(np.diff(v) <= 0):
            raise ValueError("R27 collision matrices require the canonical ten increasing positive velocity nodes")
        if k6.shape != (2, 10, 72, 72) or q6.shape != (72, 10) or s6.shape != (72, 72) or g6.shape != (2, 10, 72, 72):
            raise ValueError("R27 N6 matrices do not match the canonical (2,10,72,72) schema")
        if k10.shape != (2, 10, 120, 120) or q10.shape != (120, 10) or s10.shape != (120, 120) or g10.shape != (2, 10, 120, 120):
            raise ValueError("R27 N10 matrices do not match the canonical (2,10,120,120) schema")
        for name, array in arrays.items():
            if not np.all(np.isfinite(array)):
                raise ValueError(f"R27 collision archive {name} contains non-finite values")
        for n, k_all, q, s, gram in ((6, k6, q6, s6, g6), (10, k10, q10, s10, g10)):
            sscale = max(float(np.linalg.norm(s, "fro")), 1e-300)
            if np.linalg.norm(s + s.T, "fro") / sscale > tolerance:
                raise ValueError(f"R27 N{n} streaming matrix is not antisymmetric")
            qscale = max(float(np.linalg.norm(q, "fro")), 1e-300)
            for iv in range(2):
                for inode in range(10):
                    k = 0.5 * (k_all[iv, inode] + k_all[iv, inode].T)
                    kscale = max(float(np.linalg.norm(k, "fro")), 1e-300)
                    if np.linalg.norm(k_all[iv, inode] - k, "fro") / kscale > tolerance:
                        raise ValueError(f"R27 N{n} collision matrix is not symmetric")
                    if np.linalg.norm(k @ q, "fro") / (kscale * qscale) > tolerance:
                        raise ValueError(f"R27 N{n} collision matrix does not preserve its ten invariants")
                    largest = float(np.linalg.eigvalsh(k)[-1])
                    if largest > tolerance * max(float(np.linalg.norm(k, 2)), 1e-300):
                        raise ValueError(f"R27 N{n} collision matrix has a growing direction")
                    gg = 0.5 * (gram[iv, inode] + gram[iv, inode].T)
                    if np.linalg.eigvalsh(gg)[0] < -tolerance * max(float(np.linalg.norm(gg, 2)), 1e-300):
                        raise ValueError(f"R27 N{n} collision Gram matrix is not positive semidefinite")
        return cls(v, k6, k10, q6, q10, s6, s10, g6, g10, digest, str(path.resolve()))

    def matrices(self, variant_index: int, velocity_km_s: float, resolution: int = 10):
        if variant_index not in (0, 1):
            raise IndexError("R27 potential variant index must be 0 or 1")
        if resolution == 6:
            k_all, q, s = self.collision_N6, self.invariants_N6, self.streaming_N6
        elif resolution == 10:
            k_all, q, s = self.collision_N10, self.invariants_N10, self.streaming_N10
        else:
            raise ValueError("Moment resolution must be 6 or 10")
        v = float(velocity_km_s)
        if not np.isfinite(v) or v < self.velocity_km_s[0] or v > self.velocity_km_s[-1]:
            raise ValueError("Requested collision-matrix velocity lies outside the measured R27 domain")
        log_v = np.log(self.velocity_km_s)
        x = np.log(v)
        hi = int(np.searchsorted(log_v, x, side="right"))
        if hi == 0:
            lo = hi = 0
            t = 0.0
        elif hi >= len(log_v):
            lo = hi = len(log_v) - 1
            t = 0.0
        else:
            lo = hi - 1
            t = (x - log_v[lo]) / (log_v[hi] - log_v[lo])
        k0 = 0.5 * (k_all[variant_index, lo] + k_all[variant_index, lo].T)
        if lo == hi:
            k = k0.copy()
        else:
            k1 = 0.5 * (k_all[variant_index, hi] + k_all[variant_index, hi].T)
            k = (1.0 - t) * k0 + t * k1
        # Gamma/H supplies the characteristic relaxation scale. Normalize
        # the dissipative shape by its spectral radius; retain the stored
        # streaming matrix in its supplied basis normalization.
        eigenvalues = np.linalg.eigvalsh(k)
        damping_scale = float(max(abs(eigenvalues[0]), abs(eigenvalues[-1])))
        if damping_scale <= 0 or not np.isfinite(damping_scale):
            raise FloatingPointError("R27 collision generator has no finite dissipative scale")
        if float(np.linalg.norm(s, "fro")) <= 0:
            raise FloatingPointError("R27 streaming generator has zero norm")
        return k / damping_scale, s.copy(), q.copy()


@dataclass(frozen=True)
class ModeEvolutionResult:
    a: np.ndarray
    state: np.ndarray
    invariant_history: np.ndarray
    max_invariant_drift: float
    max_collision_invariant_residual: float
    maximum_collision_entropy_production: float
    initial_norm: float
    final_norm: float
    min_state_norm: float
    max_state_norm: float
    solver_message: str


class A31CollisionalModeEvolution:
    """Evolve one Fourier mode with a conserving R27 moment generator.

    gamma_over_H is the transport rate in units of H. metric_source, when
    supplied, must already be projected into the same R27 moment basis.
    """

    def __init__(self, archive: CollisionMatrixArchive, variant_index=0, resolution=10):
        if variant_index not in (0, 1):
            raise IndexError("R27 potential variant index must be 0 or 1")
        if resolution not in (6, 10):
            raise ValueError("Moment resolution must be 6 or 10")
        self.archive = archive
        self.variant_index = int(variant_index)
        self.resolution = int(resolution)

    def evolve(self, a_grid, k_over_aH, gamma_over_H, effective_velocity_km_s,
               initial_state, metric_source=None, rtol=2e-7, atol=1e-10,
               max_step=0.04):
        a = np.asarray(a_grid, dtype=float)
        kh = np.asarray(k_over_aH, dtype=float)
        gh = np.asarray(gamma_over_H, dtype=float)
        vv = np.asarray(effective_velocity_km_s, dtype=float)
        y0 = np.asarray(initial_state, dtype=float).reshape(-1)
        n = len(a)
        if n < 2 or any(x.shape != (n,) for x in (kh, gh, vv)):
            raise ValueError("a, k/(aH), Gamma/H and velocity histories must share at least two samples")
        if np.any(~np.isfinite(a)) or np.any(a <= 0) or np.any(np.diff(a) <= 0):
            raise ValueError("Scale-factor grid must be finite, positive and increasing")
        if np.any(~np.isfinite(kh)) or np.any(kh < 0) or np.any(~np.isfinite(gh)) or np.any(gh < 0):
            raise ValueError("Streaming and collision rates must be finite and nonnegative")
        if np.any(~np.isfinite(vv)) or np.any(vv < self.archive.velocity_km_s[0]) or np.any(vv > self.archive.velocity_km_s[-1]):
            raise ValueError("Effective relative velocities must remain inside the measured R27 domain")
        dim = 72 if self.resolution == 6 else 120
        if y0.shape != (dim,) or not np.all(np.isfinite(y0)):
            raise ValueError(f"Initial mode state must be a finite vector of length {dim}")
        source = np.zeros((n, dim), dtype=float) if metric_source is None else np.asarray(metric_source, dtype=float)
        if source.shape != (n, dim) or not np.all(np.isfinite(source)):
            raise ValueError(f"Metric source must have shape {(n, dim)} and finite entries")

        ln_a = np.log(a)
        matrices = [self.archive.matrices(self.variant_index, value, self.resolution) for value in vv]
        streaming = matrices[0][1]
        invariants = matrices[0][2]
        invariant_scale = max(float(np.linalg.norm(invariants, "fro")), 1e-300)
        invariant_initial = invariants.T @ y0

        def rhs(x, y):
            kappa = float(np.interp(x, ln_a, kh))
            gamma = float(np.interp(x, ln_a, gh))
            velocity = float(np.interp(x, ln_a, vv))
            collision, _, _ = self.archive.matrices(self.variant_index, velocity, self.resolution)
            forcing = np.asarray([np.interp(x, ln_a, source[:, j]) for j in range(dim)])
            return kappa * (streaming @ y) + gamma * (collision @ y) + forcing

        solution = solve_ivp(
            rhs, (ln_a[0], ln_a[-1]), y0, method="BDF",
            t_eval=ln_a, rtol=rtol, atol=atol, max_step=max_step,
        )
        if not solution.success or solution.y.shape != (dim, n) or not np.all(np.isfinite(solution.y)):
            raise RuntimeError(f"Collisional mode integration failed: {solution.message}")
        states = solution.y.T
        invariant_history = states @ invariants
        invariant_drift = (
            np.max(np.linalg.norm(invariant_history - invariant_initial[None, :], axis=1))
            / max(float(np.linalg.norm(invariant_initial)), invariant_scale * 1e-14, 1e-300)
        )
        collision_invariant_residual = 0.0
        entropy_production = -np.inf
        for state, gamma, velocity in zip(states, gh, vv):
            collision, _, q_basis = self.archive.matrices(self.variant_index, velocity, self.resolution)
            collision_scale = max(float(np.linalg.norm(collision, "fro")), 1e-300)
            collision_invariant_residual = max(
                collision_invariant_residual,
                float(np.linalg.norm(q_basis.T @ collision, "fro"))
                / max(collision_scale * float(np.linalg.norm(q_basis, "fro")), 1e-300),
            )
            entropy_production = max(entropy_production, float(gamma * (state @ collision @ state)))
        norms = np.linalg.norm(states, axis=1)
        return ModeEvolutionResult(
            a.copy(), states, invariant_history, float(invariant_drift),
            float(collision_invariant_residual), float(entropy_production),
            float(norms[0]), float(norms[-1]), float(np.min(norms)),
            float(np.max(norms)), str(solution.message),
        )
