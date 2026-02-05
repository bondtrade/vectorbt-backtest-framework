import pandas as pd
from abc import ABC, abstractmethod
from typing import Dict, List


class BaseStrategy(ABC):
    """
    Abstract Base Class for all trading strategies.
    Enforces a strict interface for signal generation and state management.
    """

    def __init__(self, name: str, symbols: List[str], parameters: Dict):
        """
        Initializes the strategy with configuration parameters.

        Args:
            name (str): Unique identifier for the strategy.
            symbols (List[str]): List of assets to trade.
            parameters (Dict): Hyperparameters (e.g., lookback periods, thresholds).
        """
        self.name = name
        self.symbols = symbols
        self.parameters = parameters
        self.is_backtest = False

    @abstractmethod
    def on_data(self, data: pd.DataFrame) -> Dict[str, str]:
        """
        Main logic entry point for live trading.
        Called on every new data tick/bar.

        Args:
            data (pd.DataFrame): Multi-index DataFrame with timestamps and symbols.

        Returns:
            Dict[str, str]: Signal dictionary {symbol: 'BUY'|'SELL'|'HOLD'}
        """
        pass

    @abstractmethod
    def optimize(self, historical_data: pd.DataFrame) -> Dict:
        """
        Performs walk-forward optimization to find optimal parameters.
        """
        pass

    def set_backtest_mode(self, enabled: bool):
        self.is_backtest = enabled
