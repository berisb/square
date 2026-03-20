"""
IBKR API client — connects via ib_insync and fetches all data needed for
portfolio analytics: positions, trades, cash, P&L history, and market prices.
"""

from __future__ import annotations

import logging
from datetime import datetime, timedelta
from typing import Optional

import pandas as pd
import yfinance as yf
from ib_insync import IB, Contract, PortfolioItem, Stock, Forex, Option, Future

from config import config

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Connection helpers
# ---------------------------------------------------------------------------

def connect(cfg=None) -> IB:
    """Create and return a connected IB instance."""
    cfg = cfg or config.ibkr
    ib = IB()
    ib.connect(cfg.host, cfg.port, clientId=cfg.client_id, timeout=cfg.timeout, readonly=cfg.readonly)
    logger.info("Connected to IBKR at %s:%s (client_id=%s)", cfg.host, cfg.port, cfg.client_id)
    return ib


def disconnect(ib: IB) -> None:
    if ib.isConnected():
        ib.disconnect()
        logger.info("Disconnected from IBKR")


# ---------------------------------------------------------------------------
# Portfolio snapshot
# ---------------------------------------------------------------------------

def get_portfolio(ib: IB) -> pd.DataFrame:
    """
    Return current portfolio positions as a DataFrame.

    Columns: symbol, sec_type, currency, position, avg_cost,
             market_price, market_value, unrealized_pnl, realized_pnl
    """
    items: list[PortfolioItem] = ib.portfolio()
    rows = []
    for item in items:
        contract = item.contract
        rows.append({
            "symbol": contract.symbol,
            "sec_type": contract.secType,
            "currency": contract.currency,
            "exchange": getattr(contract, "exchange", ""),
            "position": item.position,
            "avg_cost": item.averageCost,
            "market_price": item.marketPrice,
            "market_value": item.marketValue,
            "unrealized_pnl": item.unrealizedPNL,
            "realized_pnl": item.realizedPNL,
        })
    df = pd.DataFrame(rows)
    return df


# ---------------------------------------------------------------------------
# Account summary
# ---------------------------------------------------------------------------

def get_account_summary(ib: IB) -> dict:
    """Return key account summary values as a flat dict."""
    tags = [
        "NetLiquidation",
        "TotalCashValue",
        "GrossPositionValue",
        "UnrealizedPnL",
        "RealizedPnL",
        "MaintMarginReq",
        "InitMarginReq",
        "AvailableFunds",
        "ExcessLiquidity",
        "Leverage",
        "EquityWithLoanValue",
    ]
    summaries = ib.accountSummary()
    result = {}
    for s in summaries:
        if s.tag in tags:
            try:
                result[s.tag] = float(s.value)
            except ValueError:
                result[s.tag] = s.value
    return result


# ---------------------------------------------------------------------------
# Trade history → daily P&L series
# ---------------------------------------------------------------------------

def get_trades(ib: IB, days: int = 365) -> pd.DataFrame:
    """
    Fetch completed trades for the last *days* calendar days.

    Columns: symbol, sec_type, date, action, quantity, price, commission,
             realized_pnl, currency
    """
    executions = ib.reqExecutions()
    rows = []
    cutoff = datetime.now() - timedelta(days=days)
    for fill in executions:
        exec_time = pd.to_datetime(fill.execution.time)
        if exec_time < cutoff:
            continue
        rows.append({
            "symbol": fill.contract.symbol,
            "sec_type": fill.contract.secType,
            "date": exec_time,
            "action": fill.execution.side,
            "quantity": fill.execution.shares,
            "price": fill.execution.price,
            "commission": fill.commissionReport.commission if fill.commissionReport else 0.0,
            "realized_pnl": fill.commissionReport.realizedPNL if fill.commissionReport else 0.0,
            "currency": fill.contract.currency,
        })
    df = pd.DataFrame(rows)
    if not df.empty:
        df["date"] = pd.to_datetime(df["date"])
        df.sort_values("date", inplace=True)
    return df


# ---------------------------------------------------------------------------
# Daily NAV (Net Asset Value) history via PnL stream
# ---------------------------------------------------------------------------

def get_daily_pnl(ib: IB, days: int = 365) -> pd.DataFrame:
    """
    Attempt to fetch daily P&L history from IBKR flex queries (if configured)
    or reconstruct from executions.  Returns a DataFrame with columns:
        date, daily_pnl, cumulative_pnl, nav
    """
    # IBKR does not expose a direct daily-NAV endpoint through the socket API.
    # We request the PnL subscription for the live value, then reconstruct
    # a best-effort daily series from executions + current portfolio value.
    account = ib.managedAccounts()[0]
    pnl = ib.reqPnL(account)
    ib.sleep(1)  # let the subscription populate

    trades = get_trades(ib, days=days)
    if trades.empty:
        logger.warning("No trade history found; daily P&L series will be empty.")
        return pd.DataFrame(columns=["date", "daily_pnl", "cumulative_pnl"])

    daily = (
        trades.groupby(trades["date"].dt.date)["realized_pnl"]
        .sum()
        .reset_index()
        .rename(columns={"date": "date", "realized_pnl": "daily_pnl"})
    )
    daily["date"] = pd.to_datetime(daily["date"])
    daily.sort_values("date", inplace=True)
    daily["cumulative_pnl"] = daily["daily_pnl"].cumsum()
    return daily


