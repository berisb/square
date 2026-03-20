"""
Risk management metrics.

Metrics implemented
-------------------
Drawdown analysis
    maximum_drawdown, drawdown_series, drawdown_details,
    average_drawdown, ulcer_index, pain_index, pain_ratio

Value at Risk (VaR)
    historical_var, parametric_var, cornish_fisher_var, monte_carlo_var

Expected Shortfall / CVaR
    historical_cvar, parametric_cvar, monte_carlo_cvar

Distribution statistics
    skewness, excess_kurtosis, tail_ratio, jarque_bera_test

Correlation & factor risk
    correlation_matrix, rolling_correlation, semi_variance,
    conditional_beta (bear/bull market beta)

Concentration risk
    herfindahl_index, effective_n

Stress metrics
    worst_n_days, best_n_days, consecutive_losses, tail_loss_ratio

Summary
    compute_all_risk_metrics
"""

from __future__ import annotations

import warnings
from typing import Optional

import numpy as np
import pandas as pd
from scipy import stats


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _validate(returns: pd.Series) -> pd.Series:
    returns = returns.dropna()
    if returns.empty:
        raise ValueError("Return series is empty after dropping NaN values.")
    return returns


# ---------------------------------------------------------------------------
# Drawdown analysis
# ---------------------------------------------------------------------------

def drawdown_series(returns: pd.Series) -> pd.Series:
    """Return a series of drawdowns (current loss from peak, as a decimal ≤ 0)."""
    r = _validate(returns)
    wealth = (1 + r).cumprod()
    peak = wealth.cummax()
    return (wealth / peak - 1).rename("drawdown")


def maximum_drawdown(returns: pd.Series) -> float:
    """Maximum drawdown (negative decimal, e.g. -0.20 = -20%)."""
    dd = drawdown_series(returns)
    return float(dd.min())


def drawdown_details(returns: pd.Series) -> pd.DataFrame:
    """
    Return a DataFrame with one row per distinct drawdown period.
    Columns: start, valley, end, drawdown_pct, duration_days, recovery_days
    """
    r = _validate(returns)
    wealth = (1 + r).cumprod()
    peak = wealth.cummax()
    dd = wealth / peak - 1

    in_dd = False
    periods = []
    start = valley = None
    valley_val = 0.0

    for date, val in dd.items():
        if val < 0:
            if not in_dd:
                in_dd = True
                start = date
                valley = date
                valley_val = val
            elif val < valley_val:
                valley = date
                valley_val = val
        else:
            if in_dd:
                end = date
                dur = (valley - start).days if hasattr(valley - start, "days") else len(r[start:valley])
                rec = (end - valley).days if hasattr(end - valley, "days") else len(r[valley:end])
                periods.append({
                    "start": start,
                    "valley": valley,
                    "end": end,
                    "drawdown_pct": valley_val * 100,
                    "duration_days": dur,
                    "recovery_days": rec,
                })
                in_dd = False

    # Drawdown still open at end of period
    if in_dd:
        periods.append({
            "start": start,
            "valley": valley,
            "end": None,
            "drawdown_pct": valley_val * 100,
            "duration_days": (valley - start).days if hasattr(valley - start, "days") else None,
            "recovery_days": None,
        })

    df = pd.DataFrame(periods)
    if not df.empty:
        df.sort_values("drawdown_pct", inplace=True)
    return df


def average_drawdown(returns: pd.Series) -> float:
    """Mean of all distinct drawdown lows (negative decimal)."""
    details = drawdown_details(returns)
    if details.empty:
        return 0.0
    return float(details["drawdown_pct"].mean() / 100)


def ulcer_index(returns: pd.Series) -> float:
    """
    Ulcer Index = RMS of drawdown series.
    Lower is better.  Captures both depth and duration of drawdowns.
    """
    dd = drawdown_series(returns)
    return float(np.sqrt((dd ** 2).mean()))


def pain_index(returns: pd.Series) -> float:
    """
    Pain Index = mean absolute drawdown.
    Similar to ulcer index but uses mean instead of RMS.
    """
    dd = drawdown_series(returns)
    return float(dd.abs().mean())


