#!/usr/bin/env python3
"""
IBKR Portfolio Analytics — CLI entry point.

Usage
-----
    # Full analytics with live IBKR connection
    python main.py

    # Specify custom look-back period and benchmark
    python main.py --days 180 --benchmark QQQ

    # Demo mode: generate a synthetic report without connecting to IBKR
    python main.py --demo

    # Save chart + CSV
    python main.py --save-chart --save-csv

    # Quiet (no console tables; useful when only saving files)
    python main.py --quiet --save-chart --save-csv

Environment variables (override config.py defaults)
-----------------------------------------------------
    IBKR_HOST         default 127.0.0.1
    IBKR_PORT         default 7497  (TWS paper; use 7496 for live)
    IBKR_CLIENT_ID    default 1
    BENCHMARK_TICKER  default SPY
    RISK_FREE_RATE    default 0.05
    LOOKBACK_DAYS     default 365
    VAR_CONFIDENCE    default 0.95
    MC_SIMULATIONS    default 10000
    OUTPUT_DIR        default reports
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

from config import config
from performance_metrics import compute_all_performance_metrics
from risk_metrics import compute_all_risk_metrics
from portfolio_report import PortfolioReport, console

logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# CLI argument parsing
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="IBKR Portfolio Analytics Tool",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--host", default=config.ibkr.host, help="TWS/Gateway host")
    parser.add_argument("--port", type=int, default=config.ibkr.port, help="TWS/Gateway port")
    parser.add_argument("--client-id", type=int, default=config.ibkr.client_id, dest="client_id")
    parser.add_argument("--benchmark", default=config.analytics.benchmark, help="Benchmark ticker")
    parser.add_argument("--risk-free-rate", type=float, default=config.analytics.risk_free_rate, dest="risk_free_rate")
    parser.add_argument("--days", type=int, default=config.analytics.lookback_days, help="Look-back window (calendar days)")
    parser.add_argument("--confidence", type=float, default=config.analytics.var_confidence, help="VaR/CVaR confidence level")
    parser.add_argument("--mc-sims", type=int, default=config.analytics.mc_simulations, dest="mc_sims", help="Monte Carlo simulations")
    parser.add_argument("--save-chart", action="store_true", dest="save_chart", help="Save multi-panel PNG chart")
    parser.add_argument("--save-csv", action="store_true", dest="save_csv", help="Save metrics CSV")
    parser.add_argument("--output-dir", default=config.analytics.output_dir, dest="output_dir", help="Output directory")
    parser.add_argument("--quiet", action="store_true", help="Suppress console table output")
    parser.add_argument("--demo", action="store_true", help="Run in demo mode (synthetic data, no IBKR connection)")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")
    return parser.parse_args()


# ---------------------------------------------------------------------------
# Demo mode — synthetic data
# ---------------------------------------------------------------------------

def generate_demo_data(days: int = 365, benchmark: str = "SPY") -> tuple:
    """
    Generate synthetic portfolio and market data for demo / testing.
    Returns (portfolio_returns, benchmark_returns, portfolio_df, account_summary).
    """
    rng = np.random.default_rng(42)
    n = days
    dates = pd.bdate_range(end=pd.Timestamp.today(), periods=n)

    # Portfolio: slightly alpha-generating strategy with realistic params
    bench_ret = pd.Series(rng.normal(0.0004, 0.010, n), index=dates, name=benchmark)
    alpha_component = rng.normal(0.0002, 0.004, n)
    port_ret = pd.Series(0.7 * bench_ret.values + alpha_component, index=dates, name="portfolio")

    # Synthetic positions
    symbols = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "META", "TSLA", "JPM", "V", "UNH"]
    market_values = rng.dirichlet(np.ones(len(symbols))) * 500_000
    portfolio_df = pd.DataFrame({
        "symbol": symbols,
        "sec_type": ["STK"] * len(symbols),
        "currency": ["USD"] * len(symbols),
        "exchange": ["SMART"] * len(symbols),
        "position": rng.integers(10, 500, len(symbols)).astype(float),
        "avg_cost": rng.uniform(50, 400, len(symbols)),
        "market_price": rng.uniform(50, 400, len(symbols)),
        "market_value": market_values,
        "unrealized_pnl": (rng.random(len(symbols)) - 0.4) * 10_000,
        "realized_pnl": (rng.random(len(symbols)) - 0.3) * 5_000,
    })

    total_mv = portfolio_df["market_value"].sum()
    account_summary = {
        "NetLiquidation": total_mv * 1.05,
        "TotalCashValue": total_mv * 0.05,
        "GrossPositionValue": total_mv,
        "UnrealizedPnL": portfolio_df["unrealized_pnl"].sum(),
        "RealizedPnL": portfolio_df["realized_pnl"].sum(),
        "MaintMarginReq": total_mv * 0.25,
        "InitMarginReq": total_mv * 0.50,
        "AvailableFunds": total_mv * 0.55,
        "ExcessLiquidity": total_mv * 0.30,
        "Leverage": 1.0,
        "EquityWithLoanValue": total_mv,
    }
    return port_ret, bench_ret, portfolio_df, account_summary


# ---------------------------------------------------------------------------
# Live IBKR data fetch
# ---------------------------------------------------------------------------

def fetch_live_data(args: argparse.Namespace) -> tuple:
    """Connect to IBKR and fetch all required data."""
    from ibkr_client import (
        connect, disconnect,
        get_portfolio, get_account_summary,
        build_portfolio_returns, get_benchmark_returns,
    )

    # Apply CLI overrides to config
    config.ibkr.host = args.host
    config.ibkr.port = args.port
    config.ibkr.client_id = args.client_id

    console.print(f"[cyan]Connecting to IBKR at {args.host}:{args.port}...[/cyan]")
    ib = connect()

    try:
        console.print("[cyan]Fetching account summary...[/cyan]")
        account_summary = get_account_summary(ib)

        console.print("[cyan]Fetching positions...[/cyan]")
        portfolio_df = get_portfolio(ib)

        if portfolio_df.empty:
            console.print("[yellow]Warning: No open positions found.[/yellow]")
            return None, None, portfolio_df, account_summary

        console.print("[cyan]Building portfolio return series...[/cyan]")
        port_ret = build_portfolio_returns(ib, portfolio_df, days=args.days)

    finally:
        disconnect(ib)

    console.print(f"[cyan]Fetching {args.benchmark} benchmark returns...[/cyan]")
    bench_ret = get_benchmark_returns(args.benchmark, days=args.days)

    return port_ret, bench_ret, portfolio_df, account_summary


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    args = parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    # Apply analytics config overrides from CLI
    cfg = config.analytics
    cfg.benchmark = args.benchmark
    cfg.risk_free_rate = args.risk_free_rate
    cfg.lookback_days = args.days
    cfg.var_confidence = args.confidence
    cfg.mc_simulations = args.mc_sims
    cfg.output_dir = args.output_dir

    # -----------------------------------------------------------------------
    # Data acquisition
    # -----------------------------------------------------------------------
    if args.demo:
        console.print("[bold yellow]Running in DEMO mode (synthetic data).[/bold yellow]")
        port_ret, bench_ret, portfolio_df, account_summary = generate_demo_data(
            days=args.days, benchmark=args.benchmark
        )
    else:
        try:
            port_ret, bench_ret, portfolio_df, account_summary = fetch_live_data(args)
        except Exception as exc:
            console.print(f"[bold red]Failed to connect to IBKR: {exc}[/bold red]")
            console.print("[yellow]Tip: use --demo to run with synthetic data, or check TWS/Gateway is running.[/yellow]")
            return 1

    if port_ret is None or port_ret.empty:
        console.print("[bold red]No return data available. Cannot compute analytics.[/bold red]")
        return 1

    # -----------------------------------------------------------------------
    # Compute metrics
    # -----------------------------------------------------------------------
    console.print("[cyan]Computing performance metrics...[/cyan]")
    perf = compute_all_performance_metrics(
        portfolio_returns=port_ret,
        benchmark_returns=bench_ret,
        risk_free_rate=cfg.risk_free_rate,
        trading_days_per_year=cfg.trading_days_per_year,
    )

    console.print("[cyan]Computing risk metrics...[/cyan]")
    position_weights = (
        portfolio_df.set_index("symbol")["market_value"]
        if not portfolio_df.empty and "market_value" in portfolio_df.columns
        else None
    )
    risk = compute_all_risk_metrics(
        portfolio_returns=port_ret,
        benchmark_returns=bench_ret,
        position_weights=position_weights,
        confidence=cfg.var_confidence,
        risk_free_rate=cfg.risk_free_rate,
        mc_simulations=cfg.mc_simulations,
        trading_days_per_year=cfg.trading_days_per_year,
    )

    # -----------------------------------------------------------------------
    # Report
    # -----------------------------------------------------------------------
    report = PortfolioReport(
        portfolio_returns=port_ret,
        benchmark_returns=bench_ret,
        portfolio_df=portfolio_df,
        account_summary=account_summary,
        perf_metrics=perf,
        risk_metrics=risk,
        cfg=cfg,
    )

    if not args.quiet:
        report.print_console()

    if args.save_chart:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        chart_path = os.path.join(cfg.output_dir, f"portfolio_analytics_{ts}.png")
        path = report.save_charts(chart_path)
        console.print(f"[green]Chart saved → {path}[/green]")

    if args.save_csv:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_path = os.path.join(cfg.output_dir, f"metrics_{ts}.csv")
        path = report.save_csv(csv_path)
        console.print(f"[green]CSV saved  → {path}[/green]")

    return 0


if __name__ == "__main__":
    sys.exit(main())