# ---------------------------------------------------------------------------
# Historical market data (IBKR bars)
# ---------------------------------------------------------------------------

def get_historical_prices(
    ib: IB,
    symbol: str,
    sec_type: str = "STK",
    exchange: str = "SMART",
    currency: str = "USD",
    duration: str = "1 Y",
    bar_size: str = "1 day",
) -> pd.DataFrame:
    """
    Fetch OHLCV bars for a single contract from IBKR.
    Falls back to yfinance if IBKR returns no data (e.g. for index proxies).

    Returns DataFrame with columns: date, open, high, low, close, volume.
    """
    if sec_type == "STK":
        contract = Stock(symbol, exchange, currency)
    elif sec_type == "CASH":
        contract = Forex(symbol)
    else:
        contract = Contract(symbol=symbol, secType=sec_type, exchange=exchange, currency=currency)

    ib.qualifyContracts(contract)
    bars = ib.reqHistoricalData(
        contract,
        endDateTime="",
        durationStr=duration,
        barSizeSetting=bar_size,
        whatToShow="ADJUSTED_LAST",
        useRTH=True,
        formatDate=1,
    )
    if bars:
        df = pd.DataFrame([{
            "date": pd.to_datetime(b.date),
            "open": b.open,
            "high": b.high,
            "low": b.low,
            "close": b.close,
            "volume": b.volume,
        } for b in bars])
        df.set_index("date", inplace=True)
        return df

    logger.warning("IBKR returned no data for %s; falling back to yfinance.", symbol)
    return _yfinance_fallback(symbol, duration)


def _yfinance_fallback(symbol: str, duration: str = "1 Y") -> pd.DataFrame:
    """Download price history from yfinance as a fallback."""
    period_map = {"1 Y": "1y", "2 Y": "2y", "5 Y": "5y", "6 M": "6mo", "3 M": "3mo"}
    period = period_map.get(duration, "1y")
    ticker = yf.Ticker(symbol)
    df = ticker.history(period=period)
    df.index = pd.to_datetime(df.index).tz_localize(None)
    df.columns = [c.lower() for c in df.columns]
    df = df[["open", "high", "low", "close", "volume"]]
    return df


# ---------------------------------------------------------------------------
# Portfolio-level return series
# ---------------------------------------------------------------------------

def build_portfolio_returns(
    ib: IB,
    portfolio_df: pd.DataFrame,
    days: int = 365,
) -> pd.Series:
    """
    Build a daily portfolio return series weighted by current market value.

    For each held position, fetch historical prices and blend returns by
    weight (market value / total portfolio value).

    Returns a pd.Series indexed by date, values are daily returns (decimal).
    """
    total_mv = portfolio_df["market_value"].sum()
    if total_mv == 0:
        raise ValueError("Total market value is zero — cannot compute returns.")

    weighted_returns: Optional[pd.Series] = None

    for _, row in portfolio_df.iterrows():
        symbol = row["symbol"]
        sec_type = row["sec_type"]
        weight = row["market_value"] / total_mv

        try:
            prices = get_historical_prices(
                ib, symbol, sec_type=sec_type, duration=f"{days} D" if days <= 365 else "1 Y"
            )
            if prices.empty:
                logger.warning("No price data for %s; skipping.", symbol)
                continue
            returns = prices["close"].pct_change().dropna() * weight
            if weighted_returns is None:
                weighted_returns = returns
            else:
                weighted_returns = weighted_returns.add(returns, fill_value=0)
        except Exception as exc:
            logger.warning("Could not fetch prices for %s: %s", symbol, exc)

    if weighted_returns is None or weighted_returns.empty:
        raise ValueError("Could not build portfolio return series — no valid price data.")

    weighted_returns.name = "portfolio"
    return weighted_returns.sort_index()


def get_benchmark_returns(symbol: str, days: int = 365) -> pd.Series:
    """Download benchmark daily returns via yfinance."""
    period = "1y" if days <= 365 else "2y"
    ticker = yf.Ticker(symbol)
    hist = ticker.history(period=period)
    hist.index = pd.to_datetime(hist.index).tz_localize(None)
    returns = hist["Close"].pct_change().dropna()
    returns.name = symbol
    return returns
