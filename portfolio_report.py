"""
Portfolio report generator.

Produces:
  1. A rich text console report (via the `rich` library)
  2. A multi-panel matplotlib figure saved as a PNG
  3. An optional CSV export of all metrics

Usage
-----
    report = PortfolioReport(
        portfolio_returns=port_ret,
        benchmark_returns=bench_ret,
        portfolio_df=portfolio_df,
        account_summary=account_summary,
        perf_metrics=perf_metrics,
        risk_metrics=risk_metrics,
        config=config.analytics,
    )
    report.print_console()
    report.save_charts("reports/portfolio_report.png")
    report.save_csv("reports/metrics.csv")
"""

from __future__ import annotations

import os
from datetime import datetime
from typing import Optional

import matplotlib
matplotlib.use("Agg")  # non-interactive backend for headless environments
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mtick
import numpy as np
import pandas as pd
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.columns import Columns
from rich import box

from config import AnalyticsConfig
from risk_metrics import drawdown_series, worst_n_days, best_n_days


console = Console()

_FMT_PCT = "{:.2%}"
_FMT_2DP = "{:.4f}"
_FMT_DOLLAR = "${:,.2f}"


def _pct(v) -> str:
    try:
        return _FMT_PCT.format(v)
    except (TypeError, ValueError):
        return "N/A"


def _dp(v, dp: int = 4) -> str:
    try:
        return f"{v:.{dp}f}"
    except (TypeError, ValueError):
        return "N/A"


def _dollar(v) -> str:
    try:
        return _FMT_DOLLAR.format(v)
    except (TypeError, ValueError):
        return "N/A"


# ---------------------------------------------------------------------------
# Main report class
# ---------------------------------------------------------------------------

