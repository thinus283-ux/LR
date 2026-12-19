import json 
import csv 
import math 
from pathlib import Path 
import numpy as np 
from scipy.integrate import solve_ivp, simpson, cumulative_trapezoid 
from scipy.special import kve 
# ================================================================ 
# 1. GOOGLE DRIVE AND FILE LOCATIONS 
# ================================================================ 
try: 
    from google.colab import drive 
    drive.mount('/content/drive') 
    ROOT = Path('/content/drive/MyDrive') 
except Exception: 
    ROOT = Path(__file__).resolve().parents[1] / 'Outputs' 
BASE = ( 
    ROOT 
    / 'DQG13_R3_IndependentEntropy_v2' 
    / 'DQG13_R3_v2_six_species_f_q_a.npz' 
) 
# Fallback to the earlier R3 kinetic-equilibrium baseline. 
BASE_FALLBACK = ( 
    ROOT 
    / 'DQG13_R3_Boltzmann_Production' 
    / 'DQG13_R3_A31_six_species_f_q_a.npz' 
) 
OUT = ROOT / 'DQG13_R3_MomentumProjected_v3' 
OUT.mkdir(parents=True, exist_ok=True) 
if not BASE.exists(): 
    if BASE_FALLBACK.exists(): 
        BASE = BASE_FALLBACK 
    else: 
        raise FileNotFoundError( 
            'R3 baseline not found. Run R3 v2 first. Expected: ' 
            + str(BASE) 
        ) 
