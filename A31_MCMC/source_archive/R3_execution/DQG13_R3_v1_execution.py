import os 
import json 
import csv 
import math 
from pathlib import Path 
import numpy as np 
from scipy.integrate import solve_ivp 
from scipy.special import kv 
# ============================================================ 
# 1. GOOGLE DRIVE OUTPUT 
# ============================================================ 
try: 
    from google.colab import drive 
    drive.mount('/content/drive') 
    DRIVE_ROOT = Path('/content/drive/MyDrive') 
except Exception: 
    DRIVE_ROOT = Path(__file__).resolve().parents[1] / 'Outputs' 
OUT = DRIVE_ROOT / 'DQG13_R3_Boltzmann_Production' 
OUT.mkdir(parents=True, exist_ok=True) 
# ============================================================ 
# 2. MODEL AND A31 SPECIES REGISTRY 
# ============================================================ 
MODEL = 'Dark Quantum Gravity 1.3 — R3 A31 six-species kinetic  production' 
CLOSURE = ( 
    'A44 UTDC 3-to-2 network with common kinetic temperature ' 
    'and MB moments' 
) 
BRANCH_ID = 'A31_R2_UTDC_kinetic_equilibrium_R3' 
SPECIES = [
    'G_0++_gs',
    'Gstar_0++_ex1',
    'T_2++_gs',
    'P_0-+_gs',
    'U_2-+_gs',
    'Tstar_2++_ex1'
] 
MASSES_GEV = np.array([ 
    0.500014800, 
    0.810127126, 
    0.707373490, 
    0.795712524, 
    0.927956586, 
    0.954802131 
], dtype=float) 
DEGENERACIES = np.array([ 
    1, 1, 5, 1, 5, 5 
], dtype=float) 
# ============================================================ 
# 3. ACCEPTED A44 UTDC RATE AND BRANCH FRACTIONS 
# ============================================================ 
K32_GEV5 = 2.2669148047e3  # common A44 abundance-consistent reference, 2026-12-19 
BRANCH_FRACTIONS = np.array([ 
    0.297767,   # 3G -> GG 
    0.380706,   # 3G -> GG* 
    0.181516,   # 3G -> GT (D) 
    0.132798,   # 3G -> TT (S) 
    0.005254,   # 3G -> TT (D) 
    0.000208,   # 3G -> TT (G) 
    0.001751    # 3G -> GT* (D) 
], dtype=float) 
# A44 channel endpoints in canonical six-state A31 ordering. 
# States 3 and 4 remain present in the six-state vector. 
CHANNEL_PAIRS = [ 
    (0, 0), 
    (0, 1), 
    (0, 2), 
    (2, 2), 
    (2, 2), 
    (2, 2), 
    (0, 5) 
] 
# Dark-to-visible entropy ratio used by the accepted A44 network. 
DARK_TO_SM_ENTROPY = 1.88358e-8 
# ============================================================ 
# 4. COSMOLOGICAL CONSTANTS 
# ============================================================ 
MPL_GEV = 1.22089e19 
T_GAMMA0_GEV = 2.34865e-13 
GSTAR_S0 = 3.91 
RHO_CRIT0_H2_GEV4 = 8.0992e-47 
# Rev. 9 comparison only. 
# This value is never used to rescale the distribution. 
OMEGA_D_H2_REPORTED = 0.1149967320 
# ============================================================ 
# 5. NUMERICAL SETTINGS 
# ============================================================ 
X_INITIAL = 10.0 
X_FINAL = 150.0 
N_EARLY_EPOCHS = 320 
N_LATE_EPOCHS = 100 
N_Q = 2400 
RTOL = 2.0e-8 
ATOL = 1.0e-10 
MAX_STEP = 0.05 
# ============================================================ 
# 6. STANDARD MODEL g* / g*s INTERPOLATION 
# ============================================================ 
_G_T = np.array([ 
    1e-6, 
    1e-3, 
    1e-2, 
    1e-1, 
    2e-1, 
    5e-1, 
    1.0, 
    5.0, 
    100.0 
]) 
_G_S = np.array([ 
    3.91, 
    10.75, 
    10.75, 
    17.25, 
    30.0, 
    61.75, 
    75.75, 
    86.25, 
    106.75 
]) 
# ============================================================ 
# 7. JSON SERIALIZATION FIX 
# ============================================================ 
def json_safe(value): 
    """ 
    Recursively convert NumPy scalars, arrays, tuples and Path 
    objects into standard Python objects accepted by json.dumps. 
    This specifically fixes NumPy boolean serialization errors. 
    """ 
    if isinstance(value, dict): 
        return { 
            str(k): json_safe(v) 
            for k, v in value.items() 
        } 
    if isinstance(value, (list, tuple)): 
        return [ 
            json_safe(v) 
            for v in value 
        ] 
    if isinstance(value, np.ndarray): 
        return json_safe(value.tolist()) 
    if isinstance(value, np.generic): 
        return json_safe(value.item()) 
    if isinstance(value, Path): 
        return str(value) 
    if value is None or isinstance( 
        value, (str, bool, int, float) 
    ): 
        return value 
    raise TypeError( 
        f'Unsupported report value for JSON: {type(value).__name__}' 
    ) 
