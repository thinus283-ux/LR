"""Symmetry-blocked coupled-channel scattering for the six-state DQG A31 sector.

The module starts with the complete L=0 basis.  It provides:
* canonical LSJ channel construction and J^PC block partitioning;
* a real-symmetric reactance-matrix unitarisation check;
* leading-order local HAL-QCD potential extraction from reduced-radial NBS data;
* coupled radial propagation with open and closed channels;
* unitary open-channel S matrices.

Physical amplitudes are produced only from supplied lattice/NBS inputs.  The
synthetic matrices used in tests are explicitly numerical controls.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import json
from pathlib import Path
from typing import Iterable

import numpy as np
from scipy.integrate import solve_ivp

SPECIES = (
    "G_0++_gs",
    "Gstar_0++_ex1",
    "T_2++_gs",
    "P_0-+_gs",
    "U_2-+_gs",
    "Tstar_2++_ex1",
)
MASSES_GEV = np.asarray(
    [0.547349400168, 0.886818943111, 0.774337990488,
     0.871039762658, 1.015802893693, 1.045189809746],
    dtype=float,
)
SPINS = (0, 0, 2, 0, 2, 2)
PARITIES = (+1, +1, +1, -1, -1, +1)
CHARGE_CONJUGATIONS = (+1, +1, +1, +1, +1, +1)
CANONICAL_PAIR_ORDER = tuple((i, j) for i in range(6) for j in range(i, 6))
HBARC_GEV_FM = 0.1973269804
LIGHTEST_THREE_BODY_THRESHOLD_GEV = 3.0 * float(np.min(MASSES_GEV))
BASIS_NAME = "A31_complete_L0_spin_coupled_basis_v1"


@dataclass(frozen=True)
class TwoBodyChannel:
    i: int
    j: int
    L: int
    S: int
    J: int
    parity: int
    charge_conjugation: int
    identical: bool
    threshold_GeV: float
    reduced_mass_GeV: float
    label: str

    def as_dict(self) -> dict:
        return asdict(self)


def _pair_kinematics(i: int, j: int) -> tuple[float, float]:
    mi, mj = float(MASSES_GEV[i]), float(MASSES_GEV[j])
    return mi + mj, mi * mj / (mi + mj)


def build_s_wave_channels() -> tuple[TwoBodyChannel, ...]:
    """Construct every symmetry-allowed L=0 channel in canonical pair order.

    For L=0, J=S.  For identical integer-spin bosons, the two-spin state is
    restricted to the exchange-symmetric sector (-1)^(L+S)=+1.
    All six registered states have C=+.
    """
    result: list[TwoBodyChannel] = []
    for i, j in CANONICAL_PAIR_ORDER:
        si, sj = SPINS[i], SPINS[j]
        p = PARITIES[i] * PARITIES[j]
        c = CHARGE_CONJUGATIONS[i] * CHARGE_CONJUGATIONS[j]
        identical = i == j
        threshold, reduced_mass = _pair_kinematics(i, j)
        for total_spin in range(abs(si - sj), si + sj + 1):
            L = 0
            if identical and ((-1) ** (L + total_spin)) != 1:
                continue
            J = total_spin
            label = (
                f"{SPECIES[i]}__{SPECIES[j]}__L{L}_S{total_spin}"
                f"_J{J}_P{p:+d}_C{c:+d}"
            )
            result.append(
                TwoBodyChannel(
                    i=i, j=j, L=L, S=total_spin, J=J, parity=p,
                    charge_conjugation=c, identical=identical,
                    threshold_GeV=threshold, reduced_mass_GeV=reduced_mass,
                    label=label,
                )
            )
    return tuple(result)


def group_channels_by_jpc(
    channels: Iterable[TwoBodyChannel] | None = None,
) -> dict[tuple[int, int, int], tuple[TwoBodyChannel, ...]]:
    channels = tuple(build_s_wave_channels() if channels is None else channels)
    keys = sorted({(c.J, c.parity, c.charge_conjugation) for c in channels})
    return {
        key: tuple(c for c in channels
                   if (c.J, c.parity, c.charge_conjugation) == key)
        for key in keys
    }


def channel_basis_manifest() -> dict:
    channels = build_s_wave_channels()
    blocks = group_channels_by_jpc(channels)
    represented_pairs = sorted({(c.i, c.j) for c in channels})
    return {
        "basis": BASIS_NAME,
        "partial_wave_scope": "L=0 only; higher-L and tensor-induced L mixing are subsequent extensions",
        "species": list(SPECIES),
        "masses_GeV": MASSES_GEV.tolist(),
        "spins": list(SPINS),
        "intrinsic_parities": list(PARITIES),
        "charge_conjugations": list(CHARGE_CONJUGATIONS),
        "canonical_unordered_pair_count": len(CANONICAL_PAIR_ORDER),
        "represented_unordered_pair_count": len(represented_pairs),
        "channel_count": len(channels),
        "block_count": len(blocks),
        "blocks": [
            {
                "key": {"J": key[0], "parity": key[1],
                        "charge_conjugation": key[2]},
                "channel_count": len(block),
                "channels": [c.as_dict() for c in block],
            }
            for key, block in blocks.items()
        ],
        "identical_boson_rule": "(-1)^(L+S)=+1",
        "abundance_Omega_D_h2": 0.1149967320,
        "physical_amplitudes_produced": False,
    }


def two_body_threshold_audit() -> dict:
    """Flag pair thresholds above the lightest three-particle threshold.

    Above this conservative threshold, a two-body-only S matrix omits open
    multiparticle channels and cannot represent the full unitary scattering
    problem. Those incoming pairs require explicit 2<->3 dynamics.
    """
    below, above = [], []
    for i, j in CANONICAL_PAIR_ORDER:
        threshold = float(MASSES_GEV[i] + MASSES_GEV[j])
        item = {
            "pair": [SPECIES[i], SPECIES[j]],
            "pair_threshold_GeV": threshold,
            "three_lightest_threshold_GeV": LIGHTEST_THREE_BODY_THRESHOLD_GEV,
        }
        (below if threshold < LIGHTEST_THREE_BODY_THRESHOLD_GEV else above).append(item)
    return {
        "lightest_three_body_threshold_GeV": LIGHTEST_THREE_BODY_THRESHOLD_GEV,
        "two_body_pairs_below_three_body_threshold": below,
        "two_body_pairs_at_or_above_three_body_threshold": above,
        "count_below": len(below),
        "count_at_or_above": len(above),
        "two_to_three_channels_potentially_open_for_pairs_at_or_above": True,
        "JPC_selection_rules_require_blockwise_check": True,
        "interpretation": "Conservative kinematic threshold flag; the actual allowed 2<->3 final states must be resolved separately in each JPC sector.",
    }


def blockwise_two_body_window_audit(
    channels: Iterable[TwoBodyChannel] | None = None,
) -> dict:
    """Resolve which JPC blocks have an on-shell two-body window below W3.

    This is a kinematic classification only. Allowed three-body states still
    require a separate JPC and partial-wave selection-rule analysis.
    """
    channel_list = tuple(build_s_wave_channels() if channels is None else channels)
    blocks = group_channels_by_jpc(channel_list)
    records = []
    for key, block in blocks.items():
        thresholds = np.asarray([c.threshold_GeV for c in block], dtype=float)
        lowest = float(np.min(thresholds))
        highest = float(np.max(thresholds))
        open_below_w3 = int(np.count_nonzero(
            thresholds < LIGHTEST_THREE_BODY_THRESHOLD_GEV
        ))
        has_window = open_below_w3 > 0
        records.append({
            "J": int(key[0]),
            "parity": int(key[1]),
            "charge_conjugation": int(key[2]),
            "channel_count": int(len(block)),
            "minimum_two_body_threshold_GeV": lowest,
            "maximum_two_body_threshold_GeV": highest,
            "channel_count_below_first_omitted_inelastic_threshold": open_below_w3,
            "has_two_body_only_open_window_below_three_body_threshold": bool(has_window),
            "two_body_only_energy_window_GeV": (
                [lowest, LIGHTEST_THREE_BODY_THRESHOLD_GEV] if has_window else None
            ),
            "three_body_selection_rules_resolved": False,
            "status": (
                "TWO_BODY_ON_SHELL_WINDOW_EXISTS"
                if has_window
                else "NO_TWO_BODY_ON_SHELL_WINDOW_BEFORE_FIRST_OMITTED_INELASTIC_THRESHOLD"
            ),
        })
    eligible = [item for item in records
                if item["has_two_body_only_open_window_below_three_body_threshold"]]
    multiparticle_first = [item for item in records
                           if not item["has_two_body_only_open_window_below_three_body_threshold"]]
    return {
        "first_omitted_three_body_threshold_GeV": LIGHTEST_THREE_BODY_THRESHOLD_GEV,
        "block_count": len(records),
        "blocks_with_two_body_only_open_window": len(eligible),
        "blocks_without_two_body_only_open_window": len(multiparticle_first),
        "blocks": records,
        "interpretation": (
            "Kinematic accessibility only. The actual allowed 2<->3 channels "
            "must be determined from conserved JPC and three-body partial waves."
        ),
    }


def unitary_s_matrix_from_reactance(K: np.ndarray) -> np.ndarray:
    """Cayley-transform a real symmetric reactance matrix to a unitary S."""
    matrix = np.asarray(K, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("K must be a square matrix")
    if not np.all(np.isfinite(matrix)):
        raise ValueError("K must contain finite values")
    asym = np.linalg.norm(matrix - matrix.T) / max(np.linalg.norm(matrix), 1.0)
    if asym > 1e-11:
        raise ValueError(f"K must be symmetric; relative asymmetry={asym:.3e}")
    identity = np.eye(matrix.shape[0], dtype=complex)
    left = identity - 1j * matrix
    right = identity + 1j * matrix
    # S = (I + iK)(I - iK)^(-1), evaluated without explicitly inverting.
    S = np.linalg.solve(left.T, right.T).T
    return S


def s_matrix_unitarity_residual(S: np.ndarray) -> float:
    S = np.asarray(S, dtype=complex)
    if S.ndim != 2 or S.shape[0] != S.shape[1]:
        raise ValueError("S must be square")
    residual = S.conj().T @ S - np.eye(S.shape[0], dtype=complex)
    return float(np.linalg.norm(residual, ord=2))


def _validate_nbs_input(
    r_fm: np.ndarray,
    cm_energies_GeV: np.ndarray,
    wavefunctions: np.ndarray,
    channels: tuple[TwoBodyChannel, ...],
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    r = np.asarray(r_fm, dtype=float).reshape(-1)
    energies = np.asarray(cm_energies_GeV, dtype=float).reshape(-1)
    psi = np.asarray(wavefunctions, dtype=float)
    n_ch = len(channels)
    if r.size < 8 or not np.all(np.isfinite(r)) or np.any(np.diff(r) <= 0):
        raise ValueError("r_fm must be finite, increasing and contain at least 8 points")
    if abs(float(r[0])) > 1e-12:
        raise ValueError("NBS radial grid must start at r=0 fm for regular s-wave boundary conditions")
    if energies.size < n_ch + 1 or not np.all(np.isfinite(energies)):
        raise ValueError("At least nch+1 finite centre-of-mass energy levels are required")
    if np.any(np.diff(energies) <= 0):
        raise ValueError("NBS centre-of-mass energies must be strictly increasing")
    if psi.shape != (energies.size, n_ch, r.size):
        raise ValueError(
            "reduced_radial_nbs_wavefunctions must have shape "
            f"(n_energy,n_channel,n_r)={(energies.size,n_ch,r.size)}; got {psi.shape}"
        )
    if not np.all(np.isfinite(psi)):
        raise ValueError("NBS wavefunctions must be finite")
    thresholds = np.asarray([c.threshold_GeV for c in channels], dtype=float)
    lowest_two_body_threshold = float(np.min(thresholds))
    if energies[0] <= lowest_two_body_threshold:
        raise ValueError(
            "Two-body NBS energy levels must lie above the lowest two-body "
            "threshold in the block to define an on-shell scattering window"
        )
    if energies[-1] >= LIGHTEST_THREE_BODY_THRESHOLD_GEV:
        raise ValueError(
            "Two-body HAL-QCD extraction window must remain below the "
            "lightest omitted three-body threshold; include the multiparticle "
            "sector before extending above it"
        )
    return r, energies, psi


def extract_leading_order_hal_qcd_potential(
    r_fm: np.ndarray,
    cm_energies_GeV: np.ndarray,
    reduced_radial_nbs_wavefunctions: np.ndarray,
    channels: tuple[TwoBodyChannel, ...],
) -> tuple[np.ndarray, dict]:
    """Extract a leading-order local coupled potential from NBS wavefunctions.

    The energy-independent local matrix is obtained by an overdetermined
    pointwise least-squares solve of B(r)=V_LO(r) Psi(r).  This is the
    leading term of the HAL-QCD derivative expansion, not the exact
    nonlocal potential.  The returned diagnostics quantify reconstruction
    residual, matrix symmetry and basis conditioning at each radius.
    """
    channels = tuple(channels)
    r, energies, psi = _validate_nbs_input(
        r_fm, cm_energies_GeV, reduced_radial_nbs_wavefunctions, channels
    )
    r_nat = r / HBARC_GEV_FM
    derivative = np.gradient(psi, r_nat, axis=2, edge_order=2)
    second = np.gradient(derivative, r_nat, axis=2, edge_order=2)
    thresholds = np.asarray([c.threshold_GeV for c in channels])
    reduced_masses = np.asarray([c.reduced_mass_GeV for c in channels])
    relative_energy = energies[:, None] - thresholds[None, :]
    # (E_rel - H_0)u = V u, with H_0=-d^2/(2 mu dr^2) for L=0.
    source = (
        relative_energy[:, :, None] * psi
        + second / (2.0 * reduced_masses[None, :, None])
    )
    n_ch, n_r = len(channels), r.size
    potential = np.empty((n_r, n_ch, n_ch), dtype=float)
    residuals = np.empty(n_r, dtype=float)
    asymmetries = np.empty(n_r, dtype=float)
    condition_numbers = np.empty(n_r, dtype=float)
    for ir in range(n_r):
        # Reduced radial s-wave functions vanish at the origin by regularity,
        # so the channel-amplitude matrix has rank zero at r=0.  The local
        # potential at that single point is assigned by its first positive-r
        # neighbour; no origin sample is used in the matrix inversion.
        if ir == 0:
            continue
        basis = psi[:, :, ir].T
        target = source[:, :, ir].T
        singular_values = np.linalg.svd(basis, compute_uv=False)
        rank = int(np.linalg.matrix_rank(basis, tol=1e-11))
        if rank != n_ch:
            raise ValueError(
                f"NBS channel basis loses rank at radial index {ir}: "
                f"rank={rank}, expected={n_ch}"
            )
        condition_numbers[ir] = float(
            singular_values[0] / max(singular_values[-1], 1e-300)
        )
        raw = target @ np.linalg.pinv(basis, rcond=1e-11)
        asymmetries[ir] = float(
            np.linalg.norm(raw - raw.T) / max(np.linalg.norm(raw), 1e-14)
        )
        sym = 0.5 * (raw + raw.T)
        potential[ir] = sym
        residuals[ir] = float(
            np.linalg.norm(target - sym @ basis)
            / max(np.linalg.norm(target), 1e-14)
        )
    potential[0] = potential[1]
    residuals[0] = residuals[1]
    asymmetries[0] = asymmetries[1]
    condition_numbers[0] = condition_numbers[1]
    report = {
        "method": "HAL_QCD_LO_local_derivative_expansion",
        "energy_independent_fit": True,
        "n_energy_levels": int(energies.size),
        "n_channels": int(n_ch),
        "max_relative_reconstruction_residual": float(np.max(residuals)),
        "median_relative_reconstruction_residual": float(np.median(residuals)),
        "max_relative_pre_symmetrisation_asymmetry": float(np.max(asymmetries)),
        "max_nbs_basis_condition_number": float(np.max(condition_numbers)),
        "symmetric_potential_enforced": True,
        "nonlocal_derivative_terms_included": False,
        "physical_validation": "requires energy-window, operator-basis, lattice-spacing and volume stability",
    }
    return potential, report


def solve_coupled_s_wave_block(
    r_fm: np.ndarray,
    potential_GeV: np.ndarray,
    channels: tuple[TwoBodyChannel, ...],
    s_grid_GeV2: np.ndarray,
    *,
    first_omitted_inelastic_threshold_GeV: float = LIGHTEST_THREE_BODY_THRESHOLD_GEV,
    rtol: float = 2e-9,
    atol: float = 2e-11,
) -> dict:
    """Propagate a real symmetric HAL-QCD potential and return open-channel S.

    Closed channels are retained in the radial propagation and eliminated
    through their decaying asymptotic logarithmic derivative.  The radial
    equation is nonrelativistic and therefore intended for the fitted
    near-threshold domain of the NBS interaction.
    """
    channels = tuple(channels)
    r = np.asarray(r_fm, dtype=float).reshape(-1)
    V = np.asarray(potential_GeV, dtype=float)
    s_grid = np.asarray(s_grid_GeV2, dtype=float).reshape(-1)
    n = len(channels)
    if r.size < 8 or abs(float(r[0])) > 1e-12 or np.any(np.diff(r) <= 0):
        raise ValueError("Radial grid must start at zero and be strictly increasing")
    if V.shape != (r.size, n, n) or not np.all(np.isfinite(V)):
        raise ValueError(f"Potential matrix must have shape {(r.size,n,n)} and be finite")
    if s_grid.size == 0 or np.any(~np.isfinite(s_grid)) or np.any(s_grid <= 0):
        raise ValueError("s_grid_GeV2 must contain finite positive energies")
    if np.max(np.sqrt(s_grid)) >= float(first_omitted_inelastic_threshold_GeV):
        raise ValueError(
            "Two-body-only S-matrix energy grid reaches the first omitted "
            "inelastic threshold; include the multiparticle sector before proceeding"
        )
    asym = np.max(
        np.linalg.norm(V - np.swapaxes(V, 1, 2), axis=(1, 2))
        / np.maximum(np.linalg.norm(V, axis=(1, 2)), 1e-14)
    )
    if asym > 1e-8:
        raise ValueError(f"Potential is not symmetric: maximum relative asymmetry={asym:.3e}")
    if np.max(np.abs(V[-1])) > 1e-5:
        raise ValueError(
            "Potential has not decayed at the outer radial boundary; extend the NBS radial grid"
        )

    thresholds = np.asarray([c.threshold_GeV for c in channels])
    mus = np.asarray([c.reduced_mass_GeV for c in channels])
    if any(c.L != 0 for c in channels):
        raise ValueError("This solver version is restricted to L=0 channels")
    r_nat = r / HBARC_GEV_FM
    r0 = max(1e-7, r_nat[1] * 1e-3)
    r_max = float(r_nat[-1])
    if r0 >= r_max:
        raise ValueError("Radial interval is too short")
    sqrt_mu = np.sqrt(mus)
    mass_weight = 2.0 * sqrt_mu[:, None] * sqrt_mu[None, :]
    eye = np.eye(n)
    initial = np.concatenate(((r0 * eye).reshape(-1), eye.reshape(-1)))

    def interpolate_V(r_value: float) -> np.ndarray:
        r_fm_value = r_value * HBARC_GEV_FM
        return np.asarray(
            [[np.interp(r_fm_value, r, V[:, a, b])
              for b in range(n)] for a in range(n)],
            dtype=float,
        )

    outputs = []
    for s_value in s_grid:
        w = float(np.sqrt(s_value))
        threshold_tolerance = 32.0 * np.finfo(float).eps * np.maximum(np.abs(thresholds), 1.0)
        open_mask = w > thresholds + threshold_tolerance
        if not np.any(open_mask):
            outputs.append(None)
            continue
        k2 = 2.0 * mus * (w - thresholds)

        def rhs(radius: float, y: np.ndarray) -> np.ndarray:
            u = y[: n*n].reshape(n, n)
            up = y[n*n :].reshape(n, n)
            A = np.diag(-k2) + mass_weight * interpolate_V(radius)
            upp = A @ u
            return np.concatenate((up.reshape(-1), upp.reshape(-1)))

        step = float(np.min(np.diff(r_nat)))
        sol = solve_ivp(
            rhs, (r0, r_max), initial, method="DOP853",
            rtol=rtol, atol=atol, max_step=max(step, 1e-4),
        )
        if not sol.success:
            raise RuntimeError(f"Coupled radial integration failed at sqrt(s)={w:.8g}: {sol.message}")
        U = sol.y[: n*n, -1].reshape(n, n)
        Up = sol.y[n*n :, -1].reshape(n, n)
        condition = float(np.linalg.cond(U))
        if not np.isfinite(condition) or condition > 1e14:
            raise np.linalg.LinAlgError(
                f"Fundamental solution is ill-conditioned at sqrt(s)={w:.8g}: cond={condition:.3e}"
            )
        Y = np.linalg.solve(U.T, Up.T).T
        Y = 0.5 * (Y + Y.T)

        open_indices = np.flatnonzero(open_mask)
        closed_indices = np.flatnonzero(~open_mask)
        Yoo = Y[np.ix_(open_indices, open_indices)]
        if closed_indices.size:
            Yoc = Y[np.ix_(open_indices, closed_indices)]
            Yco = Y[np.ix_(closed_indices, open_indices)]
            Ycc = Y[np.ix_(closed_indices, closed_indices)]
            kappas = np.sqrt(-k2[closed_indices])
            closed_log_derivative = np.diag(-kappas)
            Yeff = Yoo + Yoc @ np.linalg.solve(
                closed_log_derivative - Ycc, Yco
            )
        else:
            Yeff = Yoo

        k_open = np.sqrt(k2[open_indices])
        # Unit-flux reference functions.  Their Wronskian is unity in every
        # channel, so a Hermitian coupled potential produces a symmetric K
        # matrix even when the open-channel momenta differ.
        sqrt_k = np.sqrt(k_open)
        j = np.diag(np.sin(k_open * r_max) / sqrt_k)
        nfun = np.diag(-np.cos(k_open * r_max) / sqrt_k)
        jp = np.diag(sqrt_k * np.cos(k_open * r_max))
        np_ = np.diag(sqrt_k * np.sin(k_open * r_max))
        left = Yeff @ nfun - np_
        right = Yeff @ j - jp
        K_raw = np.linalg.solve(left, right)
        K_asym = float(
            np.linalg.norm(K_raw - K_raw.T) / max(np.linalg.norm(K_raw), 1e-14)
        )
        K = 0.5 * (K_raw + K_raw.T)
        S = unitary_s_matrix_from_reactance(K)
        unitary_residual = s_matrix_unitarity_residual(S)
        outputs.append({
            "open_indices": open_indices,
            "K": K,
            "S": S,
            "K_symmetry_residual": K_asym,
            "S_unitarity_residual": unitary_residual,
            "fundamental_condition_number": condition,
        })

    max_n = n
    K_full = np.full((s_grid.size, max_n, max_n), np.nan, dtype=float)
    S_full = np.full((s_grid.size, max_n, max_n), np.nan + 1j*np.nan, dtype=complex)
    open_mask_full = np.zeros((s_grid.size, n), dtype=bool)
    unitary = np.full(s_grid.size, np.nan, dtype=float)
    k_symmetry = np.full(s_grid.size, np.nan, dtype=float)
    for index, item in enumerate(outputs):
        if item is None:
            continue
        ids = item["open_indices"]
        open_mask_full[index, ids] = True
        K_full[index][np.ix_(ids, ids)] = item["K"]
        S_full[index][np.ix_(ids, ids)] = item["S"]
        unitary[index] = item["S_unitarity_residual"]
        k_symmetry[index] = item["K_symmetry_residual"]
    return {
        "s_grid_GeV2": s_grid,
        "channel_labels": [c.label for c in channels],
        "open_channel_mask": open_mask_full,
        "K_matrix_open": K_full,
        "S_matrix_open": S_full,
        "unitarity_residual": unitary,
        "K_symmetry_residual": k_symmetry,
        "potential_symmetry_residual": float(asym),
        "radial_method": "coupled_DOP853_LO_HAL_QCD",
        "energy_domain": "near-threshold nonrelativistic reduction of the lattice-extracted NBS potential",
        "full_nonlocal_HAL_QCD_potential": False,
    }


def load_nbs_block_archive(path: str | Path, expected_channels: tuple[TwoBodyChannel, ...]) -> dict:
    """Load one symmetry-block NBS archive using the documented schema."""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(path)
    with np.load(path, allow_pickle=False) as z:
        required = {
            "r_fm", "cm_energies_GeV",
            "reduced_radial_nbs_wavefunctions", "metadata_json",
        }
        missing = required - set(z.files)
        if missing:
            raise KeyError(f"NBS block archive missing {sorted(missing)}")
        r = np.asarray(z["r_fm"], dtype=float)
        energies = np.asarray(z["cm_energies_GeV"], dtype=float)
        psi = np.asarray(z["reduced_radial_nbs_wavefunctions"], dtype=float)
        meta_raw = np.asarray(z["metadata_json"]).reshape(-1)
        if meta_raw.size != 1:
            raise ValueError("metadata_json must be a scalar JSON string")
        meta = json.loads(str(meta_raw[0]))
    if meta.get("input_kind") != "A31_HALQCD_REDUCED_RADIAL_NBS":
        raise ValueError("NBS archive input_kind must be A31_HALQCD_REDUCED_RADIAL_NBS")
    if meta.get("normalisation_status") != "SINGLE_PARTICLE_RESIDUES_REMOVED":
        raise ValueError("NBS archive must document single-particle residue normalisation")
    required_meta = (
        "lattice_spacing_fm", "spatial_extent_fm", "temporal_extent",
        "operator_basis", "energy_extraction", "source_correlator_sha256",
        "source_reference",
    )
    missing_meta = [key for key in required_meta if key not in meta or meta[key] in (None, "", [], {})]
    if missing_meta:
        raise ValueError(f"NBS archive metadata missing provenance fields: {missing_meta}")
    if float(meta["lattice_spacing_fm"]) <= 0 or float(meta["spatial_extent_fm"]) <= 0:
        raise ValueError("NBS lattice spacing and spatial extent must be positive")
    if int(meta["temporal_extent"]) <= 0:
        raise ValueError("NBS temporal extent must be positive")
    correlator_hash = str(meta["source_correlator_sha256"]).lower()
    if len(correlator_hash) != 64 or any(ch not in "0123456789abcdef" for ch in correlator_hash):
        raise ValueError("source_correlator_sha256 must be a 64-character hexadecimal SHA-256")
    labels = [c.label for c in expected_channels]
    if meta.get("channel_labels") != labels:
        raise ValueError("NBS archive channel_labels do not match the canonical JPC block order")
    return {"r_fm": r, "cm_energies_GeV": energies,
            "reduced_radial_nbs_wavefunctions": psi, "metadata": meta}


def solve_nbs_block_archive(path: str | Path, channels: tuple[TwoBodyChannel, ...],
                            s_grid_GeV2: np.ndarray) -> dict:
    archive = load_nbs_block_archive(path, channels)
    potential, extraction_report = extract_leading_order_hal_qcd_potential(
        archive["r_fm"], archive["cm_energies_GeV"],
        archive["reduced_radial_nbs_wavefunctions"], channels,
    )
    result = solve_coupled_s_wave_block(
        archive["r_fm"], potential, channels, s_grid_GeV2
    )
    result["potential_GeV"] = potential
    result["potential_extraction_report"] = extraction_report
    result["source_path"] = str(path)
    result["source_metadata"] = archive["metadata"]
    return result


def write_basis_manifest(path: str | Path) -> dict:
    manifest = channel_basis_manifest()
    Path(path).write_text(json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")
    return manifest
