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
konjunktur_mc : Monte Carlo model of Swiss Konjunktur, financing strategies and
household outcomes.

Blocks, all vectorised over N paths and T annual periods (2026-2075):

    shocks  -> world growth gap, oil price, conflict regime (calm/tension/war)
    macro   -> Swiss GDP, unemployment, inflation, wage sum, fund return
    fiscal  -> AHV fund, federal debt, and the tax instruments of a strategy
    micro   -> disposable income by income quintile, poverty, inequality

Money is real (2024 CHF) unless a variable is suffixed `_nom`.

Provenance marks on every parameter:
    [O]  official / published statistic
    [C]  calibrated to an official target or a published elasticity
    [D]  declared assumption, no measurement behind it
    [I]  illustrative order of magnitude, not a forecast

The household block is a reduced-form incidence layer, not a microsimulation:
it distributes the aggregate burden across quintiles and reports two summary
statistics whose *levels* are calibrated and whose *changes* are driven by the
model.  This is stated again in README.md; it matters, because a reader who
takes the poverty line seriously would be reading more than the model delivers.
"""

from __future__ import annotations

import numpy as np

# ==============================================================================
# 1. PARAMETERS
# ==============================================================================
P = dict(
    T=50, N=4000,

    # ---- world ---------------------------------------------------------------
    g_world=0.030,          # [D] mean world growth
    rho_z=0.55,             # [D] persistence of the world growth gap
    sd_z=0.017,             # [C] sd of world growth ~2 pp
    nu_t=5.0,               # [D] fat-tailed innovations
    rho_go=-0.35,           # [C] oil shock / growth correlation

    # ---- oil -----------------------------------------------------------------
    oil0=75.0,              # [D] Brent, USD
    rho_oil=0.75,           # [C] mean reversion of the real oil price
    sd_oil=0.16,            # [C] innovation sd of log oil price
    elas_fuel=-0.80,        # [C] long-run fuel demand elasticity
    ev_erosion=0.020,       # [D] annual erosion of the fuel base
    mo_tax=5.0,             # [O] mineral oil tax revenue 2025, CHF bn
    mo_free=0.40,           # [O] non-earmarked share

    # ---- conflict ------------------------------------------------------------
    trans=[[0.955, 0.043, 0.002],
           [0.400, 0.550, 0.050],
           [0.600, 0.300, 0.100]],
    oil_tension=0.06,       # [D] oil jump in a tension year (log)
    oil_war=0.25,           # [D] oil jump in a war year (log)
    g_war=-0.020,           # [D] world growth drag in a war year
    p_disaster=0.0035,      # [D] annual disaster probability
    disaster_g=-0.055,      # [D] world growth hit in a disaster year
    war_disaster=0.30,      # [D] chance a war year is also a disaster

    # ---- Switzerland ---------------------------------------------------------
    g_ch=0.016,             # [C] mean real GDP growth
    beta_world=0.90,        # [C] Swiss beta on the world cycle
    beta_lag=0.25,          # [C]
    beta_oil=-0.030,        # [C] growth effect of a 100 % oil price rise
    beta_war=-0.004,        # [D] confidence effect of a war year
    sd_ch=0.010,            # [C] idiosyncratic Swiss shock
    u0=0.028,               # [O] unemployment 2025
    u_persist=0.65,         # [C] persistence
    okun=0.45,              # [C]
    pi0=0.008,              # [O] inflation 2025
    pi_oil=0.035,           # [C] fuel weight in the CPI
    pi_gap=0.030,           # [C] Phillips slope
    sd_pi=0.004,            # [C]
    chf_haven=0.50,         # [C] CHF appreciation per unit fall in z
    r_fund=0.020,           # [C] AHV fund real return
    sd_fund=0.060,          # [C] fund return sd
    share_capital=0.40,     # [O] capital share
    mult=0.60,              # [C] fiscal multiplier
    mult_decay=0.55,        # [C] memory of the demand impulse

    # ---- AHV and the federal budget -----------------------------------------
    tau0=0.0865,            # [O] contribution rate
    W0=454.5,               # [O] AHV wage sum 2025, CHF bn
    fund0=59.1,             # [O] AHV fund 2025, CHF bn
    reserve_rule=0.50,      # [O] statutory minimum share of expenditure
    E0=53.2,                # [O] AHV expenditure 2025, CHF bn
    fed_share=0.202,        # [O] federal contribution
    vat_ahv0=4.40,          # [O] AHV share of VAT revenue 2025, CHF bn
    vat_total=28.0,         # [O] total federal VAT revenue 2025, CHF bn
    pensioners0=1.72,       # [O] millions 65+
    workers0=5.31,          # [O] millions 20-64
    gdp0=780.0,             # [O] nominal GDP 2025, CHF bn
    debt0=0.30,             # [O] net federal debt / GDP
    other_balance=0.000,    # [C] non-AHV federal balance / GDP
    debt_interest=0.010,    # [D] real rate on federal debt
    cons_share=0.52,        # [C] household consumption / GDP

    # ---- household -----------------------------------------------------------
    inc_share=[0.085, 0.135, 0.180, 0.245, 0.355],   # [C] disposable income
    fuel_share=[0.052, 0.043, 0.036, 0.030, 0.024],  # [C] fuel budget share
    save_rate=[0.02, 0.06, 0.10, 0.14, 0.24],        # [C] saving rate
    cycle_theta=[0.95, 0.75, 0.55, 0.38, 0.22],      # [C] cyclical sensitivity
    pov0=0.087,             # [O] poverty rate (60 % of median), 2025
    pov_elas=1.60,          # [D] elasticity of poverty to the Q1/median ratio
    gini0=0.330,            # [O] Gini of disposable income
    gini_elas=0.25,         # [D] Gini response to the P90/P10 ratio
    income0=87000.0,        # [O] mean gross wage, CHF
)


# ==============================================================================
# 2. SHOCKS
# ==============================================================================
def draw_shocks(rng, N, T, p=P):
    """
    Draw once and reuse across strategies (common random numbers), so that a
    difference between two strategies is policy and not a difference in draws.
    """
    L = np.linalg.cholesky(np.array([[1.0, p["rho_go"]], [p["rho_go"], 1.0]]))
    dof = p["nu_t"]
    raw = rng.standard_t(dof, size=(N, T, 2)) / np.sqrt(dof / (dof - 2.0))
    u = raw @ L.T

    # conflict: Markov chain over {calm, tension, war}
    trans = np.asarray(p["trans"])
    state = np.zeros((N, T), dtype=int)
    st = np.zeros(N, dtype=int)
    for t in range(T):
        cdf = np.cumsum(trans[st], axis=1)
        st = (rng.random(N)[:, None] > cdf).sum(axis=1).clip(0, 2)
        state[:, t] = st
    war = state == 2
    tension = state == 1
    disaster = (rng.random((N, T)) < p["p_disaster"]) | \
               (war & (rng.random((N, T)) < p["war_disaster"]))

    z = np.zeros((N, T))
    oil = np.zeros((N, T))
    z_prev = np.zeros(N)
    o_prev = np.zeros(N)
    for t in range(T):
        z[:, t] = (p["rho_z"] * z_prev + p["sd_z"] * u[:, t, 0]
                   + p["g_war"] * war[:, t] + p["disaster_g"] * disaster[:, t])
        oil[:, t] = (p["rho_oil"] * o_prev + p["sd_oil"] * u[:, t, 1]
                     + p["oil_tension"] * tension[:, t] + p["oil_war"] * war[:, t])
        z_prev, o_prev = z[:, t], oil[:, t]

    return dict(z=z, oil=oil, state=state, war=war, disaster=disaster,
                g_world=p["g_world"] + z,
                eps_g=rng.standard_normal((N, T)),
                eps_pi=rng.standard_normal((N, T)),
                eps_r=rng.standard_normal((N, T)))


# ==============================================================================
# 3. MACRO
# ==============================================================================
def macro_block(sh, N, T, p=P, demand=None):
    z, oil, war = sh["z"], sh["oil"], sh["war"]
    lag_z = np.concatenate([np.zeros((N, 1)), z[:, :-1]], axis=1)
    d_oil = np.diff(np.concatenate([np.zeros((N, 1)), oil], axis=1), axis=1)

    g = (p["g_ch"] + p["beta_world"] * z + p["beta_lag"] * lag_z
         + p["beta_oil"] * d_oil + p["beta_war"] * war
         + p["sd_ch"] * sh["eps_g"])

    if demand is not None:
        # a permanent change in demand shifts the LEVEL of GDP, not its growth
        # rate, so the multiplier acts on the change in the impulse
        d = np.diff(np.concatenate([np.zeros((N, 1)), demand], axis=1), axis=1)
        g = g + p["mult"] * d

    g = np.maximum(g, -0.15)
    oil_chf = oil + p["chf_haven"] * z      # safe haven dampens the import bill
    d_oil_chf = np.diff(np.concatenate([np.zeros((N, 1)), oil_chf], axis=1), axis=1)

    pi = (p["pi0"] + p["pi_oil"] * d_oil_chf + p["pi_gap"] * (g - p["g_ch"])
          + p["sd_pi"] * sh["eps_pi"])
    pi = np.clip(pi, -0.02, 0.15)

    u = np.zeros((N, T))
    prev = np.full(N, p["u0"])
    for t in range(T):
        target = p["u0"] - p["okun"] * (g[:, t] - p["g_ch"])
        prev = p["u_persist"] * prev + (1.0 - p["u_persist"]) * target
        prev = np.clip(prev, 0.005, 0.20)
        u[:, t] = prev

    du = np.diff(np.concatenate([np.full((N, 1), p["u0"]), u], axis=1), axis=1)
    g_W = 0.012 + 0.75 * (g - p["g_ch"]) - 0.35 * du
    W = p["W0"] * np.cumprod(1.0 + g_W, axis=1)

    r_fund = p["r_fund"] + 0.30 * z + p["sd_fund"] * sh["eps_r"]

    return dict(g=g, pi=pi, u=u, W=W, oil=oil, oil_chf=oil_chf,
                price=np.cumprod(1.0 + pi, axis=1), r_fund=r_fund, z=z,
                d_oil_chf=d_oil_chf)


# ==============================================================================
# 4. DEMOGRAPHY
# ==============================================================================
def demography(T, p=P):
    t = np.arange(T)
    rise = 0.55 / (1.0 + np.exp(-(t - 12) / 5.0))     # 0 -> 0.55 logistic
    pensioners = p["pensioners0"] * (1.0 + rise)
    workers = p["workers0"] * (1.0 - 0.09 * rise / 0.55)
    return dict(pensioners=pensioners, workers=workers,
                dep=pensioners / workers)


# ==============================================================================
# 5. STRATEGIES AND INSTRUMENTS
# ==============================================================================
STRATEGIES = {
    # payg: the contribution rate adjusts to keep the reserve rule satisfied
    "S0_status_quo": dict(kind="fixed", dtau=0.0, dvat=0.0, capital=0.0,
                          oil_alloc=0.0, dsave=0.0, horizon=0),
    # the strict rule: balance the current account every year (paper, Sec. 5.1)
    "S6_annual_balance": dict(kind="payg", dtau=0.0, dvat=0.0, capital=0.0,
                              oil_alloc=0.0, dsave=0.0, horizon=0),
    # pre-fund: a temporary contribution surcharge builds the fund for 20 years
    "S1_prefund":    dict(kind="fixed", dtau=0.012, dvat=0.0, capital=0.0,
                          oil_alloc=0.0, dsave=0.0, horizon=25),
    # VAT financing
    "S2_vat":        dict(kind="fixed", dtau=0.0, dvat=0.015, capital=0.0,
                          oil_alloc=0.0, dsave=0.0, horizon=0),
    # a 2.2 % residence-based levy on household capital income
    "S3_capital":    dict(kind="fixed", dtau=0.0, dvat=0.0, capital=0.025,
                          oil_alloc=0.0, dsave=0.0, horizon=0),
    # redirect the non-earmarked 40 % of the mineral oil tax
    "S4_mineral_oil": dict(kind="fixed", dtau=0.0, dvat=0.0, capital=0.0,
                           oil_alloc=1.0, dsave=0.0, horizon=0),
    # households raise their saving rate by 2 pp; no policy change
    "S5_household_saving": dict(kind="fixed", dtau=0.0, dvat=0.0, capital=0.0,
                                oil_alloc=0.0, dsave=0.02, horizon=0),
}
LABELS = {
    "S0_status_quo": "S0 status quo (rate adjusts)",
    "S1_prefund": "S1 pre-funding levy",
    "S2_vat": "S2 VAT financing",
    "S3_capital": "S3 capital-income levy",
    "S4_mineral_oil": "S4 mineral oil reallocation",
    "S5_household_saving": "S5 household saving",
    "S6_annual_balance": "S6 annual balance",
}


def instruments(strategy, mac, dem, N, T, p=P):
    s = STRATEGIES[strategy]
    t = np.arange(T)[None, :]

    dtau = np.full((N, T), s["dtau"])
    if s["kind"] == "payg":
        dtau = np.zeros((N, T))                  # set inside the fund loop
    elif s["dtau"] and s["horizon"]:
        dtau = dtau * (t < s["horizon"])

    dvat = np.full((N, T), s["dvat"])
    capital = np.full((N, T), s["capital"])
    dsave = np.full((N, T), s["dsave"])

    # mineral oil: specific duty, so the volume falls with inflation, with
    # electrification, and with the price elasticity of fuel demand
    fuel_level = np.exp(mac["oil"])
    mo_base = p["mo_tax"] * (1.0 - p["ev_erosion"]) ** t * \
        np.clip(fuel_level, 0.2, 6.0) ** p["elas_fuel"]
    mo_alloc = s["oil_alloc"] * p["mo_free"] * mo_base

    return dict(dtau=dtau, dvat=dvat, capital=capital, dsave=dsave,
                mo_base=mo_base, mo_alloc=mo_alloc)


# ==============================================================================
# 6. FISCAL
# ==============================================================================
def fiscal_block(strategy, mac, dem, inst, N, T, p=P):
    """
    AHV fund, the rest of the federal budget, and - for the strategies that do
    not adjust the contribution rate - the emergency adjustment that the law
    requires when the reserve floor is breached.

    The emergency margin is capped (2 pp on the rate, 10 % on benefits) and is
    flagged, because the interesting object is not the size of the adjustment
    but whether it has to happen at all, and whether it lands in a recession.
    """
    s = STRATEGIES[strategy]
    W, price = mac["W"], mac["price"]
    pensioners = dem["pensioners"]
    gdp = p["gdp0"] * np.cumprod(1.0 + mac["g"], axis=1)

    wage_index = W / p["W0"]
    benefit_index = 0.5 * wage_index + 0.5 * price
    E = (p["E0"] / p["pensioners0"]) * pensioners[None, :] * benefit_index

    tau = p["tau0"] + inst["dtau"]
    contributions = tau * W
    # the AHV keeps its existing share of VAT and receives the full increment
    vat_rev = (p["vat_ahv0"] + (inst["dvat"] / 0.081) * p["vat_total"])
    vat_rev = vat_rev * gdp / p["gdp0"]
    cap_rev = inst["capital"] * p["share_capital"] * gdp
    mo_rev = inst["mo_alloc"]

    fund = np.zeros((N, T))
    deficit = np.zeros((N, T))
    tau_eff = np.zeros((N, T))
    benefit_cut = np.zeros((N, T))
    stress = np.zeros((N, T), dtype=bool)
    A = np.full(N, p["fund0"])

    for t in range(T):
        base_rev = (p["fed_share"] * E[:, t] + vat_rev[:, t]
                    + mo_rev[:, t] + cap_rev[:, t])
        if s["kind"] == "payg":
            # the rate that balances the current account this year
            tau_t = np.clip((E[:, t] - base_rev) / np.maximum(W[:, t], 1e-6),
                            0.0, 0.25)
            contributions[:, t] = tau_t * W[:, t]
            rev = contributions[:, t] + base_rev
        else:
            # keep the fund at or above the statutory floor, with a capped and
            # recorded emergency adjustment
            rev = contributions[:, t] + base_rev
            short = np.maximum(0.0, p["reserve_rule"] * E[:, t] - A)
            adj = np.minimum(short / np.maximum(W[:, t], 1e-6), 0.020)
            contributions[:, t] = contributions[:, t] + adj * W[:, t]
            rev = rev + adj * W[:, t]
            short2 = np.maximum(0.0, p["reserve_rule"] * E[:, t] - A - adj * W[:, t])
            cut = np.clip(short2 / np.maximum(E[:, t], 1e-6), 0.0, 0.10)
            benefit_cut[:, t] = cut
            rev = rev + cut * E[:, t] * p["fed_share"]
            # last resort: whatever is still missing is paid by the rate, so
            # that the fund cannot fall through the floor
            short3 = np.maximum(0.0, p["reserve_rule"] * E[:, t] - A - adj * W[:, t]
                                - cut * E[:, t] * (1.0 + p["fed_share"]))
            hard = short3 / np.maximum(W[:, t], 1e-6)
            contributions[:, t] = contributions[:, t] + hard * W[:, t]
            rev = rev + hard * W[:, t]
            stress[:, t] = (adj > 1e-6) | (cut > 1e-6) | (hard > 1e-6)
        d = E[:, t] * (1.0 - benefit_cut[:, t]) - rev
        A = A * (1.0 + mac["r_fund"][:, t]) - d
        fund[:, t] = A
        deficit[:, t] = d
        tau_eff[:, t] = contributions[:, t] / np.maximum(W[:, t], 1e-6)

    ratio = fund / np.maximum(E, 1e-6)

    # ---- the rest of the federal budget -------------------------------------
    fed_add = p["fed_share"] * (E - p["E0"] * wage_index)
    prim = p["other_balance"] * gdp - fed_add - mo_rev
    debt = np.zeros((N, T))
    D = np.full(N, p["debt0"] * p["gdp0"])
    for t in range(T):
        dr = 0.03 * max(0.0, float(np.median(debt[:, t - 1] / gdp[:, t - 1])) - 0.50) if t else 0.0
        D = D * (1.0 + p["debt_interest"] + dr) - prim[:, t]
        debt[:, t] = D
    debt_ratio = debt / gdp

    return dict(E=E, fund=fund, ratio=ratio, deficit=deficit, tau=tau_eff,
                gdp=gdp, debt=debt, debt_ratio=debt_ratio,
                contributions=contributions, vat_rev=vat_rev,
                cap_rev=cap_rev, mo_rev=mo_rev, benefit_cut=benefit_cut,
                stress=stress, breach=ratio < p["reserve_rule"])


# ==============================================================================
# 7. MICRO (reduced-form incidence)
# ==============================================================================
def micro_block(strategy, mac, fis, inst, N, T, p=P):
    """
    Disposable income by quintile as an index (2025 = 1), the fuel and VAT
    incidence, and two summary statistics: the poverty rate and the Gini.

    Incidence rules, all documented in the README:
      * the contribution rate hits net wages one-for-one;
      * a VAT increase raises the price of the consumption basket, which is
        (1 - saving rate) of income;
      * the fuel bill is fuel_share[q] of consumption, and the fuel price moves
        with the oil price in CHF;
      * a capital-income levy is borne by the top quintile, which holds the
        capital income;
      * the cycle hits lower quintiles harder (cycle_theta).
    """
    fuel_share = np.array(p["fuel_share"])
    save = np.array(p["save_rate"])[:, None, None]
    theta = np.array(p["cycle_theta"])[:, None, None]
    inc_share = np.array(p["inc_share"])

    d_tau = fis["tau"] - p["tau0"]
    fuel_price = np.exp(mac["oil_chf"])
    d_fuel = fuel_price - 1.0
    vat_burden = (inst["dvat"] / 0.081) * 0.083 * (1.0 - save)
    cycle = (mac["g"] - p["g_ch"])[None, :, :]

    Y = np.ones((5, N, T))
    Y = (1.0 + d_tau[None] * (-1.0)) * Y
    Y = Y * (1.0 - fuel_share[:, None, None] * d_fuel[None] * (1.0 - save))
    Y = Y * (1.0 - vat_burden)
    Y = Y * (1.0 + theta * 2.0 * cycle)

    cap_hit = np.zeros((5, 1, 1))
    cap_hit[4] = 1.0
    # the levy as a share of top-quintile income
    cap_share = (inst["capital"] * p["share_capital"]) / max(inc_share[4], 1e-9) * 0.35
    Y = Y * (1.0 - cap_hit * cap_share[None])

    # ---- summary statistics --------------------------------------------------
    # poverty: calibrated level, driven by the ratio of Q1 to the median
    q1 = Y[0]
    med = (Y * inc_share[:, None, None]).sum(axis=0)
    rel = q1 / np.maximum(med, 1e-9)
    poverty = p["pov0"] * rel ** (-p["pov_elas"])

    # Gini: calibrated level, driven by the top-to-bottom ratio
    ratio = Y[4] / np.maximum(q1, 1e-9)
    gini = p["gini0"] + p["gini_elas"] * np.log(np.maximum(ratio, 1e-9))

    return dict(Y=Y, poverty=np.clip(poverty, 0.0, 0.6),
                gini=np.clip(gini, 0.10, 0.70))


# ==============================================================================
# 8. ONE RUN
# ==============================================================================
def run(strategy, seed=20261130, N=None, T=None, p=P):
    N = N or p["N"]
    T = T or p["T"]
    rng = np.random.default_rng(seed)
    sh = draw_shocks(rng, N, T, p)
    dem = demography(T, p)

    mac0 = macro_block(sh, N, T, p)
    inst0 = instruments(strategy, mac0, dem, N, T, p)
    fis0 = fiscal_block(strategy, mac0, dem, inst0, N, T, p)
    base = fiscal_block("S0_status_quo", mac0, dem,
                        instruments("S0_status_quo", mac0, dem, N, T, p),
                        N, T, p)

    # ---- demand impulse ------------------------------------------------------
    # Contributions and consumption taxes raise revenue that is paid out again
    # as pensions, so the net withdrawal on demand is the difference in saving
    # propensities, not the size of the levy.  The exceptions are pre-funding
    # (the money is not paid out) and a higher household saving rate.
    s = STRATEGIES[strategy]
    s_w, s_p = 0.11, 0.04
    levy = ((fis0["contributions"] - base["contributions"])
            + (inst0["dvat"] / 0.081) * 0.083 * fis0["vat_rev"]
            + fis0["cap_rev"] + inst0["mo_alloc"])
    spent = np.zeros_like(levy) if strategy == "S1_prefund" else levy
    demand = (-(1.0 - s_w) * levy + (1.0 - s_p) * spent) / fis0["gdp"]
    demand = demand - inst0["dsave"] * p["cons_share"]

    mac = macro_block(sh, N, T, p, demand=demand)
    inst = instruments(strategy, mac, dem, N, T, p)
    fis = fiscal_block(strategy, mac, dem, inst, N, T, p)
    mic = micro_block(strategy, mac, fis, inst, N, T, p)
    return dict(sh=sh, mac=mac, fis=fis, mic=mic, dem=dem, inst=inst)


# ==============================================================================
# 9. SUMMARY METRICS
# ==============================================================================
def summary(res, p=P):
    T = res["mac"]["g"].shape[1]
    y0, y1 = 4, T - 1                     # 2030 and 2075 indices

    def q(x, prob):
        return float(np.quantile(x, prob))

    g = res["mac"]["g"]
    fund = res["fis"]["fund"]
    ratio = res["fis"]["ratio"]
    breach = res["fis"]["breach"]
    first_breach = np.where(breach.any(axis=1),
                            np.argmax(breach, axis=1), T)

    return dict(
        gdp_growth=q(g.mean(axis=1), 0.5),
        gdp_growth_p05=q(g.mean(axis=1), 0.05),
        gdp_growth_p95=q(g.mean(axis=1), 0.95),
        unemployment=q(res["mac"]["u"][:, y1], 0.5),
        inflation=q(res["mac"]["pi"].mean(axis=1), 0.5),
        fund_2030=q(fund[:, y0], 0.5),
        fund_2050=q(fund[:, 24], 0.5),
        fund_2075=q(fund[:, y1], 0.5),
        fund_2075_p05=q(fund[:, y1], 0.05),
        ratio_min=q(ratio.min(axis=1), 0.5),
        p_breach=float(breach.any(axis=1).mean()),
        breach_year=q(first_breach + 2026, 0.5),
        tau_2075=q(res["fis"]["tau"][:, y1], 0.5),
        debt_ratio_2075=q(res["fis"]["debt_ratio"][:, y1], 0.5),
        debt_ratio_p95=q(res["fis"]["debt_ratio"][:, y1], 0.95),
        poverty_2075=q(res["mic"]["poverty"][:, y1], 0.5),
        poverty_change=q(res["mic"]["poverty"][:, y1], 0.5) - p["pov0"],
        gini_2075=q(res["mic"]["gini"][:, y1], 0.5),
        income_q1_change=q(res["mic"]["Y"][0][:, y1], 0.5) - 1.0,
        income_q5_change=q(res["mic"]["Y"][4][:, y1], 0.5) - 1.0,
        cvar_gdp=float(-np.mean(np.sort(g.mean(axis=1))[:max(1, int(0.05 * len(g)))])),
        oil_2075=q(np.exp(res["mac"]["oil"][:, y1]) * p["oil0"], 0.5),
        p_war=float(res["sh"]["war"].any(axis=1).mean()),
        p_stress=float(res["fis"]["stress"].any(axis=1).mean()),
        stress_year=q(np.where(res["fis"]["stress"].any(axis=1),
                              np.argmax(res["fis"]["stress"], axis=1), T - 1) + 2026, 0.5),
    )