def pain_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """
    Pain Ratio = annualized excess return / Pain Index.
    Analogous to Sharpe but penalises sustained drawdowns rather than volatility.
    """
    from performance_metrics import cagr  # local to avoid circular at module load
    pi = pain_index(returns)
    if pi == 0:
        return np.nan
    ann_ret = cagr(returns, trading_days_per_year)
    return float((ann_ret - risk_free_rate) / pi)


# ---------------------------------------------------------------------------
# Value at Risk (VaR)
# ---------------------------------------------------------------------------

def historical_var(returns: pd.Series, confidence: float = 0.95) -> float:
    """
    Historical (non-parametric) VaR at given confidence level.
    Returns the loss at the (1 − confidence) quantile (positive = loss).
    """
    r = _validate(returns)
    return float(-np.percentile(r, (1 - confidence) * 100))


def parametric_var(
    returns: pd.Series,
    confidence: float = 0.95,
    trading_days_per_year: int = 252,
) -> float:
    """
    Parametric (Gaussian) daily VaR.
    Assumes returns are normally distributed.
    Returns positive loss value.
    """
    r = _validate(returns)
    z = stats.norm.ppf(1 - confidence)
    return float(-(r.mean() + z * r.std(ddof=1)))


def cornish_fisher_var(
    returns: pd.Series,
    confidence: float = 0.95,
) -> float:
    """
    Modified VaR using the Cornish-Fisher expansion to account for
    skewness (S) and excess kurtosis (K).
    """
    r = _validate(returns)
    z = stats.norm.ppf(1 - confidence)
    s = stats.skew(r)
    k = stats.kurtosis(r)  # excess kurtosis

    # Cornish-Fisher adjusted z
    z_cf = (z
            + (z ** 2 - 1) * s / 6
            + (z ** 3 - 3 * z) * k / 24
            - (2 * z ** 3 - 5 * z) * s ** 2 / 36)

    return float(-(r.mean() + z_cf * r.std(ddof=1)))


def monte_carlo_var(
    returns: pd.Series,
    confidence: float = 0.95,
    simulations: int = 10_000,
    seed: int = 42,
) -> float:
    """
    Monte Carlo VaR via GBM simulation parameterised by sample mean and std.
    Returns positive loss value.
    """
    r = _validate(returns)
    rng = np.random.default_rng(seed)
    mu = r.mean()
    sigma = r.std(ddof=1)
    sim_returns = rng.normal(mu, sigma, simulations)
    return float(-np.percentile(sim_returns, (1 - confidence) * 100))


# ---------------------------------------------------------------------------
# Expected Shortfall / Conditional VaR (CVaR)
# ---------------------------------------------------------------------------

def historical_cvar(returns: pd.Series, confidence: float = 0.95) -> float:
    """
    Historical CVaR (Expected Shortfall) — mean loss beyond VaR threshold.
    Returns positive value.
    """
    r = _validate(returns)
    var_threshold = -historical_var(r, confidence)
    tail = r[r <= var_threshold]
    if tail.empty:
        return historical_var(r, confidence)
    return float(-tail.mean())


def parametric_cvar(
    returns: pd.Series,
    confidence: float = 0.95,
) -> float:
    """
    Parametric (Gaussian) CVaR = mean loss in the left tail.
    CVaR = −μ + σ × φ(z) / (1−c)
    where φ is the standard normal PDF and z is the z-score.
    """
    r = _validate(returns)
    z = stats.norm.ppf(1 - confidence)
    phi_z = stats.norm.pdf(z)
    cvar = -(r.mean() - r.std(ddof=1) * phi_z / (1 - confidence))
    return float(cvar)


def monte_carlo_cvar(
    returns: pd.Series,
    confidence: float = 0.95,
    simulations: int = 10_000,
    seed: int = 42,
) -> float:
    """Monte Carlo CVaR — mean of simulated returns beyond VaR threshold."""
    r = _validate(returns)
    rng = np.random.default_rng(seed)
    mu = r.mean()
    sigma = r.std(ddof=1)
    sim_returns = rng.normal(mu, sigma, simulations)
    var_threshold = np.percentile(sim_returns, (1 - confidence) * 100)
    tail = sim_returns[sim_returns <= var_threshold]
    return float(-tail.mean())


