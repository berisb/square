# IBKR Portfolio Analytics Tool

A comprehensive portfolio analytics platform that connects to Interactive Brokers (IBKR) via the TWS/Gateway API and computes every major investment performance and risk management metric.

---

## Features

### Performance Metrics
| Category | Metrics |
|---|---|
| **Core Returns** | Total Return, CAGR, Annualized Log Return |
| **Volatility** | Annualized Volatility, Downside Deviation |
| **Risk-Adjusted** | Sharpe, Sortino, Calmar, Treynor, Omega, Upside Potential Ratio |
| **Benchmark-Relative** | Alpha, Beta, Jensen's Alpha, Information Ratio, Tracking Error, R², Up/Down Capture |
| **Time-Weighted / Money-Weighted** | TWR, MWR (XIRR) |
| **Trade Statistics** | Win Rate, Profit Factor, Payoff Ratio, Gain-to-Pain Ratio |
| **Rolling** | Rolling Returns, Rolling Sharpe, Rolling Beta, Rolling Volatility |

### Risk Metrics
| Category | Metrics |
|---|---|
| **Drawdown** | Maximum Drawdown, Average Drawdown, Drawdown Details (start/valley/end/duration/recovery) |
| **Drawdown Indices** | Ulcer Index, Pain Index, Pain Ratio |
| **VaR (3 methods)** | Historical VaR, Parametric (Gaussian) VaR, Cornish-Fisher VaR, Monte Carlo VaR |
| **CVaR / Expected Shortfall** | Historical CVaR, Parametric CVaR, Monte Carlo CVaR |
| **Distribution** | Skewness, Excess Kurtosis, Tail Ratio, Jarque-Bera normality test |
| **Factor Risk** | Semi-Variance, Bull Beta, Bear Beta, Rolling Correlation |
| **Concentration** | Herfindahl-Hirschman Index (HHI), Effective N |
| **Stress / Tail** | Worst/Best N Days, Consecutive Losses, Tail Loss Ratio |

### Reporting
- **Rich console tables** — color-coded, formatted output
- **6-panel matplotlib figure** — cumulative returns, drawdown, rolling volatility, rolling Sharpe, return distribution, monthly returns heatmap
- **CSV export** — all ~50 metrics in a single file

---

## Architecture

```
square/
├── config.py              # IBKRConfig + AnalyticsConfig (env-var overridable)
├── ibkr_client.py         # IB connection, portfolio/trade/price fetching, return series builder
├── performance_metrics.py # All performance calculations (pure functions on pd.Series)
├── risk_metrics.py        # All risk calculations (pure functions on pd.Series)
├── portfolio_report.py    # Console + chart + CSV report generator
├── main.py                # CLI entry point
└── requirements.txt
```

---

## Prerequisites

1. **Interactive Brokers account** with TWS or IB Gateway running locally
2. **API access enabled** in TWS: `Edit → Global Configuration → API → Settings`
   - Check "Enable ActiveX and Socket Clients"
   - Set socket port (default paper: `7497`, live: `7496`)
3. **Python 3.10+**

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Usage

### Demo mode (no IBKR connection required)
```bash
python main.py --demo
```

### Full report with live IBKR data
```bash
# TWS paper trading (default port 7497)
python main.py

# TWS live trading
python main.py --port 7496

# IB Gateway paper / live
python main.py --port 4002   # paper
python main.py --port 4001   # live
```

### Save chart and CSV
```bash
python main.py --demo --save-chart --save-csv --output-dir reports
```

### Custom parameters
```bash
python main.py \
  --benchmark QQQ \
  --risk-free-rate 0.045 \
  --days 252 \
  --confidence 0.99 \
  --mc-sims 50000 \
  --save-chart \
  --save-csv
```

### All CLI flags
```
--host           TWS/Gateway host          (default: 127.0.0.1)
--port           TWS/Gateway port          (default: 7497)
--client-id      API client ID             (default: 1)
--benchmark      Benchmark ticker          (default: SPY)
--risk-free-rate Annualized risk-free rate (default: 0.05)
--days           Look-back window (days)   (default: 365)
--confidence     VaR/CVaR confidence       (default: 0.95)
--mc-sims        Monte Carlo simulations   (default: 10000)
--save-chart     Save PNG chart
--save-csv       Save metrics CSV
--output-dir     Output directory          (default: reports)
--quiet          Suppress console output
--demo           Run with synthetic data
--verbose        Enable debug logging
```

### Environment variable overrides
```bash
export IBKR_HOST=192.168.1.100
export IBKR_PORT=7496
export BENCHMARK_TICKER=QQQ
export RISK_FREE_RATE=0.045
export LOOKBACK_DAYS=504
export VAR_CONFIDENCE=0.99
export MC_SIMULATIONS=50000
export OUTPUT_DIR=/data/reports
python main.py
```

---

## Metric Definitions

### Performance

| Metric | Formula / Description |
|---|---|
| **Total Return** | `∏(1 + rᵢ) − 1` |
| **CAGR** | `(1 + total_return)^(1/years) − 1` |
| **Sharpe Ratio** | `(Rp − Rf) / σp` annualized |
| **Sortino Ratio** | `(Rp − Rf) / σ_downside` |
| **Calmar Ratio** | `CAGR / |Max Drawdown|` |
| **Treynor Ratio** | `(Rp − Rf) / β` |
| **Omega Ratio** | `Σ gains above MAR / Σ losses below MAR` |
| **Jensen's Alpha** | `Rp − [Rf + β(Rb − Rf)]` annualized |
| **Information Ratio** | `annualized active return / tracking error` |
| **Tracking Error** | `annualized std(Rp − Rb)` |
| **Upside Capture** | `portfolio return on benchmark up-days / benchmark return` |
| **Downside Capture** | `portfolio return on benchmark down-days / benchmark return` |

### Risk

| Metric | Formula / Description |
|---|---|
| **Maximum Drawdown** | `min(wealth / peak_wealth − 1)` |
| **Ulcer Index** | `√mean(drawdown²)` — penalises depth and duration |
| **Pain Index** | `mean(|drawdown|)` |
| **Historical VaR** | Empirical quantile at `(1−c)` level |
| **Parametric VaR** | `−(μ + z_c · σ)` under Gaussian assumption |
| **Cornish-Fisher VaR** | Parametric VaR adjusted for skewness & kurtosis |
| **Monte Carlo VaR** | Simulated quantile from GBM |
| **Historical CVaR** | `E[loss | loss > VaR]` from observed returns |
| **Parametric CVaR** | `−μ + σ · φ(z) / (1−c)` |
| **HHI** | `Σ wᵢ²` — concentration index |
| **Effective N** | `1 / HHI` — effective number of positions |
| **Bull/Bear Beta** | Beta computed on up/down benchmark days separately |

---

## Programmatic Usage

```python
from ibkr_client import connect, disconnect, get_portfolio, build_portfolio_returns, get_benchmark_returns
from performance_metrics import compute_all_performance_metrics
from risk_metrics import compute_all_risk_metrics
from portfolio_report import PortfolioReport
from config import config

ib = connect()
portfolio_df = get_portfolio(ib)
port_ret = build_portfolio_returns(ib, portfolio_df)
disconnect(ib)

bench_ret = get_benchmark_returns("SPY")

perf = compute_all_performance_metrics(port_ret, bench_ret, risk_free_rate=0.05)
risk = compute_all_risk_metrics(port_ret, bench_ret, confidence=0.95)

report = PortfolioReport(port_ret, bench_ret, portfolio_df, {}, perf, risk)
report.print_console()
report.save_charts("reports/analytics.png")
report.save_csv("reports/metrics.csv")
```