# ============================================================ 
# 8. NUMERICAL INTEGRATION HELPER 
# ============================================================ 
def trapz(y, x, axis=-1): 
    if hasattr(np, 'trapezoid'): 
        return np.trapezoid( 
            y, 
            x=x, 
            axis=axis 
        ) 
    return np.trapz( 
        y, 
        x=x, 
        axis=axis 
    ) 
# ============================================================ 
# 9. THERMAL BACKGROUND FUNCTIONS 
# ============================================================ 
def gstar_s(T_sm): 
    T_sm = max( 
        float(T_sm), 
        float(_G_T[0]) 
    ) 
    return float( 
        np.interp( 
            np.log10(T_sm), 
            np.log10(_G_T), 
            _G_S 
        ) 
    ) 
def solve_Tsm_from_entropy(s_sm): 
    if not np.isfinite(s_sm) or s_sm <= 0: 
        raise FloatingPointError( 
            'Visible entropy density became non-positive.' 
        ) 
    T_sm = ( 
        45.0 * s_sm / 
        (2.0 * np.pi**2 * 10.75) 
    )**(1.0 / 3.0) 
    for _ in range(40): 
        gs = gstar_s(T_sm) 
        new_T = ( 
            45.0 * s_sm / 
            (2.0 * np.pi**2 * gs) 
        )**(1.0 / 3.0) 
        if abs(new_T / T_sm - 1.0) < 1e-12: 
            T_sm = new_T 
            break 
        T_sm = new_T 
    return T_sm, gstar_s(T_sm) 
# ============================================================ 
# 10. EXACT MAXWELL-BOLTZMANN EQUILIBRIUM MOMENTS 
# ============================================================ 
def equilibrium_moments(T): 
    if not np.isfinite(T) or T <= 0: 
        raise FloatingPointError( 
            'Dark temperature became non-positive.' 
        ) 
    x = MASSES_GEV / T 
    k0 = kv(0, x) 
    k1 = kv(1, x) 
    k2 = kv(2, x) 
    k3 = kv(3, x) 
    if np.any(~np.isfinite(k2)) or np.any(k2 <= 0): 
        raise FloatingPointError( 
            'Bessel K2 underflow/invalid equilibrium moment.' 
        ) 
    n_eq = ( 
        DEGENERACIES 
        * MASSES_GEV**2 
        * T 
        / (2.0 * np.pi**2) 
        * k2 
    ) 
    ratio = k1 / k2 
    mean_energy = MASSES_GEV * ratio + 3.0 * T 
    k1p = -0.5 * (k0 + k2) 
    k2p = -0.5 * (k1 + k3) 
    ratio_p = ( 
        (k1p * k2 - k1 * k2p) 
        / (k2 * k2) 
    ) 
    heat_capacity = 3.0 - x*x*ratio_p 
    if np.any(n_eq <= 0) or np.any(heat_capacity <= 0): 
        raise FloatingPointError( 
            'Invalid equilibrium density or heat capacity.' 
        ) 
    return n_eq, mean_energy, heat_capacity 
# ============================================================ 
# 11. STOICHIOMETRIC REACTION NETWORK 
# ============================================================ 
STOICH = np.zeros( 
    (6, 7), 
    dtype=float 
) 
for a, (i, j) in enumerate(CHANNEL_PAIRS): 
    STOICH[0, a] -= 3.0 
    STOICH[i, a] += 1.0 
    STOICH[j, a] += 1.0 