# ================================================================ 
# 2. LOCKED A31 REGISTRY AND A44 REACTION NETWORK 
# ================================================================ 
MODEL = ( 
    'Dark Quantum Gravity 1.3 — ' 
    'R3 v3 moment-projected A44 kinetic closure' 
) 
BRANCH_ID = ( 
    'A31_R2_UTDC_moment_projected_momentum_R3_v3' 
) 
CLOSURE = ( 
    'A44 seven-channel species chemistry with positive ' 
    'q-dependent gain/loss profiles; species number moments ' 
    'matched and total dark-sector collision energy moment ' 
    'projected to zero.' 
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
K32 = 2.2669148047e3  # GeV^-5; common A44 reference solution, 2026-12-19 
BRANCH = np.array([ 
    0.297767, 
    0.380706, 
    0.181516, 
    0.132798, 
    0.005254, 
    0.000208, 
    0.001751 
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
OMEGA_REV9 = 0.1149967320 
# ================================================================ 
# 3. CONSTANTS AND NUMERICAL SETTINGS 
# ================================================================ 
MPL_GEV = 1.22089e19 
T_CMB0_GEV = 2.34865e-13 
GS0 = 3.91 
RHO_CRIT0_H2 = 8.0992e-47 
X0 = 10.0 
XEND = 150.0 
N_EARLY = 2000 
N_LATE = 100 
# Odd number of quadrature nodes. 
# q = qmax*s^2 clusters resolution near the populated low-q region. 
NQ = 1201 
RTOL = 2e-8 
ATOL = 1e-10 
MAX_STEP = 0.035 
# ================================================================ 
# 4. APPROXIMATE STANDARD-MODEL THERMODYNAMICS 
# ================================================================ 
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
# ================================================================ 
# 5. JSON SERIALIZATION 
# ================================================================ 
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
        f'Cannot JSON serialize {type(x).__name__}' 
    ) 
# ================================================================ 
# 6. LOAD AND VALIDATE R3 BASELINE 
# ================================================================ 
with np.load( 
    BASE, 
    allow_pickle=False 
) as z: 
    old_a = np.asarray( 
        z['a_grid'], 
        dtype=float 
    ) 
    old_q = np.asarray( 
        z['q_grid_GeV'], 
        dtype=float 
    ) 
    old_f = np.asarray( 
        z['f_grid'], 
        dtype=float 
    ) 
    old_T = ( 
        np.asarray( 
            z['T_D_grid_GeV'], 
            dtype=float 
        ) 
        if 'T_D_grid_GeV' in z 
        else None 
    ) 
if ( 
    old_f.ndim != 3 
    or old_f.shape[1] != 6 
    or old_f.shape[2] != len(old_q) 
): 
    raise ValueError( 
        'Baseline must contain f_grid with axes (a,6,q).' 
    ) 
if ( 
    not np.all(np.diff(old_a) > 0) 
    or not np.isclose( 
        old_a[-1], 
        1.0, 
        atol=1e-12, 
        rtol=0 
    ) 
): 
    raise ValueError( 
        'Baseline scale-factor grid is invalid.' 
    ) 
if ( 
    np.any(~np.isfinite(old_f)) 
    or np.any(old_f < 0) 
): 
    raise ValueError( 
        'Baseline distribution contains invalid occupations.' 
    ) 
# ================================================================ 
# 7. MAXWELL-BOLTZMANN THERMODYNAMICS 
# ================================================================ 
def thermal_moments(T): 
    if not np.isfinite(T) or T <= 0: 
        raise FloatingPointError( 
            'Dark temperature must be positive.' 
        ) 
    x = MASS / T 
    # Scaled modified Bessel functions prevent underflow. 
    k0, k1, k2, k3 = ( 
        kve(0, x), 
        kve(1, x), 
        kve(2, x), 
        kve(3, x) 
    ) 
    if ( 
        np.any(~np.isfinite(k2)) 
        or np.any(k2 <= 0) 
    ): 
        raise FloatingPointError( 
            'Invalid scaled Bessel K2.' 
        ) 
    neq = ( 
        GDEG 
        * MASS**2 
        * T 
        * k2 
        * np.exp(-x) 
        / (2*np.pi**2) 
    ) 
    ratio = k1 / k2 
    ebar = MASS * ratio + 3*T 
    # Derivative of K1/K2 using scaled-Bessel derivatives. 
    k1p_scaled = k1 - 0.5*(k0 + k2) 
    k2p_scaled = k2 - 0.5*(k1 + k3) 
    ratio_p = ( 
        k1p_scaled*k2 
        - k1*k2p_scaled 
    ) / (k2*k2) 
    cv = 3.0 - x*x*ratio_p 
    if ( 
        np.any(neq <= 0) 
        or np.any(cv <= 0) 
        or np.any(~np.isfinite(cv)) 
    ): 
        raise FloatingPointError( 
            'Invalid equilibrium density or heat capacity.' 
        ) 
    return neq, ebar, cv 
# ================================================================ 
# 8. VISIBLE-SECTOR THERMODYNAMICS 
# ================================================================ 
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
    return ( 
        2*np.pi**2/45 
    ) * interp_g(T, GS_TAB) * T**3 
def sm_rho(T): 
    return ( 
        np.pi**2/30 
    ) * interp_g(T, GR_TAB) * T**4 
def invert_sm_entropy(s): 
    if not np.isfinite(s) or s <= 0: 
        raise FloatingPointError( 
            'SM entropy density must be positive.' 
        ) 
    T = ( 
        45*s 
        / (2*np.pi**2*10.75) 
    )**(1/3) 
    for _ in range(80): 
        Tn = ( 
            45*s 
            / (2*np.pi**2*interp_g(T, GS_TAB)) 
        )**(1/3) 
        if abs(Tn/T - 1) < 2e-13: 
            T = Tn 
            break 
        T = Tn 
    return T 
# ================================================================ 
# 9. A44 STOICHIOMETRIC MATRIX 
# ================================================================ 
STOICH = np.zeros( 
    (6, 7), 
    dtype=float 
) 
for a, (i, j) in enumerate(CHANNELS): 
    STOICH[0, a] -= 3.0 
    STOICH[i, a] += 1.0 
    STOICH[j, a] += 1.0 
# ================================================================ 
# 10. INITIAL ENTROPY NORMALIZATION 
# ================================================================ 
T_D0 = MASS[0] / X0 
N0, EB0, CV0 = thermal_moments(T_D0) 
S_D0 = float( 
    np.sum( 
        N0 * (EB0/T_D0 + 1.0) 
    ) 
) 
S_SM0 = S_D0 / XI_DSM 
T_SM0 = invert_sm_entropy(S_SM0) 
S_SM_TODAY = sm_entropy(T_CMB0_GEV) 
A_INITIAL = ( 
    S_SM_TODAY / S_SM0 
)**(1/3) 
if not (0 < A_INITIAL < 1): 
    raise RuntimeError( 
        f'Invalid initial scale factor {A_INITIAL}' 
    ) 
# ================================================================ 
# 11. COMOVING MOMENTUM GRID 
# ================================================================ 
qmax = float(old_q[-1]) 
scoord = np.linspace( 
    0.0, 
    1.0, 
    NQ 
) 
q = qmax * scoord**2 
# Initial six-species MB state, z_i=1. 
p0 = q / A_INITIAL 
E0 = np.sqrt( 
    p0[None, :]**2 
    + MASS[:, None]**2 
) 
f0 = np.exp( 
    np.clip( 
        -E0/T_D0, 
        -745, 
        0 
    ) 
) 
# ================================================================ 
# 12. A44 MOMENT SYSTEM 
# ================================================================ 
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
    zvals = np.exp( 
        np.clip( 
            logz, 
            -700, 
            700 
        ) 
    ) 
    rhoD = float( 
        np.sum(n*ebar) 
    ) 
    PD = float( 
        np.sum(n)*T 
    ) 
    sD = float( 
        np.sum( 
            n*(ebar/T + 1.0 - logz) 
        ) 
    ) 
    # Visible comoving entropy is independently conserved. 
    sSM = ( 
        S_SM0 
        * math.exp(-3.0*float(u)) 
    ) 
    TSM = invert_sm_entropy(sSM) 
    rhoSM = sm_rho(TSM) 
    H = math.sqrt( 
        (8*np.pi/(3*MPL_GEV**2)) 
        * (rhoSM + rhoD) 
    ) 
    gamma = np.empty(7) 
    affinity = np.empty(7) 
    for a, (i, j) in enumerate(CHANNELS): 
        lf = 3.0*logz[0] 
        lr = logz[i] + logz[j] 
        affinity[a] = lf - lr 
        forward = math.exp( 
            float(np.clip(lf, -700, 700)) 
        ) 
        reverse = math.exp( 
            float(np.clip(lr, -700, 700)) 
        ) 
        gamma[a] = ( 
            KCH[a] 
            * neq[0]**3 
            * (forward - reverse) 
        ) 
    R = STOICH @ gamma 
    sigma_chem = float( 
        np.sum(gamma*affinity) 
    ) 
    return dict( 
        T=T, 
        n=n, 
        neq=neq, 
        ebar=ebar, 
        cv=cv, 
        logz=logz, 
        z=zvals, 
        rhoD=rhoD, 
        PD=PD, 
        sD=sD, 
        sSM=sSM, 
        TSM=TSM, 
        rhoSM=rhoSM, 
        H=H, 
        gamma=gamma, 
        affinity=affinity, 
        R=R, 
        sigma_chem=sigma_chem 
    ) 
# ================================================================ 
# 13. MOMENT BOLTZMANN EQUATIONS 
# ================================================================ 
def rhs(u, y): 
    b = background(u, y) 
    dn_du = ( 
        -3*b['n'] 
        + b['R']/b['H'] 
    ) 
    dT_du = ( 
        -3*(b['rhoD']+b['PD']) 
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
        dn_du/b['n'], 
        dT_du/b['T'] 
    ] 
def endpoint(u, y): 
    return ( 
        y[6] 
        - math.log(MASS[0]/XEND) 
    ) 
endpoint.terminal = True 
endpoint.direction = -1 
# ================================================================ 
# 14. SOLVE THE A44 MOMENT SYSTEM 
# ================================================================ 
print( 
    'Running R3 v3 A44 moment-projected momentum reconstruction...' 
) 
y0 = np.r_[ 
    np.log(N0), 
    math.log(T_D0) 
] 
sol = solve_ivp( 
    rhs, 
    (0.0, 30.0), 
    y0, 
    method='BDF', 
    rtol=RTOL, 
    atol=ATOL, 
    max_step=MAX_STEP, 
    dense_output=True, 
    events=endpoint 
) 
if not sol.success: 
    raise RuntimeError( 
        'A44 moment solver failed: ' + str(sol.message) 
    ) 
if len(sol.t_events[0]) != 1: 
    raise RuntimeError( 
        'A44 solver did not reach x=150.' 
    ) 
u_end = float( 
    sol.t_events[0][0] 
) 
u_early = np.linspace( 
    0.0, 
    u_end, 
    N_EARLY 
) 
y_early = sol.sol(u_early) 
T_early = np.exp( 
    y_early[6] 
) 
n_early = np.exp( 
    y_early[:6] 
).T 
a_early = ( 
    A_INITIAL 
    * np.exp(u_early) 
) 
# ================================================================ 
# 15. SPLIT FORWARD AND REVERSE A44 EVENTS 
# ================================================================ 
def event_gain_loss(gamma): 
    production = np.zeros(6) 
    destruction = np.zeros(6) 
    for rate, (i, j) in zip(gamma, CHANNELS): 
        if rate >= 0.0: 
            destruction[0] += 3.0*rate 
            production[i] += rate 
            production[j] += rate 
        else: 
            rev = -rate 
            destruction[i] += rev 
            destruction[j] += rev 
            production[0] += 3.0*rev 
    return production, destruction 
# ================================================================ 
# 16. MOMENTUM-DEPENDENT MB GAIN PROFILES 
# ================================================================ 
def mb_gain_profile(a, Tgain): 
    p = q/a 
    E = np.sqrt( 
        p[None, :]**2 
        + MASS[:, None]**2 
    ) 
    # Subtract each rest mass; species normalization cancels it. 
    W = np.exp( 
        np.clip( 
            -(E-MASS[:, None])/Tgain, 
            -745.0, 
            0.0 
        ) 
    ) 
    q2W = q[None, :]**2*W 
    integral = simpson( 
        q2W, 
        x=q, 
        axis=1 
    ) 
    norm = ( 
        GDEG 
        / (2*np.pi**2*a**3) 
        * integral 
    ) 
    ebar = ( 
        simpson( 
            q2W*E, 
            x=q, 
            axis=1 
        ) 
        / integral 
    ) 
    var = ( 
        simpson( 
            q2W*(E-ebar[:, None])**2, 
            x=q, 
            axis=1 
        ) 
        / integral 
    ) 
    if ( 
        np.any(norm <= 0) 
        or np.any(~np.isfinite(norm)) 
    ): 
        raise FloatingPointError( 
            'Invalid MB gain-profile normalization.' 
        ) 
    return W, norm, ebar, var 
# ================================================================ 
# 17. ENERGY-MATCHED POSITIVE GAIN/LOSS OPERATOR 
# ================================================================ 
def projected_gain_loss(a, b, f): 
    prod, loss = event_gain_loss( 
        b['gamma'] 
    ) 
    if float(np.sum(prod)+np.sum(loss)) == 0.0: 
        zeros = np.zeros_like(f) 
        return ( 
            zeros, 
            np.zeros(6), 
            dict( 
                Tgain=b['T'], 
                prod=prod, 
                loss=loss, 
                number_residual=0.0, 
                energy_residual=0.0 
            ) 
        ) 
    # Actual distribution moments determine the energy removed. 
    n_now, rho_now, _, _ = distribution_moments( 
        a, 
        f 
    ) 
    mean_loss = np.divide( 
        rho_now, 
        n_now, 
        out=MASS.copy(), 
        where=n_now > 0 
    ) 
    Q_loss = float( 
        np.dot(loss, mean_loss) 
    ) 
    if np.sum(prod) <= 0.0: 
        raise RuntimeError( 
            'A44 event projection has losses but no production  channel.' 
        ) 
    # Minimum possible energy in the produced particles. 
    min_gain_energy = float( 
        np.dot(prod, MASS) 
    ) 
    if Q_loss < min_gain_energy*(1.0-1e-9): 
        raise RuntimeError( 
            'A44 event projection cannot conserve energy with ' 
            'positive MB gains: ' 
            f'available={Q_loss:.8e}, ' 
            f'minimum_product_rest_energy={min_gain_energy:.8e}.' 
        ) 
    def gain_energy_analytic(Tg): 
        x = MASS/Tg 
        ebar = ( 
            MASS*(kve(1, x)/kve(2, x)) 
            + 3.0*Tg 
        ) 
        return float( 
            np.dot(prod, ebar) 
        ) 
    # Bracket the common gain temperature. 
    lo = 1e-7 
    hi = max( 
        float(b['T'])*2.0, 
        1e-3 
    ) 
    while ( 
        gain_energy_analytic(hi) < Q_loss 
        and hi < 1e4 
    ): 
        hi *= 2.0 
    if gain_energy_analytic(hi) < Q_loss: 
        raise RuntimeError( 
            'Could not bracket the energy-matched gain temperature.' 
        ) 
    from scipy.optimize import brentq 
    Tgain = float( 
        brentq( 
            lambda Tg: gain_energy_analytic(Tg)-Q_loss, 
            lo, 
            hi, 
            xtol=1e-12, 
            rtol=1e-10, 
            maxiter=100 
        ) 
    ) 
    # Correct the temperature using the actual discrete q grid. 
    for _ in range(4): 
        W, norm, ebar, var = mb_gain_profile( 
            a, 
            Tgain 
        ) 
        Q_grid = float( 
            np.dot(prod, ebar) 
        ) 
        dQdT = float( 
            np.dot(prod, var)/(Tgain*Tgain) 
        ) 
        if dQdT <= 0 or not np.isfinite(dQdT): 
            break 
        delta = ( 
            Q_loss-Q_grid 
        ) / dQdT 
        Tgain = max( 
            1e-7, 
            Tgain+delta 
        ) 
        if abs(delta)/Tgain < 1e-9: 
            break 
    W, norm, ebar, var = mb_gain_profile( 
        a, 
        Tgain 
    ) 
    gain_coeff = np.divide( 
        prod, 
        norm, 
        out=np.zeros(6), 
        where=norm > 0 
    ) 
    gain = gain_coeff[:, None]*W 
    # Loss is proportional to the current species distribution. 
    loss_rate = np.divide( 
        loss, 
        n_now, 
        out=np.zeros(6), 
        where=n_now > 0 
    ) 
    # Number-rate matching. 
    number_gain = ( 
        GDEG 
        / (2*np.pi**2*a**3) 
        * simpson( 
            q[None, :]**2*gain, 
            x=q, 
            axis=1 
        ) 
    ) 
    number_loss = loss_rate*n_now 
    number_res = float( 
        np.max( 
            np.abs( 
                (number_gain-number_loss)-b['R'] 
            ) 
            / 
            max( 
                float(np.max(np.abs(b['R']))), 
                1e-250 
            ) 
        ) 
    ) 
    # Energy-rate matching. 
    Ephys = np.sqrt( 
        (q[None, :]/a)**2 
        + MASS[:, None]**2 
    ) 
    Q_gain_num = float( 
        np.sum( 
            GDEG/(2*np.pi**2*a**3) 
            * simpson( 
                q[None, :]**2*Ephys*gain, 
                x=q, 
                axis=1 
            ) 
        ) 
    ) 
    Q_loss_num = float( 
        np.dot( 
            loss_rate, 
            rho_now 
        ) 
    ) 
    energy_res = ( 
        abs(Q_gain_num-Q_loss_num) 
        / 
        max( 
            abs(Q_loss_num), 
            abs(b['rhoD']*b['H'])*1e-14, 
            1e-250 
        ) 
    ) 
    return ( 
        gain, 
        loss_rate, 
        dict( 
            Tgain=Tgain, 
            prod=prod, 
            loss=loss, 
            number_residual=number_res, 
            energy_residual=energy_res, 
            Q_gain=Q_gain_num, 
            Q_loss=Q_loss_num 
        ) 
    ) 
# ================================================================ 
# 18. DIRECT DISTRIBUTION MOMENTS 
# ================================================================ 
def distribution_moments(a, f): 
    Ecom = np.sqrt( 
        q[None, :]**2 
        + (a*MASS[:, None])**2 
    ) 
    q2f = q[None, :]**2*f 
    n = ( 
        GDEG 
        / (2*np.pi**2*a**3) 
        * simpson( 
            q2f, 
            x=q, 
            axis=1 
        ) 
    ) 
    rho = ( 
        GDEG 
        / (2*np.pi**2*a**4) 
        * simpson( 
            q2f*Ecom, 
            x=q, 
            axis=1 
        ) 
    ) 
    P = ( 
        GDEG 
        / (6*np.pi**2*a**4) 
        * simpson( 
            q[None, :]**4*f/Ecom, 
            x=q, 
            axis=1 
        ) 
    ) 
    ff = np.maximum( 
        f, 
        1e-300 
    ) 
    sint = f*(1.0-np.log(ff)) 
    s = float( 
        np.sum( 
            GDEG/(2*np.pi**2*a**3) 
            * simpson( 
                q[None, :]**2*sint, 
                x=q, 
                axis=1 
            ) 
        ) 
    ) 
    return n, rho, P, s 
# ================================================================ 
# 19. RECONSTRUCT THE MOMENTUM DISTRIBUTION 
# ================================================================ 
f_early = np.empty( 
    (N_EARLY, 6, NQ), 
    dtype=np.float64 
) 
f_early[0] = f0 
H_early = np.empty(N_EARLY) 
rho_moment = np.empty(N_EARLY) 
P_moment = np.empty(N_EARLY) 
sD_early = np.empty(N_EARLY) 
sSM_early = np.empty(N_EARLY) 
TSM_early = np.empty(N_EARLY) 
gamma_early = np.empty( 
    (N_EARLY, 7) 
) 
sigma_chem_early = np.empty(N_EARLY) 
R_history = np.empty( 
    (N_EARLY, 6) 
) 
number_kernel_resid = np.empty(N_EARLY) 
energy_kernel_resid = np.empty(N_EARLY) 
Tgain_history = np.empty(N_EARLY) 
for k, u in enumerate(u_early): 
    b = background( 
        u, 
        y_early[:, k] 
    ) 
    f_now = f_early[k] 
    gain0, loss0, diag0 = projected_gain_loss( 
        float(a_early[k]), 
        b, 
        f_now 
    ) 
    H_early[k] = b['H'] 
    rho_moment[k] = b['rhoD'] 
    P_moment[k] = b['PD'] 
    sD_early[k] = b['sD'] 
    sSM_early[k] = b['sSM'] 
    TSM_early[k] = b['TSM'] 
    gamma_early[k] = b['gamma'] 
    sigma_chem_early[k] = b['sigma_chem'] 
    R_history[k] = b['R'] 
    number_kernel_resid[k] = diag0['number_residual'] 
    energy_kernel_resid[k] = diag0['energy_residual'] 
    Tgain_history[k] = diag0['Tgain'] 
    if k == N_EARLY-1: 
        break 
    h = float( 
        u_early[k+1]-u_early[k] 
    ) 
    lam0 = loss0/b['H'] 
    g0 = gain0/b['H'] 
    # Positive exponential predictor. 
    decay0 = np.exp( 
        -np.clip( 
            lam0*h, 
            0.0, 
            700.0 
        ) 
    ) 
    f_pred = ( 
        f_now*decay0[:, None] 
    ) 
    active0 = lam0 > 1e-30 
    f_pred[active0] += ( 
        g0[active0]/lam0[active0, None] 
    ) * ( 
        1.0-decay0[active0][:, None] 
    ) 
    f_pred[~active0] += ( 
        g0[~active0]*h 
    ) 
    # Endpoint corrector. 
    b1 = background( 
        u_early[k+1], 
        y_early[:, k+1] 
    ) 
    gain1, loss1, _ = projected_gain_loss( 
        float(a_early[k+1]), 
        b1, 
        f_pred 
    ) 
    lam1 = loss1/b1['H'] 
    g1 = gain1/b1['H'] 
    lam = 0.5*(lam0+lam1) 
    g = 0.5*(g0+g1) 
    decay = np.exp( 
        -np.clip( 
            lam*h, 
            0.0, 
            700.0 
        ) 
    ) 
    f_next = ( 
        f_now*decay[:, None] 
    ) 
    active = lam > 1e-30 
    f_next[active] += ( 
        g[active]/lam[active, None] 
    ) * ( 
        1.0-decay[active][:, None] 
    ) 
    f_next[~active] += ( 
        g[~active]*h 
    ) 
    f_early[k+1] = f_next 
min_f_early = float( 
    np.min(f_early) 
) 
# ================================================================ 
# 20. COLLISIONLESS POST-ENDPOINT EVOLUTION 
# ================================================================ 
a_dec = float( 
    a_early[-1] 
) 
a_late = np.geomspace( 
    a_dec, 
    1.0, 
    N_LATE 
)[1:] 
f_late = np.repeat( 
    f_early[-1][None, :, :], 
    len(a_late), 
    axis=0 
) 
a_grid = np.r_[ 
    a_early, 
    a_late 
] 
f_grid = np.concatenate([ 
    f_early, 
    f_late 
], axis=0) 
# ================================================================ 
# 21. DIRECT PHASE-SPACE MOMENTS 
# ================================================================ 
n_direct = np.empty( 
    (len(a_grid), 6) 
) 
rho_direct = np.empty_like( 
    n_direct 
) 
P_direct = np.empty_like( 
    n_direct 
) 
s_direct = np.empty( 
    len(a_grid) 
) 
for k, a in enumerate(a_grid): 
    ( 
        n_direct[k], 
        rho_direct[k], 
        P_direct[k], 
        s_direct[k] 
    ) = distribution_moments( 
        float(a), 
        f_grid[k] 
    ) 
# ================================================================ 
# 22. INDEPENDENT MOMENT RECONSTRUCTION 
# ================================================================ 
# L1 species-number residual, normalized by total number density. 
n_resid = ( 
    np.sum( 
        np.abs( 
            n_direct[:N_EARLY]-n_early 
        ), 
        axis=1 
    ) 
    / 
    np.maximum( 
        np.sum(n_early, axis=1), 
        1e-250 
    ) 
) 
rho_target_species = np.empty( 
    (N_EARLY, 6) 
) 
for k in range(N_EARLY): 
    bb = background( 
        u_early[k], 
        y_early[:, k] 
    ) 
    rho_target_species[k] = ( 
        bb['n']*bb['ebar'] 
    ) 
rho_target_total = np.sum( 
    rho_target_species, 
    axis=1 
) 
rho_resid = ( 
    np.abs( 
        np.sum( 
            rho_direct[:N_EARLY], 
            axis=1 
        ) 
        - rho_target_total 
    ) 
    / 
    np.maximum( 
        rho_target_total, 
        1e-250 
    ) 
) 
# ================================================================ 
# 23. INDEPENDENT ENERGY CONSERVATION 
# ================================================================ 
rho_total_direct = np.sum( 
    rho_direct, 
    axis=1 
) 
P_total_direct = np.sum( 
    P_direct, 
    axis=1 
) 
drhodu_fd = np.gradient( 
    rho_total_direct[:N_EARLY], 
    u_early, 
    edge_order=2 
) 
energy_resid_fd = ( 
    np.abs( 
        drhodu_fd 
        + 3*(rho_total_direct[:N_EARLY] 
             + P_total_direct[:N_EARLY]) 
    ) 
    / 
    np.maximum( 
        3*(rho_total_direct[:N_EARLY] 
           + P_total_direct[:N_EARLY]), 
        1e-250 
    ) 
) 
# ================================================================ 
# 24. INTEGRATED CHEMICAL ENTROPY LEDGER 
# ================================================================ 
Scom = ( 
    np.exp(3*u_early) 
    * sD_early 
) 
Scom_pred = ( 
    Scom[0] 
    + cumulative_trapezoid( 
        np.exp(3*u_early) 
        * sigma_chem_early 
        / H_early, 
        u_early, 
        initial=0.0 
    ) 
) 
entropy_ledger_resid = ( 
    np.abs( 
        Scom-Scom_pred 
    ) 
    / 
    np.maximum( 
        np.abs(Scom), 
        1e-250 
    ) 
) 
# ================================================================ 
# 25. COLLISIONLESS COMOVING CONSERVATION 
# ================================================================ 
late_nc = ( 
    a_grid[N_EARLY:]**3 
    * np.sum( 
        n_direct[N_EARLY:], 
        axis=1 
    ) 
) 
late_sc = ( 
    a_grid[N_EARLY:]**3 
    * s_direct[N_EARLY:] 
) 
late_n_resid = float( 
    np.max( 
        np.abs( 
            late_nc/late_nc[0]-1 
        ) 
    ) 
) 
late_s_resid = float( 
    np.max( 
        np.abs( 
            late_sc/late_sc[0]-1 
        ) 
    ) 
) 
# ================================================================ 
# 26. DOUBLED-Q ABUNDANCE CHECK 
# ================================================================ 
qfine = ( 
    qmax 
    * np.linspace(0.0, 1.0, 2*NQ-1)**2 
) 
rho_fine_i = np.empty(6) 
for i in range(6): 
    ffine = np.interp( 
        qfine, 
        q, 
        f_grid[-1, i] 
    ) 
    ecom_fine = np.sqrt( 
        qfine**2 + MASS[i]**2 
    ) 
    rho_fine_i[i] = ( 
        GDEG[i] 
        / (2*np.pi**2) 
        * simpson( 
            qfine**2*ecom_fine*ffine, 
            x=qfine 
        ) 
    ) 
# ================================================================ 
# 27. PRESENT-DAY RELIC ABUNDANCE 
# ================================================================ 
omega_i = ( 
    rho_direct[-1] 
    / RHO_CRIT0_H2 
) 
omega_total = float( 
    np.sum(omega_i) 
) 
omega_fine = float( 
    np.sum(rho_fine_i) 
    / RHO_CRIT0_H2 
) 
q_refinement = ( 
    abs(omega_fine-omega_total) 
    / 
    max(abs(omega_total), 1e-250) 
) 
w_today = float( 
    np.sum(P_direct[-1]) 
    / 
    np.sum(rho_direct[-1]) 
) 
# ================================================================ 
# 28. BDF TOLERANCE CONVERGENCE 
# ================================================================ 
sol_tight = solve_ivp( 
    rhs, 
    (0.0, 30.0), 
    y0, 
    method='BDF', 
    rtol=5e-9, 
    atol=2e-11, 
    max_step=MAX_STEP, 
    dense_output=True, 
    events=endpoint 
) 
if ( 
    not sol_tight.success 
    or len(sol_tight.t_events[0]) != 1 
): 
    raise RuntimeError( 
        'Tight BDF convergence run failed.' 
    ) 
y_tight_end = sol_tight.sol( 
    float(sol_tight.t_events[0][0]) 
) 
y_base_end = sol.sol(u_end) 
b_base_end = background( 
    u_end, 
    y_base_end 
) 
b_tight_end = background( 
    float(sol_tight.t_events[0][0]), 
    y_tight_end 
) 
Y_base = ( 
    np.exp(y_base_end[:6]) 
    / S_SM0 
) 
Y_tight = ( 
    np.exp(y_tight_end[:6]) 
    / S_SM0 
) 
bdf_resid = float( 
    np.max( 
        np.abs(Y_base-Y_tight) 
        / 
        np.maximum( 
            np.abs(Y_tight), 
            1e-250 
        ) 
    ) 
) 
# ================================================================ 
# 29. ACCEPTANCE CHECKS 
# ================================================================ 
checks = { 
    'A31_six_species_registry': 
        len(SPECIES) == 6, 
    'A44_branch_fractions_sum_to_one': 
        abs(float(np.sum(BRANCH))-1.0) < 2e-7, 
    'A44_BDF_reaches_x150': 
        bool( 
            sol.success 
            and len(sol.t_events[0]) == 1 
        ), 
    'chemical_H_theorem_nonnegative': 
        bool( 
            np.min(sigma_chem_early) >= -1e-12 
        ), 
    'projected_species_number_moments': 
        bool( 
            np.max(number_kernel_resid) < 2e-5 
        ), 
    'projected_total_energy_moment': 
        bool( 
            np.max(energy_kernel_resid) < 2e-5 
        ), 
    'nonnegative_f_distribution': 
        bool( 
            min_f_early >= -1e-10 
        ), 
    'phase_space_number_reconstruction': 
        bool( 
            np.max(n_resid) < 5e-3 
        ), 
    'phase_space_energy_reconstruction': 
        bool( 
            np.max(rho_resid) < 1e-2 
        ), 
    'independent_energy_conservation': 
        bool( 
            np.max(energy_resid_fd[2:-2]) < 1e-2 
        ), 
    'integrated_chemical_entropy_ledger': 
        bool( 
            np.max(entropy_ledger_resid[2:]) < 2e-2 
        ), 
    'collisionless_comoving_number': 
        bool( 
            late_n_resid < 2e-3 
        ), 
    'collisionless_comoving_entropy': 
        bool( 
            late_s_resid < 2e-3 
        ), 
    'doubled_q_abundance_convergence': 
        bool( 
            q_refinement < 5e-4 
        ), 
    'BDF_tolerance_convergence': 
        bool( 
            bdf_resid < 2e-5 
        ), 
    'today_scale_factor_normalization': 
        bool( 
            np.isclose( 
                a_grid[-1], 
                1.0, 
                atol=1e-12, 
                rtol=0 
            ) 
        ) 
} 
# ================================================================ 
# 30. METADATA 
# ================================================================ 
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
    'channels_zero_based': 
        CHANNELS, 
    'initial_dark_to_SM_entropy_ratio': 
        XI_DSM, 
    'momentum_projection': { 
        'number_moment': 
            'Exactly matched to A44 net species rates on the numerical  q grid.', 
        'energy_moment': 
            'Zero total dark-sector energy moment enforced by matching  the common gain-spectrum temperature to the energy removed by the loss  terms.', 
        'spectral_shape': 
            'Positive unit-fugacity Maxwell-Boltzmann gain profiles  with a common energy-matched gain temperature; losses are proportional  to the current species distributions.', 
        'elastic_operator': 
            'Not included; no differential elastic kernel was  supplied.', 
        'CTP_source': 
            'Not included; no momentum-dependent CTP source spectrum  was supplied.', 
        'inelastic_operator': 
            'A44 integrated 3G<->ij rates projected onto q-dependent  profiles; not derived from differential amplitudes.' 
    }, 
    'sm_equation_of_state': 
        'Explicit approximate tabulated g*_s and g*_rho.', 
    'abundance_rescaling': 
        False, 
    'source_status': 
        'A44_moment_projected_effective_kinetic_closure_not_full_CTP', 
    'baseline_file': 
        str(BASE) 
} 
# ================================================================ 
# 31. BUILD REPORT 
# ================================================================ 
report = { 
    'decision': 
        'R3_V3_A44_MOMENT_PROJECTED_MOMENTUM_DISTRIBUTION_CONSTRUCTED', 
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
    'distribution_shape_a_species_q': 
        list(f_grid.shape), 
    'q_grid_min_GeV': 
        float(q[0]), 
    'q_grid_max_GeV': 
        float(q[-1]), 
    'a_initial': 
        float(A_INITIAL), 
    'a_kinetic_endpoint': 
        float(a_dec), 
    'a_today': 
        float(a_grid[-1]), 
    'Omega_D_h2': 
        omega_total, 
    'Omega_D_h2_doubled_q': 
        omega_fine, 
    'Omega_D_h2_Rev9_comparison_only': 
        OMEGA_REV9, 
    'relative_difference_from_Rev9': 
        abs(omega_total-OMEGA_REV9)/OMEGA_REV9, 
    'w_today': 
        w_today, 
    'minimum_f_early': 
        min_f_early, 
    'maximum_projected_number_residual': 
        float(np.max(number_kernel_resid)), 
    'maximum_projected_energy_residual': 
        float(np.max(energy_kernel_resid)), 
    'Tgain_min_GeV': 
        float(np.min(Tgain_history)), 
    'Tgain_max_GeV': 
        float(np.max(Tgain_history)), 
    'maximum_phase_space_number_residual': 
        float(np.max(n_resid)), 
    'maximum_phase_space_energy_residual': 
        float(np.max(rho_resid)), 
    'maximum_independent_energy_residual': 
        float(np.max(energy_resid_fd[2:-2])), 
    'maximum_entropy_ledger_residual': 
        float(np.max(entropy_ledger_resid[2:])), 
    'collisionless_number_residual': 
        late_n_resid, 
    'collisionless_entropy_residual': 
        late_s_resid, 
    'doubled_q_relative_difference': 
        float(q_refinement), 
    'BDF_tolerance_relative_difference': 
        bdf_resid, 
    'checks': 
        checks, 
    'metadata': 
        metadata 
} 
# ================================================================ 
# 32. SAVE NATIVE DISTRIBUTION 
# ================================================================ 
npz_path = ( 
    OUT 
    / 'DQG13_R3_v3_moment_projected_f_q_a.npz' 
) 
np.savez_compressed( 
    npz_path, 
    a_grid=a_grid, 
    u_grid_early=u_early, 
    q_grid_GeV=q, 
    f_grid=f_grid, 
    T_eff_early_GeV=T_early, 
    n_moment_early_GeV3=n_early, 
    n_from_f_GeV3=n_direct, 
    rho_from_f_GeV4=rho_direct, 
    P_from_f_GeV4=P_direct, 
    s_from_f_GeV3=s_direct, 
    Omega_i_h2_today=omega_i, 
    metadata_json=np.array( 
        json.dumps( 
            json_safe(metadata), 
            allow_nan=False 
        ) 
    ) 
) 
# ================================================================ 
# 33. SAVE CHEMICAL HISTORY CSV 
# ================================================================ 
history_path = ( 
    OUT 
    / 'DQG13_R3_v3_projected_chemical_history.csv' 
) 
with history_path.open( 
    'w', 
    newline='', 
    encoding='utf-8' 
) as fh: 
    fields = [ 
        'u', 
        'a', 
        'x', 
        'T_eff_GeV', 
        'H_GeV', 
        'rho_D_GeV4', 
        'P_D_GeV4', 
        'sigma_chemical_GeV4', 
        'Tgain_GeV', 
        'number_kernel_residual', 
        'energy_kernel_residual', 
        'number_reconstruction_residual', 
        'energy_reconstruction_residual', 
        'energy_conservation_fd_residual' 
    ] 
    fields += [ 
        f'n_{s}_GeV3' 
        for s in SPECIES 
    ] 
    writer = csv.DictWriter( 
        fh, 
        fieldnames=fields 
    ) 
    writer.writeheader() 
    for k, u in enumerate(u_early): 
        row = { 
            'u': 
                float(u), 
            'a': 
                float(a_early[k]), 
            'x': 
                float(MASS[0]/T_early[k]), 
            'T_eff_GeV': 
                float(T_early[k]), 
            'H_GeV': 
                float(H_early[k]), 
            'rho_D_GeV4': 
                float(rho_moment[k]), 
            'P_D_GeV4': 
                float(P_moment[k]), 
            'sigma_chemical_GeV4': 
                float(sigma_chem_early[k]), 
            'Tgain_GeV': 
                float(Tgain_history[k]), 
            'number_kernel_residual': 
                float(number_kernel_resid[k]), 
            'energy_kernel_residual': 
                float(energy_kernel_resid[k]), 
            'number_reconstruction_residual': 
                float(n_resid[k]), 
            'energy_reconstruction_residual': 
                float(rho_resid[k]), 
            'energy_conservation_fd_residual': 
                float(energy_resid_fd[k]) 
        } 
        for i, s in enumerate(SPECIES): 
            row[f'n_{s}_GeV3'] = float( 
                n_early[k, i] 
            ) 
        writer.writerow(row) 
# ================================================================ 
# 34. SAVE SPECIES RELIC BUDGET 
# ================================================================ 
budget_path = ( 
    OUT 
    / 'DQG13_R3_v3_species_relic_budget.csv' 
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
            'fraction_total' 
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
            'fraction_total': 
                float(omega_i[i]/omega_total) 
        }) 
