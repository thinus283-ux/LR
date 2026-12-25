"""Collisionless six-state multistream transport in a common gravitational field.

This is a plane-symmetric Vlasov-Poisson / phase-space sheet calculation.
Configuration-labelled streams interpenetrate.  Their weights are conserved; no
binary collision, hard-sphere bounce, merger, or pairwise momentum exchange is
applied.  All streams source one common Poisson field and respond to it.

The dimensionless plane-symmetric solver is a controlled nonlinear transport
component.  Connecting its mode-dependent source to the full Jordan-frame
Einstein-Boltzmann hierarchy remains a separate cosmological integration.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np

from dqg_a31_sources import (
    A31OccupationSource,
    DEGENERACIES,
    MASSES_R26_GEV,
    SPECIES,
)


@dataclass(frozen=True)
class MultistreamSheetState:
    """Weighted six-configuration phase-space sheets in a periodic 1D geometry."""

    position: np.ndarray
    velocity_x: np.ndarray
    transverse_speed_squared: np.ndarray
    mass_weight: np.ndarray
    species_index: np.ndarray
    stream_index: np.ndarray
    initial_velocity_x: np.ndarray
    box_length: float
    initial_coherent_velocity_x: np.ndarray | None = None
    lagrangian_position: np.ndarray | None = None

    def validated(self) -> "MultistreamSheetState":
        n = np.asarray(self.position).size
        arrays = (
            np.asarray(self.velocity_x),
            np.asarray(self.transverse_speed_squared),
            np.asarray(self.mass_weight),
            np.asarray(self.species_index),
            np.asarray(self.stream_index),
            np.asarray(self.initial_velocity_x),
        )
        if self.initial_coherent_velocity_x is not None:
            arrays = arrays + (np.asarray(self.initial_coherent_velocity_x),)
        if self.lagrangian_position is not None:
            arrays = arrays + (np.asarray(self.lagrangian_position),)
        if n < 2 or any(x.shape != (n,) for x in arrays):
            raise ValueError("All phase-space stream arrays must be one-dimensional and equally sized")
        x = np.asarray(self.position, dtype=float)
        v = np.asarray(self.velocity_x, dtype=float)
        vt2 = np.asarray(self.transverse_speed_squared, dtype=float)
        w = np.asarray(self.mass_weight, dtype=float)
        species = np.asarray(self.species_index, dtype=int)
        stream = np.asarray(self.stream_index, dtype=int)
        if not all(np.all(np.isfinite(z)) for z in arrays):
            raise ValueError("Phase-space coordinates, velocities and weights must be finite")
        if np.any(v * v + vt2 >= 1.0):
            raise ValueError("The nonrelativistic sheet solver requires total speeds below c")
        if np.any(vt2 < 0) or np.any(w <= 0):
            raise ValueError("Transverse speed squared must be nonnegative and mass weights positive")
        if np.any((species < 0) | (species >= 6)):
            raise ValueError("Configuration indices must refer to the six canonical A31 configurations")
        if not np.isfinite(self.box_length) or self.box_length <= 0:
            raise ValueError("Periodic box length must be finite and positive")
        if np.any(x < 0) or np.any(x >= self.box_length):
            raise ValueError("Phase-space positions must lie inside the periodic box")
        if self.lagrangian_position is not None:
            q = np.asarray(self.lagrangian_position, dtype=float)
            if np.any(q < 0) or np.any(q >= self.box_length):
                raise ValueError("Lagrangian sheet coordinates must lie inside the periodic box")
        return self


@dataclass(frozen=True)
class GravityField:
    """One gravitational field sourced by the combined six-configuration population."""

    acceleration: np.ndarray
    potential: np.ndarray
    density_contrast: np.ndarray
    mean_density: float
    potential_energy: float


@dataclass(frozen=True)
class MultistreamGravityResult:
    """Evolution history and conservation diagnostics for the stream ensemble."""

    final_state: MultistreamSheetState
    time: np.ndarray
    kinetic_energy: np.ndarray
    gravitational_potential_energy: np.ndarray
    total_energy: np.ndarray
    total_momentum: np.ndarray
    turnaround_fraction: np.ndarray
    phase_space_sheet_fold_fraction: np.ndarray
    species_sheet_fold_fraction: np.ndarray
    outbound_kinetic_energy: np.ndarray
    outbound_rms_speed: np.ndarray
    returning_kinetic_energy: np.ndarray
    returning_rms_speed: np.ndarray
    species_kinetic_energy: np.ndarray
    species_momentum: np.ndarray
    initial_total_mass: float
    final_total_mass: float
    maximum_relative_total_energy_drift: float
    maximum_relative_momentum_drift: float
    stream_count: int
    maximum_net_force_correction: float
    binary_collision_terms_used: bool


def _cic_deposit(position: np.ndarray, weights: np.ndarray, box_length: float, grid_size: int) -> np.ndarray:
    """Cloud-in-cell deposit with periodic boundaries; returns density per length."""
    dx = box_length / grid_size
    coordinate = np.mod(position, box_length) / dx
    left = np.floor(coordinate).astype(int) % grid_size
    fraction = coordinate - np.floor(coordinate)
    right = (left + 1) % grid_size
    mass_grid = np.zeros(grid_size, dtype=float)
    np.add.at(mass_grid, left, weights * (1.0 - fraction))
    np.add.at(mass_grid, right, weights * fraction)
    return mass_grid / dx


def _cic_interpolate(position: np.ndarray, values: np.ndarray, box_length: float) -> np.ndarray:
    """Interpolate a periodic grid field with the same CIC basis used for deposit."""
    grid_size = values.size
    dx = box_length / grid_size
    coordinate = np.mod(position, box_length) / dx
    left = np.floor(coordinate).astype(int) % grid_size
    fraction = coordinate - np.floor(coordinate)
    right = (left + 1) % grid_size
    return values[left] * (1.0 - fraction) + values[right] * fraction



def _cic_interpolate_acceleration(position: np.ndarray, potential: np.ndarray, box_length: float) -> np.ndarray:
    """Return the force consistent with the CIC-interpolated potential energy.

    For a particle at fractional cell coordinate eta, the assigned potential
    is linear between the two mesh nodes.  Its exact derivative is
    (Phi_right-Phi_left)/dx, so the acceleration is the negative slope.
    Using this same assignment/interpolation pair makes the leapfrog force
    the derivative of the discrete gravitational energy functional.
    """
    grid_size = potential.size
    dx = box_length / grid_size
    coordinate = np.mod(position, box_length) / dx
    left = np.floor(coordinate).astype(int) % grid_size
    right = (left + 1) % grid_size
    return -(potential[right] - potential[left]) / dx


def _remove_net_self_force(acceleration: np.ndarray, mass_weight: np.ndarray) -> tuple[np.ndarray, float]:
    """Project out the particle-mesh zero-mode force in an isolated periodic box.

    Translation invariance requires the summed internal gravitational force
    to vanish.  CIC grid pinning can leave a small residual net force, so the
    mass-weighted mean acceleration is removed while preserving all relative
    accelerations and the centre-of-mass frame.
    """
    acceleration = np.asarray(acceleration, dtype=float)
    mass_weight = np.asarray(mass_weight, dtype=float)
    correction = float(np.sum(mass_weight * acceleration) / np.sum(mass_weight))
    return acceleration - correction, correction

def solve_periodic_self_gravity(
    position: np.ndarray,
    mass_weight: np.ndarray,
    *,
    box_length: float = 1.0,
    grid_size: int = 128,
    poisson_coupling: float = 1.0,
) -> GravityField:
    """Solve the 1D periodic Poisson equation for the total six-configuration density.

    Uses d²Phi/dx² = poisson_coupling * delta_rho/rho_bar, with zero-mean
    potential.  The acceleration is -dPhi/dx.  A common density source is
    formed from every stream before the field is solved.
    """
    x = np.asarray(position, dtype=float).reshape(-1)
    weights = np.asarray(mass_weight, dtype=float).reshape(-1)
    if x.size != weights.size or x.size < 2:
        raise ValueError("Position and mass-weight arrays must have the same nontrivial shape")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(weights)) or np.any(weights <= 0):
        raise ValueError("Positions and mass weights must be finite and weights positive")
    if not np.isfinite(box_length) or box_length <= 0 or grid_size < 16:
        raise ValueError("A positive box and at least 16 mesh cells are required")
    if not np.isfinite(poisson_coupling) or poisson_coupling < 0:
        raise ValueError("Poisson coupling must be finite and nonnegative")

    dx = box_length / grid_size
    density = _cic_deposit(x, weights, box_length, grid_size)
    mean_density = float(np.sum(weights) / box_length)
    contrast = density / mean_density - 1.0
    contrast_hat = np.fft.rfft(contrast)
    wave_number = 2.0 * np.pi * np.fft.rfftfreq(grid_size, d=dx)
    potential_hat = np.zeros_like(contrast_hat, dtype=complex)
    acceleration_hat = np.zeros_like(contrast_hat, dtype=complex)
    nonzero = wave_number > 0
    potential_hat[nonzero] = (
        -poisson_coupling * contrast_hat[nonzero] / wave_number[nonzero] ** 2
    )
    acceleration_hat[nonzero] = (
        1j * poisson_coupling * contrast_hat[nonzero] / wave_number[nonzero]
    )
    potential = np.fft.irfft(potential_hat, n=grid_size)
    acceleration_grid = np.fft.irfft(acceleration_hat, n=grid_size)
    potential_energy = 0.5 * dx * float(np.sum((density - mean_density) * potential))
    return GravityField(
        acceleration=acceleration_grid,
        potential=potential,
        density_contrast=contrast,
        mean_density=mean_density,
        potential_energy=float(potential_energy),
    )


def common_gravity_stress_energy(
    state: MultistreamSheetState,
) -> dict:
    """Return one summed configuration-resolved nonrelativistic stress-energy tensor.

    The source is assembled once from every stream.  In units where c=1,
    T00 includes rest-mass plus kinetic energy, T0x is momentum density, and
    Tij is the kinetic stress tensor.  The result is the common metric source,
    with state-resolved components included for diagnostics.
    """
    state = state.validated()
    species = np.asarray(state.species_index, dtype=int)
    weight = np.asarray(state.mass_weight, dtype=float)
    vx = np.asarray(state.velocity_x, dtype=float)
    vt2 = np.asarray(state.transverse_speed_squared, dtype=float)
    kinetic = 0.5 * weight * (vx * vx + vt2)
    momentum = weight * vx
    stress_xx = weight * vx * vx
    stress_transverse = 0.5 * weight * vt2
    stress = np.diag([
        float(np.sum(stress_xx)),
        float(np.sum(stress_transverse)),
        float(np.sum(stress_transverse)),
    ])
    species_mass = np.bincount(species, weights=weight, minlength=6)
    species_kinetic = np.bincount(species, weights=kinetic, minlength=6)
    species_momentum = np.bincount(species, weights=momentum, minlength=6)
    total_rest_mass = float(np.sum(weight))
    total_bulk_velocity_x = float(np.sum(momentum) / total_rest_mass)
    dispersion = np.diag([
        float(np.sum(weight * (vx - total_bulk_velocity_x) ** 2)),
        float(np.sum(stress_transverse)),
        float(np.sum(stress_transverse)),
    ])
    species_stress = np.zeros((6, 3, 3), dtype=float)
    for index in range(6):
        selected = species == index
        species_stress[index, 0, 0] = float(np.sum(stress_xx[selected]))
        transverse = float(np.sum(stress_transverse[selected]))
        species_stress[index, 1, 1] = transverse
        species_stress[index, 2, 2] = transverse
    total_kinetic = float(np.sum(kinetic))
    return {
        "aggregate_mass_weight": total_rest_mass,
        "species_mass_weight": species_mass,
        "rest_mass_energy_density": total_rest_mass,
        "aggregate_kinetic_energy": total_kinetic,
        "kinetic_energy_density": total_kinetic,
        "total_energy_density_T00": total_rest_mass + total_kinetic,
        "aggregate_momentum_x": float(np.sum(momentum)),
        "momentum_density_T0x": float(np.sum(momentum)),
        "bulk_velocity_x": total_bulk_velocity_x,
        "velocity_dispersion_stress_tensor_Piij": dispersion,
        "aggregate_kinetic_stress_tensor": stress,
        "kinetic_stress_tensor_Tij": stress,
        "species_rest_mass_energy_density": species_mass,
        "species_kinetic_energy_density": species_kinetic,
        "species_momentum_density_T0x": species_momentum,
        "species_kinetic_stress_tensor_Tij": species_stress,
        "single_common_gravity_source": True,
        "species_count": 6,
        "summed_once": True,
        "approximation": "nonrelativistic kinetic stress-energy through O(v^2/c^2)",
    }

def _phase_space_sheet_folds(
    position: np.ndarray,
    lagrangian_position: np.ndarray,
    stream_index: np.ndarray,
    species_index: np.ndarray,
    box_length: float,
) -> tuple[float, np.ndarray]:
    """Measure Lagrangian-sheet folds after unwrapping periodic Eulerian positions.

    Each stream_index identifies one initially ordered phase-space sheet.  A
    fold is a neighboring Lagrangian segment whose Eulerian ordering reverses
    (dx/dq <= 0).  This is a direct one-dimensional shell-crossing diagnostic,
    rather than a count of the thermal quadrature streams present initially.
    """
    x = np.asarray(position, dtype=float)
    q = np.asarray(lagrangian_position, dtype=float)
    stream = np.asarray(stream_index, dtype=int)
    species = np.asarray(species_index, dtype=int)
    total_segments = 0
    folded_segments = 0
    species_total = np.zeros(6, dtype=int)
    species_folded = np.zeros(6, dtype=int)
    for sid in np.unique(stream):
        indices = np.flatnonzero(stream == sid)
        if indices.size < 3:
            continue
        order = indices[np.argsort(q[indices], kind="stable")]
        x_ordered = np.mod(x[order], box_length)
        x_unwrapped = np.unwrap(2.0 * np.pi * x_ordered / box_length) * box_length / (2.0 * np.pi)
        dx = np.diff(x_unwrapped)
        fold = dx <= 0.0
        nfold = int(np.count_nonzero(fold))
        nseg = int(dx.size)
        total_segments += nseg
        folded_segments += nfold
        sid_species = int(species[order[0]])
        species_total[sid_species] += nseg
        species_folded[sid_species] += nfold
    fraction = float(folded_segments / total_segments) if total_segments else 0.0
    species_fraction = np.divide(
        species_folded,
        species_total,
        out=np.zeros(6, dtype=float),
        where=species_total > 0,
    )
    return fraction, species_fraction

def evolve_multistream_gravity(
    initial_state: MultistreamSheetState,
    *,
    poisson_coupling: float,
    time_step: float,
    steps: int,
    grid_size: int = 128,
) -> MultistreamGravityResult:
    """Evolve interpenetrating streams through one self-consistent gravitational field.

    A kick-drift-kick (leapfrog) integrator is used.  Stream labels and mass
    weights are fixed, so streams pass through one another without merging or
    binary collisions.  The common gravitational field is recalculated from
    the combined six-configuration population at every force evaluation.
    """
    state = initial_state.validated()
    if not np.isfinite(time_step) or time_step <= 0 or int(steps) < 1:
        raise ValueError("Time step and number of evolution steps must be positive")
    if grid_size < 16:
        raise ValueError("At least 16 mesh cells are required")

    x = np.asarray(state.position, dtype=float).copy()
    v = np.asarray(state.velocity_x, dtype=float).copy()
    vt2 = np.asarray(state.transverse_speed_squared, dtype=float).copy()
    mass = np.asarray(state.mass_weight, dtype=float).copy()
    species = np.asarray(state.species_index, dtype=int).copy()
    stream = np.asarray(state.stream_index, dtype=int).copy()
    v_initial = np.asarray(state.initial_velocity_x, dtype=float).copy()
    v_coherent_initial = (
        v_initial.copy() if state.initial_coherent_velocity_x is None
        else np.asarray(state.initial_coherent_velocity_x, dtype=float).copy()
    )
    lagrangian_position = (
        x.copy() if state.lagrangian_position is None
        else np.asarray(state.lagrangian_position, dtype=float).copy()
    )
    box = float(state.box_length)
    mass_initial = float(np.sum(mass))
    momentum_initial = float(np.sum(mass * v))
    energy_initial_kinetic = 0.5 * float(np.sum(mass * (v * v + vt2)))

    history_time = np.empty(steps + 1, dtype=float)
    history_kinetic = np.empty(steps + 1, dtype=float)
    history_potential = np.empty(steps + 1, dtype=float)
    history_total = np.empty(steps + 1, dtype=float)
    history_momentum = np.empty(steps + 1, dtype=float)
    history_turnaround = np.empty(steps + 1, dtype=float)
    history_sheet_fold = np.empty(steps + 1, dtype=float)
    history_species_sheet_fold = np.empty((steps + 1, 6), dtype=float)
    history_outbound_kinetic = np.empty(steps + 1, dtype=float)
    history_outbound_rms_speed = np.empty(steps + 1, dtype=float)
    history_returning_kinetic = np.empty(steps + 1, dtype=float)
    history_returning_rms_speed = np.empty(steps + 1, dtype=float)
    history_species_kinetic = np.empty((steps + 1, 6), dtype=float)
    history_species_momentum = np.empty((steps + 1, 6), dtype=float)
    maximum_net_force_correction = 0.0

    def record(index: int, time: float, field: GravityField) -> None:
        kinetic_by_species = np.bincount(
            species,
            weights=0.5 * mass * (v * v + vt2),
            minlength=6,
        )
        momentum_by_species = np.bincount(species, weights=mass * v, minlength=6)
        kinetic = float(np.sum(kinetic_by_species))
        momentum = float(np.sum(mass * v))
        history_time[index] = time
        history_kinetic[index] = kinetic
        history_potential[index] = field.potential_energy
        history_total[index] = kinetic + field.potential_energy
        history_momentum[index] = momentum
        launched_outward = (np.abs(v_coherent_initial) > 1e-14) & (v_initial * v_coherent_initial > 0.0)
        still_outbound = launched_outward & (v * v_coherent_initial > 0.0)
        returning = launched_outward & (v * v_coherent_initial <= 0.0)
        history_turnaround[index] = (
            float(np.sum(mass[returning]) / np.sum(mass[launched_outward]))
            if np.any(launched_outward) else 0.0
        )
        history_outbound_kinetic[index] = 0.5 * float(np.sum(mass[still_outbound] * (v[still_outbound] ** 2 + vt2[still_outbound])))
        history_outbound_rms_speed[index] = (
            float(np.sqrt(np.sum(mass[still_outbound] * (v[still_outbound] ** 2 + vt2[still_outbound])) / np.sum(mass[still_outbound])))
            if np.any(still_outbound) else 0.0
        )
        history_returning_kinetic[index] = 0.5 * float(np.sum(mass[returning] * (v[returning] ** 2 + vt2[returning])))
        history_returning_rms_speed[index] = (
            float(np.sqrt(np.sum(mass[returning] * (v[returning] ** 2 + vt2[returning])) / np.sum(mass[returning])))
            if np.any(returning) else 0.0
        )
        fold_fraction, species_fold_fraction = _phase_space_sheet_folds(
            x, lagrangian_position, stream, species, box
        )
        history_sheet_fold[index] = fold_fraction
        history_species_sheet_fold[index] = species_fold_fraction
        history_species_kinetic[index] = kinetic_by_species
        history_species_momentum[index] = momentum_by_species

    field = solve_periodic_self_gravity(
        x, mass, box_length=box, grid_size=grid_size,
        poisson_coupling=poisson_coupling,
    )
    record(0, 0.0, field)
    for step in range(1, steps + 1):
        acceleration = _cic_interpolate_acceleration(x, field.potential, box)
        acceleration, force_correction = _remove_net_self_force(acceleration, mass)
        maximum_net_force_correction = max(maximum_net_force_correction, abs(force_correction))
        v_half = v + 0.5 * time_step * acceleration
        x = np.mod(x + time_step * v_half, box)
        next_field = solve_periodic_self_gravity(
            x, mass, box_length=box, grid_size=grid_size,
            poisson_coupling=poisson_coupling,
        )
        next_acceleration = _cic_interpolate_acceleration(x, next_field.potential, box)
        next_acceleration, next_force_correction = _remove_net_self_force(next_acceleration, mass)
        maximum_net_force_correction = max(maximum_net_force_correction, abs(next_force_correction))
        v = v_half + 0.5 * time_step * next_acceleration
        field = next_field
        record(step, step * time_step, field)

    final_kinetic = history_kinetic[-1]
    final_potential = history_potential[-1]
    final_total = history_total[-1]
    energy_drift = float(
        np.max(np.abs(history_total - history_total[0]))
        / max(abs(history_total[0]), energy_initial_kinetic, 1e-30)
    )
    momentum_drift = float(
        np.max(np.abs(history_momentum - momentum_initial))
        / max(abs(momentum_initial), mass_initial * max(np.max(np.abs(v_initial)), 1e-12), 1e-30)
    )
    final_state = MultistreamSheetState(
        position=x,
        velocity_x=v,
        transverse_speed_squared=vt2,
        mass_weight=mass,
        species_index=species,
        stream_index=stream,
        initial_velocity_x=v_initial,
        box_length=box,
        initial_coherent_velocity_x=v_coherent_initial,
        lagrangian_position=lagrangian_position,
    )
    return MultistreamGravityResult(
        final_state=final_state,
        time=history_time,
        kinetic_energy=history_kinetic,
        gravitational_potential_energy=history_potential,
        total_energy=history_total,
        total_momentum=history_momentum,
        turnaround_fraction=history_turnaround,
        phase_space_sheet_fold_fraction=history_sheet_fold,
        species_sheet_fold_fraction=history_species_sheet_fold,
        outbound_kinetic_energy=history_outbound_kinetic,
        outbound_rms_speed=history_outbound_rms_speed,
        returning_kinetic_energy=history_returning_kinetic,
        returning_rms_speed=history_returning_rms_speed,
        species_kinetic_energy=history_species_kinetic,
        species_momentum=history_species_momentum,
        initial_total_mass=mass_initial,
        final_total_mass=float(np.sum(mass)),
        maximum_relative_total_energy_drift=energy_drift,
        maximum_relative_momentum_drift=momentum_drift,
        stream_count=int(np.unique(stream).size),
        maximum_net_force_correction=float(maximum_net_force_correction),
        binary_collision_terms_used=False,
    )


def build_r3_multistream_sheet(
    source: A31OccupationSource,
    scale_factor: float,
    *,
    grid_points: int = 128,
    radial_shells: int = 4,
    angular_order: int = 8,
    box_length: float = 1.0,
    density_wave_amplitude: float = 0.04,
    initial_bulk_velocity: float = 0.08,
) -> tuple[MultistreamSheetState, dict]:
    """Discretize each R3 species distribution into number-preserving streams.

    A controlled plane-symmetric mode is applied to the Lagrangian sheet.  The
    same metric seed is used for all species, while each species retains the
    speed distribution calculated from its own saved occupation array.
    """
    a = float(scale_factor)
    if not np.isfinite(a) or a < source.a_grid[0] or a > source.a_grid[-1]:
        raise ValueError("Scale factor lies outside the stored R3 interval")
    if grid_points < 32 or radial_shells < 2 or angular_order < 4:
        raise ValueError("Insufficient position, radial or angular quadrature resolution")
    if not 0.0 <= density_wave_amplitude < 0.5:
        raise ValueError("The initial sheet perturbation must remain below shell crossing")
    if not np.isfinite(box_length) or box_length <= 0:
        raise ValueError("Box length must be finite and positive")
    if not np.isfinite(initial_bulk_velocity) or abs(initial_bulk_velocity) >= 1.0:
        raise ValueError("Initial bulk velocity amplitude must be subluminal")

    q = np.asarray(source.q_grid_GeV, dtype=float)
    f = np.asarray(source.distribution_at(a, q), dtype=float)
    masses = np.asarray(source.masses_GeV, dtype=float)
    degeneracy = np.asarray(source.degeneracy, dtype=float)
    normalization = float(source.canonical_normalization())
    if f.shape != (6, q.size) or np.any(~np.isfinite(f)) or np.any(f < 0):
        raise ValueError("R3 returned an invalid six-configuration occupation distribution")
    if masses.shape != (6,) or degeneracy.shape != (6,) or normalization <= 0:
        raise ValueError("R3 species registry or common normalization is invalid")

    dq = np.empty_like(q)
    dq[0] = 0.5 * (q[1] - q[0])
    dq[-1] = 0.5 * (q[-1] - q[-2])
    dq[1:-1] = 0.5 * (q[2:] - q[:-2])
    mu, mu_weight = np.polynomial.legendre.leggauss(angular_order)
    mu_weight = mu_weight / 2.0

    lagrangian_x = (np.arange(grid_points, dtype=float) + 0.5) * box_length / grid_points
    wave_number = 2.0 * np.pi / box_length
    positions = lagrangian_x - (
        density_wave_amplitude / wave_number
    ) * np.sin(wave_number * lagrangian_x)
    coherent_velocity = initial_bulk_velocity * np.sin(wave_number * lagrangian_x)

    out_position = []
    out_lagrangian_position = []
    out_velocity = []
    out_transverse = []
    out_mass = []
    out_species = []
    out_stream = []
    species_density = np.zeros(6, dtype=float)
    species_mean_v2 = np.zeros(6, dtype=float)
    radial_nodes = np.zeros((6, radial_shells), dtype=float)
    stream_id = 0
    species_stream_count = np.zeros(6, dtype=int)

    for species in range(6):
        number_weights = q * q * f[species] * dq
        total_weight = float(np.sum(number_weights))
        if not np.isfinite(total_weight) or total_weight <= 0:
            raise ValueError(f"R3 species {SPECIES[species]} has zero number support")
        number_density = (
            normalization * degeneracy[species] * total_weight
            / (2.0 * np.pi**2 * a**3)
        )
        species_density[species] = number_density
        energy = np.sqrt(q * q + (a * masses[species]) ** 2)
        speed_squared = (q / np.maximum(energy, 1e-300)) ** 2
        species_mean_v2[species] = float(
            np.sum(number_weights * speed_squared) / total_weight
        )

        positive = number_weights > 0
        q_positive = q[positive]
        weights_positive = number_weights[positive]
        cdf = np.cumsum(weights_positive)
        cdf /= cdf[-1]
        quantiles = (np.arange(radial_shells, dtype=float) + 0.5) / radial_shells
        q_nodes = np.interp(quantiles, cdf, q_positive)
        radial_nodes[species] = q_nodes
        speed_nodes = q_nodes / np.sqrt(q_nodes * q_nodes + (a * masses[species]) ** 2)

        for shell, speed in enumerate(speed_nodes):
            for angular_index, (mu_node, angle_weight) in enumerate(zip(mu, mu_weight)):
                vx = speed * float(mu_node) + coherent_velocity
                vt2 = speed * speed * (1.0 - float(mu_node) ** 2)
                fraction = (1.0 / radial_shells) * float(angle_weight)
                particle_mass_weight = (
                    masses[species] * number_density * fraction
                    * box_length / grid_points
                )
                n = grid_points
                out_position.append(positions.copy())
                out_lagrangian_position.append(lagrangian_x.copy())
                out_velocity.append(vx.copy())
                out_transverse.append(np.full(n, vt2, dtype=float))
                out_mass.append(np.full(n, particle_mass_weight, dtype=float))
                out_species.append(np.full(n, species, dtype=int))
                out_stream.append(np.full(n, stream_id, dtype=int))
                stream_id += 1
                species_stream_count[species] += 1

    state = MultistreamSheetState(
        position=np.concatenate(out_position),
        velocity_x=np.concatenate(out_velocity),
        transverse_speed_squared=np.concatenate(out_transverse),
        mass_weight=np.concatenate(out_mass),
        species_index=np.concatenate(out_species),
        stream_index=np.concatenate(out_stream),
        initial_velocity_x=np.concatenate(out_velocity),
        box_length=float(box_length),
        initial_coherent_velocity_x=np.concatenate([
            coherent_velocity.copy() for _ in range(6 * radial_shells * angular_order)
        ]),
        lagrangian_position=np.concatenate(out_lagrangian_position),
    ).validated()
    total_mass = float(np.sum(state.mass_weight))
    diagnostics = {
        "R3_source_sha256": source.source_sha256,
        "canonical_Omega_D_h2": float(source.canonical_Omega_D_h2),
        "canonical_common_normalization": normalization,
        "scale_factor": a,
        "species": list(SPECIES),
        "species_degeneracy": degeneracy.tolist(),
        "species_mass_GeV": masses.tolist(),
        "species_number_density_GeV3": species_density.tolist(),
        "species_R3_mean_speed_squared": species_mean_v2.tolist(),
        "species_R3_rms_speed_c": np.sqrt(species_mean_v2).tolist(),
        "species_radial_q_nodes_GeV": radial_nodes.tolist(),
        "species_stream_count": species_stream_count.tolist(),
        "radial_shells_per_species": radial_shells,
        "angular_projection_nodes": angular_order,
        "spatial_grid_points_per_stream": grid_points,
        "total_stream_count": stream_id,
        "total_phase_space_tracers": int(state.position.size),
        "initial_density_wave_amplitude": density_wave_amplitude,
        "initial_bulk_velocity_amplitude_c": initial_bulk_velocity,
        "total_phase_space_mass_weight": total_mass,
        "occupation_arrays_modified": False,
        "common_temperature_imposed": False,
        "binary_collision_terms_used": False,
        "gravity_source": "one summed six-configuration density field",
        "initial_coherent_bulk_velocity_recorded": True,
        "lagrangian_sheet_coordinate_recorded": True,
    }
    return state, diagnostics
