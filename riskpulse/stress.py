from typing import Dict, List
from .models import Portfolio

HISTORICAL_SCENARIOS = {
    "2008_Lehman_Crisis": {"SPY": -0.215, "QQQ": -0.198, "BTC": -0.450, "DEF": -0.180},
    "2020_Covid_Liquidity_Shock": {"SPY": -0.124, "QQQ": -0.115, "BTC": -0.370, "DEF": -0.120},
    "2022_Interest_Rate_Hike": {"SPY": -0.055, "QQQ": -0.082, "BTC": -0.150, "DEF": -0.060},
    "Flash_Crash_Liquidity_Drain": {"SPY": -0.090, "QQQ": -0.095, "BTC": -0.220, "DEF": -0.090}
}

class StressTestEngine:
    @staticmethod
    def simulate_scenarios(portfolio: Portfolio) -> Dict[str, Dict[str, float]]:
        results = {}
        total_val = portfolio.total_value

        for name, shocks in HISTORICAL_SCENARIOS.items():
            post_shock_val = 0.0
            for pos in portfolio.positions:
                shock = shocks.get(pos.symbol.upper(), shocks.get("DEF", -0.10))
                post_shock_val += pos.market_value * (1.0 + shock)

            loss_amount = total_val - post_shock_val
            pct_loss = (loss_amount / total_val) * 100 if total_val > 0 else 0.0

            results[name] = {
                "initial_value": total_val,
                "post_shock_value": post_shock_val,
                "loss_amount": loss_amount,
                "percentage_loss": pct_loss
            }

        return results
