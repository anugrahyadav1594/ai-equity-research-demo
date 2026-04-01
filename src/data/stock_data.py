"""
Indian Stock Data Fetcher.
Tries Yahoo Finance first, falls back to hardcoded sample data.
"""

import pandas as pd
import numpy as np
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)

# Try importing yfinance, but don't fail if Yahoo is blocked
try:
    import yfinance as yf
    YF_AVAILABLE = True
except ImportError:
    YF_AVAILABLE = False

from src.data.sample_financials import (
    get_sample_info,
    get_sample_income_stmt,
    get_sample_balance_sheet,
    get_sample_cashflow,
    get_sample_price_history,
)


class IndianStockData:
    """
    Fetches financial data for NSE-listed companies.
    Uses Yahoo Finance if available, otherwise falls back to sample data.
    """

    def __init__(self, symbol: str):
        self.raw_symbol = symbol.replace('.NS', '').replace('.BO', '')
        if not symbol.endswith('.NS') and not symbol.endswith('.BO'):
            self.symbol = f"{symbol}.NS"
        else:
            self.symbol = symbol

        self._info = None
        self._yf_failed = False

        if YF_AVAILABLE:
            try:
                self.ticker = yf.Ticker(self.symbol)
            except:
                self.ticker = None
                self._yf_failed = True
        else:
            self.ticker = None
            self._yf_failed = True

    @property
    def info(self) -> dict:
        """Company info — tries Yahoo, falls back to sample."""
        if self._info is not None:
            return self._info

        if not self._yf_failed and self.ticker:
            try:
                self._info = self.ticker.info
                if self._info and len(self._info) > 5:
                    logger.info(f"Got live info for {self.symbol}")
                    return self._info
                else:
                    logger.warning(f"Yahoo info too small for {self.symbol}, using sample")
                    self._yf_failed = True
            except Exception as e:
                logger.warning(f"Yahoo info failed for {self.symbol}: {e}, using sample")
                self._yf_failed = True

        self._info = get_sample_info(self.raw_symbol)
        if not self._info:
            self._info = {}
        return self._info

    def get_income_statement(self, quarterly: bool = False) -> Optional[pd.DataFrame]:
        """Get Income Statement — tries Yahoo, falls back to sample."""
        if not self._yf_failed and self.ticker:
            try:
                if quarterly:
                    df = self.ticker.quarterly_financials
                else:
                    df = self.ticker.financials
                if df is not None and not df.empty:
                    return df
            except:
                pass

        df = get_sample_income_stmt(self.raw_symbol)
        return df if not df.empty else None

    def get_balance_sheet(self, quarterly: bool = False) -> Optional[pd.DataFrame]:
        """Get Balance Sheet — tries Yahoo, falls back to sample."""
        if not self._yf_failed and self.ticker:
            try:
                if quarterly:
                    df = self.ticker.quarterly_balance_sheet
                else:
                    df = self.ticker.balance_sheet
                if df is not None and not df.empty:
                    return df
            except:
                pass

        df = get_sample_balance_sheet(self.raw_symbol)
        return df if not df.empty else None

    def get_cashflow(self, quarterly: bool = False) -> Optional[pd.DataFrame]:
        """Get Cash Flow — tries Yahoo, falls back to sample."""
        if not self._yf_failed and self.ticker:
            try:
                if quarterly:
                    df = self.ticker.quarterly_cashflow
                else:
                    df = self.ticker.cashflow
                if df is not None and not df.empty:
                    return df
            except:
                pass

        df = get_sample_cashflow(self.raw_symbol)
        return df if not df.empty else None

    def get_key_ratios(self) -> Dict[str, Any]:
        """Calculate key financial ratios."""
        i = self.info
        return {
            "Market Cap (INR Cr)": self._to_crores(i.get('marketCap')),
            "P/E Ratio (TTM)": self._safe_round(i.get('trailingPE')),
            "Forward P/E": self._safe_round(i.get('forwardPE')),
            "P/B Ratio": self._safe_round(i.get('priceToBook')),
            "EV/EBITDA": self._safe_round(i.get('enterpriseToEbitda')),
            "PEG Ratio": self._safe_round(i.get('pegRatio')),
            "ROE (%)": self._to_percent(i.get('returnOnEquity')),
            "ROA (%)": self._to_percent(i.get('returnOnAssets')),
            "Profit Margin (%)": self._to_percent(i.get('profitMargins')),
            "Operating Margin (%)": self._to_percent(i.get('operatingMargins')),
            "Gross Margin (%)": self._to_percent(i.get('grossMargins')),
            "Debt/Equity": self._safe_round(i.get('debtToEquity')),
            "Current Ratio": self._safe_round(i.get('currentRatio')),
            "Quick Ratio": self._safe_round(i.get('quickRatio')),
            "EPS (TTM)": self._safe_round(i.get('trailingEps')),
            "Book Value": self._safe_round(i.get('bookValue')),
            "Dividend Yield (%)": self._to_percent(i.get('dividendYield')),
            "Revenue Growth (%)": self._to_percent(i.get('revenueGrowth')),
            "Earnings Growth (%)": self._to_percent(i.get('earningsGrowth')),
            "52W High": self._safe_round(i.get('fiftyTwoWeekHigh')),
            "52W Low": self._safe_round(i.get('fiftyTwoWeekLow')),
            "50D MA": self._safe_round(i.get('fiftyDayAverage')),
            "200D MA": self._safe_round(i.get('twoHundredDayAverage')),
            "Beta": self._safe_round(i.get('beta')),
        }

    def get_company_info(self) -> Dict[str, Any]:
        """Get company overview."""
        i = self.info
        return {
            "Name": i.get('longName', 'N/A'),
            "Sector": i.get('sector', 'N/A'),
            "Industry": i.get('industry', 'N/A'),
            "Description": i.get('longBusinessSummary', 'No description available.'),
            "Website": i.get('website', 'N/A'),
            "Employees": i.get('fullTimeEmployees', 'N/A'),
            "Market Cap": self._to_crores(i.get('marketCap')),
            "Currency": i.get('currency', 'INR'),
        }

    def get_historical_prices(self, period: str = "1y", interval: str = "1d") -> Optional[pd.DataFrame]:
        """Get historical prices — tries Yahoo, falls back to generated sample."""
        if not self._yf_failed and self.ticker:
            try:
                hist = self.ticker.history(period=period, interval=interval)
                if hist is not None and not hist.empty:
                    return hist
            except:
                pass

        return get_sample_price_history(self.raw_symbol)

    def get_current_price(self) -> Optional[float]:
        """Get current market price."""
        try:
            return self.info.get('currentPrice') or self.info.get('regularMarketPrice')
        except:
            return None

    @staticmethod
    def _to_crores(value) -> Optional[str]:
        if value is None:
            return "N/A"
        try:
            crores = value / 1e7
            if crores >= 100000:
                return f"{crores/100000:.2f} Lakh Cr"
            elif crores >= 1000:
                return f"{crores/1000:.2f}K Cr"
            else:
                return f"{crores:.2f} Cr"
        except:
            return "N/A"

    @staticmethod
    def _to_percent(value) -> Optional[str]:
        if value is None:
            return "N/A"
        try:
            return f"{value * 100:.2f}%"
        except:
            return "N/A"

    @staticmethod
    def _safe_round(value, decimals: int = 2):
        if value is None:
            return "N/A"
        try:
            return round(float(value), decimals)
        except:
            return "N/A"
