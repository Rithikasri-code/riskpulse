import argparse
import sys
import json
import random
from .models import Portfolio, Position
from .var_engine import VaREngine
from .stress import StressTestEngine

def generate_synthetic_returns(days: int = 500, mean: float = 0.0005, stdev: float = 0.015):
    random.seed(42)
    return [random.gauss(mean, stdev) for _ in range(days)]

def main():
    parser = argparse.ArgumentParser(description="RiskPulse: Portfolio Value-at-Risk & Stress Testing CLI")
    subparsers = parser.add_subparsers(dest="command")

    var_parser = subparsers.add_parser("var")
    var_parser.add_argument("--capital", type=float, default=1000000.0)
    var_parser.add_argument("--days", type=int, default=500)

    stress_parser = subparsers.add_parser("stress")
    stress_parser.add_argument("--capital", type=float, default=1000000.0)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(0)

    positions = [
        Position("SPY", 0.50, args.capital * 0.50),
        Position("QQQ", 0.30, args.capital * 0.30),
        Position("BTC", 0.20, args.capital * 0.20),
    ]
    portfolio = Portfolio("Institutional_Growth_Book", positions)

    if args.command == "var":
        hist_returns = generate_synthetic_returns(args.days)
        metrics = VaREngine.calculate_portfolio_metrics(portfolio, hist_returns)

        print("-" * 75)
        print("RISKPULSE // PORTFOLIO VALUE-AT-RISK (VaR) ANALYSIS")
        print(f"Portfolio Total Value: ${portfolio.total_value:,.2f}")
        print("-" * 75)
        print(f"{'Metric':<35} | {'Value':<18} | {'% Capital':<12}")
        print("-" * 75)
        print(f"{'Parametric VaR (95% 1-Day)':<35} | ${metrics.parametric_var_95:>16,.2f} | {metrics.parametric_var_95 / portfolio.total_value * 100:>10.2f}%")
        print(f"{'Parametric VaR (99% 1-Day)':<35} | ${metrics.parametric_var_99:>16,.2f} | {metrics.parametric_var_99 / portfolio.total_value * 100:>10.2f}%")
        print(f"{'Historical VaR (95% 1-Day)':<35} | ${metrics.historical_var_95:>16,.2f} | {metrics.historical_var_95 / portfolio.total_value * 100:>10.2f}%")
        print(f"{'Historical VaR (99% 1-Day)':<35} | ${metrics.historical_var_99:>16,.2f} | {metrics.historical_var_99 / portfolio.total_value * 100:>10.2f}%")
        print(f"{'Expected Shortfall / CVaR (95%)':<35} | ${metrics.expected_shortfall_95:>16,.2f} | {metrics.expected_shortfall_95 / portfolio.total_value * 100:>10.2f}%")
        print(f"{'Expected Shortfall / CVaR (99%)':<35} | ${metrics.expected_shortfall_99:>16,.2f} | {metrics.expected_shortfall_99 / portfolio.total_value * 100:>10.2f}%")
        print("-" * 75)
        print(f"Annualized Volatility: {metrics.annualized_volatility * 100:.2f}% | Sharpe Ratio: {metrics.sharpe_ratio:.2f} | Max Drawdown: {metrics.max_drawdown * 100:.2f}%")

    elif args.command == "stress":
        results = StressTestEngine.simulate_scenarios(portfolio)
        print("-" * 80)
        print("RISKPULSE // HISTORICAL CRISIS STRESS-TESTING SCENARIOS")
        print(f"Portfolio Inception Value: ${portfolio.total_value:,.2f}")
        print("-" * 80)
        print(f"{'Crisis Scenario':<32} | {'Post-Shock Value':<18} | {'Loss ($)':<14} | {'Loss (%)':<10}")
        print("-" * 80)
        for name, data in results.items():
            print(f"{name:<32} | ${data['post_shock_value']:>16,.2f} | -${data['loss_amount']:>12,.2f} | -{data['percentage_loss']:>8.2f}%")
        print("-" * 80)

if __name__ == "__main__":
    main()