K_CHANNELS = K32_GEV5 * BRANCH_FRACTIONS 
# ============================================================ 
# 12. BACKGROUND AND REACTION RATES 
# ============================================================ 
def background_and_rates(y): 
    logn = np.asarray( 
        y[:6], 
        dtype=float 
    ) 
    logT = float(y[6]) 
    T = math.exp(logT) 
    n = np.exp(logn) 
    n_eq, mean_energy, cv = equilibrium_moments(T) 
    logz = logn - np.log(n_eq) 
    # Protect solver probes against numerical overflow. 
    z = np.exp( 
        np.clip( 
            logz, 
            -700.0, 
            700.0 
        ) 
    ) 
    rho = float( 
        np.sum(n * mean_energy) 
    ) 
    pressure = float( 
        np.sum(n) * T 
    ) 
    entropy_dark = float( 
        np.sum( 
            n * ( 
                mean_energy / T 
                + 1.0 
                - logz 
            ) 
        ) 
    ) 
    entropy_sm = ( 
        entropy_dark / 
        DARK_TO_SM_ENTROPY 
    ) 
    T_sm, gs = solve_Tsm_from_entropy( 
        entropy_sm 
    ) 
    H = ( 
        1.66 
        * math.sqrt(gs) 
        * T_sm**2 
        / MPL_GEV 
    ) 
    gamma = np.empty( 
        7, 
        dtype=float 
    ) 
    for a, (i, j) in enumerate(CHANNEL_PAIRS): 
        gamma[a] = ( 
            K_CHANNELS[a] 
            * n_eq[0]**3 
            * ( 
                z[0]**3 
                - z[i] * z[j] 
            ) 
        ) 
    reaction_source = STOICH @ gamma 
    return { 
        'T': T, 
        'n': n, 
        'n_eq': n_eq, 
        'z': z, 
        'logz': logz, 
        'mean_energy': mean_energy, 
        'cv': cv, 
        'rho': rho, 
        'P': pressure, 
        's_dark': entropy_dark, 
        's_sm': entropy_sm, 
        'T_sm': T_sm, 
        'gstar': gs, 
        'H': H, 
        'gamma': gamma, 
        'R': reaction_source 
    } 
# ============================================================ 
# 13. BOLTZMANN DIFFERENTIAL EQUATIONS 
# ============================================================ 
def rhs(ln_a_raw, y): 
    b = background_and_rates(y) 
    n = b['n'] 
    # d n_i / d ln(a) = -3 n_i + R_i/H. 
    dn_dln_a = ( 
        -3.0 * n 
        + b['R'] / b['H'] 
    ) 
    # First law: 
    # d rho / d ln(a) + 3(rho + P) = 0. 
    dT_dln_a = ( 
        -3.0 * (b['rho'] + b['P']) 
        - float( 
            np.dot( 
                b['mean_energy'], 
                dn_dln_a 
            ) 
        ) 
    ) / float( 
        np.dot( 
            n, 
            b['cv'] 
        ) 
    ) 
    return np.r_[ 
        dn_dln_a / n, 
        dT_dln_a / b['T'] 
    ] 
# ============================================================ 
# 14. KINETIC ENDPOINT EVENT 
# ============================================================ 
def endpoint_event(ln_a_raw, y): 
    return ( 
        y[6] 
        - math.log( 
            MASSES_GEV[0] / X_FINAL 
        ) 
    ) 
endpoint_event.terminal = True 
endpoint_event.direction = -1 
# ============================================================ 
# 15. RUN THE SIX-SPECIES NETWORK 
# ============================================================ 
def run_network( 
    rtol=RTOL, 
    atol=ATOL 
): 
    T0 = MASSES_GEV[0] / X_INITIAL 
    n0, _, _ = equilibrium_moments(T0) 
    y0 = np.r_[ 
        np.log(n0), 
        math.log(T0) 
    ] 
    sol = solve_ivp( 
        rhs, 
        (0.0, 14.0), 
        y0, 
        method='BDF', 
        rtol=rtol, 
        atol=atol, 
        max_step=MAX_STEP, 
        dense_output=True, 
        events=endpoint_event 
    ) 
    if not sol.success: 
        raise RuntimeError( 
            'BDF solver failed: ' + str(sol.message) 
        ) 
    if len(sol.t_events[0]) != 1: 
        raise RuntimeError( 
            'BDF solver did not reach x=150 kinetic endpoint.' 
        ) 
    u_end = float( 
        sol.t_events[0][0] 
    ) 
    y_end = sol.sol(u_end) 
    if not np.isclose( 
        math.exp(y_end[6]), 
        MASSES_GEV[0] / X_FINAL, 
        rtol=1e-7, 
        atol=0.0 
    ): 
        raise RuntimeError( 
            'Final dark temperature does not match x=150.' 
        ) 
    return sol, u_end 
