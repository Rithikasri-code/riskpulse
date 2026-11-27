# RiskPulse: Portfolio Value-at-Risk & Stress-Testing Analytics CLI

RiskPulse is a quantitative portfolio risk engine and command-line analytics tool implemented in Python. It evaluates potential capital drawdown, computes multi-horizon Value-at-Risk (Parametric and Historical simulation), calculates Expected Shortfall (Conditional VaR), and models extreme market shocks through historical financial crisis stress-testing scenarios.

## Architecture

```mermaid
flowchart TD
    Portfolio["Portfolio Ingestion\n(Asset Weights & Total Notional)"] --> Returns["Historical Return Series Matrix"]
    Returns --> Engine["VaREngine Core"]
    Engine --> Parametric["Parametric Variance-Covariance VaR\n(Gaussian Z-Score Scaling 95% & 99%)"]
    Engine --> Historical["Historical Simulation VaR\n(Non-Parametric Quantile Sorting)"]
    Engine --> ExpectedShortfall["Expected Shortfall / CVaR\n(Average Tail Loss Beyond VaR Threshold)"]
    Portfolio --> Stress["StressTestEngine\n(2008 Lehman, 2020 Covid, Rate Hike Shocks)"]
    Parametric --> Report["Terminal Risk Report"]
    Historical --> Report
    ExpectedShortfall --> Report
    Stress --> Report
```

## Features

- Parametric Value-at-Risk: Uses normal distribution covariance scaling across 95% and 99% confidence intervals.
- Historical Simulation VaR: Non-parametric empirical distribution ranking directly reflecting fat tails without assuming Gaussian distributions.
- Expected Shortfall (CVaR): Measures the conditional expected loss beyond the VaR cutoff point, providing a coherent risk measure.
- Crisis Stress Scenarios: Evaluates portfolio resilience against historical market dislocations including the 2008 Lehman collapse, 2020 Covid liquidity crunch, and 2022 interest rate shocks.
- Statistical Risk Metrics: Annualized volatility, Sharpe Ratio, and maximum historical drawdown.

## Command Line Usage

### 1. Compute Portfolio Value-at-Risk
```bash
python -m riskpulse.cli var --capital 1000000 --days 500
```

### 2. Run Historical Crisis Stress Scenarios
```bash
python -m riskpulse.cli stress --capital 1000000
```

## Running Unit Tests

```bash
pytest tests/ -v
```

## License

MIT License
