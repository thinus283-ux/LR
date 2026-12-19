"""Build a source-verified broad-velocity A31 transport table from |M|^2 archives.

This module uses the existing spin-averaged, pair-resolved differential
amplitude reader. It does not extrapolate the ten-node R27 effective table.
"""
from __future__ import annotations

import hashlib
import json

import numpy as np

from dqg_a31_sources import (
    A31R27TransportArchive,
    PhysicalAmplitudeArchive,
    DEGENERACIES,
    MASSES_R26_GEV,
)

C_KM_S = 299792.458
GEV_TO_GRAM = 1.7826619216278976e-24
GEV_INV2_TO_CM2 = 0.3893793721e-27
CANONICAL_VARIANTS = ("R26_2021_Yukawa", "R26_2024_Yukawa")


def invariant_s_from_relative_speed(m_i_GeV, m_j_GeV, v_rel_km_s):
    """Return Mandelstam s for two on-shell masses at invariant relative speed.

    The relativistic relative speed is defined by
    v_rel^2 = 1 - (m_i m_j / (p_i.p_j))^2, hence
    s = m_i^2 + m_j^2 + 2 m_i m_j / sqrt(1 - v_rel^2).
    """
    mi = float(m_i_GeV)
    mj = float(m_j_GeV)
    v = np.asarray(v_rel_km_s, dtype=float)
    if mi <= 0 or mj <= 0 or np.any(~np.isfinite(v)) or np.any(v < 0) or np.any(v >= C_KM_S):
        raise ValueError("Masses must be positive and relative speeds must lie in [0,c)")
    beta = v / C_KM_S
    return mi * mi + mj * mj + 2.0 * mi * mj / np.sqrt(1.0 - beta * beta)


def _speed_for_s(m_i, m_j, s):
    threshold = (m_i + m_j) ** 2
    if s <= threshold:
        return 0.0
    denominator = s - m_i * m_i - m_j * m_j
    ratio = 2.0 * m_i * m_j / denominator
    if ratio >= 1.0:
        return 0.0
    return C_KM_S * float(np.sqrt(1.0 - ratio * ratio))


def _coerce_amplitude(item):
    if isinstance(item, PhysicalAmplitudeArchive):
        return item
    return PhysicalAmplitudeArchive.load(item)