# ============================================================ 
# 16. INITIAL PRODUCTION RUN 
# ============================================================ 
print( 
    'Running six-species A31/A44 Boltzmann network...' 
) 
sol, u_end = run_network() 
# ============================================================ 
# 17. EARLY NETWORK HISTORY 
# ============================================================ 
u_early = np.linspace( 
    0.0, 
    u_end, 
    N_EARLY_EPOCHS 
) 
y_early = sol.sol(u_early) 
T_early = np.exp( 
    y_early[6] 
) 
n_early = np.exp( 
    y_early[:6] 
).T 
z_early = np.empty_like( 
    n_early 
) 
H_early = np.empty( 
    N_EARLY_EPOCHS 
) 
s_dark_early = np.empty( 
    N_EARLY_EPOCHS 
) 
s_sm_early = np.empty( 
    N_EARLY_EPOCHS 
) 
Tsm_early = np.empty( 
    N_EARLY_EPOCHS 
) 
gstar_early = np.empty( 
    N_EARLY_EPOCHS 
) 
rho_early = np.empty( 
    N_EARLY_EPOCHS 
) 
rho_i_early = np.empty( 
    (N_EARLY_EPOCHS, 6) 
) 
P_early = np.empty( 
    N_EARLY_EPOCHS 
) 
energy_ledger_residual = np.empty( 
    N_EARLY_EPOCHS 
) 
for k in range(N_EARLY_EPOCHS): 
    yk = y_early[:, k] 
    b = background_and_rates(yk) 
    z_early[k] = b['z'] 
    H_early[k] = b['H'] 
    s_dark_early[k] = b['s_dark'] 
    s_sm_early[k] = b['s_sm'] 
    Tsm_early[k] = b['T_sm'] 
    gstar_early[k] = b['gstar'] 
    rho_early[k] = b['rho'] 
    rho_i_early[k] = ( 
        b['n'] * b['mean_energy'] 
    ) 
    P_early[k] = b['P'] 
    dy = rhs( 
        u_early[k], 
        yk 
    ) 
    dn_du = ( 
        dy[:6] * b['n'] 
    ) 
    dT_du = ( 
        dy[6] * b['T'] 
    ) 
    rho_prime = float( 
        np.dot( 
            b['mean_energy'], 
            dn_du 
        ) 
        + 
        np.dot( 
            b['n'], 
            b['cv'] 
        ) * dT_du 
    ) 
    energy_ledger_residual[k] = ( 
        abs( 
            rho_prime 
            + 3.0 * (b['rho'] + b['P']) 
        ) 
        / 
        ( 
            3.0 * (b['rho'] + b['P']) 
        ) 
    ) 
# ============================================================ 
# 18. SCALE-FACTOR NORMALIZATION 
# ============================================================ 
T_dec = float( 
    T_early[-1] 
) 
n_dec = n_early[-1].copy() 
z_dec = z_early[-1].copy() 
s_sm_dec = float( 
    s_sm_early[-1] 
) 
s_sm_today = ( 
    (2.0 * np.pi**2 / 45.0) 
    * GSTAR_S0 
    * T_GAMMA0_GEV**3 
) 
a_dec = ( 
    s_sm_today / s_sm_dec 
)**(1.0 / 3.0) 
if not (0.0 < a_dec < 1.0): 
    raise RuntimeError( 
        f'Invalid decoupling scale factor a_dec={a_dec}.' 
    ) 
a_early = ( 
    a_dec 
    * np.exp(u_early - u_end) 
) 
# ============================================================ 
# 19. COMOVING MOMENTUM GRID 
# ============================================================ 
thermal_scales = ( 
    a_early[:, None] 
    * np.sqrt( 
        2.0 
        * MASSES_GEV[None, :] 
        * T_early[:, None] 
    ) 
) 
q_max = ( 
    12.0 
    * float( 
        np.max(thermal_scales) 
    ) 
) 
if not np.isfinite(q_max) or q_max <= 0: 
    raise RuntimeError( 
        'Invalid comoving momentum extent.' 
    ) 
q_grid = np.linspace( 
    0.0, 
    q_max, 
    N_Q 
) 
# ============================================================ 
# 20. CONSTRUCT SIX-SPECIES OCCUPATION ARRAYS 
# ============================================================ 
f_early = np.empty( 
    ( 
        N_EARLY_EPOCHS, 
        6, 
        N_Q 
    ), 
    dtype=np.float64 
) 
for k in range(N_EARLY_EPOCHS): 
    a = a_early[k] 
    p = q_grid / a 
    eps = np.sqrt( 
        p[None, :]**2 
        + MASSES_GEV[:, None]**2 
    ) 
    logf = ( 
        np.log(z_early[k])[:, None] 
        - eps / T_early[k] 
    ) 
    f_early[k] = np.exp( 
        np.clip( 
            logf, 
            -745.0, 
            700.0 
        ) 
    ) 
# ============================================================ 
# 21. COLLISIONLESS POST-ENDPOINT EVOLUTION 
# ============================================================ 
a_late = np.geomspace( 
    a_dec, 
    1.0, 
    N_LATE_EPOCHS 
)[1:] 
f_dec = f_early[-1].copy() 
f_late = np.repeat( 
    f_dec[None, :, :], 
    len(a_late), 
    axis=0 
) 
n_late = ( 
    n_dec[None, :] 
    * (a_dec / a_late[:, None])**3 
) 
T_late = ( 
    T_dec 
    * (a_dec / a_late)**2 
) 
# ============================================================ 
# 22. ASSEMBLE FULL ARRAYS 
# ============================================================ 
a_grid = np.concatenate([ 
    a_early, 
    a_late 
]) 
f_grid = np.concatenate([ 
    f_early, 
    f_late 
], axis=0) 
T_D_grid = np.concatenate([ 
    T_early, 
    T_late 
]) 
n_grid = np.concatenate([ 
    n_early, 
    n_late 
], axis=0) 
if f_grid.shape != ( 
    len(a_grid), 
    6, 
    len(q_grid) 
): 
    raise RuntimeError( 
        'f_grid output axes are not (a,species,q).' 
    ) 