# ================================================================ 
# 35. SAVE JSON REPORT 
# ================================================================ 
json_path = ( 
    OUT 
    / 'DQG13_R3_v3_moment_projected_report.json' 
) 
json_path.write_text( 
    json.dumps( 
        json_safe(report), 
        indent=2, 
        allow_nan=False 
    ), 
    encoding='utf-8' 
) 
# ================================================================ 
# 36. FINAL CONSOLE REPORT 
# ================================================================ 
print( 
    '\nDQG 1.3 R3 v3 MOMENT-PROJECTED RUN COMPLETE' 
) 
print( 
    json.dumps( 
        json_safe({ 
            'decision': 
                report['decision'], 
            'checks_passed': 
                report['checks_passed'], 
            'checks_total': 
                report['checks_total'], 
            'failed_checks': 
                report['failed_checks'], 
            'distribution_shape_a_species_q': 
                report['distribution_shape_a_species_q'], 
            'Omega_D_h2': 
                omega_total, 
            'Omega_D_h2_Rev9_comparison_only': 
                OMEGA_REV9, 
            'relative_difference_from_Rev9': 
                report['relative_difference_from_Rev9'], 
            'maximum_projected_number_residual': 
                report['maximum_projected_number_residual'], 
            'maximum_projected_energy_residual': 
                report['maximum_projected_energy_residual'], 
            'maximum_phase_space_number_residual': 
                report['maximum_phase_space_number_residual'], 
            'maximum_phase_space_energy_residual': 
                report['maximum_phase_space_energy_residual'], 
            'maximum_independent_energy_residual': 
                report['maximum_independent_energy_residual'], 
            'maximum_entropy_ledger_residual': 
                report['maximum_entropy_ledger_residual'], 
            'doubled_q_relative_difference': 
                report['doubled_q_relative_difference'], 
            'BDF_tolerance_relative_difference': 
                report['BDF_tolerance_relative_difference'], 
            'outputs': { 
                'npz': str(npz_path), 
                'history_csv': str(history_path), 
                'budget_csv': str(budget_path), 
                'report_json': str(json_path) 
            } 
        }), 
        indent=2, 
        allow_nan=False 
    ) 
) 
if all(checks.values()): 
    print( 
        '\nAll effective-kernel numerical checks passed.' 
    ) 
else: 
    print( 
        '\nSome checks failed. Preserve the output and inspect the  report; ' 
        'do not mark R3 source-fed closure complete.' 
    ) 
print( 
    'This is an A44 moment-projected effective kinetic closure; ' 
    'it is not a first-principles differential CTP collision  calculation.' 
) 