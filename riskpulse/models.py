from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class Position:
    symbol: str
    weight: float
    market_value: float

@dataclass
class Portfolio:
    name: str
    positions: List[Position]

    @property
    def total_value(self) -> float:
        return sum(p.market_value for p in self.positions)

@dataclass
class RiskMetrics:
    parametric_var_95: float
    parametric_var_99: float
    historical_var_95: float
    historical_var_99: float
    expected_shortfall_95: float
    expected_shortfall_99: float
    annualized_volatility: float
    sharpe_ratio: float
    max_drawdown: float