if ( 
    not np.all(np.diff(a_grid) > 0) 
    or not np.isclose(a_grid[-1], 1.0) 
): 
    raise RuntimeError( 
        'Scale-factor grid is not strictly increasing to a_today=1.' 
    ) 
if ( 
    not np.all(np.isfinite(f_grid)) 
    or np.any(f_grid < 0) 
): 
    raise RuntimeError( 
        'Occupation array contains non-finite or negative values.' 
    ) 
# ============================================================ 
# 23. RELATIVISTIC STRESS-ENERGY MOMENTS 
# ============================================================ 
rho_grid = np.empty( 
    (len(a_grid), 6), 
    dtype=float 
) 
P_grid = np.empty_like( 
    rho_grid 
) 
n_from_f_grid = np.empty_like( 
    rho_grid 
) 
for k, a in enumerate(a_grid): 
    eps = np.sqrt( 
        q_grid[None, :]**2 
        + (a * MASSES_GEV[:, None])**2 
    ) 
    q2f = ( 
        q_grid[None, :]**2 
        * f_grid[k] 
    ) 
    q4f_over_eps = ( 
        q_grid[None, :]**4 
        / eps 
        * f_grid[k] 
    ) 
    n_from_f_grid[k] = ( 
        DEGENERACIES 
        / (2.0 * np.pi**2 * a**3) 
        * trapz( 
            q2f, 
            q_grid, 
            axis=1 
        ) 
    ) 
    rho_grid[k] = ( 
        DEGENERACIES 
        / (2.0 * np.pi**2 * a**4) 
        * trapz( 
            q2f * eps, 
            q_grid, 
            axis=1 
        ) 
    ) 
    P_grid[k] = ( 
        DEGENERACIES 
        / (6.0 * np.pi**2 * a**4) 
        * trapz( 
            q4f_over_eps, 
            q_grid, 
            axis=1 
        ) 
    ) 
# ============================================================ 
# 24. PRESENT-DAY RELIC ABUNDANCE 
# ============================================================ 
rho_today_i = rho_grid[-1] 
P_today_i = P_grid[-1] 
Omega_i_h2 = ( 
    rho_today_i 
    / RHO_CRIT0_H2_GEV4 
) 
Omega_total_h2 = float( 
    np.sum(Omega_i_h2) 
) 
w_today = float( 
    np.sum(P_today_i) 
    / 
    np.sum(rho_today_i) 
) 
# ============================================================ 
# 25. INDEPENDENT MOMENT RECONSTRUCTION CHECKS 
# ============================================================ 
probe_idx = np.unique( 
    np.linspace( 
        0, 
        N_EARLY_EPOCHS - 1, 
        16 
    ).astype(int) 
) 
number_moment_residuals = [] 
energy_moment_residuals = [] 
for k in probe_idx: 
    rn = ( 
        np.abs( 
            n_from_f_grid[k] - n_early[k] 
        ) 
        / 
        np.maximum( 
            n_early[k], 
            1e-300 
        ) 
    ) 
    re = ( 
        np.abs( 
            rho_grid[k] - rho_i_early[k] 
        ) 
        / 
        np.maximum( 
            rho_i_early[k], 
            1e-300 
        ) 
    ) 
    number_moment_residuals.append( 
        float(np.max(rn)) 
    ) 
    energy_moment_residuals.append( 
        float(np.max(re)) 
    ) 
# ============================================================ 
# 26. MOMENTUM GRID REFINEMENT CHECK 
# ============================================================ 
idx_coarse = np.arange( 
    0, 
    N_Q, 
    2 
) 
if idx_coarse[-1] != N_Q - 1: 
    idx_coarse = np.r_[ 
        idx_coarse, 
        N_Q - 1 
    ] 
rho_today_coarse = [] 
for i in range(6): 
    integ = trapz( 
        q_grid[idx_coarse]**2 
        * np.sqrt( 
            q_grid[idx_coarse]**2 
            + MASSES_GEV[i]**2 
        ) 
        * f_grid[-1, i, idx_coarse], 
        q_grid[idx_coarse] 
    ) 
    rho_today_coarse.append( 
        DEGENERACIES[i] 
        / (2.0 * np.pi**2) 
        * integ 
    ) 