# ---------------------------------------------------------------------------
# Distribution statistics
# ---------------------------------------------------------------------------

def skewness(returns: pd.Series) -> float:
    """Sample skewness of the return distribution."""
    return float(stats.skew(_validate(returns)))


def excess_kurtosis(returns: pd.Series) -> float:
    """Excess (Fisher) kurtosis (normal = 0)."""
    return float(stats.kurtosis(_validate(returns)))


def tail_ratio(returns: pd.Series, percentile: float = 5.0) -> float:
    """
    Tail ratio = |95th percentile| / |5th percentile|.
    Values > 1 indicate fatter right tail (positive skew).
    """
    r = _validate(returns)
    right = abs(np.percentile(r, 100 - percentile))
    left = abs(np.percentile(r, percentile))
    if left == 0:
        return np.inf
    return float(right / left)


def jarque_bera_test(returns: pd.Series) -> dict:
    """
    Jarque-Bera test for normality.
    Returns stat, p_value, and whether normality is rejected at 5%.
    """
    r = _validate(returns)
    stat, p_value = stats.jarque_bera(r)
    return {
        "jb_statistic": float(stat),
        "p_value": float(p_value),
        "reject_normality_5pct": bool(p_value < 0.05),
    }


# ---------------------------------------------------------------------------
# Correlation and factor risk
# ---------------------------------------------------------------------------

def correlation_matrix(returns_dict: dict[str, pd.Series]) -> pd.DataFrame:
    """
    Compute a pairwise correlation matrix.
    returns_dict: {label: pd.Series of daily returns}
    """
    df = pd.DataFrame(returns_dict)
    return df.corr()


def rolling_correlation(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    window: int = 63,
) -> pd.Series:
    """Rolling correlation between portfolio and benchmark."""
    r = _validate(returns)
    b = _validate(benchmark_returns)
    aligned = pd.concat([r, b], axis=1, join="inner").dropna()
    return aligned.iloc[:, 0].rolling(window).corr(aligned.iloc[:, 1]).rename("rolling_corr")


def semi_variance(returns: pd.Series, mar: float = 0.0) -> float:
    """
    Semi-variance: variance of returns below MAR.
    Used to measure downside risk.
    """
    r = _validate(returns)
    below = r[r < mar] - mar
    return float((below ** 2).mean())


def conditional_beta(
    returns: pd.Series,
    benchmark_returns: pd.Series,
) -> dict:
    """
    Bull-market and bear-market betas (conditional on benchmark direction).
    """
    r = _validate(returns)
    b = _validate(benchmark_returns)
    aligned = pd.concat([r, b], axis=1, join="inner").dropna()
    aligned.columns = ["port", "bench"]

    bull = aligned[aligned["bench"] >= 0]
    bear = aligned[aligned["bench"] < 0]

    def _beta(sub: pd.DataFrame) -> float:
        if len(sub) < 2:
            return np.nan
        cov = np.cov(sub["port"], sub["bench"])
        return cov[0, 1] / cov[1, 1] if cov[1, 1] != 0 else np.nan

    return {"bull_beta": _beta(bull), "bear_beta": _beta(bear)}


# ---------------------------------------------------------------------------
# Concentration risk (position-level)
# ---------------------------------------------------------------------------

def herfindahl_index(weights: pd.Series) -> float:
    """
    Herfindahl-Hirschman Index (HHI) of portfolio concentration.
    HHI = Σ w_i²   Range: [1/N, 1]   Lower = more diversified.
    """
    w = weights.abs() / weights.abs().sum()
    return float((w ** 2).sum())


def effective_n(weights: pd.Series) -> float:
    """
    Effective number of independent bets = 1 / HHI.
    Higher = more diversified.
    """
    hhi = herfindahl_index(weights)
    return float(1 / hhi) if hhi > 0 else np.inf


