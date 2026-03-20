"""
Investment performance metrics.

Every public function accepts a pd.Series of daily returns (decimal, e.g. 0.01
for +1%) and optional configuration parameters. Functions return either a float
or a pd.Series / pd.DataFrame depending on the metric.

Metrics implemented
-------------------
Core returns
    total_return, cagr, annualized_return (alias), log_return

Risk-adjusted returns
    sharpe_ratio, sortino_ratio, calmar_ratio, treynor_ratio,
    omega_ratio, upside_potential_ratio

Benchmark-relative
    alpha, beta, information_ratio, jensens_alpha, tracking_error,
    r_squared, capture_ratios (up/down capture)

Rolling
    rolling_returns, rolling_sharpe, rolling_beta, rolling_volatility

Other
    time_weighted_return (TWR), money_weighted_return (MWR / XIRR),
    win_rate, profit_factor, payoff_ratio, gain_to_pain_ratio
"""

from __future__ import annotations

import warnings
from typing import Optional

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import brentq


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _validate(returns: pd.Series) -> pd.Series:
    returns = returns.dropna()
    if returns.empty:
        raise ValueError("Return series is empty after dropping NaN values.")
    return returns


def _ann_factor(trading_days_per_year: int = 252) -> int:
    return trading_days_per_year


# ---------------------------------------------------------------------------
# Core return measures
# ---------------------------------------------------------------------------

def total_return(returns: pd.Series) -> float:
    """Compound total return over the full period."""
    r = _validate(returns)
    return float((1 + r).prod() - 1)


def cagr(returns: pd.Series, trading_days_per_year: int = 252) -> float:
    """
    Compound Annual Growth Rate (annualized geometric return).
    Assumes daily returns; uses actual number of trading days.
    """
    r = _validate(returns)
    n_years = len(r) / trading_days_per_year
    if n_years == 0:
        return 0.0
    return float((1 + r).prod() ** (1 / n_years) - 1)


# Alias
annualized_return = cagr


def log_return(returns: pd.Series) -> float:
    """Continuously compounded total log return."""
    r = _validate(returns)
    return float(np.log1p(r).sum())


def annualized_log_return(returns: pd.Series, trading_days_per_year: int = 252) -> float:
    """Annualized continuously compounded log return."""
    r = _validate(returns)
    n_years = len(r) / trading_days_per_year
    return float(np.log1p(r).sum() / n_years) if n_years else 0.0


# ---------------------------------------------------------------------------
# Volatility
# ---------------------------------------------------------------------------

def annualized_volatility(returns: pd.Series, trading_days_per_year: int = 252) -> float:
    """Annualized standard deviation of daily returns."""
    r = _validate(returns)
    return float(r.std(ddof=1) * np.sqrt(trading_days_per_year))