Omega_coarse = float( 
    np.sum(rho_today_coarse) 
    / RHO_CRIT0_H2_GEV4 
) 
q_refinement_residual = ( 
    abs( 
        Omega_coarse - Omega_total_h2 
    ) 
    / 
    max( 
        abs(Omega_total_h2), 
        1e-300 
    ) 
) 
# ============================================================ 
# 27. DETAILED-BALANCE CHECK 
# ============================================================ 
T_test = MASSES_GEV[0] / 20.0 
neq_test, _, _ = equilibrium_moments( 
    T_test 
) 
logn_eq_test = np.log( 
    neq_test 
) 
y_eq_test = np.r_[ 
    logn_eq_test, 
    math.log(T_test) 
] 
b_eq_test = background_and_rates( 
    y_eq_test 
) 
detailed_balance_residual = float( 
    np.max( 
        np.abs( 
            b_eq_test['gamma'] 
        ) 
    ) 
    / 
    max( 
        K32_GEV5 * neq_test[0]**3, 
        1e-300 
    ) 
) 
# ============================================================ 
# 28. INDEPENDENT BDF TOLERANCE CONVERGENCE 
# ============================================================ 
sol_tight, u_end_tight = run_network( 
    rtol=5e-9, 
    atol=2e-11 
) 
y_end_tight = sol_tight.sol( 
    u_end_tight 
) 
b_end_tight = background_and_rates( 
    y_end_tight 
) 
yield_coarse = ( 
    np.exp( 
        sol.sol(u_end)[:6] 
    ) 
) 
yield_tight = np.exp( 
    y_end_tight[:6] 
) 
Y_coarse = ( 
    yield_coarse / s_sm_dec 
) 
Y_tight = ( 
    yield_tight / b_end_tight['s_sm'] 
) 
bdf_radau_style_rel = float( 
    np.max( 
        np.abs( 
            Y_coarse - Y_tight 
        ) 
        / 
        np.maximum( 
            np.abs(Y_tight), 
            1e-300 
        ) 
    ) 
) 
# ============================================================ 
# 29. ACCEPTANCE CHECKS 
# ============================================================ 
checks = { 
    'A31_six_species_registry': 
        len(SPECIES) == 6, 
    'A44_seven_branch_fractions_sum_to_one': 
        abs( 
            float(np.sum(BRANCH_FRACTIONS)) - 1.0 
        ) < 2e-7, 
    'BDF_network_reached_x_150': 
        bool( 
            sol.success 
            and len(sol.t_events[0]) == 1 
        ), 
    'detailed_balance_at_unit_fugacity': 
        detailed_balance_residual < 1e-10, 
    'positive_finite_occupation_array': 
        bool( 
            np.all(np.isfinite(f_grid)) 
            and np.all(f_grid >= 0) 
        ), 
    'a_today_normalization': 
        bool( 
            np.isclose( 
                a_grid[-1], 
                1.0, 
                rtol=0, 
                atol=1e-12 
            ) 
        ), 
    'momentum_number_reconstruction': 
        max(number_moment_residuals) < 5e-3, 
    'momentum_energy_reconstruction': 
        max(energy_moment_residuals) < 5e-3, 
    'momentum_grid_refinement': 
        q_refinement_residual < 5e-3, 
    'BDF_tolerance_convergence': 
        bdf_radau_style_rel < 2e-5, 
    'energy_ledger_conservation': 
        float( 
            np.max(energy_ledger_residual) 
        ) < 1e-10 
} 
# ============================================================ 
# 30. METADATA 
# ============================================================ 
metadata = { 
    'model': MODEL, 
    'branch_id': BRANCH_ID, 
    'source_status': 
        'A44_UTDC_species_resolved_chemical_Boltzmann_evolution', 
    'species_labels': SPECIES, 
    'masses_GeV': 
        MASSES_GEV.tolist(), 
    'degeneracies': 
        DEGENERACIES.astype(int).tolist(), 
    'f_semantics': 
        'occupation_per_internal_state', 
    'scale_factor_convention': 
        'a_today=1', 
    'q_unit': 
        'GeV', 
    'f_axis_order': 
        'a,species,q', 
    'collision_model': 
        CLOSURE, 
    'K32_GeV_minus5': 
        K32_GEV5, 
    'branch_fractions': 
        BRANCH_FRACTIONS.tolist(), 
    'channel_pairs_zero_based': 
        CHANNEL_PAIRS, 
    'dark_to_SM_entropy_ratio': 
        DARK_TO_SM_ENTROPY, 
    'initial_x': 
        X_INITIAL, 
    'kinetic_endpoint_x': 
        X_FINAL, 
    'post_endpoint_treatment': 
        'collisionless_freeze_in_comoving_q', 
    'abundance_rescaling_applied': 
        False, 
    'R0_R1_R2_R4_R5_reopened': 
        False, 
    'scope_note': ( 
        'This is the R2 A44 operational kinetic-equilibrium closure ' 
        'carried into R3. It produces six numerical occupation arrays ' 
        'and exact relativistic moments. It is not mislabeled as a ' 
        'separately derived nonthermal CTP source-fed spectrum.' 
    ) 
} 
# ============================================================ 
# 31. SAVE NATIVE NUMERICAL DATA 
# ============================================================ 
npz_path = ( 
    OUT / 
    'DQG13_R3_A31_six_species_f_q_a.npz' 
) 
np.savez_compressed( 
    npz_path, 
    a_grid=a_grid, 
    q_grid_GeV=q_grid, 
    f_grid=f_grid, 
    n_grid_GeV3=n_grid, 
    n_from_f_grid_GeV3=n_from_f_grid, 
    T_D_grid_GeV=T_D_grid, 
    rho_grid_GeV4=rho_grid, 
    P_grid_GeV4=P_grid, 
    Omega_i_h2_today=Omega_i_h2, 
    metadata_json=np.array( 
        json.dumps( 
            json_safe(metadata), 
            allow_nan=False 
        ) 
    ) 
) 
# ============================================================ 
# 32. SPECIES-RESOLVED ABUNDANCE CSV 
# ============================================================ 
with ( 
    OUT / 
    'DQG13_R3_species_relic_budget.csv' 
).open( 
    'w', 
    newline='', 
    encoding='utf-8' 
) as f: 
    writer = csv.DictWriter( 
        f, 
        fieldnames=[ 
            'species', 
            'mass_GeV', 
            'degeneracy', 
            'Omega_i_h2', 
            'fraction_of_total' 
        ] 
    ) 
    writer.writeheader() 
    for i in range(6): 
        writer.writerow({ 
            'species': 
                SPECIES[i], 
            'mass_GeV': 
                float(MASSES_GEV[i]), 
            'degeneracy': 
                int(DEGENERACIES[i]), 
            'Omega_i_h2': 
                float(Omega_i_h2[i]), 
            'fraction_of_total': 
                float( 
                    Omega_i_h2[i] / 
                    Omega_total_h2 
                ) 
        }) 
