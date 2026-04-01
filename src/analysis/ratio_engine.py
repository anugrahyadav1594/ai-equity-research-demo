"""
Financial Ratio Engine.
Calculates 30+ ratios from yfinance financial statements.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class RatioEngine:
    """Calculates comprehensive financial ratios from 3 statements."""

    def __init__(self, income_stmt: pd.DataFrame, balance_sheet: pd.DataFrame,
                 cashflow: pd.DataFrame, info: dict):
        self.is_ = income_stmt
        self.bs = balance_sheet
        self.cf = cashflow
        self.info = info

    def _safe_get(self, df: pd.DataFrame, label: str, col_idx: int = 0):
        """Safely get a value from a DataFrame"""
        try:
            if df is None or df.empty:
                return None
            if label in df.index:
                val = df.loc[label].iloc[col_idx]
                if pd.isna(val):
                    return None
                return float(val)
        except (KeyError, IndexError, TypeError):
            pass
        return None

    def _safe_divide(self, numerator, denominator, multiply: float = 1.0) -> Optional[float]:
        """Safely divide two values"""
        if numerator is None or denominator is None or denominator == 0:
            return None
        try:
            return round((numerator / denominator) * multiply, 2)
        except:
            return None

    def profitability_ratios(self) -> Dict[str, Any]:
        """Calculate profitability ratios"""
        revenue = self._safe_get(self.is_, 'Total Revenue')
        gross_profit = self._safe_get(self.is_, 'Gross Profit')
        operating_income = self._safe_get(self.is_, 'Operating Income')
        ebitda = self._safe_get(self.is_, 'EBITDA')
        net_income = self._safe_get(self.is_, 'Net Income')
        total_equity = self._safe_get(self.bs, 'Stockholders Equity')
        total_assets = self._safe_get(self.bs, 'Total Assets')

        return {
            "Gross Margin (%)": self._safe_divide(gross_profit, revenue, 100),
            "Operating Margin (%)": self._safe_divide(operating_income, revenue, 100),
            "EBITDA Margin (%)": self._safe_divide(ebitda, revenue, 100),
            "Net Profit Margin (%)": self._safe_divide(net_income, revenue, 100),
            "Return on Equity (%)": self._safe_divide(net_income, total_equity, 100),
            "Return on Assets (%)": self._safe_divide(net_income, total_assets, 100),
        }

    def liquidity_ratios(self) -> Dict[str, Any]:
        """Calculate liquidity ratios"""
        current_assets = self._safe_get(self.bs, 'Current Assets')
        current_liabilities = self._safe_get(self.bs, 'Current Liabilities')
        inventory = self._safe_get(self.bs, 'Inventory') or 0
        cash = self._safe_get(self.bs, 'Cash And Cash Equivalents') or 0

        return {
            "Current Ratio": self._safe_divide(current_assets, current_liabilities),
            "Quick Ratio": self._safe_divide(
                (current_assets - inventory) if current_assets else None,
                current_liabilities
            ),
            "Cash Ratio": self._safe_divide(cash, current_liabilities),
        }

    def leverage_ratios(self) -> Dict[str, Any]:
        """Calculate leverage/solvency ratios"""
        total_debt = self._safe_get(self.bs, 'Total Debt')
        total_equity = self._safe_get(self.bs, 'Stockholders Equity')
        total_assets = self._safe_get(self.bs, 'Total Assets')
        ebit = self._safe_get(self.is_, 'EBIT')
        interest = self._safe_get(self.is_, 'Interest Expense')

        return {
            "Debt to Equity": self._safe_divide(total_debt, total_equity),
            "Debt to Assets": self._safe_divide(total_debt, total_assets),
            "Equity Multiplier": self._safe_divide(total_assets, total_equity),
            "Interest Coverage": self._safe_divide(
                ebit, abs(interest) if interest else None
            ),
        }

    def efficiency_ratios(self) -> Dict[str, Any]:
        """Calculate efficiency/activity ratios"""
        revenue = self._safe_get(self.is_, 'Total Revenue')
        total_assets = self._safe_get(self.bs, 'Total Assets')
        inventory = self._safe_get(self.bs, 'Inventory')
        receivables = self._safe_get(self.bs, 'Net Receivables')
        cogs = self._safe_get(self.is_, 'Cost Of Revenue')

        return {
            "Asset Turnover": self._safe_divide(revenue, total_assets),
            "Inventory Turnover": self._safe_divide(cogs, inventory),
            "Receivables Turnover": self._safe_divide(revenue, receivables),
            "Days Sales Outstanding": self._safe_divide(
                receivables, revenue, 365
            ) if revenue else None,
            "Days Inventory Outstanding": self._safe_divide(
                inventory, cogs, 365
            ) if cogs else None,
        }

    def valuation_ratios(self) -> Dict[str, Any]:
        """Calculate valuation ratios from yfinance info"""
        i = self.info or {}
        return {
            "P/E Ratio (TTM)": self._round_val(i.get('trailingPE')),
            "Forward P/E": self._round_val(i.get('forwardPE')),
            "P/B Ratio": self._round_val(i.get('priceToBook')),
            "P/S Ratio": self._round_val(i.get('priceToSalesTrailing12Months')),
            "EV/EBITDA": self._round_val(i.get('enterpriseToEbitda')),
            "EV/Revenue": self._round_val(i.get('enterpriseToRevenue')),
            "PEG Ratio": self._round_val(i.get('pegRatio')),
            "Dividend Yield (%)": round(
                i.get('dividendYield', 0) * 100, 2
            ) if i.get('dividendYield') else "N/A",
        }

    def cashflow_ratios(self) -> Dict[str, Any]:
        """Calculate cash flow ratios"""
        operating_cf = self._safe_get(self.cf, 'Operating Cash Flow')
        capex = self._safe_get(self.cf, 'Capital Expenditure')
        revenue = self._safe_get(self.is_, 'Total Revenue')
        net_income = self._safe_get(self.is_, 'Net Income')
        total_debt = self._safe_get(self.bs, 'Total Debt')

        free_cash_flow = None
        if operating_cf is not None and capex is not None:
            free_cash_flow = operating_cf + capex

        return {
            "Operating Cash Flow (Cr)": round(
                operating_cf / 1e7, 2
            ) if operating_cf else "N/A",
            "Free Cash Flow (Cr)": round(
                free_cash_flow / 1e7, 2
            ) if free_cash_flow else "N/A",
            "FCF Margin (%)": self._safe_divide(free_cash_flow, revenue, 100),
            "Cash Flow to Net Income": self._safe_divide(operating_cf, net_income),
            "Cash Flow to Debt": self._safe_divide(operating_cf, total_debt),
        }

    def get_all_ratios(self) -> Dict[str, Dict]:
        """Get all ratios organized by category"""
        return {
            "Profitability": self.profitability_ratios(),
            "Liquidity": self.liquidity_ratios(),
            "Leverage": self.leverage_ratios(),
            "Efficiency": self.efficiency_ratios(),
            "Valuation": self.valuation_ratios(),
            "Cash Flow": self.cashflow_ratios(),
        }

    def get_flat_ratios(self) -> Dict[str, Any]:
        """Get all ratios in a flat dictionary"""
        flat = {}
        for category_ratios in self.get_all_ratios().values():
            flat.update(category_ratios)
        return flat

    @staticmethod
    def _round_val(value, decimals=2):
        if value is None:
            return "N/A"
        try:
            return round(float(value), decimals)
        except:
            return "N/A"
