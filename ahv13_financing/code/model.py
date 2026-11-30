# -*- coding: utf-8 -*-
# Life Optimizer
# Copyright (C) 2026 MILAN NIKOLIC
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""
================================================================================
 A13-AHV : Sustainable financing of the 13th AHV pension
 Quantitative model (two blocks)
   Block A : annual fiscal projection of the AHV (official BSV reference
             scenario 2024-2040, extended to 2140)
   Block B : 5-year overlapping-generations model of a small open economy
             (GHH preferences, endogenous labour supply, bequests, EGM)
 Units: CHF billions (aggregates), CHF thousands (per household),
        real 2024 prices, 5-year periods in Block B.
================================================================================
"""
import json
import math
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "out")
os.makedirs(OUT, exist_ok=True)

# ==============================================================================
# 1. PARAMETERS
# ==============================================================================
P = dict(
    # ---- AHV finance ---------------------------------------------------------
    tau0=0.0865,            # effective contribution rate on the AHV wage sum
    fed_share=0.202,        # federal contribution / expenditure (Art. 112 BV)
    r_f=0.02,               # real discount rate on the AHV fund
    fund_2025=59.1,         # AHV fund end-2025 (BSV); CHF bn
    iv_debt=10.3,           # AHV claims on the IV (not recoverable)
    reserve_rule=0.50,      # statutory minimum: fund >= 50 % of annual expenditure
    constraint_horizon=2075,
    # ---- household sector (Block B) -----------------------------------------
    J=16, T=36,             # 16 age groups (20..95), 36 periods (2025-2204)
    ret_age=9,              # age group 9 = 60-64 : last working group
    sigma=2.0, eta=0.40, l0=0.75,
    r=0.03,                 # real interest rate
    alpha0=0.40,            # capital share 2025
    alpha1=0.50,            # capital share 2100 (automation scenario)
    phi_b=0.35,             # warm-glow bequest weight
    beta_ann=0.97,          # annual discount factor
    n_grid=400, a_max=2600.0,   # asset grid, CHF thousands
    # ---- instrument menu ----------------------------------------------------
    mo_total=5.0,           # mineral oil tax revenue 2025, CHF bn
    mo_free=0.40,           # share going to the general federal budget
    mo_erosion=0.020,       # annual erosion of the fuel base
    mo_eps=0.80,            # fuel demand elasticity
    wealth_share=0.26,      # share of national wealth above CHF 5 m
    inherit_share=0.45,     # share of estates above CHF 2 m
    capital_share_hh=0.75,  # share of capital income accruing to households
    ftt_gross=2.0,          # FTT revenue at reference rate, CHF bn
    ftt_eps=2.5,
    fed_add=3.0,            # federal contribution increase per unit, CHF bn
)
P["beta5"] = P["beta_ann"] ** 5

# ==============================================================================
# 2. OFFICIAL BASELINE DATA  (BSV 20.08.2025, reference scenario, real 2024)
#    year, expenditure, contributions, VAT, federal, other, current balance,
#    investment income, operating result, fund
# ==============================================================================
BSV = np.array([
    [2024, 50941, 38669, 4397, 10290, 362,  2778, 2775, 5553, 55914],
    [2025, 53177, 39506, 4752, 10742, 357,  2180, 1083, 3263, 59121],
    [2026, 58003, 40009, 4807, 11717, 377, -1093, 1297,  205, 59032],
    [2027, 59276, 40624, 4888, 11974, 378, -1412, 1413,    1, 58565],
    [2028, 59839, 41307, 4969, 12087, 375, -1100, 1445,  344, 58387],
    [2029, 61945, 41978, 5052, 12513, 371, -2030, 1462, -568, 57241],
    [2030, 62770, 42660, 5134, 12680, 368, -1929, 1428, -500, 56173],
    [2031, 65208, 43369, 5219, 13172, 364, -3083, 1374,-1709, 53908],
    [2032, 65839, 44076, 5304, 13300, 360, -2800, 1310,-1489, 51885],
    [2033, 68348, 44793, 5391, 13806, 357, -4001, 1227,-2774, 48597],
    [2034, 68741, 45616, 5489, 13886, 353, -3397, 1138,-2258, 45857],
    [2035, 70800, 46300, 5600, 14300, 300, -4200, 1000,-3200, 42200],
    [2036, 71000, 47100, 5700, 14300, 300, -3600,  900,-2600, 39200],
    [2037, 73100, 47800, 5800, 14800, 300, -4400,  800,-3600, 35200],
    [2038, 73000, 48500, 5800, 14800, 300, -3600,  700,-2900, 32000],
    [2039, 75000, 49300, 5900, 15100, 300, -4300,  600,-3700, 28000],
    [2040, 74900, 50000, 6000, 15100, 300, -3400,  500,-2900, 24900],
])
RLS = np.array([11.4, 11.7, 12.6, 12.6, 12.6, 12.8, 12.8, 13.0, 13.0, 13.2,
                13.1, 13.2, 13.1, 13.3, 13.2, 13.1, 13.2]) / 100.0

YEAR0, YEAR1 = 2024, 2140
YRS = np.arange(YEAR0, YEAR1 + 1)
NY = len(YRS)


def _ext(xk, yk):
    return np.interp(YRS, xk, yk)


def build_fiscal():
    E = _ext(BSV[:, 0], BSV[:, 1])
    M = _ext(BSV[:, 0], BSV[:, 3])
    F = _ext(BSV[:, 0], BSV[:, 4])
    O = _ext(BSV[:, 0], BSV[:, 5])
    m_r, f_r, o_r = (M / E)[-1], (F / E)[-1], (O / E)[-1]
    # expenditure ratio (percent of the AHV wage sum): official path, then a
    # demographic hump that peaks around 2060 and declines slowly
    ext_y = np.array([2040., 2050., 2060., 2075., 2090., 2140.])
    ext_r = np.array([13.2, 13.4, 13.5, 13.4, 13.1, 12.8]) / 100.0
    ratio = np.where(YRS <= 2040, _ext(BSV[:, 0], RLS), np.interp(YRS, ext_y, ext_r))
    # official wage sum implied by the ratio, and its growth
    LS_known = E / np.where(YRS <= 2040, _ext(BSV[:, 0], RLS), np.nan)
    g = np.where(YRS <= 2040, 0.016,
                 0.008 + 0.008 * np.exp(-(YRS - 2040) / 12.0))
    LS = np.zeros(NY)
    LS[0] = LS_known[0]
    for i in range(1, NY):
        LS[i] = LS[i - 1] * (1 + g[i])
    LS[:17] = LS_known[:17]
    E = ratio * LS
    E[:17] = _ext(BSV[:, 0], BSV[:, 1])[:17]
    return dict(E=E, LS=LS, ratio=ratio,
                M=np.where(YRS <= 2040, M, m_r * E),
                F=np.where(YRS <= 2040, F, f_r * E),
                O=np.where(YRS <= 2040, O, o_r * E))


FISC = build_fiscal()

# ==============================================================================
# 3. DEMOGRAPHY (5-year periods)
# ==============================================================================
PSI = np.array([0.997, 0.996, 0.995, 0.993, 0.989, 0.983, 0.974, 0.960,
                0.940, 0.910, 0.860, 0.780, 0.660, 0.500, 0.320, 0.200])
N0 = np.array([550., 590., 600., 590., 570., 560., 570., 560.,
               520., 460., 420., 350., 280., 170., 70., 20.])


def demography(inflow=452.0, gamma=0.9975):
    T, J = P["T"], P["J"]
    N = np.zeros((T, J))
    N[0] = N0
    for t in range(T - 1):
        N[t + 1, 1:] = N[t, :-1] * PSI[:-1]
        N[t + 1, 0] = inflow * gamma ** t
    return N


N = demography()                                  # thousands of persons
N65 = N[:, P["ret_age"]:].sum(1)
NWORK = N[:, :P["ret_age"]].sum(1)
DEP = N65 / NWORK

# ==============================================================================
# 4. PRICES, PRODUCTIVITY, WAGE PATH
# ==============================================================================
def alpha_path():
    """Capital (incl. automation rent) share: 0.40 in 2025 -> 0.50 in 2100."""
    t = np.arange(P["T"])
    x = np.clip((t * 5) / 75.0, 0, 1)
    return P["alpha0"] + (P["alpha1"] - P["alpha0"]) * (3 * x ** 2 - 2 * x ** 3)


def wage_and_pension():
    """Annual wage per worker (CHF thousands) and pension per retiree."""
    yrs_per = 2025 + 5 * np.arange(P["T"])
    LS = np.interp(yrs_per, YRS, FISC["LS"])              # CHF m (annual)
    E = np.interp(yrs_per, YRS, FISC["E"])                # CHF m (annual)
    L0 = NWORK * P["l0"]                                   # thousands of FTE
    w_ann = LS / L0                                        # CHF thousands per FTE
    p_ann = E / N65                                        # CHF thousands per retiree
    return w_ann, p_ann


W_ANN, P_ANN = wage_and_pension()


# ==============================================================================
# 5. HOUSEHOLD PROBLEM
#    Exact solution in closed form.  Under GHH preferences the policy is affine
#    in assets, X_j(a) = A_j a + B_j, and the borrowing constraint only truncates
#    the saving function at zero.  Backward recursion on (A_j, B_j) is therefore
#    exact and no numerical grid is required.
# ==============================================================================
def chi0():
    return (1 - P["tau0"]) / P["l0"] ** (1 / P["eta"])


CHI = chi0()


def hours(tau):
    """GHH labour supply with a balanced-growth normalisation of disutility."""
    return np.clip(((1.0 - tau) / CHI) ** P["eta"], 0.0, 1.0)


def solve_households(pol):
    J, T = P["J"], P["T"]
    sig, beta, phi, eta = P["sigma"], P["beta5"], P["phi_b"], P["eta"]
    R5 = (1 + P["r"]) ** 5
    kap = phi ** (1 / sig)
    ncoh = T + J - 1
    coh = np.arange(-(J - 1), T)

    def rnet(t):
        t = min(max(int(t), 0), T - 1)
        return 1.0 + (1 - pol["thetaK"][t]) * (R5 - 1) - 5 * pol["thetaW"][t]

    def Rn(j, t):
        if j <= 1:
            return rnet(t)
        return rnet(t) / max(PSI[max(j - 2, 0)], 1e-9)

    Xp = np.zeros((ncoh, J))
    Cp = np.zeros((ncoh, J))
    Ap = np.zeros((ncoh, J + 1))

    for ci, c in enumerate(coh):
        tt = [min(max(c + j, 0), T - 1) for j in range(J)]
        inr = [0 <= (c + j) < T for j in range(J)]
        earn = np.array([pol["w5"][tt[j]] * pol["l"][tt[j]]
                         if (j + 1 <= P["ret_age"]) else 0.0
                         for j in range(J)])
        pen = np.array([pol["p5"][tt[j]] if (j + 1 >= P["ret_age"] + 1) else 0.0
                        for j in range(J)])
        Rn_j = np.array([Rn(j + 1, tt[j]) for j in range(J)])
        Rn_next = np.array([Rn(j + 2, tt[min(j + 1, J - 1)]) if j + 1 < J else Rn_j[j]
                            for j in range(J)])
        vl = earn * eta / (1.0 + eta)
        wh = earn / (1.0 + eta) - np.array([pol["ls"][tt[j]] if "ls" in pol else 0.0 for j in range(J)])

        # ---- backward recursion on the affine policy --------------------------
        Ac = np.zeros(J)
        Bc = np.zeros(J)
        Cc = np.zeros(J)
        Dc = np.zeros(J)
        Ac[J - 1] = Rn_j[J - 1] / (1.0 + kap)
        Bc[J - 1] = (pen[J - 1] + wh[J - 1]) / (1.0 + kap)
        Cc[J - 1] = kap * Ac[J - 1]
        Dc[J - 1] = kap * Bc[J - 1]
        for j in range(J - 2, -1, -1):
            phi_j = (beta * PSI[j] * Rn_next[j]) ** (-1.0 / sig)
            A, B = Ac[j + 1], Bc[j + 1]
            den = 1.0 + phi_j * A
            Cc[j] = Rn_j[j] / den
            Dc[j] = (pen[j] + wh[j] - phi_j * B) / den
            Ac[j] = phi_j * A * Cc[j]
            Bc[j] = phi_j * (A * Dc[j] + B)

        # ---- forward simulation from zero initial assets ----------------------
        a = 0.0
        for j in range(J):
            Ap[ci, j] = a
            an = Cc[j] * a + Dc[j]
            if an < 0.0:
                an = 0.0
                X = Rn_j[j] * a + pen[j] + wh[j]
                cj = Rn_j[j] * a + earn[j] + pen[j]
            else:
                X = Ac[j] * a + Bc[j]
                cj = X + vl[j]
            Xp[ci, j] = X
            Cp[ci, j] = cj
            a = an
        Ap[ci, J] = a

    return dict(coh=coh, X=Xp, C=Cp, A=Ap)


def lifetime_utility(Xpath):
    J, sig, beta = P["J"], P["sigma"], P["beta5"]
    disc = np.ones(J)
    for j in range(1, J):
        disc[j] = disc[j - 1] * beta * PSI[j - 1]
    U = (Xpath ** (1 - sig) / (1 - sig)) @ disc
    kap = P["phi_b"] ** (1 / sig)
    U = U + disc[-1] * P["phi_b"] * (kap * Xpath[:, -1]) ** (1 - sig) / (1 - sig)
    return U


# ==============================================================================
# 6. AGGREGATION
# ==============================================================================
def aggregate(sol, pol):
    """Labour input, wage sum, wealth, bequests, capital income."""
    T, J = P["T"], P["J"]
    coh, X, A = sol["coh"], sol["X"], sol["A"]
    L = np.zeros(T)
    W = np.zeros(T)
    K = np.zeros(T)
    Bq = np.zeros(T)       # bequests (assets left at death), annualised
    for t in range(T):
        for ci, c in enumerate(coh):
            j = t - c + 1                      # age group index at period t
            if 1 <= j <= J:
                n = N[t, j - 1]
                if j <= P["ret_age"]:
                    L[t] += n * pol["l"][t] / 1000.0            # millions of FTE
                    W[t] += n * pol["l"][t] * pol["w5"][t] / 5000.0  # CHF bn, annual
                K[t] += n * A[ci, j - 1] / 1000.0               # CHF bn
                Bq[t] += n * A[ci, j - 1] * (1 - PSI[j - 1]) / 1000.0
    return dict(L=L, W=W, K=K, Bq=Bq / 5.0)


# ==============================================================================
# 7. FISCAL ENGINE
# ==============================================================================
def annualised(x, yrs_per=None):
    yrs_per = 2025 + 5 * np.arange(P["T"]) if yrs_per is None else yrs_per
    return np.interp(YRS, yrs_per, x, left=x[0], right=x[-1])


def instrument_revenue(name, u, t5, agg, alpha):
    """Revenue of instrument `name` at multiple `u` of the reference rate.
       Returns an array over the 5-year periods (CHF bn, annual)."""
    yrs_per = 2025 + 5 * np.arange(P["T"])
    t_ann = np.interp(yrs_per, YRS, np.arange(NY), left=0, right=NY - 1)
    fade = (1 - P["mo_erosion"]) ** (yrs_per - 2025.0)
    if name == "MO":
        return P["mo_total"] * P["mo_free"] * fade * u
    if name == "MOS":      # surcharge on the mineral oil tax rate
        return P["mo_total"] * fade * u * (1 - P["mo_eps"] * u)
    if name == "K":
        base = P["capital_share_hh"] * alpha * (agg["W"] / (1 - alpha))
        return 0.01 * u * base
    if name == "W":
        return 0.0033 * u * P["wealth_share"] * agg["K"]
    if name == "I":
        return 0.10 * u * P["inherit_share"] * agg["Bq"]
    if name == "FTT":
        return P["ftt_gross"] * u * max(0.0, 1 - P["ftt_eps"] * (u - 1))
    if name == "F":
        return P["fed_add"] * u * np.ones(P["T"])
    raise KeyError(name)


def fund_path(rev5, E_ann):
    """Given annual revenue (bn) and annual expenditure, compute the fund and the
       two sustainability indicators. rev5 is over 5-year periods."""
    yrs_per = 2025 + 5 * np.arange(P["T"])
    rev = np.interp(YRS, yrs_per, rev5, left=rev5[0], right=rev5[-1])
    fund = np.zeros(NY)
    fund[0] = P["fund_2025"]
    for i in range(1, NY):
        fund[i] = fund[i - 1] * (1 + P["r_f"]) + rev[i] - E_ann[i]
    return fund


def sustainability(rev5):
    E = np.interp(YRS, BSV[:, 0], BSV[:, 1], left=BSV[0, 1], right=np.nan)
    E[:17] = BSV[:, 1]
    rev = np.interp(YRS, 2025 + 5 * np.arange(P["T"]), rev5,
                    left=rev5[0], right=rev5[-1])
    defi = E - rev
    fund = np.zeros(NY)
    fund[0] = P["fund_2025"]
    for i in range(1, NY):
        fund[i] = fund[i - 1] * (1 + P["r_f"]) - defi[i]
    # (i) statutory reserve rule up to the constraint horizon
    mask = (YRS >= 2026) & (YRS <= P["constraint_horizon"])
    ok_reserve = bool(np.all(fund[mask] >= P["reserve_rule"] * E[mask]))
    min_ratio = float(np.min(fund[mask] / E[mask]))
    # (ii) intertemporal budget constraint, terminal perpetuity
    disc = (1 + P["r_f"]) ** -(YRS - 2025)
    pv = float(np.sum(defi[1:] * disc[1:]))
    tail = float(np.mean(defi[-5:])) / P["r_f"] * disc[-1]
    G0 = pv + tail - P["fund_2025"]
    return dict(ok=ok_reserve and G0 <= 0, ok_reserve=ok_reserve, G0=G0,
                min_ratio=min_ratio, fund=fund, defi=defi, pv=pv)


# ==============================================================================
# 8. SCENARIOS
# ==============================================================================
def make_policy(tau, thK=0.0, thW=0.0, alpha=None):
    T = P["T"]
    alpha = alpha_path() if alpha is None else alpha
    l = np.array([hours(tau[t]) for t in range(T)])
    W = (N[:, :P["ret_age"]].sum(1) * l * W_ANN) / 1000.0
    w5 = 5.0 * W_ANN
    p5 = 5.0 * P_ANN
    return dict(tau=tau, thetaK=np.full(T, thK), thetaW=np.full(T, thW),
                l=l, W=W, w5=w5, p5=p5, alpha=alpha)


def run(tau, thK=0.0, thW=0.0):
    pol = make_policy(tau, thK, thW)
    sol = solve_households(pol)
    agg = aggregate(sol, pol)
    U = lifetime_utility(sol["X"])
    return pol, sol, agg, U


if __name__ == "__main__":
    # sanity checks
    pol = make_policy(np.full(P["T"], P["tau0"]))
    sol = solve_households(pol)
    agg = aggregate(sol, pol)
    print("workers 2025 (m):", round(float(agg["L"][0]), 3))
    print("wage sum 2025 (bn):", round(float(agg["W"][0]), 1))
    print("wealth 2025 (bn):", round(float(agg["K"][0]), 1))
    print("bequests 2025 (bn/yr):", round(float(agg["Bq"][0]), 1))
    print("X first cohort first period:", np.round(sol["X"][:, 0], 1))
    print("assets at 65:", np.round(sol["A"][:5, 9], 1))
    print("dep ratio 2025/2050/2100:", round(DEP[0], 3), round(DEP[5], 3), round(DEP[15], 3))