# ============================================================ 
# 33. SOLVER HISTORY CSV 
# ============================================================ 
with ( 
    OUT / 
    'DQG13_R3_chemical_history.csv' 
).open( 
    'w', 
    newline='', 
    encoding='utf-8' 
) as f: 
    fields = [ 
        'a', 
        'x', 
        'T_D_GeV', 
        'T_SM_GeV', 
        'H_GeV', 
        's_dark_GeV3', 
        's_SM_GeV3' 
    ] 
    fields += [ 
        f'n_{s}_GeV3' 
        for s in SPECIES 
    ] 
    fields += [ 
        f'z_{s}' 
        for s in SPECIES 
    ] 
    writer = csv.DictWriter( 
        f, 
        fieldnames=fields 
    ) 
    writer.writeheader() 
    for k in range(N_EARLY_EPOCHS): 
        row = { 
            'a': 
                float(a_early[k]), 
            'x': 
                float( 
                    MASSES_GEV[0] / 
                    T_early[k] 
                ), 
            'T_D_GeV': 
                float(T_early[k]), 
            'T_SM_GeV': 
                float(Tsm_early[k]), 
            'H_GeV': 
                float(H_early[k]), 
            's_dark_GeV3': 
                float(s_dark_early[k]), 
            's_SM_GeV3': 
                float(s_sm_early[k]) 
        } 
        for i, s in enumerate(SPECIES): 
            row[f'n_{s}_GeV3'] = float( 
                n_early[k, i] 
            ) 
            row[f'z_{s}'] = float( 
                z_early[k, i] 
            ) 
        writer.writerow(row) 
