import pytest
from riskpulse.models import Position, Portfolio
from riskpulse.var_engine import VaREngine
from riskpulse.stress import StressTestEngine

def test_portfolio_valuation():
    positions = [
        Position("AAPL", 0.5, 500000.0),
        Position("GOOG", 0.5, 500000.0),
    ]
    p = Portfolio("Tech_Book", positions)
    assert p.total_value == 1000000.0

def test_var_metrics_calculation():
    positions = [Position("SPY", 1.0, 1000000.0)]
    p = Portfolio("Index_Book", positions)

    returns = [0.01, -0.015, 0.005, -0.02, 0.008, -0.004, 0.012, -0.03, 0.002, 0.001] * 20
    metrics = VaREngine.calculate_portfolio_metrics(p, returns)

    assert metrics.parametric_var_95 > 0.0
    assert metrics.parametric_var_99 > metrics.parametric_var_95
    assert metrics.historical_var_95 > 0.0
    assert metrics.expected_shortfall_95 >= metrics.historical_var_95
    assert metrics.annualized_volatility > 0.0

def test_stress_testing_shocks():
    positions = [
        Position("SPY", 0.6, 600000.0),
        Position("BTC", 0.4, 400000.0),
    ]
    p = Portfolio("Balanced_Book", positions)
    results = StressTestEngine.simulate_scenarios(p)

    assert "2008_Lehman_Crisis" in results
    lehman = results["2008_Lehman_Crisis"]
    assert lehman["initial_value"] == 1000000.0
    assert lehman["post_shock_value"] < 1000000.0
    assert lehman["loss_amount"] > 0.0
    assert lehman["percentage_loss"] > 0.0
