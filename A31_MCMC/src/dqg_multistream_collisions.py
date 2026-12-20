"""Pair-resolved relativistic elastic scattering for DQG multistream populations.

The input is the six-state A31 spin-averaged differential-amplitude archive.
Each population is a phase-space stream with a species label, number density,
and relativistic bulk velocity.  The kernel integrates the CM differential
cross section and returns event-weighted energy and momentum transfer.

Units are natural units (hbar=c=k_B=1): masses and momenta in GeV,
number densities in GeV^3, cross sections in GeV^-2, and source rates in GeV^5.
The implementation assumes dilute classical elastic 2-to-2 scattering.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Sequence

import numpy as np

from dqg_a31_sources import (
    A31OccupationSource,
    MASSES_R26_GEV,
    PhysicalAmplitudeArchive,
    SPECIES,
)


@dataclass(frozen=True)
class MultistreamPopulation:
    """One species-resolved stream or velocity-space population."""

    species_index: int
    number_density_GeV3: float
    velocity_c: tuple[float, float, float]
    label: str = ""

    def validated(self) -> tuple[int, float, np.ndarray]:
        species = int(self.species_index)
        density = float(self.number_density_GeV3)
        velocity = np.asarray(self.velocity_c, dtype=float).reshape(-1)
        if species < 0 or species >= len(SPECIES):
            raise ValueError(f"Species index must lie in [0,{len(SPECIES)-1}]")
        if not np.isfinite(density) or density < 0:
            raise ValueError("Population number density must be finite and nonnegative")
        if velocity.shape != (3,) or not np.all(np.isfinite(velocity)):
            raise ValueError("Population velocity must be a finite three-vector")
        speed2 = float(velocity @ velocity)
        if speed2 >= 1.0:
            raise ValueError("Population bulk speed must be subluminal")
        return species, density, velocity


@dataclass(frozen=True)
class PairScatteringMoment:
    """CM-integrated cross section and mean four-momentum transfer per event."""

    sigma_total_GeV2: float
    moller_speed_c: float
    delta_energy_a_GeV: float
    delta_energy_b_GeV: float
    delta_momentum_a_GeV: tuple[float, float, float]
    delta_momentum_b_GeV: tuple[float, float, float]
    delta_stress_a_GeV3: tuple[tuple[float, float, float], ...]
    delta_stress_b_GeV3: tuple[tuple[float, float, float], ...]
    energy_momentum_residual: float


@dataclass(frozen=True)
class MultistreamCollisionResult:
    """Conservative collision sources for all supplied stream populations."""

    population_energy_source_GeV5: np.ndarray
    population_momentum_source_GeV5: np.ndarray
    population_stress_source_GeV5: np.ndarray
    population_internal_energy_source_GeV5: np.ndarray
    species_energy_source_GeV5: np.ndarray
    species_momentum_source_GeV5: np.ndarray
    species_stress_source_GeV5: np.ndarray
    pair_event_rate_GeV4: np.ndarray
    pair_records: tuple[dict, ...]
    total_event_rate_GeV4: float
    total_internal_heating_GeV5: float
    energy_conservation_residual: float
    momentum_conservation_residual: float



@lru_cache(maxsize=16)
def _angular_quadrature(order: int):
    """Cached Gauss-Legendre polar and uniform azimuth quadrature."""
    mu, weights = np.polynomial.legendre.leggauss(int(order))
    phi_count = max(32, 2 * int(order))
    phi = 2.0 * np.pi * (np.arange(phi_count, dtype=float) + 0.5) / phi_count
    cos_phi = np.cos(phi)
    sin_phi = np.sin(phi)
    for array in (mu, weights, phi, cos_phi, sin_phi):
        array.setflags(write=False)
    return mu, weights, phi, cos_phi, sin_phi

def _lorentz_gamma(velocity: np.ndarray) -> float:
    speed2 = float(velocity @ velocity)
    if speed2 >= 1.0:
        raise ValueError("Lorentz boost must be subluminal")
    return float(1.0 / np.sqrt(1.0 - speed2))


def _boost_to_lab(
    energy_star: float,
    momentum_star: np.ndarray,
    beta_cm: np.ndarray,
) -> tuple[float, np.ndarray]:
    """Boost a CM four-vector into the lab frame."""
    beta2 = float(beta_cm @ beta_cm)
    gamma = _lorentz_gamma(beta_cm)
    beta_dot_p = float(beta_cm @ momentum_star)
    energy_lab = gamma * (energy_star + beta_dot_p)
    if beta2 <= 1e-30:
        return energy_lab, momentum_star.copy()
    factor = ((gamma - 1.0) * beta_dot_p / beta2) + gamma * energy_star
    momentum_lab = momentum_star + factor * beta_cm
    return float(energy_lab), momentum_lab


def _boost_to_cm(
    energy_lab: float,
    momentum_lab: np.ndarray,
    beta_cm: np.ndarray,
) -> tuple[float, np.ndarray]:
    """Boost a lab four-vector into the two-particle CM frame."""
    beta2 = float(beta_cm @ beta_cm)
    gamma = _lorentz_gamma(beta_cm)
    beta_dot_p = float(beta_cm @ momentum_lab)
    energy_star = gamma * (energy_lab - beta_dot_p)
    if beta2 <= 1e-30:
        return float(energy_star), momentum_lab.copy()
    factor = ((gamma - 1.0) * beta_dot_p / beta2) - gamma * energy_lab
    momentum_star = momentum_lab + factor * beta_cm
    return float(energy_star), momentum_star


def _moller_speed(
    energy_a: float,
    momentum_a: np.ndarray,
    mass_a: float,
    energy_b: float,
    momentum_b: np.ndarray,
    mass_b: float,
) -> float:
    """Invariant Møller flux speed in units of c."""
    dot = energy_a * energy_b - float(momentum_a @ momentum_b)
    invariant_flux2 = dot * dot - (mass_a * mass_b) ** 2
    return float(np.sqrt(max(invariant_flux2, 0.0)) / max(energy_a * energy_b, 1e-300))


def pair_scattering_moment(
    amplitudes: PhysicalAmplitudeArchive,
    species_a: int,
    species_b: int,
    velocity_a_c: Sequence[float],
    velocity_b_c: Sequence[float],
    *,
    angular_order: int = 64,
) -> PairScatteringMoment:
    """Integrate one elastic event over the physical CM scattering angle.

    The azimuthal average is analytic because the archived spin-averaged
    differential amplitude depends only on s and cos(theta).  Both outgoing
    particles are Lorentz-boosted back to the lab frame before taking their
    mean four-momentum transfer.
    """
    ia, ib = int(species_a), int(species_b)
    if not (0 <= ia < 6 and 0 <= ib < 6):
        raise ValueError("Pair indices must refer to the six canonical A31 species")
    va = np.asarray(velocity_a_c, dtype=float).reshape(-1)
    vb = np.asarray(velocity_b_c, dtype=float).reshape(-1)
    if va.shape != (3,) or vb.shape != (3,) or not np.all(np.isfinite(va)) or not np.all(np.isfinite(vb)):
        raise ValueError("Incoming stream velocities must be finite three-vectors")
    if float(va @ va) >= 1.0 or float(vb @ vb) >= 1.0:
        raise ValueError("Incoming stream speeds must be subluminal")
    if angular_order < 8:
        raise ValueError("Angular quadrature order must be at least eight")

    ma = float(MASSES_R26_GEV[ia])
    mb = float(MASSES_R26_GEV[ib])
    ga = _lorentz_gamma(va)
    gb = _lorentz_gamma(vb)
    ea = ga * ma
    eb = gb * mb
    pa = ea * va
    pb = eb * vb

    total_energy = ea + eb
    total_momentum = pa + pb
    beta_cm = total_momentum / total_energy
    invariant_s = total_energy * total_energy - float(total_momentum @ total_momentum)
    threshold = (ma + mb) ** 2
    if invariant_s < threshold * (1.0 - 2e-11):
        raise ArithmeticError("Incoming four-momenta fall below the elastic pair threshold")
    sqrt_s = float(np.sqrt(max(invariant_s, threshold)))
    lam1 = max(invariant_s - (ma + mb) ** 2, 0.0)
    lam2 = max(invariant_s - (ma - mb) ** 2, 0.0)
    p_star = float(np.sqrt(lam1 * lam2) / (2.0 * sqrt_s))
    ea_star = (invariant_s + ma * ma - mb * mb) / (2.0 * sqrt_s)
    eb_star = (invariant_s + mb * mb - ma * ma) / (2.0 * sqrt_s)

    moller = _moller_speed(ea, pa, ma, eb, pb, mb)
    # Near co-moving streams, s-(m_a+m_b)^2 can be positive at floating-point
    # roundoff while the CM momentum vector is unresolved. Treat this as the
    # zero-relative-speed limit rather than normalizing a numerical zero vector.
    threshold_momentum = max(1e-13 * sqrt_s, 1e-15)
    if p_star <= threshold_momentum or moller <= 1e-13:
        return PairScatteringMoment(
            0.0, moller, 0.0, 0.0, (0.0, 0.0, 0.0),
            (0.0, 0.0, 0.0),
            tuple(tuple(0.0 for _ in range(3)) for _ in range(3)),
            tuple(tuple(0.0 for _ in range(3)) for _ in range(3)),
            0.0,
        )

    _, pa_star = _boost_to_cm(ea, pa, beta_cm)
    pa_star_norm = float(np.linalg.norm(pa_star))
    if not np.isfinite(pa_star_norm) or pa_star_norm <= threshold_momentum:
        return PairScatteringMoment(
            0.0, moller, 0.0, 0.0, (0.0, 0.0, 0.0),
            (0.0, 0.0, 0.0),
            tuple(tuple(0.0 for _ in range(3)) for _ in range(3)),
            tuple(tuple(0.0 for _ in range(3)) for _ in range(3)),
            0.0,
        )
    direction = pa_star / pa_star_norm
    # The differential amplitude is azimuth-independent.  The azimuthal
    # average of the outgoing CM momentum is p_star*cos(theta)*direction.
    mu, weights, phi, cos_phi, sin_phi = _angular_quadrature(angular_order)
    dsigma_domega = amplitudes.differential_cross_section(
        amplitudes.pair_index(ia, ib),
        np.full_like(mu, invariant_s),
        mu,
        identical_pair=(ia == ib),
    )
    if np.any(~np.isfinite(dsigma_domega)) or np.any(dsigma_domega < 0):
        raise FloatingPointError("Differential amplitude produced invalid cross sections")
    angular_weights = 2.0 * np.pi * weights
    weighted = angular_weights * dsigma_domega
    sigma_total = float(np.sum(weighted))
    if not np.isfinite(sigma_total) or sigma_total <= 0:
        raise ValueError(
            f"Physical amplitude grid gives no positive support for A31 pair ({ia},{ib}) "
            f"at s={invariant_s:.9g} GeV^2"
        )

    delta_e_a = 0.0
    delta_e_b = 0.0
    delta_p_a = np.zeros(3, dtype=float)
    delta_p_b = np.zeros(3, dtype=float)
    # T_ij requires the full azimuthal second moment.  Vectorize the uniform
    # azimuth rule so source-derived stream quadratures remain practical.
    phi_count = len(phi)
    reference = np.array([0.0, 0.0, 1.0]) if abs(direction[2]) < 0.9 else np.array([0.0, 1.0, 0.0])
    basis_1 = np.cross(direction, reference)
    basis_1 /= np.linalg.norm(basis_1)
    basis_2 = np.cross(direction, basis_1)
    cosine_grid = mu[:, None]
    transverse_grid = np.sqrt(np.maximum(1.0 - cosine_grid * cosine_grid, 0.0))
    azimuth = cos_phi[None, :, None] * basis_1 + sin_phi[None, :, None] * basis_2
    outgoing_direction = cosine_grid[:, :, None] * direction + transverse_grid[:, :, None] * azimuth
    outgoing_p_a_star = p_star * outgoing_direction
    outgoing_p_b_star = -outgoing_p_a_star
    beta2 = float(beta_cm @ beta_cm)
    gamma_cm = _lorentz_gamma(beta_cm)
    # First angular moments: azimuth averaging is analytic because the
    # differential amplitude depends only on s and cos(theta).
    for cosine, weight in zip(mu, weighted):
        outgoing_a_star_mean = p_star * float(cosine) * direction
        outgoing_b_star_mean = -outgoing_a_star_mean
        e_a_mean, p_a_mean = _boost_to_lab(ea_star, outgoing_a_star_mean, beta_cm)
        e_b_mean, p_b_mean = _boost_to_lab(eb_star, outgoing_b_star_mean, beta_cm)
        delta_e_a += float(weight) * (e_a_mean - ea)
        delta_e_b += float(weight) * (e_b_mean - eb)
        delta_p_a += float(weight) * (p_a_mean - pa)
        delta_p_b += float(weight) * (p_b_mean - pb)
    if beta2 <= 1e-30:
        outgoing_e_a = np.full((len(mu), phi_count), ea_star, dtype=float)
        outgoing_e_b = np.full((len(mu), phi_count), eb_star, dtype=float)
        outgoing_p_a = outgoing_p_a_star
        outgoing_p_b = outgoing_p_b_star
    else:
        beta_dot_a = np.einsum("ijk,k->ij", outgoing_p_a_star, beta_cm)
        beta_dot_b = -beta_dot_a
        outgoing_e_a = gamma_cm * (ea_star + beta_dot_a)
        outgoing_e_b = gamma_cm * (eb_star + beta_dot_b)
        factor_a = ((gamma_cm - 1.0) * beta_dot_a / beta2) + gamma_cm * ea_star
        factor_b = ((gamma_cm - 1.0) * beta_dot_b / beta2) + gamma_cm * eb_star
        outgoing_p_a = outgoing_p_a_star + factor_a[:, :, None] * beta_cm
        outgoing_p_b = outgoing_p_b_star + factor_b[:, :, None] * beta_cm
    angular_weight = weighted[:, None] / phi_count
    incoming_stress_a = np.outer(pa, pa) / ea
    incoming_stress_b = np.outer(pb, pb) / eb
    outgoing_stress_a = (
        outgoing_p_a[:, :, :, None] * outgoing_p_a[:, :, None, :]
        / np.maximum(outgoing_e_a[:, :, None, None], 1e-300)
    )
    outgoing_stress_b = (
        outgoing_p_b[:, :, :, None] * outgoing_p_b[:, :, None, :]
        / np.maximum(outgoing_e_b[:, :, None, None], 1e-300)
    )
    delta_stress_a = np.sum(
        angular_weight[:, :, None, None] * (outgoing_stress_a - incoming_stress_a),
        axis=(0, 1),
    )
    delta_stress_b = np.sum(
        angular_weight[:, :, None, None] * (outgoing_stress_b - incoming_stress_b),
        axis=(0, 1),
    )

    delta_e_a /= sigma_total
    delta_e_b /= sigma_total
    delta_p_a /= sigma_total
    delta_p_b /= sigma_total
    delta_stress_a /= sigma_total
    delta_stress_b /= sigma_total
    energy_residual = abs(delta_e_a + delta_e_b) / max(ea + eb, 1e-300)
    momentum_residual = float(np.linalg.norm(delta_p_a + delta_p_b)) / max(
        float(np.linalg.norm(pa) + np.linalg.norm(pb) + 2.0 * p_star), 1e-300
    )
    residual = max(energy_residual, momentum_residual)
    if residual > 2e-10:
        raise ArithmeticError(
            f"Pair collision failed four-momentum conservation: residual={residual:.3e}"
        )
    return PairScatteringMoment(
        sigma_total_GeV2=sigma_total,
        moller_speed_c=moller,
        delta_energy_a_GeV=float(delta_e_a),
        delta_energy_b_GeV=float(delta_e_b),
        delta_momentum_a_GeV=tuple(float(x) for x in delta_p_a),
        delta_momentum_b_GeV=tuple(float(x) for x in delta_p_b),
        delta_stress_a_GeV3=tuple(tuple(float(x) for x in row) for row in delta_stress_a),
        delta_stress_b_GeV3=tuple(tuple(float(x) for x in row) for row in delta_stress_b),
        energy_momentum_residual=float(residual),
    )


class A31MultistreamCollisionKernel:
    """Evaluate exact pair-event exchange across six-species stream populations."""

    def __init__(self, amplitudes: PhysicalAmplitudeArchive, angular_order: int = 64):
        if not isinstance(amplitudes, PhysicalAmplitudeArchive):
            raise TypeError("A31 multistream kernel requires a validated physical-amplitude archive")
        if angular_order < 8:
            raise ValueError("Angular quadrature order must be at least eight")
        self.amplitudes = amplitudes
        self.angular_order = int(angular_order)

    def evaluate(
        self,
        populations: Sequence[MultistreamPopulation],
    ) -> MultistreamCollisionResult:
        """Return pairwise collision sources while conserving total four-momentum.

        The input populations are distinct stream bins.  Unordered population
        pairs are counted once; self-pairs receive the usual one-half event
        factor.  Momentum transfer is equal and opposite.  The difference
        between energy transfer and bulk-flow work is recorded as internal
        kinetic-energy redistribution.
        """
        items = tuple(populations)
        if len(items) < 2:
            raise ValueError("At least two stream populations are required")
        validated = [item.validated() for item in items]
        count = len(items)
        energy_source = np.zeros(count, dtype=float)
        momentum_source = np.zeros((count, 3), dtype=float)
        stress_source = np.zeros((count, 3, 3), dtype=float)
        event_rates = np.zeros((count, count), dtype=float)
        records: list[dict] = []

        for a in range(count):
            ia, na, va = validated[a]
            if na == 0:
                continue
            for b in range(a, count):
                ib, nb, vb = validated[b]
                if nb == 0:
                    continue
                moment = pair_scattering_moment(
                    self.amplitudes, ia, ib, va, vb,
                    angular_order=self.angular_order,
                )
                if moment.sigma_total_GeV2 == 0 or moment.moller_speed_c == 0:
                    continue
                symmetry = 0.5 if a == b else 1.0
                rate = symmetry * na * nb * moment.moller_speed_c * moment.sigma_total_GeV2
                if not np.isfinite(rate) or rate < 0:
                    raise FloatingPointError("Pair collision event rate is not finite and nonnegative")
                delta_pa = np.asarray(moment.delta_momentum_a_GeV)
                delta_pb = np.asarray(moment.delta_momentum_b_GeV)
                force_a = rate * delta_pa
                force_b = rate * delta_pb
                energy_a = rate * moment.delta_energy_a_GeV
                energy_b = rate * moment.delta_energy_b_GeV

                energy_source[a] += energy_a
                energy_source[b] += energy_b
                momentum_source[a] += force_a
                momentum_source[b] += force_b
                stress_source[a] += rate * np.asarray(moment.delta_stress_a_GeV3)
                stress_source[b] += rate * np.asarray(moment.delta_stress_b_GeV3)
                event_rates[a, b] += rate
                if a != b:
                    event_rates[b, a] += rate
                bulk_work = float(va @ force_a + vb @ force_b)
                heat = energy_a + energy_b - bulk_work
                records.append({
                    "population_a": a,
                    "population_b": b,
                    "species_a": ia,
                    "species_b": ib,
                    "species_a_name": SPECIES[ia],
                    "species_b_name": SPECIES[ib],
                    "population_a_label": items[a].label,
                    "population_b_label": items[b].label,
                    "event_rate_GeV4": float(rate),
                    "sigma_total_GeV2": float(moment.sigma_total_GeV2),
                    "moller_speed_c": float(moment.moller_speed_c),
                    "energy_source_a_GeV5": float(energy_a),
                    "energy_source_b_GeV5": float(energy_b),
                    "momentum_source_a_GeV5": force_a.tolist(),
                    "momentum_source_b_GeV5": force_b.tolist(),
                    "bulk_work_GeV5": float(bulk_work),
                    "internal_heating_GeV5": float(heat),
                    "four_momentum_residual": float(moment.energy_momentum_residual),
                })

        velocity_array = np.asarray([entry[2] for entry in validated], dtype=float)
        internal_energy_source = energy_source - np.einsum(
            "ij,ij->i", velocity_array, momentum_source
        )
        species_energy = np.zeros(6, dtype=float)
        species_momentum = np.zeros((6, 3), dtype=float)
        species_stress = np.zeros((6, 3, 3), dtype=float)
        for index, (species, _, _) in enumerate(validated):
            species_energy[species] += energy_source[index]
            species_momentum[species] += momentum_source[index]
            species_stress[species] += stress_source[index]

        energy_residual = abs(float(np.sum(energy_source))) / max(
            float(np.sum(np.abs(energy_source))), 1e-300
        )
        momentum_residual = float(np.linalg.norm(np.sum(momentum_source, axis=0))) / max(
            float(np.sum(np.linalg.norm(momentum_source, axis=1))), 1e-300
        )
        if energy_residual > 2e-10 or momentum_residual > 2e-10:
            raise ArithmeticError(
                "Multistream collision sources do not conserve total energy and momentum"
            )

        total_heating = float(np.sum(internal_energy_source))
        if total_heating < -2e-10 * max(float(np.sum(np.abs(energy_source))), 1e-300):
            raise ArithmeticError("Elastic stream scattering increased coherent bulk-flow energy")
        return MultistreamCollisionResult(
            population_energy_source_GeV5=energy_source,
            population_momentum_source_GeV5=momentum_source,
            population_stress_source_GeV5=stress_source,
            population_internal_energy_source_GeV5=internal_energy_source,
            species_energy_source_GeV5=species_energy,
            species_momentum_source_GeV5=species_momentum,
            species_stress_source_GeV5=species_stress,
            pair_event_rate_GeV4=event_rates,
            pair_records=tuple(records),
            total_event_rate_GeV4=float(sum(x["event_rate_GeV4"] for x in records)),
            total_internal_heating_GeV5=total_heating,
            energy_conservation_residual=float(energy_residual),
            momentum_conservation_residual=float(momentum_residual),
        )



def isotropic_source_streams(
    source: A31OccupationSource,
    scale_factor: float,
    *,
    radial_shells: int = 8,
) -> tuple[tuple[MultistreamPopulation, ...], dict]:
    """Discretize each stored isotropic R3 distribution into velocity streams.

    Each radial shell carries an equal fraction of the species number density.
    Six antipodal Cartesian directions provide an angular quadrature with zero
    net bulk momentum and an isotropic second moment.  Shell speeds are read
    from the actual species occupation arrays; no common temperature or common
    velocity dispersion is imposed.
    """
    a = float(scale_factor)
    if not np.isfinite(a) or a <= 0:
        raise ValueError("Scale factor must be finite and positive")
    if radial_shells < 4:
        raise ValueError("At least four radial momentum shells are required")
    if a < source.a_grid[0] or a > source.a_grid[-1]:
        raise ValueError("Scale factor lies outside the source phase-space grid")

    q = np.asarray(source.q_grid_GeV, dtype=float)
    f = np.asarray(source.distribution_at(a, q), dtype=float)
    if f.shape != (6, q.size) or not np.all(np.isfinite(f)) or np.any(f < 0):
        raise ValueError("Source returned an invalid six-state occupation array")
    if q.size < radial_shells * 2 or np.any(np.diff(q) <= 0):
        raise ValueError("Source momentum grid is too short or not strictly increasing")

    dq = np.empty_like(q)
    dq[0] = 0.5 * (q[1] - q[0])
    dq[-1] = 0.5 * (q[-1] - q[-2])
    dq[1:-1] = 0.5 * (q[2:] - q[:-2])
    directions = (
        (1.0, 0.0, 0.0), (-1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0), (0.0, -1.0, 0.0),
        (0.0, 0.0, 1.0), (0.0, 0.0, -1.0),
    )

    normalization = float(source.canonical_normalization())
    if not np.isfinite(normalization) or normalization <= 0:
        raise ValueError("The common canonical phase-space normalization must be finite and positive")

    populations: list[MultistreamPopulation] = []
    number_density = np.zeros(6, dtype=float)
    exact_mean_v2 = np.zeros(6, dtype=float)
    stream_mean_v2 = np.zeros(6, dtype=float)
    radial_q = np.zeros((6, radial_shells), dtype=float)
    radial_speed = np.zeros((6, radial_shells), dtype=float)

    for species in range(6):
        number_weights = q * q * f[species] * dq
        total_weight = float(np.sum(number_weights))
        if not np.isfinite(total_weight) or total_weight <= 0:
            raise ValueError(f"Species {SPECIES[species]} has no positive number density")
        n_i = normalization * float(source.degeneracy[species]) * total_weight / (2.0 * np.pi**2 * a**3)
        energy = np.sqrt(q * q + (a * float(source.masses_GeV[species]))**2)
        v2 = (q / np.maximum(energy, 1e-300))**2
        exact_mean_v2[species] = float(np.sum(number_weights * v2) / total_weight)
        number_density[species] = n_i

        positive = number_weights > 0
        q_positive = q[positive]
        weights_positive = number_weights[positive]
        cdf = np.cumsum(weights_positive)
        cdf /= cdf[-1]
        quantiles = (np.arange(radial_shells, dtype=float) + 0.5) / radial_shells
        q_nodes = np.interp(quantiles, cdf, q_positive)
        v_nodes = q_nodes / np.sqrt(
            q_nodes * q_nodes + (a * float(source.masses_GeV[species]))**2
        )
        radial_q[species] = q_nodes
        radial_speed[species] = v_nodes
        stream_mean_v2[species] = float(np.mean(v_nodes * v_nodes))

        stream_density = n_i / (radial_shells * len(directions))
        for shell, speed in enumerate(v_nodes):
            for direction_index, direction in enumerate(directions):
                velocity = tuple(float(speed * component) for component in direction)
                populations.append(MultistreamPopulation(
                    species_index=species,
                    number_density_GeV3=stream_density,
                    velocity_c=velocity,
                    label=f"{SPECIES[species]}:q{shell}:d{direction_index}",
                ))

    relative_v2_error = np.abs(stream_mean_v2 - exact_mean_v2) / np.maximum(
        exact_mean_v2, 1e-30
    )
    diagnostics = {
        "scale_factor": a,
        "radial_shells_per_species": int(radial_shells),
        "angular_directions_per_shell": len(directions),
        "population_count": len(populations),
        "canonical_common_normalization": normalization,
        "species": list(SPECIES),
        "species_number_density_GeV3": number_density.tolist(),
        "species_exact_mean_speed_squared": exact_mean_v2.tolist(),
        "species_stream_mean_speed_squared": stream_mean_v2.tolist(),
        "species_mean_speed_squared_relative_error": relative_v2_error.tolist(),
        "species_radial_q_nodes_GeV": radial_q.tolist(),
        "species_radial_speed_nodes_c": radial_speed.tolist(),
        "species_net_stream_momentum_is_zero": True,
        "occupation_arrays_modified": False,
        "common_temperature_assumed": False,
    }
    return tuple(populations), diagnostics



@dataclass(frozen=True)
class MultistreamStressEnergy:
    """Local orthonormal-frame stress-energy moments of the stream ensemble."""

    energy_density_GeV4: float
    momentum_density_GeV4: tuple[float, float, float]
    stress_tensor_GeV4: tuple[tuple[float, float, float], ...]


@dataclass(frozen=True)
class MultistreamGravitySources:
    """Common-metric weak-field force sources, kept separate from collisions."""

    population_energy_source_GeV5: np.ndarray
    population_momentum_source_GeV5: np.ndarray
    total_energy_source_GeV5: float
    total_momentum_source_GeV5: tuple[float, float, float]


def multistream_stress_energy(
    populations: Sequence[MultistreamPopulation],
) -> MultistreamStressEnergy:
    """Sum all six species and all streams into one metric stress-energy source.

    The kinetic stress-energy in a local orthonormal frame is:
    T00=sum(n E), T0i=sum(n E v_i), Tij=sum(n E v_i v_j).
    """
    energy_density = 0.0
    momentum_density = np.zeros(3, dtype=float)
    stress = np.zeros((3, 3), dtype=float)
    for population in populations:
        species, density, velocity = population.validated()
        energy = _lorentz_gamma(velocity) * float(MASSES_R26_GEV[species])
        momentum = energy * velocity
        energy_density += density * energy
        momentum_density += density * momentum
        stress += density * np.outer(momentum, velocity)
    return MultistreamStressEnergy(
        energy_density_GeV4=float(energy_density),
        momentum_density_GeV4=tuple(float(x) for x in momentum_density),
        stress_tensor_GeV4=tuple(tuple(float(x) for x in row) for row in stress),
    )


def common_metric_gravity_sources(
    populations: Sequence[MultistreamPopulation],
    gravitational_acceleration_GeV: Sequence[float],
) -> MultistreamGravitySources:
    """Apply one weak-field gravitational acceleration to every stream.

    gravitational_acceleration_GeV is the local spatial acceleration -grad(Psi)
    in natural units. For a particle with local energy E, dp/dt=E*g and
    dE/dt=v dot dp/dt. All species and streams see the same acceleration;
    their inertial-energy weights differ. This force is kept separate from
    the equal-and-opposite internal collision exchange.
    """
    acceleration = np.asarray(gravitational_acceleration_GeV, dtype=float).reshape(-1)
    if acceleration.shape != (3,) or not np.all(np.isfinite(acceleration)):
        raise ValueError("Gravitational acceleration must be a finite three-vector")
    momentum_source = np.zeros((len(populations), 3), dtype=float)
    energy_source = np.zeros(len(populations), dtype=float)
    for index, population in enumerate(populations):
        species, density, velocity = population.validated()
        energy = _lorentz_gamma(velocity) * float(MASSES_R26_GEV[species])
        force_density = density * energy * acceleration
        momentum_source[index] = force_density
        energy_source[index] = float(velocity @ force_density)
    return MultistreamGravitySources(
        population_energy_source_GeV5=energy_source,
        population_momentum_source_GeV5=momentum_source,
        total_energy_source_GeV5=float(np.sum(energy_source)),
        total_momentum_source_GeV5=tuple(float(x) for x in np.sum(momentum_source, axis=0)),
    )

def common_temperature_rms_speed_c(temperature_GeV: float, mass_GeV: float) -> float:
    """Nonrelativistic Maxwell-Boltzmann three-dimensional RMS speed, in units of c."""
    temperature = float(temperature_GeV)
    mass = float(mass_GeV)
    if not np.isfinite(temperature) or not np.isfinite(mass) or temperature < 0 or mass <= 0:
        raise ValueError("Temperature must be nonnegative and mass must be positive")
    speed2 = 3.0 * temperature / mass
    if speed2 >= 1.0:
        raise ValueError("The nonrelativistic RMS-speed expression requires 3T/m < 1")
    return float(np.sqrt(speed2))