# ============================================================ 
# 34. BUILD PRODUCTION REPORT 
# ============================================================ 
report = { 
    'model': 
        MODEL, 
    'branch_id': 
        BRANCH_ID, 
    'closure': 
        CLOSURE, 
    'decision': 
        'R3_SIX_SPECIES_KINETIC_CLOSURE_ARRAYS_CONSTRUCTED', 
    'array_file': 
        str(npz_path), 
    'array_shape': 
        list(f_grid.shape), 
    'a_grid': { 
        'first': 
            float(a_grid[0]), 
        'last': 
            float(a_grid[-1]), 
        'count': 
            int(len(a_grid)) 
    }, 
    'q_grid_GeV': { 
        'min': 
            float(q_grid[0]), 
        'max': 
            float(q_grid[-1]), 
        'count': 
            int(len(q_grid)) 
    }, 
    'K32_GeV_minus5': 
        K32_GEV5, 
    'branch_fractions': 
        BRANCH_FRACTIONS.tolist(), 
    'Omega_i_h2': 
        Omega_i_h2.tolist(), 
    'Omega_D_h2_from_constructed_f': 
        Omega_total_h2, 
    'Rev9_source_fed_Omega_D_h2_comparison': 
        OMEGA_D_H2_REPORTED, 
    'relative_difference_from_Rev9_source_fed_value': 
        abs( 
            Omega_total_h2 - OMEGA_D_H2_REPORTED 
        ) / OMEGA_D_H2_REPORTED, 
    'w_D_today': 
        w_today, 
    'momentum_number_max_relative_residual': 
        max(number_moment_residuals), 
    'momentum_energy_max_relative_residual': 
        max(energy_moment_residuals), 
    'momentum_refinement_relative_residual': 
        q_refinement_residual, 
    'BDF_tolerance_relative_difference': 
        bdf_radau_style_rel, 
    'energy_ledger_max_relative_residual': 
        float( 
            np.max(energy_ledger_residual) 
        ), 
    'detailed_balance_residual': 
        detailed_balance_residual, 
    'checks': 
        checks, 
    'checks_passed': 
        int( 
            sum( 
                bool(v) 
                for v in checks.values() 
            ) 
        ), 
    'checks_total': 
        len(checks), 
    'metadata': 
        metadata 
} 
# ============================================================ 
# 35. WRITE JSON REPORT — FIXED SERIALIZATION 
# ============================================================ 
report_path = ( 
    OUT / 
    'DQG13_R3_Boltzmann_production_report.json' 
) 
report_path.write_text( 
    json.dumps( 
        json_safe(report), 
        indent=2, 
        allow_nan=False 
    ), 
    encoding='utf-8' 
) 
# ============================================================ 
# 36. WRITE HUMAN-READABLE TEXT REPORT 
# ============================================================ 
summary_path = ( 
    OUT / 
    'DQG13_R3_Boltzmann_production_report.txt' 
) 
summary_path.write_text( 
    MODEL + '\n' 
    + f'Closure: {CLOSURE}\n' 
    + f'f_grid shape (a,species,q): {f_grid.shape}\n' 
    + f'a_today: {a_grid[-1]:.12g}\n' 
    + f'Omega_D h^2 from f_grid: {Omega_total_h2:.12g}\n' 
    + ( 
        'Rev.9 source-fed comparison: ' 
        f'{OMEGA_D_H2_REPORTED:.12g}\n' 
    ) 
    + f'w_D(today): {w_today:.12g}\n' 
    + ( 
        'Max number-moment residual: ' 
        f'{max(number_moment_residuals):.6e}\n' 
    ) 
    + ( 
        'Max energy-moment residual: ' 
        f'{max(energy_moment_residuals):.6e}\n' 
    ) 
    + ( 
        'Momentum refinement residual: ' 
        f'{q_refinement_residual:.6e}\n' 
    ) 
    + ( 
        'BDF tolerance difference: ' 
        f'{bdf_radau_style_rel:.6e}\n' 
    ) 
    + ( 
        'Energy ledger residual: ' 
        f'{np.max(energy_ledger_residual):.6e}\n' 
    ) 
    + ( 
        f'Checks: ' 
        f'{sum(bool(v) for v in checks.values())}' 
        f'/{len(checks)}\n' 
    ) 
    + 'Abundance was not rescaled.\n', 
    encoding='utf-8' 
) 
# ============================================================ 
# 37. FINAL OUTPUT 
# ============================================================ 
print( 
    '\nDQG 1.3 R3 SIX-SPECIES BOLTZMANN RUN COMPLETE' 
) 
final_output = { 
    'decision': 
        report['decision'], 
    'checks_passed': 
        report['checks_passed'], 
    'checks_total': 
        report['checks_total'], 
    'failed_checks': [ 
        k 
        for k, v in checks.items() 
        if not v 
    ], 
    'f_grid_shape': 
        list(f_grid.shape), 
    'Omega_D_h2_from_f': 
        Omega_total_h2, 
    'Rev9_source_fed_target': 
        OMEGA_D_H2_REPORTED, 
    'relative_difference_from_target': 
        report[ 
            'relative_difference_from_Rev9_source_fed_value' 
        ], 
    'w_D_today': 
        w_today, 
    'npz': 
        str(npz_path), 
    'report': 
        str(report_path), 
    'output_folder': 
        str(OUT) 
} 
print( 
    json.dumps( 
        json_safe(final_output), 
        indent=2, 
        allow_nan=False 
    ) 
) 
if not all(checks.values()): 
    print( 
        '\nWARNING: Inspect failed numerical checks ' 
        'before treating this closure as accepted.' 
    ) 
else: 
    print( 
        '\nAll numerical construction and conservation checks passed.' 
    ) 
print( 
    'No abundance rescaling was performed; ' 
    'no R0/R1/R2/R4/R5 calculation was modified.' 
) 