def derive_transport_from_physical_amplitudes(
    amplitude_archives,
    velocity_nodes=None,
    n_velocity_nodes=128,
    v_min_km_s=1.0,
    variants=CANONICAL_VARIANTS,
    masses_GeV=MASSES_R26_GEV,
    degeneracy=DEGENERACIES,
    quadrature_order=64,
):
    """Create a two-variant A31 transport archive directly from differential amplitudes.

    Exactly two independent 21-pair amplitude archives are required, in the
    canonical potential-variant order. The returned table uses the common
    velocity domain supported by every pair in both s-grids. No endpoint
    holding or extrapolation is used during the construction.

    Output cross-sections are in cm^2/g, divided by the pair mean rest mass,
    matching the convention consumed by A31R27CollisionRates.
    """
    if len(amplitude_archives) != 2:
        raise ValueError("Exactly two physical amplitude archives are required, one for each R27 potential variant")
    variants = tuple(str(x) for x in variants)
    if len(variants) != 2 or len(set(variants)) != 2:
        raise ValueError("Two distinct potential-variant labels are required")
    masses = np.asarray(masses_GeV, dtype=float)
    deg = np.asarray(degeneracy, dtype=float)
    if masses.shape != (6,) or np.any(~np.isfinite(masses)) or np.any(masses <= 0):
        raise ValueError("Canonical six-state positive mass vector is required")
    if deg.shape != (6,) or not np.array_equal(deg, DEGENERACIES):
        raise ValueError("Degeneracies must match the six-state A31 registry")

    amplitudes = tuple(_coerce_amplitude(x) for x in amplitude_archives)
    canonical_pairs = tuple((i, j) for i in range(6) for j in range(i, 6))
    for index, amp in enumerate(amplitudes):
        if amp.pair_order != canonical_pairs or amp.M2.shape[0] != 21:
            raise ValueError(f"Amplitude archive {index} does not contain the canonical 21 unordered pairs")
        if not amp.spin_averaged:
            raise ValueError("Both amplitude archives must declare spin averaging")
        # The amplitude reader records whether the identical-final-state
        # factor is already present; it applies the missing 1/2 exactly once
        # when constructing sigma for an identical pair.

    # Intersect the two physical s-domains and all 21 pair thresholds. This
    # constructs only a velocity interval where every M^2_ij(s,cos(theta)) is
    # measured for both potential variants.
    s_low = max(float(amp.s_grid_GeV2[0]) for amp in amplitudes)
    s_high = min(float(amp.s_grid_GeV2[-1]) for amp in amplitudes)
    pair_v_low = []
    pair_v_high = []
    for i, j in canonical_pairs:
        threshold = (masses[i] + masses[j]) ** 2
        if s_high <= threshold:
            raise ValueError(f"Differential-amplitude s-grid does not reach threshold for pair {(i, j)}")
        pair_v_low.append(_speed_for_s(masses[i], masses[j], s_low))
        pair_v_high.append(_speed_for_s(masses[i], masses[j], s_high))
    common_low = max(float(v_min_km_s), max(pair_v_low))
    common_high = min(pair_v_high)
    if not common_high > common_low:
        raise ValueError("The two amplitude archives have no common physical velocity interval covering all 21 pairs")

    if velocity_nodes is None:
        if int(n_velocity_nodes) < 16:
            raise ValueError("At least 16 velocity nodes are required for a resolved amplitude-derived transport table")
        velocity = np.geomspace(common_low, common_high * (1.0 - 1e-8), int(n_velocity_nodes))
    else:
        velocity = np.asarray(velocity_nodes, dtype=float).reshape(-1)
        if velocity.size < 8 or np.any(~np.isfinite(velocity)) or np.any(velocity <= 0) or np.any(np.diff(velocity) <= 0):
            raise ValueError("Explicit velocity nodes must be finite, positive, increasing, and contain at least eight entries")
        if velocity[0] < common_low or velocity[-1] >= common_high:
            raise ValueError("Requested velocity nodes exceed the common physical s-domain of the amplitude archives")

    sigma_T = np.empty((21, 2, velocity.size), dtype=float)
    sigma_V = np.empty_like(sigma_T)
    for variant_index, amp in enumerate(amplitudes):
        for pair_index, (i, j) in enumerate(canonical_pairs):
            s = invariant_s_from_relative_speed(masses[i], masses[j], velocity)
            tolerance = 5e-12 * max(abs(float(amp.s_grid_GeV2[-1])), 1.0)
            if np.any(s < amp.s_grid_GeV2[0] - tolerance) or np.any(s > amp.s_grid_GeV2[-1] + tolerance):
                raise ValueError(f"Velocity grid requests unmeasured invariant energy for pair {(i, j)}")
            _, sig_T_GeV2, sig_V_GeV2 = amp.transport_moments(
                pair_index, s, identical_pair=(i == j), quadrature_order=quadrature_order,
            )
            mean_mass = 0.5 * (masses[i] + masses[j])
            conversion = GEV_INV2_TO_CM2 / (mean_mass * GEV_TO_GRAM)
            sigma_T[pair_index, variant_index] = sig_T_GeV2 * conversion
            sigma_V[pair_index, variant_index] = sig_V_GeV2 * conversion

    if not np.all(np.isfinite(sigma_T)) or not np.all(np.isfinite(sigma_V)) or np.any(sigma_T < 0) or np.any(sigma_V < 0):
        raise FloatingPointError("Amplitude-derived transport table contains invalid cross-sections")

    source_hashes = [amp.source_sha256 for amp in amplitudes]
    digest_payload = json.dumps({"hashes": source_hashes, "variants": variants,
                                 "velocity_km_s": velocity.tolist()}, sort_keys=True).encode()
    combined_hash = hashlib.sha256(digest_payload).hexdigest()
    metadata = {
        "input_kind": "physical_spin_averaged_differential_amplitudes",
        "source_amplitude_sha256": source_hashes,
        "potential_variants": list(variants),
        "pair_count": 21,
        "velocity_node_count": int(velocity.size),
        "velocity_domain_km_s": [float(velocity[0]), float(velocity[-1])],
        "common_invariant_s_domain_GeV2": [s_low, s_high],
        "cross_section_convention": "sigma_T and sigma_V divided by pair mean rest mass, cm^2/g",
        "angular_quadrature_order": int(quadrature_order),
        "extrapolation_used": False,
    }
    paths = [amp.source_path for amp in amplitudes]
    return A31R27TransportArchive(
        velocity_km_s=velocity,
        sigma_T_over_mean_mass_cm2_g=sigma_T,
        sigma_V_over_mean_mass_cm2_g=sigma_V,
        pair_order=canonical_pairs,
        potential_variants=variants,
        masses_GeV=masses.copy(),
        degeneracy=deg.copy(),
        source_sha256=combined_hash,
        source_path=json.dumps(paths),
        metadata=metadata,
    )
