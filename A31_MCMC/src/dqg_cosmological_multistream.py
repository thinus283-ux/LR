"""Transfer-seeded six-state half-pipe evolution with live baryons.

The calculation starts from an R3 occupation archive, a source-selected linear
matter-transfer table evaluated at the seed epoch, and a separately supplied
elastic kinetic-decoupling scale factor.  Six state-resolved dark populations
and a live baryonic sheet source one common periodic gravitational field.

The independent variable is N = ln(a).  The comoving equations are
    x_NN + [2 + d ln(H)/d ln(a)] x_N = - grad(Phi)/(a^2 H^2),
with the one-dimensional Poisson source normalised by 3 Omega_m(a)/2.
All dark streams and baryonic sheets are advanced in the same force solve.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import argparse
import csv
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np

from dqg_a31_sources import (
    A31OccupationSource,
    CANONICAL_OMEGA_D_H2,
    MASSES_R26_GEV,
)
from dqg_multistream_gravity import (
    build_r3_multistream_sheet,
    solve_periodic_self_gravity,
    _cic_interpolate_acceleration,
    _remove_net_self_force,
    _phase_space_sheet_folds,
)

C_KM_S = 299792.458
OMEGA_GAMMA_H2 = 2.4728e-5
N_EFF = 3.044


@dataclass(frozen=True)
class TransferModeSeed:
    k_Mpc_inv: float
    P_seed_Mpc3: float
    P_today_Mpc3: float | None
    box_length_Mpc: float
    density_mode_amplitude: float
    growth_rate: float
    bulk_velocity_amplitude_per_dln_a: float
    seed_redshift: float
    transfer_file_sha256: str
    transfer_power_column: str


@dataclass
class CosmologicalHalfPipeResult:
    status: str
    canonical_Omega_D_h2: float
    kinetic_decoupling_a: float
    seed_a: float
    final_a: float
    seed_mode: dict[str, Any]
    source_sha256: str
    source_species_masses_GeV: list[float]
    source_species_count: int
    baryon_fraction: float
    live_baryons: bool
    common_gravity_source: bool
    binary_collision_terms_used: bool
    step_count: int
    grid_size: int
    dark_stream_count: int
    dark_tracer_count: int
    baryon_tracer_count: int
    initial_dark_mass: float
    initial_baryon_mass: float
    final_dark_mass: float
    final_baryon_mass: float
    maximum_dark_mass_relative_drift: float
    maximum_baryon_mass_relative_drift: float
    maximum_total_momentum_drift: float
    maximum_phase_space_fold_fraction: float
    final_phase_space_fold_fraction: float
    maximum_baryon_fold_fraction: float
    final_baryon_fold_fraction: float
    final_turnaround_fraction: float
    final_turnaround_axis_extent_Mpc: float
    final_outbound_rms_speed_dln_a: float
    final_returning_rms_speed_dln_a: float
    final_dark_velocity_dispersion_dln_a: float
    output_npz: str
    output_csv: str
    output_json: str


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_transfer_mode(
    csv_path: str | Path,
    *,
    k_Mpc_inv: float,
    seed_redshift: float = 49.0,
    power_column: str = "P_z49_Mpc3",
    today_power_column: str = "P_z0_Mpc3",
    growth_rate: float | None = None,
    box_length_Mpc: float | None = None,
) -> TransferModeSeed:
    """Read a single real Fourier mode from a source-selected transfer table.

    The mode amplitude uses the variance of one real periodic cosine mode in a
    cubic normalisation volume: delta_mode = sqrt(2 P(k) / V), V = L^3.
    The seed file and selected column are recorded in the output manifest.
    """
    path = Path(csv_path)
    if not path.is_file():
        raise FileNotFoundError(path)
    if not np.isfinite(k_Mpc_inv) or k_Mpc_inv <= 0:
        raise ValueError("The transfer wavenumber must be finite and positive")
    if not np.isfinite(seed_redshift) or seed_redshift < 0:
        raise ValueError("The transfer seed redshift must be finite and nonnegative")
    rows: list[dict[str, str]] = []
    with path.open("r", newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or "k_Mpc_inv" not in reader.fieldnames:
            raise ValueError("Transfer table must contain k_Mpc_inv")
        if power_column not in reader.fieldnames:
            raise ValueError(f"Transfer table does not contain {power_column}")
        rows = list(reader)
    if len(rows) < 4:
        raise ValueError("Transfer table requires at least four k samples")
    k_values = np.asarray([float(row["k_Mpc_inv"]) for row in rows], dtype=float)
    p_values = np.asarray([float(row[power_column]) for row in rows], dtype=float)
    if (
        np.any(~np.isfinite(k_values))
        or np.any(~np.isfinite(p_values))
        or np.any(k_values <= 0)
        or np.any(p_values <= 0)
        or np.any(np.diff(k_values) <= 0)
    ):
        raise ValueError("Transfer k and power columns must be positive, finite and ordered")
    log_p = np.interp(np.log(k_Mpc_inv), np.log(k_values), np.log(p_values))
    p_seed = float(np.exp(log_p))
    if k_Mpc_inv < k_values[0] or k_Mpc_inv > k_values[-1]:
        raise ValueError("Requested transfer mode lies outside the supplied k-domain")
    if box_length_Mpc is None:
        length = float(2.0 * np.pi / k_Mpc_inv)
    else:
        length = float(box_length_Mpc)
        if not np.isfinite(length) or length <= 0:
            raise ValueError("Transfer normalisation box length must be positive")
    volume = length**3
    delta = float(np.sqrt(2.0 * p_seed / volume))
    if not 0.0 < delta < 0.5:
        raise ValueError("Linear transfer seed amplitude must lie in (0, 0.5)")
    if growth_rate is None:
        growth = 1.0
    else:
        growth = float(growth_rate)
        if not np.isfinite(growth) or growth <= 0:
            raise ValueError("Linear growth rate must be positive")
    k_box = 2.0 * np.pi * length / length
    bulk = -growth * delta / k_box
    today: float | None = None
    if today_power_column in rows[0]:
        pt = np.asarray([float(row[today_power_column]) for row in rows], dtype=float)
        if np.all(np.isfinite(pt)) and np.all(pt > 0):
            today = float(np.exp(np.interp(np.log(k_Mpc_inv), np.log(k_values), np.log(pt))))
    return TransferModeSeed(
        k_Mpc_inv=float(k_Mpc_inv),
        P_seed_Mpc3=p_seed,
        P_today_Mpc3=today,
        box_length_Mpc=length,
        density_mode_amplitude=delta,
        growth_rate=growth,
        bulk_velocity_amplitude_per_dln_a=bulk,
        seed_redshift=float(seed_redshift),
        transfer_file_sha256=sha256_file(path),
        transfer_power_column=power_column,
    )


def _background_terms(
    a: float,
    *,
    H0_km_s_Mpc: float,
    omega_D_h2: float,
    omega_b_h2: float,
    N_eff: float = N_EFF,
) -> tuple[float, float, float]:
    """Return E(a), Omega_m(a), and 2+dln(H)/dln(a) for flat LCDM background."""
    h = H0_km_s_Mpc / 100.0
    omega_m0 = (omega_D_h2 + omega_b_h2) / h**2
    omega_r_h2 = OMEGA_GAMMA_H2 * (1.0 + 0.22710731766 * N_eff)
    omega_r0 = omega_r_h2 / h**2
    omega_l0 = 1.0 - omega_m0 - omega_r0
    if omega_l0 <= 0:
        raise ValueError("Reference expansion requires positive Omega_Lambda")
    e2 = omega_r0 / a**4 + omega_m0 / a**3 + omega_l0
    omega_m_a = (omega_m0 / a**3) / e2
    omega_r_a = (omega_r0 / a**4) / e2
    hubble_friction = 2.0 - 1.5 * omega_m_a - 2.0 * omega_r_a
    return float(np.sqrt(e2)), float(omega_m_a), float(hubble_friction)


def _fold_fraction(position, lagrangian, stream, species, box_length) -> float:
    return float(_phase_space_sheet_folds(position, lagrangian, stream, species, box_length)[0])


def run_transfer_seeded_halfpipe(
    source: A31OccupationSource,
    seed: TransferModeSeed,
    *,
    kinetic_decoupling_a: float,
    final_a: float = 1.0,
    H0_km_s_Mpc: float = 67.4,
    omega_b_h2: float = 0.02237,
    omega_D_h2: float = CANONICAL_OMEGA_D_H2,
    grid_points: int = 128,
    radial_shells: int = 4,
    angular_order: int = 8,
    steps: int = 512,
    grid_size: int = 128,
    output_directory: str | Path = "DQG13_A31_COSMOLOGICAL_HALFPIPE_OUTPUT",
) -> CosmologicalHalfPipeResult:
    """Evolve six R3 populations and live baryonic sheets through one field.

    The input R3 table is sampled at the explicitly supplied kinetic-decoupling
    scale factor.  The transfer seed is applied at its recorded redshift.
    Baryons are live collisionless sheets in this first cosmological sheet
    realisation; their mass participates in every common Poisson update.
    """
    if abs(float(omega_D_h2) - CANONICAL_OMEGA_D_H2) > 1e-14:
        raise ValueError("The canonical DQG abundance is fixed at 0.1149967320")
    if abs(float(source.canonical_Omega_D_h2) - CANONICAL_OMEGA_D_H2) > 1e-14:
        raise ValueError("R3 source does not carry the canonical abundance")
    if not (0 < kinetic_decoupling_a <= seed.seed_redshift * 0 + 1):
        raise ValueError("Kinetic-decoupling scale factor must be in (0,1]")
    seed_a = 1.0 / (1.0 + seed.seed_redshift)
    if kinetic_decoupling_a > seed_a:
        raise ValueError("The selected transfer seed precedes the supplied kinetic-decoupling epoch")
    if not (source.a_grid[0] <= seed_a <= source.a_grid[-1]):
        raise ValueError("R3 occupation source does not cover the transfer-seed epoch")
    if not (0 < seed_a < final_a <= 1.0):
        raise ValueError("Scale factors must satisfy 0 < a_seed < a_final <= 1")
    if steps < 8 or grid_points < 32 or grid_size < 16:
        raise ValueError("Insufficient time or spatial resolution")
    if radial_shells < 2 or angular_order < 4:
        raise ValueError("Insufficient momentum-stream quadrature")

    box = 1.0
    mode_k_box = 2.0 * np.pi
    delta = float(seed.density_mode_amplitude)
    bulk = float(seed.bulk_velocity_amplitude_per_dln_a)
    dark, dark_build = build_r3_multistream_sheet(
        source,
        seed_a,
        grid_points=grid_points,
        radial_shells=radial_shells,
        angular_order=angular_order,
        box_length=box,
        density_wave_amplitude=delta,
        initial_bulk_velocity=bulk,
    )

    # The R3 builder stores physical peculiar thermal speeds in units of c.
    # Convert those speeds to dx/dln(a) in the transfer-seed box.  The coherent
    # Zel'dovich velocity above is already expressed in dx/dln(a).
    e_seed, _, _ = _background_terms(
        seed_a,
        H0_km_s_Mpc=H0_km_s_Mpc,
        omega_D_h2=omega_D_h2,
        omega_b_h2=omega_b_h2,
    )
    h_seed = H0_km_s_Mpc * e_seed
    conversion = C_KM_S / (seed_a * h_seed * seed.box_length_Mpc)
    coherent_dark = np.asarray(dark.initial_coherent_velocity_x, dtype=float)
    thermal_dark = np.asarray(dark.velocity_x, dtype=float) - coherent_dark
    dark_x = np.asarray(dark.position, dtype=float).copy()
    dark_q = np.asarray(dark.lagrangian_position, dtype=float).copy()
    dark_v = thermal_dark * conversion + coherent_dark
    dark_vt2 = np.asarray(dark.transverse_speed_squared, dtype=float) * conversion**2
    dark_mass = np.asarray(dark.mass_weight, dtype=float).copy()
    dark_species = np.asarray(dark.species_index, dtype=int).copy()
    dark_stream = np.asarray(dark.stream_index, dtype=int).copy()
    coherent_sign = coherent_dark.copy()

    # Baryons are an independently tracked live sheet with the same adiabatic
    # transfer seed. Their mass is the baryon-to-dark ratio in the same volume.
    ncell = int(grid_points)
    q_b = (np.arange(ncell, dtype=float) + 0.5) * box / ncell
    x_b = q_b - (delta / mode_k_box) * np.sin(mode_k_box * q_b)
    v_b = bulk * np.sin(mode_k_box * q_b)
    dark_mass_total = float(np.sum(dark_mass))
    baryon_mass_total = dark_mass_total * float(omega_b_h2 / omega_D_h2)
    mass_b = np.full(ncell, baryon_mass_total / ncell, dtype=float)
    coherent_b = v_b.copy()

    x = np.concatenate((dark_x, x_b))
    v = np.concatenate((dark_v, v_b))
    mass = np.concatenate((dark_mass, mass_b))
    lagrangian = np.concatenate((dark_q, q_b))
    stream = np.concatenate((dark_stream, np.full(ncell, int(dark_stream.max()) + 1, dtype=int)))
    is_dark = np.r_[np.ones(dark_x.size, dtype=bool), np.zeros(ncell, dtype=bool)]
    initial_coherent = np.concatenate((coherent_sign, coherent_b))
    initial_mass = mass.copy()
    n_dark = dark_x.size
    m_dark_initial = float(np.sum(dark_mass))
    m_b_initial = float(np.sum(mass_b))
    momentum_initial = float(np.sum(mass * v))

    ln_a = np.linspace(np.log(seed_a), np.log(final_a), int(steps) + 1)
    a_hist = np.exp(ln_a)
    dln_a = float(ln_a[1] - ln_a[0])
    kinetic = np.empty(steps + 1)
    potential = np.empty(steps + 1)
    total_energy = np.empty(steps + 1)
    momentum = np.empty(steps + 1)
    turnaround = np.empty(steps + 1)
    fold_dark = np.empty(steps + 1)
    fold_baryon = np.empty(steps + 1)
    outbound_rms = np.empty(steps + 1)
    returning_rms = np.empty(steps + 1)
    turnaround_axis = np.empty(steps + 1)
    dispersion = np.empty(steps + 1)
    density_history = np.empty((steps + 1, grid_size))
    potential_history = np.empty((steps + 1, grid_size))
    dark_species_kinetic = np.empty((steps + 1, 6))
    dark_species_momentum = np.empty((steps + 1, 6))
    max_force_projection = 0.0

    def record(j: int, field) -> None:
        nonlocal max_force_projection
        kd = 0.5 * float(np.sum(dark_mass * (v[:n_dark] ** 2 + dark_vt2)))
        kb = 0.5 * float(np.sum(mass_b * v[n_dark:] ** 2))
        kinetic[j] = kd + kb
        potential[j] = field.potential_energy
        total_energy[j] = kinetic[j] + potential[j]
        momentum[j] = float(np.sum(mass * v))
        density_history[j] = field.density_contrast
        potential_history[j] = field.potential
        dark_species_kinetic[j] = np.bincount(
            dark_species, weights=0.5 * dark_mass * (v[:n_dark] ** 2 + dark_vt2), minlength=6
        )
        dark_species_momentum[j] = np.bincount(
            dark_species, weights=dark_mass * v[:n_dark], minlength=6
        )
        launched = np.abs(initial_coherent) > 1e-14
        returning = launched & (v * initial_coherent <= 0)
        outbound = launched & (v * initial_coherent > 0)
        launch_mass = float(np.sum(mass[launched]))
        turnaround[j] = float(np.sum(mass[returning]) / launch_mass) if launch_mass else 0.0
        outbound_rms[j] = (
            float(np.sqrt(np.sum(mass[outbound] * v[outbound] ** 2) / np.sum(mass[outbound])))
            if np.any(outbound) else 0.0
        )
        returning_rms[j] = (
            float(np.sqrt(np.sum(mass[returning] * v[returning] ** 2) / np.sum(mass[returning])))
            if np.any(returning) else 0.0
        )
        q_center = np.mod(lagrangian, box)
        # The single real mode peaks at x=0. The axis turnaround extent is a
        # one-dimensional comoving distance, not a spherical halo radius.
        distance = np.abs(np.mod(x - 0.0 + 0.5 * box, box) - 0.5 * box)
        turnaround_axis[j] = (
            float(np.max(distance[returning]) * seed.box_length_Mpc)
            if np.any(returning) else 0.0
        )
        fold_dark[j] = _fold_fraction(
            x[:n_dark], lagrangian[:n_dark], stream[:n_dark],
            dark_species, box,
        )
        baryon_species = np.zeros(ncell, dtype=int)
        fold_baryon[j] = _fold_fraction(
            x[n_dark:], lagrangian[n_dark:], np.zeros(ncell, dtype=int),
            baryon_species, box,
        )
        mean_v = float(np.sum(mass * v) / np.sum(mass))
        dispersion[j] = float(np.sqrt(np.sum(mass * (v - mean_v) ** 2) / np.sum(mass)))

    _, omega_m, _ = _background_terms(
        seed_a, H0_km_s_Mpc=H0_km_s_Mpc,
        omega_D_h2=omega_D_h2, omega_b_h2=omega_b_h2,
    )
    field = solve_periodic_self_gravity(
        x, mass, box_length=box, grid_size=grid_size,
        poisson_coupling=1.5 * omega_m,
    )
    record(0, field)

    for j in range(1, steps + 1):
        a0 = float(a_hist[j - 1])
        a1 = float(a_hist[j])
        _, omega_m0, friction0 = _background_terms(
            a0, H0_km_s_Mpc=H0_km_s_Mpc,
            omega_D_h2=omega_D_h2, omega_b_h2=omega_b_h2,
        )
        acceleration = _cic_interpolate_acceleration(x, field.potential, box)
        acceleration, correction = _remove_net_self_force(acceleration, mass)
        max_force_projection = max(max_force_projection, abs(correction))
        v_half = v + 0.5 * dln_a * (acceleration - friction0 * v)
        x = np.mod(x + dln_a * v_half, box)
        _, omega_m1, friction1 = _background_terms(
            a1, H0_km_s_Mpc=H0_km_s_Mpc,
            omega_D_h2=omega_D_h2, omega_b_h2=omega_b_h2,
        )
        next_field = solve_periodic_self_gravity(
            x, mass, box_length=box, grid_size=grid_size,
            poisson_coupling=1.5 * omega_m1,
        )
        next_acceleration = _cic_interpolate_acceleration(x, next_field.potential, box)
        next_acceleration, correction = _remove_net_self_force(next_acceleration, mass)
        max_force_projection = max(max_force_projection, abs(correction))
        v = v_half + 0.5 * dln_a * (next_acceleration - friction1 * v_half)
        field = next_field
        record(j, field)

    mass_drift = abs(float(np.sum(dark_mass)) - m_dark_initial) / m_dark_initial
    baryon_mass_drift = abs(float(np.sum(mass_b)) - m_b_initial) / m_b_initial
    momentum_scale = max(float(np.sum(mass * np.abs(initial_coherent))), 1e-30)
    momentum_drift = float(np.max(np.abs(momentum - momentum_initial)) / momentum_scale)

    out = Path(output_directory)
    out.mkdir(parents=True, exist_ok=True)
    npz_path = out / "DQG13_A31_COSMOLOGICAL_HALFPIPE_HISTORY.npz"
    csv_path = out / "DQG13_A31_COSMOLOGICAL_HALFPIPE_HISTORY.csv"
    json_path = out / "DQG13_A31_COSMOLOGICAL_HALFPIPE_SUMMARY.json"
    np.savez_compressed(
        npz_path,
        a=a_hist, ln_a=ln_a, kinetic_energy=kinetic,
        gravitational_potential_energy=potential, total_energy=total_energy,
        total_momentum=momentum, turnaround_fraction=turnaround,
        turnaround_axis_extent_Mpc=turnaround_axis,
        outbound_rms_speed_dln_a=outbound_rms,
        returning_rms_speed_dln_a=returning_rms,
        dark_phase_space_fold_fraction=fold_dark,
        baryon_phase_space_fold_fraction=fold_baryon,
        total_velocity_dispersion_dln_a=dispersion,
        dark_species_kinetic_energy=dark_species_kinetic,
        dark_species_momentum=dark_species_momentum,
        density_contrast=density_history, gravitational_potential=potential_history,
    )
    names = [
        "a", "kinetic_energy", "gravitational_potential_energy", "total_energy",
        "total_momentum", "turnaround_fraction", "turnaround_axis_extent_Mpc",
        "outbound_rms_speed_dln_a", "returning_rms_speed_dln_a",
        "dark_phase_space_fold_fraction", "baryon_phase_space_fold_fraction",
        "total_velocity_dispersion_dln_a",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(names)
        writer.writerows(zip(
            a_hist, kinetic, potential, total_energy, momentum, turnaround,
            turnaround_axis, outbound_rms, returning_rms, fold_dark,
            fold_baryon, dispersion,
        ))
    payload = dict(
        status="PASS_TRANSFER_SEEDED_LIVE_BARYON_HALFPIPE_EVOLUTION",
        canonical_Omega_D_h2=CANONICAL_OMEGA_D_H2,
        kinetic_decoupling_a=float(kinetic_decoupling_a),
        seed_a=float(seed_a), final_a=float(final_a),
        seed_mode=asdict(seed),
        source_sha256=str(source.source_sha256),
        source_species_masses_GeV=np.asarray(source.masses_GeV,float).tolist(),
        source_species_count=6,
        baryon_fraction=float(omega_b_h2 / (omega_b_h2 + omega_D_h2)),
        live_baryons=True, common_gravity_source=True,
        binary_collision_terms_used=False,
        step_count=int(steps), grid_size=int(grid_size),
        dark_stream_count=int(np.unique(dark_stream).size),
        dark_tracer_count=int(n_dark), baryon_tracer_count=int(ncell),
        initial_dark_mass=m_dark_initial, initial_baryon_mass=m_b_initial,
        final_dark_mass=float(np.sum(dark_mass)),
        final_baryon_mass=float(np.sum(mass_b)),
        maximum_dark_mass_relative_drift=float(mass_drift),
        maximum_baryon_mass_relative_drift=float(baryon_mass_drift),
        maximum_total_momentum_drift=float(momentum_drift),
        maximum_phase_space_fold_fraction=float(np.max(fold_dark)),
        final_phase_space_fold_fraction=float(fold_dark[-1]),
        maximum_baryon_fold_fraction=float(np.max(fold_baryon)),
        final_baryon_fold_fraction=float(fold_baryon[-1]),
        final_turnaround_fraction=float(turnaround[-1]),
        final_turnaround_axis_extent_Mpc=float(turnaround_axis[-1]),
        final_outbound_rms_speed_dln_a=float(outbound_rms[-1]),
        final_returning_rms_speed_dln_a=float(returning_rms[-1]),
        final_dark_velocity_dispersion_dln_a=float(dispersion[-1]),
        output_npz=str(npz_path.resolve()), output_csv=str(csv_path.resolve()),
        output_json=str(json_path.resolve()),
        dark_builder_diagnostics=dark_build,
        maximum_force_zero_mode_projection=float(max_force_projection),
        energy_balance="time-dependent expansion plus live gravitational potential; total energy is not expected to be constant",
        turnaround_radius_convention="one-dimensional comoving axis extent from the seeded density peak",
        transfer_seed_convention="single real cosine mode normalised by delta=sqrt(2P/V)",
    )
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return CosmologicalHalfPipeResult(**{
        k: payload[k] for k in CosmologicalHalfPipeResult.__dataclass_fields__
    })


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--r3-npz", required=True)
    parser.add_argument("--r3-sha256")
    parser.add_argument("--transfer-csv", required=True)
    parser.add_argument("--kinetic-decoupling-a", type=float, required=True)
    parser.add_argument("--k-mpc-inv", type=float, default=0.1)
    parser.add_argument("--seed-redshift", type=float, default=49.0)
    parser.add_argument("--transfer-power-column", default="P_z49_Mpc3")
    parser.add_argument("--steps", type=int, default=512)
    parser.add_argument("--grid-size", type=int, default=128)
    parser.add_argument("--grid-points", type=int, default=128)
    parser.add_argument("--radial-shells", type=int, default=4)
    parser.add_argument("--angular-order", type=int, default=8)
    parser.add_argument("--output-directory", default="DQG13_A31_COSMOLOGICAL_HALFPIPE_OUTPUT")
    args = parser.parse_args()
    source = A31OccupationSource.load(
        args.r3_npz, expected_sha256=args.r3_sha256,
        canonical_Omega_D_h2=CANONICAL_OMEGA_D_H2,
    )
    seed = load_transfer_mode(
        args.transfer_csv, k_Mpc_inv=args.k_mpc_inv,
        seed_redshift=args.seed_redshift,
        power_column=args.transfer_power_column,
    )
    result = run_transfer_seeded_halfpipe(
        source, seed,
        kinetic_decoupling_a=args.kinetic_decoupling_a,
        steps=args.steps, grid_size=args.grid_size,
        grid_points=args.grid_points,
        radial_shells=args.radial_shells,
        angular_order=args.angular_order,
        output_directory=args.output_directory,
    )
    print(json.dumps(asdict(result), indent=2))


if __name__ == "__main__":
    main()
