import pandas as pd
import numpy as np
from abc import ABC, abstractmethod


class BaseNormalizer(ABC):
    """
    Abstract base class for data normalization techniques.
    Ensures consistent data scaling across different features for ML models.
    """

    @abstractmethod
    def transform(self, data: pd.DataFrame) -> pd.DataFrame:
        pass

    @abstractmethod
    def inverse_transform(self, data: pd.DataFrame) -> pd.DataFrame:
        pass


class ZScoreNormalizer(BaseNormalizer):
    """
    Standard Z-Score normalization.
    Scales data to have mean 0 and standard deviation 1.
    """

    def __init__(self):
        self.mean = None
        self.std = None

    def fit(self, data: pd.DataFrame):
        self.mean = data.mean()
        # Ensure std is not zero or None to avoid division errors
        self.std = data.std()
        self.std[self.std == 0] = 1
        return self

    def transform(self, data: pd.DataFrame) -> pd.DataFrame:
        if self.std is None or self.mean is None:
            return data
        return data.sub(self.mean).div(self.std)

    def inverse_transform(self, data: pd.DataFrame) -> pd.DataFrame:
        if self.std is None or self.mean is None:
            return data
        return data.mul(self.std).add(self.mean)


class VolatilityScaler(BaseNormalizer):
    """
    Scales data by realized volatility (annualized).
    Useful for regime identification and risk-adjusted returns.
    """

    def __init__(self, window: int = 252):
        self.window = window
        self.scale_factor = None

    def fit(self, data: pd.DataFrame):
        returns = data.pct_change().dropna()
        realized_vol = returns.rolling(window=self.window).std() * np.sqrt(252)
        # Use the latest non-NaN volatility factor
        self.scale_factor = realized_vol.dropna()
        if self.scale_factor.empty:
             self.scale_factor = 1.0
        else:
             self.scale_factor = self.scale_factor.iloc[-1]
        return self

    def transform(self, data: pd.DataFrame) -> pd.DataFrame:
        if self.scale_factor is None:
            return data
        return data.div(self.scale_factor)

    def inverse_transform(self, data: pd.DataFrame) -> pd.DataFrame:
        if self.scale_factor is None:
            return data
        return data.mul(self.scale_factor)
