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
from typing import Sequence

import numpy as np

from dqg_a31_sources import (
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
    energy_momentum_residual: float


@dataclass(frozen=True)
class MultistreamCollisionResult:
    """Conservative collision sources for all supplied stream populations."""

    population_energy_source_GeV5: np.ndarray
    population_momentum_source_GeV5: np.ndarray
    population_internal_energy_source_GeV5: np.ndarray
    species_energy_source_GeV5: np.ndarray
    species_momentum_source_GeV5: np.ndarray
    pair_event_rate_GeV4: np.ndarray
    pair_records: tuple[dict, ...]
    total_event_rate_GeV4: float
    total_internal_heating_GeV5: float
    energy_conservation_residual: float
    momentum_conservation_residual: float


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
    if p_star <= 1e-15 or moller <= 1e-15:
        return PairScatteringMoment(
            0.0, moller, 0.0, 0.0, (0.0, 0.0, 0.0),
            (0.0, 0.0, 0.0), 0.0,
        )

    _, pa_star = _boost_to_cm(ea, pa, beta_cm)
    direction = pa_star / np.linalg.norm(pa_star)
    # The differential amplitude is azimuth-independent.  The azimuthal
    # average of the outgoing CM momentum is p_star*cos(theta)*direction.
    mu, weights = np.polynomial.legendre.leggauss(angular_order)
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

    beta2 = float(beta_cm @ beta_cm)
    gamma_cm = _lorentz_gamma(beta_cm)
    delta_e_a = 0.0
    delta_e_b = 0.0
    delta_p_a = np.zeros(3, dtype=float)
    delta_p_b = np.zeros(3, dtype=float)
    for cosine, weight in zip(mu, weighted):
        # Azimuth-averaged outgoing momenta in the CM frame.
        p_out_a_star = p_star * float(cosine) * direction
        p_out_b_star = -p_out_a_star
        e_out_a, p_out_a = _boost_to_lab(ea_star, p_out_a_star, beta_cm)
        e_out_b, p_out_b = _boost_to_lab(eb_star, p_out_b_star, beta_cm)
        delta_e_a += float(weight) * (e_out_a - ea)
        delta_e_b += float(weight) * (e_out_b - eb)
        delta_p_a += float(weight) * (p_out_a - pa)
        delta_p_b += float(weight) * (p_out_b - pb)

    delta_e_a /= sigma_total
    delta_e_b /= sigma_total
    delta_p_a /= sigma_total
    delta_p_b /= sigma_total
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
        for index, (species, _, _) in enumerate(validated):
            species_energy[species] += energy_source[index]
            species_momentum[species] += momentum_source[index]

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
            population_internal_energy_source_GeV5=internal_energy_source,
            species_energy_source_GeV5=species_energy,
            species_momentum_source_GeV5=species_momentum,
            pair_event_rate_GeV4=event_rates,
            pair_records=tuple(records),
            total_event_rate_GeV4=float(sum(x["event_rate_GeV4"] for x in records)),
            total_internal_heating_GeV5=total_heating,
            energy_conservation_residual=float(energy_residual),
            momentum_conservation_residual=float(momentum_residual),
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
