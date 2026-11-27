import math
from typing import List, Dict, Tuple
from .models import Portfolio, Position, RiskMetrics

class VaREngine:
    Z_95 = 1.6448536269514722
    Z_99 = 2.3263478740408408

    @staticmethod
    def calculate_returns_mean_and_stdev(returns: List[float]) -> Tuple[float, float]:
        if not returns:
            return 0.0, 0.0
        n = len(returns)
        mean = sum(returns) / n
        variance = sum((r - mean) ** 2 for r in returns) / max(1, n - 1)
        return mean, math.sqrt(variance)

    @classmethod
    def calculate_portfolio_metrics(
        cls,
        portfolio: Portfolio,
        historical_returns: List[float],
        risk_free_rate: float = 0.04
    ) -> RiskMetrics:
        if not historical_returns:
            return RiskMetrics(0, 0, 0, 0, 0, 0, 0, 0, 0)

        n = len(historical_returns)
        mean_daily, stdev_daily = cls.calculate_returns_mean_and_stdev(historical_returns)
        total_val = portfolio.total_value

        p_var_95 = total_val * (cls.Z_95 * stdev_daily - mean_daily)
        p_var_99 = total_val * (cls.Z_99 * stdev_daily - mean_daily)

        sorted_returns = sorted(historical_returns)
        idx_95 = max(0, int(0.05 * n))
        idx_99 = max(0, int(0.01 * n))

        h_ret_95 = sorted_returns[idx_95]
        h_ret_99 = sorted_returns[idx_99]

        h_var_95 = total_val * (-h_ret_95)
        h_var_99 = total_val * (-h_ret_99)

        tail_95 = sorted_returns[:max(1, idx_95)]
        tail_99 = sorted_returns[:max(1, idx_99)]

        es_95 = total_val * (-sum(tail_95) / len(tail_95))
        es_99 = total_val * (-sum(tail_99) / len(tail_99))

        annual_vol = stdev_daily * math.sqrt(252)
        annual_return = mean_daily * 252
        sharpe = (annual_return - risk_free_rate) / annual_vol if annual_vol > 0 else 0.0

        cum = 1.0
        peak = 1.0
        max_dd = 0.0
        for r in historical_returns:
            cum *= (1.0 + r)
            if cum > peak:
                peak = cum
            dd = (peak - cum) / peak
            if dd > max_dd:
                max_dd = dd

        return RiskMetrics(
            parametric_var_95=max(0.0, p_var_95),
            parametric_var_99=max(0.0, p_var_99),
            historical_var_95=max(0.0, h_var_95),
            historical_var_99=max(0.0, h_var_99),
            expected_shortfall_95=max(0.0, es_95),
            expected_shortfall_99=max(0.0, es_99),
            annualized_volatility=annual_vol,
            sharpe_ratio=sharpe,
            max_drawdown=max_dd
        )
