import json 
import csv 
import math 
from pathlib import Path 
import numpy as np 
from scipy.integrate import solve_ivp, simpson, cumulative_trapezoid 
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
OUT = DRIVE_ROOT / 'DQG13_R3_IndependentEntropy_v2' 
OUT.mkdir(parents=True, exist_ok=True) 
# ============================================================ 
# 2. LOCKED A31 SPECIES REGISTRY 
# ============================================================ 
MODEL = 'Dark Quantum Gravity 1.3 — R3 independent-entropy production' 
BRANCH_ID = 'A31_R2_UTDC_kinetic_equilibrium_R3_v2' 
CLOSURE = ( 
    'A44 UTDC 3-to-2 species network; ' 
    'common kinetic temperature; MB moments' 
) 
SPECIES = [
    'G_0++_gs',
    'Gstar_0++_ex1',
    'T_2++_gs',
    'P_0-+_gs',
    'U_2-+_gs',
    'Tstar_2++_ex1'
] 
MASS = np.array([ 
    0.500014800, 
    0.810127126, 
    0.707373490, 
    0.795712524, 
    0.927956586, 
    0.954802131 
], dtype=float) 
GDEG = np.array([ 
    1, 1, 5, 1, 5, 5 
], dtype=float) 
# ============================================================ 
# 3. ACCEPTED A44 UTDC NETWORK 
# ============================================================ 
K32 = 2.2669148047e3  # GeV^-5; common A44 reference solution, 2026-12-19 
BRANCH = np.array([ 
    0.297767,   # 3G -> GG 
    0.380706,   # 3G -> GG* 
    0.181516,   # 3G -> GT (D) 
    0.132798,   # 3G -> TT (S) 
    0.005254,   # 3G -> TT (D) 
    0.000208,   # 3G -> TT (G) 
    0.001751    # 3G -> GT* (D) 
], dtype=float) 
CHANNELS = [ 
    (0, 0), 
    (0, 1), 
    (0, 2), 
    (2, 2), 
    (2, 2), 
    (2, 2), 
    (0, 5) 
] 
KCH = K32 * BRANCH 
XI_DSM = 1.88358e-8 
# ============================================================ 
# 4. COMPARISON VALUES — NOT NORMALIZATION INPUTS 
# ============================================================ 
OMEGA_REV9 = 0.1149967320 
OMEGA_PREVIOUS_R3 = 0.10796111349595104 
# ============================================================ 
# 5. PHYSICAL CONSTANTS AND NUMERICAL SETTINGS 
# ============================================================ 
MPL_GEV = 1.22089e19 
T_CMB0_GEV = 2.34865e-13 
RHO_CRIT0_H2 = 8.0992e-47  # GeV^4 
X0 = 10.0 
XEND = 150.0 
N_EARLY = 360 
N_LATE = 100 
# Odd number of nodes for composite Simpson integration. 
NQ = 2401 
RTOL = 2e-8 
ATOL = 1e-10 
MAX_STEP = 0.05 
# ============================================================ 
# 6. APPROXIMATE SM THERMODYNAMIC TABLE 
# ============================================================ 
# g*_s and g*_rho are kept separate. 
# This is an approximate thermodynamic table, not a replacement 
# for a precision PRIMAT or lattice-matched equation of state. 
T_TAB = np.array([ 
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
GS_TAB = np.array([ 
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
GR_TAB = np.array([ 
    3.36, 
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
# 7. SAFE JSON SERIALIZATION 
# ============================================================ 
def json_safe(x): 
    if isinstance(x, dict): 
        return { 
            str(k): json_safe(v) 
            for k, v in x.items() 
        } 
    if isinstance(x, (list, tuple)): 
        return [ 
            json_safe(v) 
            for v in x 
        ] 
    if isinstance(x, np.ndarray): 
        return json_safe(x.tolist()) 
    if isinstance(x, np.generic): 
        return json_safe(x.item()) 
    if isinstance(x, Path): 
        return str(x) 
    if x is None or isinstance( 
        x, (str, bool, int, float) 
    ): 
        return x 
    raise TypeError( 
        f'Cannot JSON-serialize {type(x).__name__}' 
    ) 
# ============================================================ 
# 8. VISIBLE-SECTOR THERMODYNAMICS 
# ============================================================ 
def interp_g(T, table): 
    T = max( 
        float(T), 
        float(T_TAB[0]) 
    ) 
    return float( 
        np.interp( 
            np.log10(T), 
            np.log10(T_TAB), 
            table 
        ) 
    ) 
def sm_entropy(T): 
    gs = interp_g(T, GS_TAB) 
    return ( 
        2.0 * np.pi**2 / 45.0 
    ) * gs * T**3 
def sm_rho(T): 
    gr = interp_g(T, GR_TAB) 
    return ( 
        np.pi**2 / 30.0 
    ) * gr * T**4 
def invert_sm_entropy(s): 
    if not np.isfinite(s) or s <= 0: 
        raise FloatingPointError( 
            'SM entropy density must be positive and finite.' 
        ) 
    T = ( 
        45.0 * s / 
        (2.0 * np.pi**2 * 10.75) 
    )**(1.0 / 3.0) 
    for _ in range(60): 
        gs = interp_g(T, GS_TAB) 
        Tnew = ( 
            45.0 * s / 
            (2.0 * np.pi**2 * gs) 
        )**(1.0 / 3.0) 
        if abs(Tnew / T - 1.0) < 2e-13: 
            T = Tnew 
            break 
        T = Tnew 
    return T 
# ============================================================ 
# 9. EXACT MB EQUILIBRIUM MOMENTS 
# ============================================================ 
def thermal_moments(T): 
    if not np.isfinite(T) or T <= 0: 
        raise FloatingPointError( 
            'Dark temperature is non-positive.' 
        ) 
    x = MASS / T 
    k0 = kv(0, x) 
    k1 = kv(1, x) 
    k2 = kv(2, x) 
    k3 = kv(3, x) 
    if np.any(~np.isfinite(k2)) or np.any(k2 <= 0): 
        raise FloatingPointError( 
            'Invalid K2 in equilibrium moments.' 
        ) 
    neq = ( 
        GDEG 
        * MASS**2 
        * T 
        * k2 
        / (2.0 * np.pi**2) 
    ) 
    ratio = k1 / k2 
    ebar = MASS * ratio + 3.0 * T 
    k1p = -0.5 * (k0 + k2) 
    k2p = -0.5 * (k1 + k3) 
    ratio_p = ( 
        k1p * k2 - k1 * k2p 
    ) / k2**2 
    cv = 3.0 - x*x*ratio_p 
    if np.any(neq <= 0) or np.any(cv <= 0): 
        raise FloatingPointError( 
            'Invalid equilibrium density or heat capacity.' 
        ) 
    return neq, ebar, cv 
# ============================================================ 
# 10. STOICHIOMETRIC MATRIX 
# ============================================================ 
STOICH = np.zeros( 
    (6, 7), 
    dtype=float 
) 
for a, (i, j) in enumerate(CHANNELS): 
    STOICH[0, a] -= 3.0 
    STOICH[i, a] += 1.0 
    STOICH[j, a] += 1.0 
# ============================================================ 
# 11. INITIAL ENTROPY NORMALIZATION 
# ============================================================ 
T_D0 = MASS[0] / X0 
N0, EB0, CV0 = thermal_moments(T_D0) 
# Initially z_i = 1. 
# Classical MB entropy: 
# s_D = sum_i n_i(E_i/T + 1). 
S_D0 = float( 
    np.sum( 
        N0 * (EB0 / T_D0 + 1.0) 
    ) 
) 
# The A44 entropy ratio sets the initial condition only. 
S_SM0 = S_D0 / XI_DSM 
T_SM0 = invert_sm_entropy(S_SM0) 
S_SM_TODAY = sm_entropy(T_CMB0_GEV) 
A_INITIAL = ( 
    S_SM_TODAY / S_SM0 
)**(1.0 / 3.0) 
if not (0.0 < A_INITIAL < 1.0): 
    raise RuntimeError( 
        f'Invalid initial scale factor {A_INITIAL}' 
    ) 
# ============================================================ 
# 12. BACKGROUND, RATES AND ENTROPY PRODUCTION 
# ============================================================ 
def background(u, y): 
    logn = np.asarray( 
        y[:6], 
        dtype=float 
    ) 
    T = math.exp( 
        float(y[6]) 
    ) 
    n = np.exp(logn) 
    neq, ebar, cv = thermal_moments(T) 
    logz = logn - np.log(neq) 
    zf = np.exp( 
        np.clip( 
            logz, 
            -700.0, 
            700.0 
        ) 
    ) 
    rhoD = float( 
        np.sum(n * ebar) 
    ) 
    PD = float( 
        np.sum(n) * T 
    ) 
    sD = float( 
        np.sum( 
            n * ( 
                ebar / T 
                + 1.0 
                - logz 
            ) 
        ) 
    ) 
    # Visible comoving entropy is independently conserved: 
    # s_SM(a) * a^3 = constant. 
    sSM = ( 
        S_SM0 
        * math.exp(-3.0 * float(u)) 
    ) 
    TSM = invert_sm_entropy(sSM) 
    rhoSM = sm_rho(TSM) 
    # Friedmann background includes SM radiation and dark energy  density. 
    H = math.sqrt( 
        (8.0 * math.pi / (3.0 * MPL_GEV**2)) 
        * (rhoSM + rhoD) 
    ) 
    gammas = np.empty( 
        7, 
        dtype=float 
    ) 
    affinities = np.empty( 
        7, 
        dtype=float 
    ) 
    for a, (i, j) in enumerate(CHANNELS): 
        lf = 3.0 * logz[0] 
        lr = logz[i] + logz[j] 
        affinities[a] = lf - lr 
        forward = math.exp( 
            float(np.clip(lf, -700.0, 700.0)) 
        ) 
        reverse = math.exp( 
            float(np.clip(lr, -700.0, 700.0)) 
        ) 
        gammas[a] = ( 
            KCH[a] 
            * neq[0]**3 
            * (forward - reverse) 
        ) 
    R = STOICH @ gammas 
    # H-theorem: 
    # sigma = sum_a Gamma_a * affinity_a >= 0. 
    sigma = float( 
        np.sum(gammas * affinities) 
    ) 
    return { 
        'T': T, 
        'n': n, 
        'neq': neq, 
        'ebar': ebar, 
        'cv': cv, 
        'logz': logz, 
        'z': zf, 
        'rhoD': rhoD, 
        'PD': PD, 
        'sD': sD, 
        'sSM': sSM, 
        'TSM': TSM, 
        'rhoSM': rhoSM, 
        'H': H, 
        'gamma': gammas, 
        'affinity': affinities, 
        'R': R, 
        'sigma': sigma 
    } 
# ============================================================ 
# 13. BOLTZMANN DIFFERENTIAL EQUATIONS 
# ============================================================ 
def rhs(u, y): 
    b = background(u, y) 
    dn_du = ( 
        -3.0 * b['n'] 
        + b['R'] / b['H'] 
    ) 
    dT_du = ( 
        -3.0 * (b['rhoD'] + b['PD']) 
        - float( 
            np.dot( 
                b['ebar'], 
                dn_du 
            ) 
        ) 
    ) / float( 
        np.dot( 
            b['n'], 
            b['cv'] 
        ) 
    ) 
    return np.r_[ 
        dn_du / b['n'], 
        dT_du / b['T'] 
    ] 
# ============================================================ 
# 14. KINETIC ENDPOINT 
# ============================================================ 
def endpoint(u, y): 
    return ( 
        y[6] 
        - math.log( 
            MASS[0] / XEND 
        ) 
    ) 
endpoint.terminal = True 
endpoint.direction = -1 
# ============================================================ 
# 15. NETWORK RUNNER 
# ============================================================ 
def run_network( 
    rtol=RTOL, 
    atol=ATOL 
): 
    y0 = np.r_[ 
        np.log(N0), 
        math.log(T_D0) 
    ] 
    sol = solve_ivp( 
        rhs, 
        (0.0, 30.0), 
        y0, 
        method='BDF', 
        rtol=rtol, 
        atol=atol, 
        max_step=MAX_STEP, 
        dense_output=True, 
        events=endpoint 
    ) 
    if not sol.success: 
        raise RuntimeError( 
            'BDF failed: ' + str(sol.message) 
        ) 
    if len(sol.t_events[0]) != 1: 
        raise RuntimeError( 
            'BDF did not reach x=150 endpoint.' 
        ) 
    uend = float( 
        sol.t_events[0][0] 
    ) 
    return sol, uend 
# ============================================================ 
# 16. RUN THE CHEMICAL NETWORK 
# ============================================================ 
print( 
    'Running R3 v2: independently conserved visible entropy + A44  chemical network...' 
) 
sol, uend = run_network() 
u_early = np.linspace( 
    0.0, 
    uend, 
    N_EARLY 
) 
y_early = sol.sol(u_early) 
T_early = np.exp( 
    y_early[6] 
) 
n_early = np.exp( 
    y_early[:6] 
).T 
# ============================================================ 
# 17. BACKGROUND HISTORIES 
# ============================================================ 
a_early = ( 
    A_INITIAL 
    * np.exp(u_early) 
) 
H_early = np.empty(N_EARLY) 
sD_early = np.empty(N_EARLY) 
sSM_early = np.empty(N_EARLY) 
TSM_early = np.empty(N_EARLY) 
rhoD_early = np.empty(N_EARLY) 
PD_early = np.empty(N_EARLY) 
sigma_early = np.empty(N_EARLY) 
z_early = np.empty( 
    (N_EARLY, 6) 
) 
gamma_early = np.empty( 
    (N_EARLY, 7) 
) 
affinity_early = np.empty( 
    (N_EARLY, 7) 
) 
for k, u in enumerate(u_early): 
    b = background( 
        u, 
        y_early[:, k] 
    ) 
    H_early[k] = b['H'] 
    sD_early[k] = b['sD'] 
    sSM_early[k] = b['sSM'] 
    TSM_early[k] = b['TSM'] 
    rhoD_early[k] = b['rhoD'] 
    PD_early[k] = b['PD'] 
    sigma_early[k] = b['sigma'] 
    z_early[k] = b['z'] 
    gamma_early[k] = b['gamma'] 
    affinity_early[k] = b['affinity'] 
# ============================================================ 
# 18. INDEPENDENT ENERGY CONSERVATION TEST 
# ============================================================ 
# This uses a finite-difference derivative of the sampled rho(u), 
# rather than substituting the analytic RHS temperature derivative. 
rho_prime_fd = np.gradient( 
    rhoD_early, 
    u_early, 
    edge_order=2 
) 
energy_resid = ( 
    np.abs( 
        rho_prime_fd 
        + 3.0 * (rhoD_early + PD_early) 
    ) 
    / 
    np.maximum( 
        3.0 * (rhoD_early + PD_early), 
        1e-300 
    ) 
) 
energy_resid_interior = energy_resid[2:-2] 
# ============================================================ 
# 19. INTEGRATED H-THEOREM ENTROPY LEDGER 
# ============================================================ 
# d(a_rel^3 s_D)/du = a_rel^3 * sigma/H 
# with a_rel = exp(u). 
Scom_analytic = ( 
    np.exp(3.0 * u_early) 
    * sD_early 
) 
Scom_source = ( 
    Scom_analytic[0] 
    + cumulative_trapezoid( 
        np.exp(3.0 * u_early) 
        * sigma_early 
        / H_early, 
        u_early, 
        initial=0.0 
    ) 
) 
entropy_ledger_resid = ( 
    np.abs( 
        Scom_analytic - Scom_source 
    ) 
    / 
    np.maximum( 
        np.abs(Scom_analytic), 
        1e-300 
    ) 
) 
# ============================================================ 
# 20. COMOVING MOMENTUM GRID 
# ============================================================ 
thermal_q_scales = ( 
    a_early[:, None] 
    * np.sqrt( 
        2.0 
        * MASS[None, :] 
        * T_early[:, None] 
    ) 
) 
qmax = ( 
    14.0 
    * float( 
        np.max(thermal_q_scales) 
    ) 
) 
if not np.isfinite(qmax) or qmax <= 0: 
    raise RuntimeError( 
        'Invalid q-grid upper limit.' 
    ) 
q = np.linspace( 
    0.0, 
    qmax, 
    NQ 
) 
# ============================================================ 
# 21. CONSTRUCT SIX-SPECIES f_i(q,a) 
# ============================================================ 
f_early = np.empty( 
    ( 
        N_EARLY, 
        6, 
        NQ 
    ), 
    dtype=np.float64 
) 
for k in range(N_EARLY): 
    p = q / a_early[k] 
    E = np.sqrt( 
        p[None, :]**2 
        + MASS[:, None]**2 
    ) 
    logf = ( 
        np.log(z_early[k])[:, None] 
        - E / T_early[k] 
    ) 
    f_early[k] = np.exp( 
        np.clip( 
            logf, 
            -745.0, 
            100.0 
        ) 
    ) 
# ============================================================ 
# 22. COLLISIONLESS POST-ENDPOINT EVOLUTION 
# ============================================================ 
a_dec = float( 
    a_early[-1] 
) 
T_dec = float( 
    T_early[-1] 
) 
a_late = np.geomspace( 
    a_dec, 
    1.0, 
    N_LATE 
)[1:] 
f_dec = f_early[-1].copy() 
f_late = np.repeat( 
    f_dec[None, :, :], 
    len(a_late), 
    axis=0 
) 
T_late = ( 
    T_dec 
    * (a_dec / a_late)**2 
) 
n_late = ( 
    n_early[-1][None, :] 
    * (a_dec / a_late[:, None])**3 
) 
# ============================================================ 
# 23. ASSEMBLE FULL DISTRIBUTION 
# ============================================================ 
a_grid = np.r_[ 
    a_early, 
    a_late 
] 
T_grid = np.r_[ 
    T_early, 
    T_late 
] 
n_grid_number = np.vstack([ 
    n_early, 
    n_late 
]) 
f_grid = np.concatenate([ 
    f_early, 
    f_late 
], axis=0) 
if f_grid.shape != ( 
    len(a_grid), 
    6, 
    NQ 
): 
    raise RuntimeError( 
        'Unexpected f_grid shape.' 
    ) 
if ( 
    np.any(~np.isfinite(f_grid)) 
    or np.any(f_grid < 0) 
): 
    raise RuntimeError( 
        'Non-finite or negative occupation values.' 
    ) 
if ( 
    not np.all(np.diff(a_grid) > 0) 
    or not np.isclose( 
        a_grid[-1], 
        1.0, 
        atol=1e-12, 
        rtol=0 
    ) 
): 
    raise RuntimeError( 
        'Scale-factor grid is not strictly increasing to a=1.' 
    ) 
# ============================================================ 
# 24. DIRECT PHASE-SPACE MOMENTS 
# ============================================================ 
rho_f = np.empty( 
    (len(a_grid), 6) 
) 
P_f = np.empty_like( 
    rho_f 
) 
n_f = np.empty_like( 
    rho_f 
) 
s_f = np.empty( 
    len(a_grid) 
) 
for k, a in enumerate(a_grid): 
    eps = np.sqrt( 
        q[None, :]**2 
        + (a * MASS[:, None])**2 
    ) 
    q2f = ( 
        q[None, :]**2 
        * f_grid[k] 
    ) 
    q4f = ( 
        q[None, :]**4 
        * f_grid[k] 
        / eps 
    ) 
    n_f[k] = ( 
        GDEG 
        / (2.0 * np.pi**2 * a**3) 
        * simpson( 
            q2f, 
            x=q, 
            axis=1 
        ) 
    ) 
    rho_f[k] = ( 
        GDEG 
        / (2.0 * np.pi**2 * a**4) 
        * simpson( 
            q2f * eps, 
            x=q, 
            axis=1 
        ) 
    ) 
    P_f[k] = ( 
        GDEG 
        / (6.0 * np.pi**2 * a**4) 
        * simpson( 
            q4f, 
            x=q, 
            axis=1 
        ) 
    ) 
    # Classical phase-space entropy integrand: 
    # f * (1 - ln f). 
    ff = f_grid[k] 
    entropy_integrand = np.zeros_like(ff) 
    mask = ff > 0 
    entropy_integrand[mask] = ( 
        ff[mask] 
        * (1.0 - np.log(ff[mask])) 
    ) 
    s_f[k] = np.sum( 
        GDEG 
        / (2.0 * np.pi**2 * a**3) 
        * simpson( 
            q[None, :]**2 * entropy_integrand, 
            x=q, 
            axis=1 
        ) 
    ) 
# ============================================================ 
# 25. PHASE-SPACE MOMENT CONSISTENCY 
# ============================================================ 
n_rel = np.max( 
    np.abs( 
        n_f[:N_EARLY] - n_early 
    ) 
    / 
    np.maximum( 
        n_early, 
        1e-300 
    ), 
    axis=1 
) 
rho_analytic_species = np.empty( 
    (N_EARLY, 6) 
) 
for k in range(N_EARLY): 
    b = background( 
        u_early[k], 
        y_early[:, k] 
    ) 
    rho_analytic_species[k] = ( 
        b['n'] * b['ebar'] 
    ) 
rho_rel = np.max( 
    np.abs( 
        rho_f[:N_EARLY] - rho_analytic_species 
    ) 
    / 
    np.maximum( 
        rho_analytic_species, 
        1e-300 
    ), 
    axis=1 
) 
s_rel = ( 
    np.abs( 
        s_f[:N_EARLY] - sD_early 
    ) 
    / 
    np.maximum( 
        sD_early, 
        1e-300 
    ) 
) 
# ============================================================ 
# 26. COLLISIONLESS COMOVING CONSERVATION 
# ============================================================ 
late_number_comoving = ( 
    a_grid[N_EARLY:]**3 
    * np.sum( 
        n_f[N_EARLY:], 
        axis=1 
    ) 
) 
late_entropy_comoving = ( 
    a_grid[N_EARLY:]**3 
    * s_f[N_EARLY:] 
) 
late_n_const_resid = np.max( 
    np.abs( 
        late_number_comoving 
        / late_number_comoving[0] 
        - 1.0 
    ) 
) 
late_s_const_resid = np.max( 
    np.abs( 
        late_entropy_comoving 
        / late_entropy_comoving[0] 
        - 1.0 
    ) 
) 
# ============================================================ 
# 27. DOUBLED MOMENTUM-GRID ABUNDANCE CHECK 
# ============================================================ 
q2 = np.linspace( 
    0.0, 
    qmax, 
    2 * NQ - 1 
) 
p_dec2 = q2 / a_dec 
E_dec2 = np.sqrt( 
    p_dec2[None, :]**2 
    + MASS[:, None]**2 
) 
f_dec2 = np.exp( 
    np.clip( 
        np.log(z_early[-1])[:, None] 
        - E_dec2 / T_dec, 
        -745.0, 
        100.0 
    ) 
) 
rho_today_2 = np.empty(6) 
for i in range(6): 
    eps_today2 = np.sqrt( 
        q2**2 + MASS[i]**2 
    ) 
    rho_today_2[i] = ( 
        GDEG[i] 
        / (2.0 * np.pi**2) 
        * simpson( 
            q2**2 
            * eps_today2 
            * f_dec2[i], 
            x=q2 
        ) 
    ) 
# ============================================================ 
# 28. PRESENT-DAY RELIC ABUNDANCE 
# ============================================================ 
rho_today = rho_f[-1] 
omega_i = ( 
    rho_today 
    / RHO_CRIT0_H2 
) 
omega_total = float( 
    np.sum(omega_i) 
) 
omega_fine = float( 
    np.sum(rho_today_2) 
    / RHO_CRIT0_H2 
) 
q_refinement_rel = ( 
    abs(omega_fine - omega_total) 
    / 
    max(abs(omega_fine), 1e-300) 
) 
w_today = float( 
    np.sum(P_f[-1]) 
    / 
    np.sum(rho_f[-1]) 
) 
# ============================================================ 
# 29. BDF TOLERANCE CONVERGENCE 
# ============================================================ 
sol_tight, uend_tight = run_network( 
    rtol=5e-9, 
    atol=2e-11 
) 
y_tight = sol_tight.sol( 
    uend_tight 
) 
b_tight = background( 
    uend_tight, 
    y_tight 
) 
y_coarse = sol.sol(uend) 
b_coarse = background( 
    uend, 
    y_coarse 
) 
Y0 = ( 
    np.exp(y_coarse[:6]) 
    / S_SM0 
) 
Y1 = ( 
    np.exp(y_tight[:6]) 
    / S_SM0 
) 
bdf_rel = float( 
    np.max( 
        np.abs(Y0 - Y1) 
        / 
        np.maximum( 
            np.abs(Y1), 
            1e-300 
        ) 
    ) 
) 
# ============================================================ 
# 30. PREVIOUS R3 BASELINE COMPARISON 
# ============================================================ 
previous_npz = Path( 
    '/content/drive/MyDrive/' 
    'DQG13_R3_Boltzmann_Production/' 
    'DQG13_R3_A31_six_species_f_q_a.npz' 
) 
previous_omega = None 
if previous_npz.exists(): 
    try: 
        with np.load( 
            previous_npz, 
            allow_pickle=False 
        ) as prev: 
            if 'Omega_i_h2_today' in prev: 
                previous_omega = float( 
                    np.sum( 
                        prev['Omega_i_h2_today'] 
                    ) 
                ) 
    except Exception as exc: 
        print( 
            'Previous baseline comparison skipped:', 
            repr(exc) 
        ) 
# ============================================================ 
# 31. ACCEPTANCE CHECKS 
# ============================================================ 
checks = { 
    'six_species_A31_registry': 
        len(SPECIES) == 6, 
    'A44_branch_fractions_sum_to_one': 
        abs( 
            float(np.sum(BRANCH)) - 1.0 
        ) < 2e-7, 
    'BDF_reached_x150': 
        bool( 
            sol.success 
            and len(sol.t_events[0]) == 1 
        ), 
    'detailed_balance_at_initial_equilibrium': 
        bool( 
            np.max( 
                np.abs( 
                    background( 
                        0.0, 
                        np.r_[ 
                            np.log(N0), 
                            math.log(T_D0) 
                        ] 
                    )['gamma'] 
                ) 
            ) < 1e-12 
        ), 
    'positive_chemical_entropy_production': 
        bool( 
            np.min(sigma_early) >= -1e-12 
        ), 
    'independent_energy_conservation_fd': 
        bool( 
            np.max(energy_resid_interior) < 5e-3 
        ), 
    'integrated_H_theorem_entropy_ledger': 
        bool( 
            np.max(entropy_ledger_resid[2:]) < 2e-2 
        ), 
    'phase_space_number_moments': 
        bool( 
            np.max(n_rel) < 2e-3 
        ), 
    'phase_space_energy_moments': 
        bool( 
            np.max(rho_rel) < 2e-3 
        ), 
    'phase_space_entropy_moments': 
        bool( 
            np.max(s_rel) < 3e-3 
        ), 
    'collisionless_comoving_number_conservation': 
        bool( 
            late_n_const_resid < 2e-3 
        ), 
    'collisionless_comoving_entropy_conservation': 
        bool( 
            late_s_const_resid < 2e-3 
        ), 
    'doubled_q_grid_abundance_convergence': 
        bool( 
            q_refinement_rel < 2e-4 
        ), 
    'BDF_tolerance_convergence': 
        bool( 
            bdf_rel < 2e-5 
        ), 
    'nonnegative_finite_distribution': 
        bool( 
            np.all(np.isfinite(f_grid)) 
            and np.all(f_grid >= 0) 
        ), 
    'a_today_normalization': 
        bool( 
            np.isclose( 
                a_grid[-1], 
                1.0, 
                atol=1e-12, 
                rtol=0 
            ) 
        ) 
} 
# ============================================================ 
# 32. METADATA INCLUDING THE UPLOADED REPORT CONTEXT 
# ============================================================ 
metadata = { 
    'model': 
        MODEL, 
    'branch_id': 
        BRANCH_ID, 
    'closure': 
        CLOSURE, 
    'species': 
        SPECIES, 
    'masses_GeV': 
        MASS.tolist(), 
    'degeneracies': 
        GDEG.astype(int).tolist(), 
    'K32_GeV_minus5': 
        K32, 
    'branch_fractions': 
        BRANCH.tolist(), 
    'channel_pairs_zero_based': 
        CHANNELS, 
    'dark_to_SM_initial_entropy_ratio': 
        XI_DSM, 
    'visible_entropy_evolution': 
        's_SM(a)*a^3 = constant; independent of dark-sector entropy  production', 
    'H_background': 
        'Friedmann H^2 = 8*pi*(rho_SM+rho_D)/(3*M_Pl^2), approximate  tabulated g*_rho and g*_s', 
    'distribution': 
        'MB kinetic-equilibrium f_i(q,a) through x=150; then fixed  comoving-q collisionless tail', 
    'q_grid_points': 
        int(NQ), 
    'abundance_rescaling': 
        False, 
    'Rev9_abundance_is_comparison_only': 
        OMEGA_REV9, 
    'uploaded_report_context': { 
        'R4B_MAP': { 
            'DQG_vs_LCDM_delta_chi2': 
                -0.0044, 
            'reported_delta_AIC': 
                -6.0044, 
            'reported_delta_BIC': 
                -28.1057, 
            'BOBYQA_status': 
                'rho reached rhoend for both reported fits', 
            'parameter_count_note': 
                'DQG k=12 and comparison LCDM k=15; parameter freedoms  are not identical.' 
        }, 
        'R4C_MCMC': { 
            'status': 
                'budget_stopped', 
            'post_burn_samples': 
                63, 
            'max_split4_R_minus_1': 
                0.30909, 
            'target_R_minus_1': 
                0.01, 
            'converged': 
                False 
        }, 
        'CAMB_matter_power_accuracy': { 
            'mpk_interpolation_branch_active_in_current_checkout': 
                False, 
            'branch_note': 
                'The template-residual interpolation prototype is on a  separate mpk-interpolation branch and requires merge to become  active.', 
            'accepted_transfer_lmaxnr_ramp': 
                '8*lAccuracyBoost at q=0.010; 14*lAccuracyBoost at  q=0.05; 45*lAccuracyBoost at q=0.12 and above; retain lmaxnr>=lmaxnu.', 
            'accepted_transfer_photon_floors': 
                'lmaxg>=12*lAccuracyBoost and  lmaxgpol>=5*lAccuracyBoost for 0.03<q<0.2.', 
            'fixed_grid_reference': 
                'For transfer_k_per_logint != 0, evaluate boosted  reference with at least 100 samples per log interval.', 
            'massive_neutrino_transfer_q_rule': 
                '4-point q above m/Tnu0=600; 5-point q above 4300;  transfer hierarchy multiplier 2.15 with  q*tau_nonrelativistic_physical<500.', 
            'CMB_massive_neutrino_setting': 
                'Separate WantCls setting with local hierarchy  multiplier 1.5; not the transfer multiplier.', 
            'remaining_CAMB_issues': 
                'High-k nonlinear matter-power and some transfer- endpoint residuals remain separate downstream checks.' 
        } 
    }, 
    'note': 
        'This remains a kinetic-equilibrium R3 closure; it is not a  momentum-resolved nonthermal CTP source/collision solution.' 
} 
# ============================================================ 
# 33. SAVE THE NATIVE DISTRIBUTION 
# ============================================================ 
npz_path = ( 
    OUT 
    / 'DQG13_R3_v2_six_species_f_q_a.npz' 
) 
np.savez_compressed( 
    npz_path, 
    a_grid=a_grid, 
    q_grid_GeV=q, 
    f_grid=f_grid, 
    T_D_grid_GeV=T_grid, 
    n_number_grid_GeV3=n_grid_number, 
    n_from_f_grid_GeV3=n_f, 
    rho_from_f_grid_GeV4=rho_f, 
    P_from_f_grid_GeV4=P_f, 
    s_from_f_grid_GeV3=s_f, 
    Omega_i_h2_today=omega_i, 
    metadata_json=np.array( 
        json.dumps( 
            json_safe(metadata), 
            allow_nan=False 
        ) 
    ) 
) 
# ============================================================ 
# 34. SAVE CHEMICAL HISTORY CSV 
# ============================================================ 
history_path = ( 
    OUT 
    / 'DQG13_R3_v2_chemical_history.csv' 
) 
with history_path.open( 
    'w', 
    newline='', 
    encoding='utf-8' 
) as fh: 
    fields = [ 
        'u=ln(a/a_initial)', 
        'a', 
        'x', 
        'T_D_GeV', 
        'T_SM_GeV', 
        'H_GeV', 
        'rho_D_GeV4', 
        'P_D_GeV4', 
        's_D_GeV3', 
        's_SM_GeV3', 
        'chemical_entropy_production_GeV4', 
        'energy_residual_fd', 
        'entropy_ledger_residual' 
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
        fh, 
        fieldnames=fields 
    ) 
    writer.writeheader() 
    for k, u in enumerate(u_early): 
        b = background( 
            u, 
            y_early[:, k] 
        ) 
        row = { 
            'u=ln(a/a_initial)': 
                float(u), 
            'a': 
                float(a_early[k]), 
            'x': 
                float(MASS[0] / T_early[k]), 
            'T_D_GeV': 
                float(T_early[k]), 
            'T_SM_GeV': 
                float(TSM_early[k]), 
            'H_GeV': 
                float(H_early[k]), 
            'rho_D_GeV4': 
                float(rhoD_early[k]), 
            'P_D_GeV4': 
                float(PD_early[k]), 
            's_D_GeV3': 
                float(sD_early[k]), 
            's_SM_GeV3': 
                float(sSM_early[k]), 
            'chemical_entropy_production_GeV4': 
                float(sigma_early[k]), 
            'energy_residual_fd': 
                float(energy_resid[k]), 
            'entropy_ledger_residual': 
                float(entropy_ledger_resid[k]) 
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
# 35. SAVE SPECIES RELIC BUDGET 
# ============================================================ 
budget_path = ( 
    OUT 
    / 'DQG13_R3_v2_relic_budget.csv' 
) 
with budget_path.open( 
    'w', 
    newline='', 
    encoding='utf-8' 
) as fh: 
    writer = csv.DictWriter( 
        fh, 
        fieldnames=[ 
            'species', 
            'mass_GeV', 
            'degeneracy', 
            'Omega_i_h2', 
            'fraction_of_total' 
        ] 
    ) 
    writer.writeheader() 
    for i, s in enumerate(SPECIES): 
        writer.writerow({ 
            'species': 
                s, 
            'mass_GeV': 
                float(MASS[i]), 
            'degeneracy': 
                int(GDEG[i]), 
            'Omega_i_h2': 
                float(omega_i[i]), 
            'fraction_of_total': 
                float( 
                    omega_i[i] / omega_total 
                ) 
        }) 
# ============================================================ 
# 36. BUILD THE COMPLETE JSON REPORT 
# ============================================================ 
report = { 
    'decision': 
        'R3_V2_INDEPENDENT_ENTROPY_KINETIC_CLOSURE_CONSTRUCTED', 
    'checks_passed': 
        int( 
            sum( 
                bool(v) 
                for v in checks.values() 
            ) 
        ), 
    'checks_total': 
        len(checks), 
    'failed_checks': [ 
        k 
        for k, v in checks.items() 
        if not v 
    ], 
    'f_grid_shape': 
        list(f_grid.shape), 
    'a_initial': 
        float(A_INITIAL), 
    'a_today': 
        float(a_grid[-1]), 
    'a_decoupling_x150': 
        float(a_dec), 
    'T_SM_initial_GeV': 
        float(T_SM0), 
    'Omega_D_h2_from_f': 
        omega_total, 
    'Omega_D_h2_doubled_q_grid': 
        omega_fine, 
    'Omega_D_h2_previous_R3': 
        ( 
            previous_omega 
            if previous_omega is not None 
            else OMEGA_PREVIOUS_R3 
        ), 
    'Omega_D_h2_Rev9_comparison': 
        OMEGA_REV9, 
    'relative_difference_from_Rev9': 
        float( 
            abs(omega_total - OMEGA_REV9) 
            / OMEGA_REV9 
        ), 
    'relative_difference_from_previous_R3': 
        float( 
            abs(omega_total - OMEGA_PREVIOUS_R3) 
            / OMEGA_PREVIOUS_R3 
        ), 
    'w_D_today': 
        w_today, 
    'max_energy_residual_finite_difference': 
        float( 
            np.max(energy_resid_interior) 
        ), 
    'max_entropy_ledger_residual': 
        float( 
            np.max(entropy_ledger_resid[2:]) 
        ), 
    'max_phase_space_number_residual': 
        float( 
            np.max(n_rel) 
        ), 
    'max_phase_space_energy_residual': 
        float( 
            np.max(rho_rel) 
        ), 
    'max_phase_space_entropy_residual': 
        float( 
            np.max(s_rel) 
        ), 
    'late_comoving_number_residual': 
        float(late_n_const_resid), 
    'late_comoving_entropy_residual': 
        float(late_s_const_resid), 
    'doubled_q_grid_relative_difference': 
        float(q_refinement_rel), 
    'BDF_tolerance_relative_difference': 
        float(bdf_rel), 
    'max_chemical_entropy_production': 
        float( 
            np.max(sigma_early) 
        ), 
    'metadata': 
        metadata, 
    'checks': 
        checks, 
    'outputs': { 
        'npz': 
            str(npz_path), 
        'history_csv': 
            str(history_path), 
        'relic_budget_csv': 
            str(budget_path) 
    } 
} 
# ============================================================ 
# 37. WRITE JSON REPORT 
# ============================================================ 
report_path = ( 
    OUT 
    / 'DQG13_R3_v2_independent_entropy_report.json' 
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
# 38. FINAL CONSOLE REPORT 
# ============================================================ 
print( 
    '\nDQG 1.3 R3 V2 COMPLETE' 
) 
summary_keys = [ 
    'decision', 
    'checks_passed', 
    'checks_total', 
    'failed_checks', 
    'f_grid_shape', 
    'Omega_D_h2_from_f', 
    'Omega_D_h2_doubled_q_grid', 
    'Omega_D_h2_previous_R3', 
    'Omega_D_h2_Rev9_comparison', 
    'relative_difference_from_Rev9', 
    'max_energy_residual_finite_difference', 
    'max_entropy_ledger_residual', 
    'max_phase_space_number_residual', 
    'max_phase_space_energy_residual', 
    'max_phase_space_entropy_residual', 
    'late_comoving_number_residual', 
    'late_comoving_entropy_residual', 
    'doubled_q_grid_relative_difference', 
    'BDF_tolerance_relative_difference', 
    'outputs' 
] 
print( 
    json.dumps( 
        json_safe({ 
            k: report[k] 
            for k in summary_keys 
        }), 
        indent=2, 
        allow_nan=False 
    ) 
) 
if all(checks.values()): 
    print( 
        'All v2 numerical and thermodynamic audit checks passed.' 
    ) 
else: 
    print( 
        'WARNING: one or more v2 checks failed; ' 
        'inspect the report before accepting R3 v2.' 
    ) 
print( 
    'No abundance rescaling was performed. ' 
    'Earlier R0/R1/R2/R4/R5 gates were not recalculated.' 
) 