class PortfolioReport:
    def __init__(
        self,
        portfolio_returns: pd.Series,
        benchmark_returns: pd.Series,
        portfolio_df: pd.DataFrame,
        account_summary: dict,
        perf_metrics: dict,
        risk_metrics: dict,
        cfg: Optional[AnalyticsConfig] = None,
    ):
        self.port_ret = portfolio_returns
        self.bench_ret = benchmark_returns
        self.portfolio_df = portfolio_df
        self.account_summary = account_summary
        self.perf = perf_metrics
        self.risk = risk_metrics
        self.cfg = cfg or AnalyticsConfig()

        self.generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # -----------------------------------------------------------------------
    # Console output
    # -----------------------------------------------------------------------

    def print_console(self) -> None:
        """Print a full rich-formatted report to the terminal."""
        console.print()
        console.rule(f"[bold cyan]IBKR Portfolio Analytics Report — {self.generated_at}[/bold cyan]")
        console.print()

        self._print_account_summary()
        self._print_positions()
        self._print_performance()
        self._print_risk()
        self._print_drawdown_table()
        self._print_tail_days()
        console.print()
        console.rule("[bold cyan]End of Report[/bold cyan]")

    def _print_account_summary(self) -> None:
        t = Table(title="Account Summary", box=box.SIMPLE_HEAVY, show_header=False)
        t.add_column("Key", style="bold")
        t.add_column("Value", justify="right")
        for k, v in self.account_summary.items():
            if isinstance(v, float):
                display = _dollar(v) if abs(v) > 1 else _dp(v)
            else:
                display = str(v)
            t.add_row(k, display)
        console.print(t)

    def _print_positions(self) -> None:
        if self.portfolio_df.empty:
            console.print("[yellow]No open positions.[/yellow]")
            return
        t = Table(title="Current Positions", box=box.SIMPLE_HEAVY)
        cols = ["symbol", "sec_type", "position", "avg_cost", "market_price",
                "market_value", "unrealized_pnl", "realized_pnl"]
        for c in cols:
            t.add_column(c.replace("_", " ").title(), justify="right" if c not in ("symbol", "sec_type") else "left")
        for _, row in self.portfolio_df.iterrows():
            t.add_row(
                str(row.get("symbol", "")),
                str(row.get("sec_type", "")),
                _dp(row.get("position", 0), 0),
                _dollar(row.get("avg_cost", 0)),
                _dollar(row.get("market_price", 0)),
                _dollar(row.get("market_value", 0)),
                _dollar(row.get("unrealized_pnl", 0)),
                _dollar(row.get("realized_pnl", 0)),
            )
        console.print(t)

    def _print_performance(self) -> None:
        p = self.perf
        rows = [
            ("Total Return", _pct(p.get("total_return"))),
            ("CAGR", _pct(p.get("cagr"))),
            ("Annualized Log Return", _pct(p.get("annualized_log_return"))),
            ("Annualized Volatility", _pct(p.get("annualized_volatility"))),
            ("Downside Deviation", _pct(p.get("downside_deviation"))),
            ("Sharpe Ratio", _dp(p.get("sharpe_ratio"))),
            ("Sortino Ratio", _dp(p.get("sortino_ratio"))),
            ("Calmar Ratio", _dp(p.get("calmar_ratio"))),
            ("Treynor Ratio", _dp(p.get("treynor_ratio"))),
            ("Omega Ratio", _dp(p.get("omega_ratio"))),
            ("Upside Potential Ratio", _dp(p.get("upside_potential_ratio"))),
            ("Alpha (annualized)", _pct(p.get("alpha"))),
            ("Beta", _dp(p.get("beta"))),
            ("Jensen's Alpha", _pct(p.get("jensens_alpha"))),
            ("Information Ratio", _dp(p.get("information_ratio"))),
            ("Tracking Error", _pct(p.get("tracking_error"))),
            ("R²", _dp(p.get("r_squared"))),
            ("Upside Capture", _pct(p.get("upside_capture"))),
            ("Downside Capture", _pct(p.get("downside_capture"))),
            ("Win Rate", _pct(p.get("win_rate"))),
            ("Profit Factor", _dp(p.get("profit_factor"))),
            ("Payoff Ratio", _dp(p.get("payoff_ratio"))),
            ("Gain-to-Pain Ratio", _dp(p.get("gain_to_pain_ratio"))),
        ]
        t = Table(title=f"Performance Metrics (Benchmark: {self.cfg.benchmark}, Rf: {self.cfg.risk_free_rate:.1%})",
                  box=box.SIMPLE_HEAVY)
        t.add_column("Metric", style="bold")
        t.add_column("Value", justify="right")
        for label, val in rows:
            t.add_row(label, val)
        console.print(t)

    def _print_risk(self) -> None:
        r = self.risk
        conf = self.cfg.var_confidence
        rows = [
            ("Maximum Drawdown", _pct(r.get("maximum_drawdown"))),
            ("Average Drawdown", _pct(r.get("average_drawdown"))),
            ("Ulcer Index", _dp(r.get("ulcer_index"))),
            ("Pain Index", _dp(r.get("pain_index"))),
            ("Pain Ratio", _dp(r.get("pain_ratio"))),
            (f"Historical VaR ({conf:.0%})", _pct(r.get("historical_var"))),
            (f"Parametric VaR ({conf:.0%})", _pct(r.get("parametric_var"))),
            (f"Cornish-Fisher VaR ({conf:.0%})", _pct(r.get("cornish_fisher_var"))),
            (f"Monte Carlo VaR ({conf:.0%})", _pct(r.get("monte_carlo_var"))),
            (f"Historical CVaR ({conf:.0%})", _pct(r.get("historical_cvar"))),
            (f"Parametric CVaR ({conf:.0%})", _pct(r.get("parametric_cvar"))),
            (f"Monte Carlo CVaR ({conf:.0%})", _pct(r.get("monte_carlo_cvar"))),
            ("Skewness", _dp(r.get("skewness"))),
            ("Excess Kurtosis", _dp(r.get("excess_kurtosis"))),
            ("Tail Ratio (95/5)", _dp(r.get("tail_ratio"))),
            ("Jarque-Bera p-value", _dp(r.get("jb_p_value"))),
            ("Reject Normality (5%)", str(r.get("reject_normality", "N/A"))),
            ("Semi-Variance", _dp(r.get("semi_variance"))),
            ("Bull Beta", _dp(r.get("bull_beta"))),
            ("Bear Beta", _dp(r.get("bear_beta"))),
            ("Max Consecutive Losses", str(r.get("max_consecutive_losses", "N/A"))),
            ("Avg Consecutive Losses", _dp(r.get("avg_consecutive_losses"))),
            ("Tail Loss Ratio (5%)", _pct(r.get("tail_loss_ratio"))),
        ]
        if "herfindahl_index" in r:
            rows += [
                ("Herfindahl Index (HHI)", _dp(r.get("herfindahl_index"))),
                ("Effective N (1/HHI)", _dp(r.get("effective_n"))),
            ]
        t = Table(title=f"Risk Metrics (VaR/CVaR confidence: {conf:.0%})", box=box.SIMPLE_HEAVY)
        t.add_column("Metric", style="bold")
        t.add_column("Value", justify="right")
        for label, val in rows:
            t.add_row(label, val)
        console.print(t)

    def _print_drawdown_table(self) -> None:
        from risk_metrics import drawdown_details
        try:
            details = drawdown_details(self.port_ret)
            if details.empty:
                return
            top5 = details.head(5)
            t = Table(title="Top 5 Drawdown Periods", box=box.SIMPLE_HEAVY)
            for col in top5.columns:
                t.add_column(col.replace("_", " ").title(), justify="right" if col.endswith(("pct", "days")) else "left")
            for _, row in top5.iterrows():
                t.add_row(*[str(v) if v is not None else "ongoing" for v in row.values])
            console.print(t)
        except Exception:
            pass

    def _print_tail_days(self) -> None:
        try:
            worst = worst_n_days(self.port_ret, 5)
            best = best_n_days(self.port_ret, 5)

            tw = Table(title="5 Worst Days", box=box.SIMPLE_HEAVY)
            tw.add_column("Date", style="bold")
            tw.add_column("Return", justify="right")
            for date, val in worst.items():
                tw.add_row(str(date.date() if hasattr(date, "date") else date), _pct(val))

            tb = Table(title="5 Best Days", box=box.SIMPLE_HEAVY)
            tb.add_column("Date", style="bold")
            tb.add_column("Return", justify="right")
            for date, val in best.items():
                tb.add_row(str(date.date() if hasattr(date, "date") else date), _pct(val))

            console.print(Columns([tw, tb]))
        except Exception:
            pass

    # -----------------------------------------------------------------------
    # Charts
    # -----------------------------------------------------------------------

    def save_charts(self, output_path: str = "reports/portfolio_report.png") -> str:
        """
        Generate a multi-panel analytics chart and save to *output_path*.
        Returns the path of the saved file.
        """
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        p = self.port_ret.dropna()
        b = self.bench_ret.dropna()

        # Align series
        aligned = pd.concat([p, b], axis=1, join="inner").dropna()
        aligned.columns = ["Portfolio", self.cfg.benchmark]

        fig = plt.figure(figsize=(20, 24), facecolor="#0d0d0d")
        fig.suptitle(
            f"Portfolio Analytics Report  |  Generated {self.generated_at}",
            color="white", fontsize=15, y=0.995, fontweight="bold"
        )
        gs = gridspec.GridSpec(4, 2, figure=fig, hspace=0.45, wspace=0.3)

        style = {
            "port_color": "#00e5ff",
            "bench_color": "#ff6f00",
            "dd_color": "#ef5350",
            "text_color": "white",
            "grid_color": "#2a2a2a",
            "bg_color": "#0d0d0d",
        }

        def _style_ax(ax, title: str) -> None:
            ax.set_facecolor(style["bg_color"])
            ax.tick_params(colors=style["text_color"])
            ax.title.set_color(style["text_color"])
            ax.set_title(title, fontsize=11, pad=8)
            for spine in ax.spines.values():
                spine.set_edgecolor(style["grid_color"])
            ax.grid(True, color=style["grid_color"], linewidth=0.5)

        # ---- Panel 1: Cumulative returns ----
        ax1 = fig.add_subplot(gs[0, :])
        cumport = (1 + aligned["Portfolio"]).cumprod() - 1
        cumbench = (1 + aligned[self.cfg.benchmark]).cumprod() - 1
        ax1.plot(cumport.index, cumport * 100, color=style["port_color"], linewidth=1.5, label="Portfolio")
        ax1.plot(cumbench.index, cumbench * 100, color=style["bench_color"], linewidth=1.5, label=self.cfg.benchmark)
        ax1.yaxis.set_major_formatter(mtick.PercentFormatter())
        ax1.legend(facecolor="#1a1a1a", labelcolor=style["text_color"])
        _style_ax(ax1, "Cumulative Returns")

        # ---- Panel 2: Drawdown ----
        ax2 = fig.add_subplot(gs[1, :])
        dd = drawdown_series(p) * 100
        ax2.fill_between(dd.index, dd, 0, color=style["dd_color"], alpha=0.6)
        ax2.plot(dd.index, dd, color=style["dd_color"], linewidth=0.8)
        ax2.yaxis.set_major_formatter(mtick.PercentFormatter())
        _style_ax(ax2, "Drawdown (%)")

        # ---- Panel 3: Rolling 21-day volatility ----
        ax3 = fig.add_subplot(gs[2, 0])
        from performance_metrics import rolling_volatility
        rvol = rolling_volatility(p, window=21) * 100
        ax3.plot(rvol.index, rvol, color=style["port_color"], linewidth=1.2)
        ax3.yaxis.set_major_formatter(mtick.PercentFormatter())
        _style_ax(ax3, "Rolling 21-Day Annualized Volatility (%)")

        # ---- Panel 4: Rolling 63-day Sharpe ----
        ax4 = fig.add_subplot(gs[2, 1])
        from performance_metrics import rolling_sharpe
        rsharpe = rolling_sharpe(p, window=63, risk_free_rate=self.cfg.risk_free_rate)
        ax4.plot(rsharpe.index, rsharpe, color=style["port_color"], linewidth=1.2)
        ax4.axhline(0, color=style["grid_color"], linewidth=1)
        _style_ax(ax4, "Rolling 63-Day Sharpe Ratio")

        # ---- Panel 5: Return distribution ----
        ax5 = fig.add_subplot(gs[3, 0])
        ax5.hist(p * 100, bins=50, color=style["port_color"], alpha=0.7, edgecolor="none")
        ax5.axvline(0, color="white", linewidth=0.8, linestyle="--")
        ax5.set_xlabel("Daily Return (%)", color=style["text_color"])
        ax5.yaxis.set_tick_params(labelcolor=style["text_color"])
        _style_ax(ax5, "Return Distribution")

        # ---- Panel 6: Monthly returns heatmap ----
        ax6 = fig.add_subplot(gs[3, 1])
        try:
            monthly = (1 + p).resample("ME").prod() - 1
            monthly_df = monthly.to_frame(name="ret")
            monthly_df["year"] = monthly_df.index.year
            monthly_df["month"] = monthly_df.index.month
            pivot = monthly_df.pivot(index="year", columns="month", values="ret")
            pivot.columns = ["Jan","Feb","Mar","Apr","May","Jun",
                             "Jul","Aug","Sep","Oct","Nov","Dec"][:len(pivot.columns)]
            im = ax6.imshow(pivot.values * 100, aspect="auto", cmap="RdYlGn",
                            vmin=-10, vmax=10)
            ax6.set_xticks(range(len(pivot.columns)))
            ax6.set_xticklabels(pivot.columns, fontsize=7, color=style["text_color"])
            ax6.set_yticks(range(len(pivot.index)))
            ax6.set_yticklabels(pivot.index, fontsize=7, color=style["text_color"])
            for i in range(pivot.shape[0]):
                for j in range(pivot.shape[1]):
                    v = pivot.values[i, j]
                    if not np.isnan(v):
                        ax6.text(j, i, f"{v:.1f}%", ha="center", va="center",
                                 fontsize=6, color="white" if abs(v) > 5 else "black")
            plt.colorbar(im, ax=ax6, shrink=0.8).ax.tick_params(colors=style["text_color"])
        except Exception:
            ax6.text(0.5, 0.5, "Insufficient data for\nmonthly heatmap",
                     ha="center", va="center", color=style["text_color"], transform=ax6.transAxes)
        _style_ax(ax6, "Monthly Returns Heatmap (%)")

        plt.savefig(output_path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
        plt.close(fig)
        return output_path

    # -----------------------------------------------------------------------
    # CSV export
    # -----------------------------------------------------------------------

    def save_csv(self, output_path: str = "reports/metrics.csv") -> str:
        """Export all metrics to a CSV file."""
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        combined = {**self.perf, **self.risk}
        rows = [{"metric": k, "value": v} for k, v in combined.items()]
        df = pd.DataFrame(rows)
        df.to_csv(output_path, index=False)
        return output_path