# ---------------------------------------------------------------------------
# Stress / tail metrics
# ---------------------------------------------------------------------------

def worst_n_days(returns: pd.Series, n: int = 5) -> pd.Series:
    """Return the n worst (most negative) daily returns."""
    r = _validate(returns)
    return r.nsmallest(n)


def best_n_days(returns: pd.Series, n: int = 5) -> pd.Series:
    """Return the n best (most positive) daily returns."""
    r = _validate(returns)
    return r.nlargest(n)


def consecutive_losses(returns: pd.Series) -> dict:
    """
    Longest streak of consecutive negative returns and average streak length.
    """
    r = _validate(returns)
    is_loss = (r < 0).astype(int)
    streaks = []
    current = 0
    for v in is_loss:
        if v:
            current += 1
        else:
            if current > 0:
                streaks.append(current)
            current = 0
    if current > 0:
        streaks.append(current)

    return {
        "max_consecutive_losses": int(max(streaks)) if streaks else 0,
        "avg_consecutive_losses": float(np.mean(streaks)) if streaks else 0.0,
        "total_loss_streaks": len(streaks),
    }


def tail_loss_ratio(returns: pd.Series, percentile: float = 5.0) -> float:
    """
    Fraction of total losses attributable to the worst-percentile days.
    Measures how concentrated losses are in the tails.
    """
    r = _validate(returns)
    threshold = np.percentile(r, percentile)
    tail_loss = abs(r[r <= threshold].sum())
    total_loss = abs(r[r < 0].sum())
    if total_loss == 0:
        return 0.0
    return float(tail_loss / total_loss)


# ---------------------------------------------------------------------------
# Summary wrapper
# ---------------------------------------------------------------------------

def compute_all_risk_metrics(
    portfolio_returns: pd.Series,
    benchmark_returns: pd.Series,
    position_weights: Optional[pd.Series] = None,
    confidence: float = 0.95,
    risk_free_rate: float = 0.05,
    mc_simulations: int = 10_000,
    trading_days_per_year: int = 252,
) -> dict:
    """Compute and return all risk metrics as a flat dict."""
    p = _validate(portfolio_returns)
    b = _validate(benchmark_returns)

    cb = conditional_beta(p, b)
    cl = consecutive_losses(p)
    jb = jarque_bera_test(p)

    result = {
        # ---- Drawdown ----
        "maximum_drawdown": maximum_drawdown(p),
        "average_drawdown": average_drawdown(p),
        "ulcer_index": ulcer_index(p),
        "pain_index": pain_index(p),
        "pain_ratio": pain_ratio(p, risk_free_rate, trading_days_per_year),
        # ---- VaR ----
        "historical_var": historical_var(p, confidence),
        "parametric_var": parametric_var(p, confidence),
        "cornish_fisher_var": cornish_fisher_var(p, confidence),
        "monte_carlo_var": monte_carlo_var(p, confidence, mc_simulations),
        # ---- CVaR / Expected Shortfall ----
        "historical_cvar": historical_cvar(p, confidence),
        "parametric_cvar": parametric_cvar(p, confidence),
        "monte_carlo_cvar": monte_carlo_cvar(p, confidence, mc_simulations),
        # ---- Distribution ----
        "skewness": skewness(p),
        "excess_kurtosis": excess_kurtosis(p),
        "tail_ratio": tail_ratio(p),
        "jb_statistic": jb["jb_statistic"],
        "jb_p_value": jb["p_value"],
        "reject_normality": jb["reject_normality_5pct"],
        # ---- Factor risk ----
        "semi_variance": semi_variance(p),
        "bull_beta": cb["bull_beta"],
        "bear_beta": cb["bear_beta"],
        # ---- Stress ----
        "max_consecutive_losses": cl["max_consecutive_losses"],
        "avg_consecutive_losses": cl["avg_consecutive_losses"],
        "tail_loss_ratio": tail_loss_ratio(p),
    }

    # Concentration (optional)
    if position_weights is not None and not position_weights.empty:
        result["herfindahl_index"] = herfindahl_index(position_weights)
        result["effective_n"] = effective_n(position_weights)

    return result
