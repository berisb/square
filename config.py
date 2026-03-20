"""
Configuration for IBKR Portfolio Analytics Tool.
Edit these settings or override via environment variables.
"""

import os
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class IBKRConfig:
    """Interactive Brokers connection configuration."""
    host: str = os.getenv("IBKR_HOST", "127.0.0.1")
    port: int = int(os.getenv("IBKR_PORT", "7497"))   # 7497=TWS paper, 7496=TWS live, 4002=IB Gateway paper, 4001=IB Gateway live
    client_id: int = int(os.getenv("IBKR_CLIENT_ID", "1"))
    timeout: float = float(os.getenv("IBKR_TIMEOUT", "30"))
    readonly: bool = True  # Analytics only — never send orders


@dataclass
class AnalyticsConfig:
    """Portfolio analytics configuration."""
    # Benchmark ticker for alpha/beta/information-ratio calculations
    benchmark: str = os.getenv("BENCHMARK_TICKER", "SPY")

    # Risk-free rate (annualized). Defaults to approximate 3-month T-bill rate.
    risk_free_rate: float = float(os.getenv("RISK_FREE_RATE", "0.05"))

    # Look-back window for historical analysis (calendar days)
    lookback_days: int = int(os.getenv("LOOKBACK_DAYS", "365"))

    # Confidence level for VaR / CVaR
    var_confidence: float = float(os.getenv("VAR_CONFIDENCE", "0.95"))

    # Number of Monte Carlo simulations for MC-VaR
    mc_simulations: int = int(os.getenv("MC_SIMULATIONS", "10000"))

    # Trading days per year used for annualisation
    trading_days_per_year: int = 252

    # Output directory for saved reports / charts
    output_dir: str = os.getenv("OUTPUT_DIR", "reports")


@dataclass
class AppConfig:
    ibkr: IBKRConfig = field(default_factory=IBKRConfig)
    analytics: AnalyticsConfig = field(default_factory=AnalyticsConfig)


# Singleton
config = AppConfig()