def downside_deviation(
    returns: pd.Series,
    mar: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """
    Annualized downside deviation below the minimum acceptable return (MAR).
    Used in Sortino ratio.  MAR is expressed as an annualized rate; it is
    converted to a daily threshold before comparison.
    """
    r = _validate(returns)
    daily_mar = (1 + mar) ** (1 / trading_days_per_year) - 1
    downside = r[r < daily_mar] - daily_mar
    return float(np.sqrt((downside ** 2).mean()) * np.sqrt(trading_days_per_year))


# ---------------------------------------------------------------------------
# Risk-adjusted returns
# ---------------------------------------------------------------------------

def sharpe_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """
    Sharpe Ratio = (annualized return − Rf) / annualized volatility.
    Rf is an annualized risk-free rate.
    """
    r = _validate(returns)
    daily_rf = (1 + risk_free_rate) ** (1 / trading_days_per_year) - 1
    excess = r - daily_rf
    if excess.std(ddof=1) == 0:
        return 0.0
    return float(excess.mean() / excess.std(ddof=1) * np.sqrt(trading_days_per_year))


def sortino_ratio(
    returns: pd.Series,
    risk_free_rate: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """
    Sortino Ratio = (annualized return − Rf) / annualized downside deviation.
    """
    r = _validate(returns)
    ann_ret = cagr(r, trading_days_per_year)
    dd = downside_deviation(r, mar=risk_free_rate, trading_days_per_year=trading_days_per_year)
    if dd == 0:
        return np.nan
    return float((ann_ret - risk_free_rate) / dd)


def calmar_ratio(
    returns: pd.Series,
    trading_days_per_year: int = 252,
) -> float:
    """
    Calmar Ratio = CAGR / |Maximum Drawdown|.
    Uses the max drawdown from the return series itself.
    """
    from risk_metrics import maximum_drawdown  # local import to avoid circular
    r = _validate(returns)
    ann_ret = cagr(r, trading_days_per_year)
    mdd = abs(maximum_drawdown(r))
    if mdd == 0:
        return np.nan
    return float(ann_ret / mdd)


def treynor_ratio(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    risk_free_rate: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """
    Treynor Ratio = (annualized return − Rf) / portfolio beta.
    """
    r = _validate(returns)
    b = beta(r, benchmark_returns)
    if b == 0:
        return np.nan
    ann_ret = cagr(r, trading_days_per_year)
    return float((ann_ret - risk_free_rate) / b)


def omega_ratio(
    returns: pd.Series,
    mar: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """
    Omega Ratio = sum of gains above MAR / sum of losses below MAR.
    MAR expressed as annualized rate; converted to daily threshold.
    """
    r = _validate(returns)
    daily_mar = (1 + mar) ** (1 / trading_days_per_year) - 1
    gains = (r[r >= daily_mar] - daily_mar).sum()
    losses = (daily_mar - r[r < daily_mar]).sum()
    if losses == 0:
        return np.inf
    return float(gains / losses)


def upside_potential_ratio(
    returns: pd.Series,
    mar: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """
    Upside Potential Ratio = upside potential / downside deviation.
    """
    r = _validate(returns)
    daily_mar = (1 + mar) ** (1 / trading_days_per_year) - 1
    upside = (r[r >= daily_mar] - daily_mar).mean()
    dd = downside_deviation(r, mar=mar, trading_days_per_year=trading_days_per_year)
    if dd == 0:
        return np.nan
    # scale upside to annualized
    upside_ann = upside * trading_days_per_year
    return float(upside_ann / dd)


# ---------------------------------------------------------------------------
# Benchmark-relative measures
# ---------------------------------------------------------------------------

def beta(returns: pd.Series, benchmark_returns: pd.Series) -> float:
    """Portfolio beta relative to the benchmark (OLS regression slope)."""
    r = _validate(returns)
    b = _validate(benchmark_returns)
    aligned = pd.concat([r, b], axis=1, join="inner").dropna()
    if len(aligned) < 2:
        return np.nan
    port, bench = aligned.iloc[:, 0], aligned.iloc[:, 1]
    cov = np.cov(port, bench)
    var_bench = cov[1, 1]
    if var_bench == 0:
        return np.nan
    return float(cov[0, 1] / var_bench)


def alpha(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    risk_free_rate: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """
    Jensen's Alpha (annualized).
    α = annualized_port_return − [Rf + β × (annualized_bench_return − Rf)]
    """
    return jensens_alpha(returns, benchmark_returns, risk_free_rate, trading_days_per_year)


def jensens_alpha(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    risk_free_rate: float = 0.0,
    trading_days_per_year: int = 252,
) -> float:
    """Jensen's Alpha = actual excess return − CAPM predicted excess return."""
    r = _validate(returns)
    b_ret = _validate(benchmark_returns)
    b = beta(r, b_ret)
    ann_port = cagr(r, trading_days_per_year)
    ann_bench = cagr(b_ret, trading_days_per_year)
    return float(ann_port - (risk_free_rate + b * (ann_bench - risk_free_rate)))


def information_ratio(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    trading_days_per_year: int = 252,
) -> float:
    """
    Information Ratio = annualized active return / tracking error.
    """
    r = _validate(returns)
    b = _validate(benchmark_returns)
    aligned = pd.concat([r, b], axis=1, join="inner").dropna()
    active = aligned.iloc[:, 0] - aligned.iloc[:, 1]
    te = active.std(ddof=1) * np.sqrt(trading_days_per_year)
    if te == 0:
        return np.nan
    ann_active = active.mean() * trading_days_per_year
    return float(ann_active / te)


def tracking_error(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    trading_days_per_year: int = 252,
) -> float:
    """Annualized standard deviation of active returns (portfolio − benchmark)."""
    r = _validate(returns)
    b = _validate(benchmark_returns)
    aligned = pd.concat([r, b], axis=1, join="inner").dropna()
    active = aligned.iloc[:, 0] - aligned.iloc[:, 1]
    return float(active.std(ddof=1) * np.sqrt(trading_days_per_year))


def r_squared(returns: pd.Series, benchmark_returns: pd.Series) -> float:
    """R² of portfolio returns regressed on benchmark returns."""
    r = _validate(returns)
    b = _validate(benchmark_returns)
    aligned = pd.concat([r, b], axis=1, join="inner").dropna()
    if len(aligned) < 2:
        return np.nan
    _, _, r_value, _, _ = stats.linregress(aligned.iloc[:, 1], aligned.iloc[:, 0])
    return float(r_value ** 2)


def capture_ratios(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    trading_days_per_year: int = 252,
) -> dict:
    """
    Upside and downside capture ratios.
    Upside capture  = portfolio return on up-benchmark days / benchmark return on those days
    Downside capture = portfolio return on down-benchmark days / benchmark return on those days
    """
    r = _validate(returns)
    b = _validate(benchmark_returns)
    aligned = pd.concat([r, b], axis=1, join="inner").dropna()
    aligned.columns = ["port", "bench"]

    up_days = aligned[aligned["bench"] >= 0]
    down_days = aligned[aligned["bench"] < 0]

    def _capture(sub: pd.DataFrame) -> float:
        if sub.empty or (1 + sub["bench"]).prod() == 1:
            return np.nan
        port_ann = (1 + sub["port"]).prod() ** (trading_days_per_year / len(sub)) - 1
        bench_ann = (1 + sub["bench"]).prod() ** (trading_days_per_year / len(sub)) - 1
        return float(port_ann / bench_ann) if bench_ann != 0 else np.nan

    return {
        "upside_capture": _capture(up_days),
        "downside_capture": _capture(down_days),
    }


# ---------------------------------------------------------------------------
# Rolling metrics
# ---------------------------------------------------------------------------

def rolling_returns(returns: pd.Series, window: int = 63) -> pd.Series:
    """Rolling compound return over *window* trading days."""
    r = _validate(returns)
    return r.rolling(window).apply(lambda x: (1 + x).prod() - 1, raw=True)


def rolling_sharpe(
    returns: pd.Series,
    window: int = 63,
    risk_free_rate: float = 0.0,
    trading_days_per_year: int = 252,
) -> pd.Series:
    """Rolling Sharpe Ratio."""
    r = _validate(returns)
    daily_rf = (1 + risk_free_rate) ** (1 / trading_days_per_year) - 1
    excess = r - daily_rf

    def _sharpe(x):
        if x.std(ddof=1) == 0:
            return np.nan
        return x.mean() / x.std(ddof=1) * np.sqrt(trading_days_per_year)

    return excess.rolling(window).apply(_sharpe, raw=True)


def rolling_beta(
    returns: pd.Series,
    benchmark_returns: pd.Series,
    window: int = 63,
) -> pd.Series:
    """Rolling beta of portfolio vs benchmark."""
    r = _validate(returns)
    b = _validate(benchmark_returns)
    aligned = pd.concat([r, b], axis=1, join="inner").dropna()
    aligned.columns = ["port", "bench"]

    roll_cov = aligned["port"].rolling(window).cov(aligned["bench"])
    roll_var = aligned["bench"].rolling(window).var(ddof=1)
    return (roll_cov / roll_var).rename("rolling_beta")


def rolling_volatility(
    returns: pd.Series,
    window: int = 21,
    trading_days_per_year: int = 252,
) -> pd.Series:
    """Rolling annualized volatility."""
    r = _validate(returns)
    return r.rolling(window).std(ddof=1) * np.sqrt(trading_days_per_year)


# ---------------------------------------------------------------------------
# Time-Weighted & Money-Weighted Returns
# ---------------------------------------------------------------------------

def time_weighted_return(
    sub_period_returns: pd.Series,
) -> float:
    """
    True Time-Weighted Return (TWR).
    Pass a Series of sub-period returns (e.g., daily returns).
    TWR = product of (1 + r_i) − 1.
    """
    r = _validate(sub_period_returns)
    return float((1 + r).prod() - 1)


def money_weighted_return(
    cash_flows: pd.Series,
    final_value: float,
    trading_days_per_year: int = 252,
) -> float:
    """
    Money-Weighted Return (MWR) — equivalent to XIRR.

    cash_flows: pd.Series indexed by date, values are cash flows (negative =
                outflows/contributions, positive = inflows/withdrawals).
    final_value: portfolio value at end of period (treated as a final inflow).

    Returns annualized IRR.
    """
    flows = cash_flows.copy()
    flows = flows.sort_index()
    # Append the final liquidation value
    end_date = flows.index[-1] if not flows.empty else pd.Timestamp.today()
    all_dates = list(flows.index) + [end_date]
    all_values = list(flows.values) + [final_value]

    t0 = pd.Timestamp(all_dates[0])
    days = [(pd.Timestamp(d) - t0).days for d in all_dates]

    def npv(rate):
        return sum(v / (1 + rate) ** (d / trading_days_per_year) for v, d in zip(all_values, days))

    try:
        mwr = brentq(npv, -0.9999, 100.0, maxiter=1000)
    except ValueError:
        mwr = np.nan
    return float(mwr)


# ---------------------------------------------------------------------------
# Trade-level statistics
# ---------------------------------------------------------------------------

def win_rate(trade_returns: pd.Series) -> float:
    """Fraction of trades with positive return."""
    r = _validate(trade_returns)
    return float((r > 0).sum() / len(r))


def profit_factor(trade_returns: pd.Series) -> float:
    """Gross profit / gross loss."""
    r = _validate(trade_returns)
    gross_profit = r[r > 0].sum()
    gross_loss = abs(r[r < 0].sum())
    if gross_loss == 0:
        return np.inf
    return float(gross_profit / gross_loss)


def payoff_ratio(trade_returns: pd.Series) -> float:
    """Average win / average loss."""
    r = _validate(trade_returns)
    avg_win = r[r > 0].mean()
    avg_loss = abs(r[r < 0].mean())
    if avg_loss == 0:
        return np.inf
    return float(avg_win / avg_loss)


def gain_to_pain_ratio(returns: pd.Series) -> float:
    """
    Gain-to-Pain Ratio = sum of all returns / abs(sum of all negative returns).
    """
    r = _validate(returns)
    total = r.sum()
    pain = abs(r[r < 0].sum())
    if pain == 0:
        return np.inf
    return float(total / pain)


# ---------------------------------------------------------------------------
# Summary wrapper
# ---------------------------------------------------------------------------

def compute_all_performance_metrics(
    portfolio_returns: pd.Series,
    benchmark_returns: pd.Series,
    risk_free_rate: float = 0.05,
    trading_days_per_year: int = 252,
) -> dict:
    """Compute and return all performance metrics as a flat dict."""
    p = _validate(portfolio_returns)
    b = _validate(benchmark_returns)

    cap = capture_ratios(p, b, trading_days_per_year)

    return {
        # ---- Core returns ----
        "total_return": total_return(p),
        "cagr": cagr(p, trading_days_per_year),
        "annualized_log_return": annualized_log_return(p, trading_days_per_year),
        # ---- Volatility ----
        "annualized_volatility": annualized_volatility(p, trading_days_per_year),
        "downside_deviation": downside_deviation(p, mar=risk_free_rate, trading_days_per_year=trading_days_per_year),
        # ---- Risk-adjusted returns ----
        "sharpe_ratio": sharpe_ratio(p, risk_free_rate, trading_days_per_year),
        "sortino_ratio": sortino_ratio(p, risk_free_rate, trading_days_per_year),
        "calmar_ratio": calmar_ratio(p, trading_days_per_year),
        "treynor_ratio": treynor_ratio(p, b, risk_free_rate, trading_days_per_year),
        "omega_ratio": omega_ratio(p, mar=risk_free_rate, trading_days_per_year=trading_days_per_year),
        "upside_potential_ratio": upside_potential_ratio(p, mar=risk_free_rate, trading_days_per_year=trading_days_per_year),
        # ---- Benchmark-relative ----
        "alpha": alpha(p, b, risk_free_rate, trading_days_per_year),
        "beta": beta(p, b),
        "jensens_alpha": jensens_alpha(p, b, risk_free_rate, trading_days_per_year),
        "information_ratio": information_ratio(p, b, trading_days_per_year),
        "tracking_error": tracking_error(p, b, trading_days_per_year),
        "r_squared": r_squared(p, b),
        "upside_capture": cap["upside_capture"],
        "downside_capture": cap["downside_capture"],
        # ---- Trade stats ----
        "win_rate": win_rate(p[p != 0]),
        "profit_factor": profit_factor(p[p != 0]),
        "payoff_ratio": payoff_ratio(p[p != 0]),
        "gain_to_pain_ratio": gain_to_pain_ratio(p),
    }
