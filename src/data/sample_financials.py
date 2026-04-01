"""
Complete hardcoded financial data for all 10 demo companies.
Provides DataFrames for income statement, balance sheet, cash flow,
price history, and company info — ZERO Yahoo Finance dependency.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def _make_dates(years_back=4):
    """Generate fiscal year end dates."""
    base = datetime(2025, 3, 31)
    return [base - timedelta(days=365 * i) for i in range(years_back)]


def _build_income_stmt(data_dict):
    """Build income statement DataFrame from dict."""
    dates = _make_dates(len(list(data_dict.values())[0]))
    df = pd.DataFrame(data_dict, index=dates).T
    return df


def _build_balance_sheet(data_dict):
    """Build balance sheet DataFrame from dict."""
    dates = _make_dates(len(list(data_dict.values())[0]))
    df = pd.DataFrame(data_dict, index=dates).T
    return df


def _build_cashflow(data_dict):
    """Build cash flow DataFrame from dict."""
    dates = _make_dates(len(list(data_dict.values())[0]))
    df = pd.DataFrame(data_dict, index=dates).T
    return df


def _generate_price_history(base_price, volatility=0.02, trend=0.0003, days=365):
    """Generate realistic looking price history."""
    dates = pd.date_range(end=datetime.now(), periods=days, freq='B')
    prices = [base_price]
    for i in range(1, len(dates)):
        change = np.random.normal(trend, volatility)
        prices.append(prices[-1] * (1 + change))

    df = pd.DataFrame({
        'Open': prices,
        'High': [p * (1 + abs(np.random.normal(0, 0.008))) for p in prices],
        'Low': [p * (1 - abs(np.random.normal(0, 0.008))) for p in prices],
        'Close': [p * (1 + np.random.normal(0, 0.003)) for p in prices],
        'Volume': [int(np.random.uniform(5e6, 25e6)) for _ in prices],
    }, index=dates)
    return df


# ============================================================
# RELIANCE
# ============================================================
RELIANCE_DATA = {
    "info": {
        "longName": "Reliance Industries Limited",
        "sector": "Energy",
        "industry": "Oil & Gas Refining & Marketing",
        "longBusinessSummary": "Reliance Industries Limited is an Indian multinational conglomerate with business interests in energy, petrochemicals, natural gas, retail, telecommunications, mass media, and textiles. It is the largest private sector company in India by revenue and market capitalization.",
        "website": "https://www.ril.com",
        "fullTimeEmployees": 389000,
        "marketCap": 1752000000000,
        "currency": "INR",
        "currentPrice": 1295.50,
        "regularMarketPrice": 1295.50,
        "trailingPE": 24.85,
        "forwardPE": 21.30,
        "priceToBook": 2.45,
        "enterpriseToEbitda": 12.80,
        "pegRatio": 1.15,
        "returnOnEquity": 0.098,
        "returnOnAssets": 0.042,
        "profitMargins": 0.0815,
        "operatingMargins": 0.145,
        "grossMargins": 0.283,
        "debtToEquity": 38.50,
        "currentRatio": 1.22,
        "quickRatio": 0.85,
        "trailingEps": 53.20,
        "bookValue": 540.00,
        "dividendYield": 0.0035,
        "revenueGrowth": 0.12,
        "earningsGrowth": 0.152,
        "fiftyTwoWeekHigh": 1608.80,
        "fiftyTwoWeekLow": 1114.85,
        "fiftyDayAverage": 1320.50,
        "twoHundredDayAverage": 1380.00,
        "beta": 0.78,
        "priceToSalesTrailing12Months": 1.80,
        "enterpriseToRevenue": 2.10,
    },
    "income_stmt": {
        "Total Revenue": [974864e7, 870250e7, 792400e7, 721500e7],
        "Cost Of Revenue": [699000e7, 635800e7, 582400e7, 538200e7],
        "Gross Profit": [275864e7, 234450e7, 210000e7, 183300e7],
        "Operating Income": [141355e7, 122800e7, 108500e7, 94200e7],
        "EBITDA": [178500e7, 155200e7, 138400e7, 120500e7],
        "EBIT": [141355e7, 122800e7, 108500e7, 94200e7],
        "Interest Expense": [-18640e7, -17200e7, -16800e7, -15400e7],
        "Net Income": [79020e7, 69500e7, 60200e7, 53500e7],
        "Tax Provision": [22150e7, 19800e7, 17500e7, 15200e7],
    },
    "balance_sheet": {
        "Total Assets": [1885200e7, 1720000e7, 1580000e7, 1450000e7],
        "Current Assets": [345800e7, 312000e7, 285000e7, 262000e7],
        "Current Liabilities": [283400e7, 258000e7, 235000e7, 218000e7],
        "Total Debt": [312500e7, 345000e7, 368000e7, 385000e7],
        "Stockholders Equity": [812000e7, 742000e7, 682000e7, 625000e7],
        "Cash And Cash Equivalents": [42500e7, 38200e7, 35800e7, 32400e7],
        "Inventory": [78200e7, 72500e7, 68400e7, 64200e7],
        "Net Receivables": [52400e7, 48200e7, 44800e7, 41500e7],
    },
    "cashflow": {
        "Operating Cash Flow": [142800e7, 128500e7, 115200e7, 102400e7],
        "Capital Expenditure": [-98400e7, -88200e7, -82500e7, -75800e7],
        "Free Cash Flow": [44400e7, 40300e7, 32700e7, 26600e7],
    },
    "base_price": 1295.50,
}

# ============================================================
# TCS
# ============================================================
TCS_DATA = {
    "info": {
        "longName": "Tata Consultancy Services Limited",
        "sector": "Technology",
        "industry": "Information Technology Services",
        "longBusinessSummary": "Tata Consultancy Services is an Indian multinational IT services and consulting company. It is the largest Indian company by market capitalization and a part of the Tata Group. TCS operates in 150 locations across 46 countries.",
        "website": "https://www.tcs.com",
        "fullTimeEmployees": 615800,
        "marketCap": 1385000000000,
        "currency": "INR",
        "currentPrice": 3520.00,
        "regularMarketPrice": 3520.00,
        "trailingPE": 30.50,
        "forwardPE": 27.80,
        "priceToBook": 14.20,
        "enterpriseToEbitda": 22.50,
        "pegRatio": 2.80,
        "returnOnEquity": 0.485,
        "returnOnAssets": 0.228,
        "profitMargins": 0.192,
        "operatingMargins": 0.262,
        "grossMargins": 0.425,
        "debtToEquity": 8.50,
        "currentRatio": 2.45,
        "quickRatio": 2.35,
        "trailingEps": 125.40,
        "bookValue": 268.00,
        "dividendYield": 0.0165,
        "revenueGrowth": 0.068,
        "earningsGrowth": 0.081,
        "fiftyTwoWeekHigh": 4592.25,
        "fiftyTwoWeekLow": 3311.80,
        "fiftyDayAverage": 3520.00,
        "twoHundredDayAverage": 3850.00,
        "beta": 0.55,
        "priceToSalesTrailing12Months": 5.40,
        "enterpriseToRevenue": 5.20,
    },
    "income_stmt": {
        "Total Revenue": [255324e7, 239080e7, 225458e7, 213020e7],
        "Cost Of Revenue": [146800e7, 138500e7, 131200e7, 124800e7],
        "Gross Profit": [108512e7, 100580e7, 94258e7, 88220e7],
        "Operating Income": [66895e7, 62200e7, 58400e7, 54800e7],
        "EBITDA": [72800e7, 67500e7, 63200e7, 59400e7],
        "EBIT": [66895e7, 62200e7, 58400e7, 54800e7],
        "Interest Expense": [-1250e7, -1180e7, -1050e7, -980e7],
        "Net Income": [49022e7, 45350e7, 42280e7, 39500e7],
        "Tax Provision": [13450e7, 12500e7, 11800e7, 11200e7],
    },
    "balance_sheet": {
        "Total Assets": [215200e7, 198500e7, 185200e7, 172400e7],
        "Current Assets": [128400e7, 118200e7, 108500e7, 99800e7],
        "Current Liabilities": [52400e7, 48200e7, 44500e7, 41200e7],
        "Total Debt": [12800e7, 11500e7, 10200e7, 9800e7],
        "Stockholders Equity": [97500e7, 89200e7, 82400e7, 76800e7],
        "Cash And Cash Equivalents": [52600e7, 48200e7, 44500e7, 40800e7],
        "Inventory": [0, 0, 0, 0],
        "Net Receivables": [62400e7, 57800e7, 53200e7, 49500e7],
    },
    "cashflow": {
        "Operating Cash Flow": [52800e7, 48500e7, 45200e7, 42000e7],
        "Capital Expenditure": [-8400e7, -7800e7, -7200e7, -6800e7],
        "Free Cash Flow": [44400e7, 40700e7, 38000e7, 35200e7],
    },
    "base_price": 3520.00,
}

# ============================================================
# HDFCBANK
# ============================================================
HDFCBANK_DATA = {
    "info": {
        "longName": "HDFC Bank Limited",
        "sector": "Financial Services",
        "industry": "Banks - Private Sector",
        "longBusinessSummary": "HDFC Bank Limited is India's largest private sector bank by assets. It offers a wide range of banking services including retail banking, wholesale banking, and treasury operations. After the merger with HDFC Ltd, it became a banking behemoth.",
        "website": "https://www.hdfcbank.com",
        "fullTimeEmployees": 212000,
        "marketCap": 1420000000000,
        "currency": "INR",
        "currentPrice": 1835.00,
        "regularMarketPrice": 1835.00,
        "trailingPE": 19.80,
        "forwardPE": 17.50,
        "priceToBook": 2.85,
        "enterpriseToEbitda": None,
        "pegRatio": 1.20,
        "returnOnEquity": 0.178,
        "returnOnAssets": 0.0205,
        "profitMargins": 0.285,
        "operatingMargins": 0.452,
        "grossMargins": None,
        "debtToEquity": None,
        "currentRatio": None,
        "quickRatio": None,
        "trailingEps": 93.50,
        "bookValue": 655.00,
        "dividendYield": 0.0105,
        "revenueGrowth": 0.102,
        "earningsGrowth": 0.212,
        "fiftyTwoWeekHigh": 1880.00,
        "fiftyTwoWeekLow": 1427.00,
        "fiftyDayAverage": 1820.00,
        "twoHundredDayAverage": 1750.00,
        "beta": 0.82,
        "priceToSalesTrailing12Months": 5.70,
        "enterpriseToRevenue": None,
    },
    "income_stmt": {
        "Total Revenue": [248500e7, 225400e7, 178500e7, 158200e7],
        "Gross Profit": [248500e7, 225400e7, 178500e7, 158200e7],
        "Operating Income": [102400e7, 88500e7, 72800e7, 62400e7],
        "EBITDA": [108500e7, 94200e7, 78500e7, 68200e7],
        "EBIT": [102400e7, 88500e7, 72800e7, 62400e7],
        "Interest Expense": [-142500e7, -132800e7, -98500e7, -88200e7],
        "Net Income": [65200e7, 53800e7, 45000e7, 38500e7],
        "Tax Provision": [18500e7, 15200e7, 12800e7, 10500e7],
    },
    "balance_sheet": {
        "Total Assets": [3580000e7, 3250000e7, 2850000e7, 2120000e7],
        "Current Assets": [520000e7, 480000e7, 425000e7, 380000e7],
        "Current Liabilities": [485000e7, 445000e7, 395000e7, 352000e7],
        "Total Debt": [280000e7, 265000e7, 248000e7, 185000e7],
        "Stockholders Equity": [498000e7, 445000e7, 398000e7, 285000e7],
        "Cash And Cash Equivalents": [185000e7, 172000e7, 158000e7, 142000e7],
        "Inventory": [0, 0, 0, 0],
        "Net Receivables": [2680000e7, 2420000e7, 2150000e7, 1580000e7],
    },
    "cashflow": {
        "Operating Cash Flow": [82500e7, 72400e7, 58200e7, 48500e7],
        "Capital Expenditure": [-16800e7, -14500e7, -12200e7, -10500e7],
        "Free Cash Flow": [65700e7, 57900e7, 46000e7, 38000e7],
    },
    "base_price": 1835.00,
}

# ============================================================
# INFY
# ============================================================
INFY_DATA = {
    "info": {
        "longName": "Infosys Limited",
        "sector": "Technology",
        "industry": "Information Technology Services",
        "longBusinessSummary": "Infosys Limited is a global leader in next-generation digital services and consulting. It enables clients in more than 56 countries to navigate their digital transformation. Infosys is the second-largest Indian IT company by revenue.",
        "website": "https://www.infosys.com",
        "fullTimeEmployees": 318000,
        "marketCap": 745000000000,
        "currency": "INR",
        "currentPrice": 1580.00,
        "regularMarketPrice": 1580.00,
        "trailingPE": 27.80,
        "forwardPE": 24.50,
      "priceToBook": 8.50,
        "enterpriseToEbitda": 19.80,
        "pegRatio": 2.50,
        "returnOnEquity": 0.325,
        "returnOnAssets": 0.168,
        "profitMargins": 0.178,
        "operatingMargins": 0.215,
        "grossMargins": 0.352,
        "debtToEquity": 10.20,
        "currentRatio": 2.15,
        "quickRatio": 2.10,
        "trailingEps": 64.50,
        "bookValue": 212.00,
        "dividendYield": 0.0245,
        "revenueGrowth": 0.052,
        "earningsGrowth": 0.075,
        "fiftyTwoWeekHigh": 1988.00,
        "fiftyTwoWeekLow": 1358.00,
        "fiftyDayAverage": 1580.00,
        "twoHundredDayAverage": 1650.00,
        "beta": 0.62,
        "priceToSalesTrailing12Months": 4.60,
        "enterpriseToRevenue": 4.40,
    },
    "income_stmt": {
        "Total Revenue": [162981e7, 154800e7, 146200e7, 138500e7],
        "Cost Of Revenue": [105636e7, 100800e7, 95500e7, 90800e7],
        "Gross Profit": [57345e7, 54000e7, 50700e7, 47700e7],
        "Operating Income": [35041e7, 32800e7, 30500e7, 28200e7],
        "EBITDA": [39200e7, 36500e7, 34000e7, 31500e7],
        "EBIT": [35041e7, 32800e7, 30500e7, 28200e7],
        "Interest Expense": [-850e7, -780e7, -720e7, -680e7],
        "Net Income": [29010e7, 27000e7, 25200e7, 23500e7],
        "Tax Provision": [8200e7, 7650e7, 7100e7, 6600e7],
    },
    "balance_sheet": {
        "Total Assets": [128500e7, 118200e7, 108500e7, 99800e7],
        "Current Assets": [82500e7, 75800e7, 69500e7, 64200e7],
        "Current Liabilities": [38400e7, 35200e7, 32400e7, 29800e7],
        "Total Debt": [8500e7, 7800e7, 7200e7, 6800e7],
        "Stockholders Equity": [72800e7, 66500e7, 61200e7, 56800e7],
        "Cash And Cash Equivalents": [32400e7, 28500e7, 25800e7, 23500e7],
        "Inventory": [0, 0, 0, 0],
        "Net Receivables": [38200e7, 35400e7, 32800e7, 30200e7],
    },
    "cashflow": {
        "Operating Cash Flow": [32500e7, 30200e7, 28000e7, 26200e7],
        "Capital Expenditure": [-5800e7, -5200e7, -4800e7, -4500e7],
        "Free Cash Flow": [26700e7, 25000e7, 23200e7, 21700e7],
    },
    "base_price": 1580.00,
}

# ============================================================
# ICICIBANK
# ============================================================
ICICIBANK_DATA = {
    "info": {
        "longName": "ICICI Bank Limited",
        "sector": "Financial Services",
        "industry": "Banks - Private Sector",
        "longBusinessSummary": "ICICI Bank Limited is a leading Indian private sector bank offering a wide range of banking and financial services to corporate and retail customers through various delivery channels.",
        "website": "https://www.icicibank.com",
        "fullTimeEmployees": 142000,
        "marketCap": 985000000000,
        "currency": "INR",
        "currentPrice": 1380.00,
        "regularMarketPrice": 1380.00,
        "trailingPE": 18.50,
        "forwardPE": 16.20,
        "priceToBook": 3.20,
        "enterpriseToEbitda": None,
        "pegRatio": 1.05,
        "returnOnEquity": 0.182,
        "returnOnAssets": 0.0235,
        "profitMargins": 0.305,
        "operatingMargins": 0.480,
        "grossMargins": None,
        "debtToEquity": None,
        "currentRatio": None,
        "quickRatio": None,
        "trailingEps": 76.50,
        "bookValue": 445.00,
        "dividendYield": 0.0078,
        "revenueGrowth": 0.225,
        "earningsGrowth": 0.258,
        "fiftyTwoWeekHigh": 1440.00,
        "fiftyTwoWeekLow": 1050.00,
        "fiftyDayAverage": 1380.00,
        "twoHundredDayAverage": 1320.00,
        "beta": 0.92,
        "priceToSalesTrailing12Months": 5.30,
        "enterpriseToRevenue": None,
    },
    "income_stmt": {
        "Total Revenue": [185200e7, 151500e7, 128500e7, 112400e7],
        "Gross Profit": [185200e7, 151500e7, 128500e7, 112400e7],
        "Operating Income": [82400e7, 68500e7, 55200e7, 45800e7],
        "EBITDA": [88500e7, 74200e7, 60500e7, 50200e7],
        "EBIT": [82400e7, 68500e7, 55200e7, 45800e7],
        "Interest Expense": [-98500e7, -82400e7, -72500e7, -65200e7],
        "Net Income": [48500e7, 38600e7, 32200e7, 25800e7],
        "Tax Provision": [14200e7, 11500e7, 9800e7, 7500e7],
    },
    "balance_sheet": {
        "Total Assets": [2250000e7, 1980000e7, 1750000e7, 1520000e7],
        "Current Assets": [380000e7, 342000e7, 305000e7, 272000e7],
        "Current Liabilities": [358000e7, 322000e7, 288000e7, 255000e7],
        "Total Debt": [185000e7, 172000e7, 158000e7, 145000e7],
        "Stockholders Equity": [248000e7, 212000e7, 185000e7, 162000e7],
        "Cash And Cash Equivalents": [125000e7, 112000e7, 98000e7, 85000e7],
        "Inventory": [0, 0, 0, 0],
        "Net Receivables": [1320000e7, 1180000e7, 1050000e7, 920000e7],
    },
    "cashflow": {
        "Operating Cash Flow": [58500e7, 48200e7, 38500e7, 32400e7],
        "Capital Expenditure": [-12500e7, -10800e7, -9500e7, -8200e7],
        "Free Cash Flow": [46000e7, 37400e7, 29000e7, 24200e7],
    },
    "base_price": 1380.00,
}

# ============================================================
# HINDUNILVR
# ============================================================
HINDUNILVR_DATA = {
    "info": {
        "longName": "Hindustan Unilever Limited",
        "sector": "Consumer Defensive",
        "industry": "Household & Personal Products",
        "longBusinessSummary": "Hindustan Unilever Limited is India's largest FMCG company. It is a subsidiary of Unilever. The company manufactures and sells branded and packaged consumer goods including soaps, detergents, skin care, cosmetics, tea, coffee, and food products.",
        "website": "https://www.hul.co.in",
        "fullTimeEmployees": 21000,
        "marketCap": 542000000000,
        "currency": "INR",
        "currentPrice": 2350.00,
        "regularMarketPrice": 2350.00,
        "trailingPE": 52.80,
        "forwardPE": 45.20,
        "priceToBook": 11.50,
        "enterpriseToEbitda": 35.80,
        "pegRatio": 4.50,
        "returnOnEquity": 0.225,
        "returnOnAssets": 0.158,
        "profitMargins": 0.168,
        "operatingMargins": 0.235,
        "grossMargins": 0.528,
        "debtToEquity": 5.20,
        "currentRatio": 1.15,
        "quickRatio": 0.82,
        "trailingEps": 43.50,
        "bookValue": 198.00,
        "dividendYield": 0.018,
        "revenueGrowth": 0.025,
        "earningsGrowth": 0.018,
        "fiftyTwoWeekHigh": 2859.00,
        "fiftyTwoWeekLow": 2136.00,
        "fiftyDayAverage": 2350.00,
        "twoHundredDayAverage": 2480.00,
        "beta": 0.35,
        "priceToSalesTrailing12Months": 8.70,
        "enterpriseToRevenue": 8.50,
    },
    "income_stmt": {
        "Total Revenue": [62452e7, 60950e7, 58850e7, 56200e7],
        "Cost Of Revenue": [29477e7, 29500e7, 28800e7, 27800e7],
        "Gross Profit": [32975e7, 31450e7, 30050e7, 28400e7],
        "Operating Income": [14676e7, 14200e7, 13500e7, 12800e7],
        "EBITDA": [15800e7, 15200e7, 14500e7, 13800e7],
        "EBIT": [14676e7, 14200e7, 13500e7, 12800e7],
        "Interest Expense": [-420e7, -380e7, -350e7, -320e7],
        "Net Income": [10492e7, 10200e7, 9800e7, 9200e7],
        "Tax Provision": [2800e7, 2700e7, 2600e7, 2450e7],
    },
    "balance_sheet": {
        "Total Assets": [52800e7, 50200e7, 48500e7, 46200e7],
        "Current Assets": [18500e7, 17800e7, 17200e7, 16500e7],
        "Current Liabilities": [16100e7, 15400e7, 14800e7, 14200e7],
        "Total Debt": [2500e7, 2200e7, 2000e7, 1800e7],
        "Stockholders Equity": [20500e7, 19800e7, 19200e7, 18500e7],
        "Cash And Cash Equivalents": [4800e7, 4200e7, 3800e7, 3500e7],
        "Inventory": [5200e7, 5000e7, 4800e7, 4600e7],
        "Net Receivables": [3200e7, 3000e7, 2800e7, 2600e7],
    },
    "cashflow": {
        "Operating Cash Flow": [12500e7, 12000e7, 11500e7, 10800e7],
        "Capital Expenditure": [-1800e7, -1650e7, -1500e7, -1400e7],
        "Free Cash Flow": [10700e7, 10350e7, 10000e7, 9400e7],
    },
    "base_price": 2350.00,
}

# ============================================================
# ITC
# ============================================================
ITC_DATA = {
    "info": {
        "longName": "ITC Limited",
        "sector": "Consumer Defensive",
        "industry": "Tobacco",
        "longBusinessSummary": "ITC Limited is an Indian multinational conglomerate with diversified interests in FMCG, hotels, paperboards, packaging, agri-business, and information technology. Its cigarettes business contributes a majority of profits.",
        "website": "https://www.itcportal.com",
        "fullTimeEmployees": 36000,
        "marketCap": 568000000000,
        "currency": "INR",
        "currentPrice": 458.00,
        "regularMarketPrice": 458.00,
        "trailingPE": 28.50,
        "forwardPE": 25.00,
        "priceToBook": 7.80,
        "enterpriseToEbitda": 17.50,
        "pegRatio": 2.20,
        "returnOnEquity": 0.285,
        "returnOnAssets": 0.185,
        "profitMargins": 0.268,
        "operatingMargins": 0.365,
        "grossMargins": 0.62,
        "debtToEquity": 0.50,
        "currentRatio": 1.65,
        "quickRatio": 1.20,
        "trailingEps": 16.20,
        "bookValue": 58.50,
        "dividendYield": 0.0285,
        "revenueGrowth": 0.058,
        "earningsGrowth": 0.072,
        "fiftyTwoWeekHigh": 528.00,
        "fiftyTwoWeekLow": 399.00,
        "fiftyDayAverage": 458.00,
        "twoHundredDayAverage": 465.00,
        "beta": 0.55,
        "priceToSalesTrailing12Months": 7.70,
        "enterpriseToRevenue": 7.50,
    },
    "income_stmt": {
        "Total Revenue": [73824e7, 69800e7, 65500e7, 62200e7],
        "Cost Of Revenue": [28073e7, 26800e7, 25400e7, 24200e7],
        "Gross Profit": [45751e7, 43000e7, 40100e7, 38000e7],
        "Operating Income": [26946e7, 25200e7, 23500e7, 22000e7],
        "EBITDA": [28500e7, 26800e7, 25000e7, 23500e7],
        "EBIT": [26946e7, 25200e7, 23500e7, 22000e7],
        "Interest Expense": [-280e7, -250e7, -220e7, -200e7],
        "Net Income": [19785e7, 18500e7, 17200e7, 16000e7],
        "Tax Provision": [7200e7, 6800e7, 6400e7, 6000e7],
    },
    "balance_sheet": {
        "Total Assets": [98500e7, 92800e7, 87500e7, 82400e7],
        "Current Assets": [42500e7, 39800e7, 37200e7, 35000e7],
        "Current Liabilities": [25800e7, 24200e7, 22800e7, 21500e7],
        "Total Debt": [1200e7, 1000e7, 850e7, 750e7],
        "Stockholders Equity": [72800e7, 68500e7, 64200e7, 60500e7],
        "Cash And Cash Equivalents": [8500e7, 7800e7, 7200e7, 6500e7],
        "Inventory": [14500e7, 13800e7, 13000e7, 12200e7],
        "Net Receivables": [8200e7, 7500e7, 7000e7, 6500e7],
    },
    "cashflow": {
        "Operating Cash Flow": [22500e7, 21000e7, 19500e7, 18200e7],
        "Capital Expenditure": [-5200e7, -4800e7, -4500e7, -4200e7],
        "Free Cash Flow": [17300e7, 16200e7, 15000e7, 14000e7],
    },
    "base_price": 458.00,
}

# ============================================================
# BHARTIARTL
# ============================================================
BHARTIARTL_DATA = {
    "info": {
        "longName": "Bharti Airtel Limited",
        "sector": "Communication Services",
        "industry": "Telecom Services",
        "longBusinessSummary": "Bharti Airtel Limited is a leading global telecommunications company with operations in 18 countries across Asia and Africa. In India, it offers 2G, 4G, 4G+, and 5G wireless services, fixed broadband and DTH services.",
        "website": "https://www.airtel.in",
        "fullTimeEmployees": 32000,
        "marketCap": 1025000000000,
        "currency": "INR",
        "currentPrice": 1720.00,
        "regularMarketPrice": 1720.00,
        "trailingPE": 78.50,
        "forwardPE": 35.20,
        "priceToBook": 8.20,
        "enterpriseToEbitda": 12.50,
        "pegRatio": 0.85,
        "returnOnEquity": 0.128,
        "returnOnAssets": 0.035,
        "profitMargins": 0.102,
        "operatingMargins": 0.285,
        "grossMargins": 0.52,
        "debtToEquity": 185.00,
        "currentRatio": 0.68,
        "quickRatio": 0.65,
        "trailingEps": 22.80,
        "bookValue": 218.00,
        "dividendYield": 0.0045,
        "revenueGrowth": 0.185,
        "earningsGrowth": 0.92,
        "fiftyTwoWeekHigh": 1779.00,
        "fiftyTwoWeekLow": 1200.00,
        "fiftyDayAverage": 1720.00,
        "twoHundredDayAverage": 1580.00,
        "beta": 0.52,
        "priceToSalesTrailing12Months": 6.50,
        "enterpriseToRevenue": 8.20,
    },
    "income_stmt": {
        "Total Revenue": [158624e7, 133800e7, 118500e7, 102800e7],
        "Cost Of Revenue": [76140e7, 65800e7, 58500e7, 52400e7],
        "Gross Profit": [82484e7, 68000e7, 60000e7, 50400e7],
        "Operating Income": [45208e7, 35200e7, 28500e7, 22400e7],
        "EBITDA": [82500e7, 68500e7, 58200e7, 48500e7],
        "EBIT": [45208e7, 35200e7, 28500e7, 22400e7],
        "Interest Expense": [-22500e7, -21800e7, -20500e7, -19200e7],
        "Net Income": [16180e7, 8500e7, 5200e7, 2800e7],
        "Tax Provision": [4200e7, 2500e7, 1500e7, 800e7],
    },
    "balance_sheet": {
        "Total Assets": [485200e7, 445000e7, 412000e7, 385000e7],
        "Current Assets": [42500e7, 38200e7, 35000e7, 32500e7],
        "Current Liabilities": [62500e7, 58200e7, 54500e7, 51200e7],
        "Total Debt": [218500e7, 225000e7, 232000e7, 240000e7],
        "Stockholders Equity": [118000e7, 105000e7, 95000e7, 88000e7],
        "Cash And Cash Equivalents": [12500e7, 10800e7, 9500e7, 8200e7],
        "Inventory": [800e7, 750e7, 700e7, 650e7],
        "Net Receivables": [8500e7, 7800e7, 7200e7, 6800e7],
    },
    "cashflow": {
        "Operating Cash Flow": [72500e7, 62400e7, 52800e7, 45200e7],
        "Capital Expenditure": [-38500e7, -35200e7, -32000e7, -28500e7],
        "Free Cash Flow": [34000e7, 27200e7, 20800e7, 16700e7],
    },
    "base_price": 1720.00,
}

# ============================================================
# SBIN
# ============================================================
SBIN_DATA = {
    "info": {
        "longName": "State Bank of India",
        "sector": "Financial Services",
        "industry": "Banks - Public Sector",
        "longBusinessSummary": "State Bank of India is the largest public sector bank in India and one of the largest banks in the world. It provides a wide range of banking products and financial services to individuals, commercial enterprises, and institutions.",
        "website": "https://www.sbi.co.in",
        "fullTimeEmployees": 232000,
        "marketCap": 685000000000,
        "currency": "INR",
        "currentPrice": 780.00,
        "regularMarketPrice": 780.00,
        "trailingPE": 9.50,
        "forwardPE": 8.80,
        "priceToBook": 1.85,
        "enterpriseToEbitda": None,
        "pegRatio": 0.65,
        "returnOnEquity": 0.212,
        "returnOnAssets": 0.0112,
        "profitMargins": 0.225,
        "operatingMargins": 0.380,
        "grossMargins": None,
        "debtToEquity": None,
        "currentRatio": None,
        "quickRatio": None,
        "trailingEps": 80.50,
        "bookValue": 415.00,
        "dividendYield": 0.0165,
        "revenueGrowth": 0.158,
        "earningsGrowth": 0.285,
        "fiftyTwoWeekHigh": 912.00,
        "fiftyTwoWeekLow": 600.00,
        "fiftyDayAverage": 780.00,
        "twoHundredDayAverage": 820.00,
        "beta": 1.15,
        "priceToSalesTrailing12Months": 1.98,
        "enterpriseToRevenue": None,
    },
    "income_stmt": {
        "Total Revenue": [345200e7, 298500e7, 262000e7, 235000e7],
        "Gross Profit": [345200e7, 298500e7, 262000e7, 235000e7],
        "Operating Income": [118500e7, 98500e7, 82000e7, 68500e7],
        "EBITDA": [125000e7, 105000e7, 88000e7, 74000e7],
        "EBIT": [118500e7, 98500e7, 82000e7, 68500e7],
        "Interest Expense": [-218000e7, -192000e7, -172000e7, -158000e7],
        "Net Income": [68500e7, 53200e7, 42800e7, 35000e7],
        "Tax Provision": [18500e7, 14800e7, 12200e7, 9500e7],
    },
    "balance_sheet": {
        "Total Assets": [6250000e7, 5680000e7, 5120000e7, 4650000e7],
        "Current Assets": [850000e7, 780000e7, 720000e7, 665000e7],
        "Current Liabilities": [820000e7, 752000e7, 695000e7, 642000e7],
        "Total Debt": [420000e7, 395000e7, 372000e7, 348000e7],
        "Stockholders Equity": [385000e7, 338000e7, 298000e7, 265000e7],
        "Cash And Cash Equivalents": [285000e7, 262000e7, 242000e7, 225000e7],
        "Inventory": [0, 0, 0, 0],
        "Net Receivables": [3980000e7, 3580000e7, 3220000e7, 2880000e7],
    },
    "cashflow": {
        "Operating Cash Flow": [95000e7, 82000e7, 68500e7, 55000e7],
        "Capital Expenditure": [-18500e7, -16200e7, -14500e7, -12800e7],
        "Free Cash Flow": [76500e7, 65800e7, 54000e7, 42200e7],
    },
    "base_price": 780.00,
}

# ============================================================
# ASIANPAINT
# ============================================================
ASIANPAINT_DATA = {
    "info": {
        "longName": "Asian Paints Limited",
        "sector": "Materials",
        "industry": "Specialty Chemicals",
        "longBusinessSummary": "Asian Paints Limited is India's largest and Asia's third-largest paint company. It manufactures and sells decorative coatings, industrial coatings, and home improvement products. The company has operations in 15 countries.",
        "website": "https://www.asianpaints.com",
        "fullTimeEmployees": 8500,
        "marketCap": 225000000000,
        "currency": "INR",
        "currentPrice": 2380.00,
        "regularMarketPrice": 2380.00,
        "trailingPE": 48.50,
        "forwardPE": 42.00,
        "priceToBook": 14.80,
        "enterpriseToEbitda": 32.50,
        "pegRatio": 3.80,
        "returnOnEquity": 0.288,
        "returnOnAssets": 0.145,
        "profitMargins": 0.135,
        "operatingMargins": 0.182,
        "grossMargins": 0.428,
        "debtToEquity": 22.50,
        "currentRatio": 1.52,
        "quickRatio": 1.05,
        "trailingEps": 48.20,
        "bookValue": 158.00,
        "dividendYield": 0.0115,
        "revenueGrowth": 0.028,
        "earningsGrowth": -0.055,
        "fiftyTwoWeekHigh": 3395.00,
        "fiftyTwoWeekLow": 2174.00,
        "fiftyDayAverage": 2380.00,
        "twoHundredDayAverage": 2650.00,
        "beta": 0.72,
        "priceToSalesTrailing12Months": 6.30,
        "enterpriseToRevenue": 6.50,
    },
    "income_stmt": {
        "Total Revenue": [35492e7, 34500e7, 33200e7, 31500e7],
        "Cost Of Revenue": [20291e7, 19800e7, 19200e7, 18500e7],
        "Gross Profit": [15201e7, 14700e7, 14000e7, 13000e7],
        "Operating Income": [6460e7, 6800e7, 6500e7, 6200e7],
        "EBITDA": [7200e7, 7500e7, 7200e7, 6800e7],
        "EBIT": [6460e7, 6800e7, 6500e7, 6200e7],
        "Interest Expense": [-380e7, -350e7, -320e7, -280e7],
        "Net Income": [4791e7, 5080e7, 4850e7, 4600e7],
        "Tax Provision": [1250e7, 1320e7, 1280e7, 1200e7],
    },
    "balance_sheet": {
        "Total Assets": [32500e7, 30800e7, 29200e7, 27500e7],
        "Current Assets": [14500e7, 13800e7, 13200e7, 12500e7],
        "Current Liabilities": [9500e7, 9000e7, 8500e7, 8000e7],
        "Total Debt": [5200e7, 4800e7, 4200e7, 3800e7],
        "Stockholders Equity": [15200e7, 14500e7, 13800e7, 13200e7],
        "Cash And Cash Equivalents": [2800e7, 2500e7, 2200e7, 2000e7],
        "Inventory": [4800e7, 4500e7, 4200e7, 3800e7],
        "Net Receivables": [3200e7, 3000e7, 2800e7, 2500e7],
    },
    "cashflow": {
        "Operating Cash Flow": [5800e7, 6200e7, 5800e7, 5500e7],
        "Capital Expenditure": [-2200e7, -2000e7, -1800e7, -1600e7],
        "Free Cash Flow": [3600e7, 4200e7, 4000e7, 3900e7],
    },
    "base_price": 2380.00,
}


# ============================================================
# MASTER LOOKUP
# ============================================================
ALL_SAMPLE_DATA = {
    "RELIANCE": RELIANCE_DATA,
    "TCS": TCS_DATA,
    "HDFCBANK": HDFCBANK_DATA,
    "INFY": INFY_DATA,
    "ICICIBANK": ICICIBANK_DATA,
    "HINDUNILVR": HINDUNILVR_DATA,
    "ITC": ITC_DATA,
    "BHARTIARTL": BHARTIARTL_DATA,
    "SBIN": SBIN_DATA,
    "ASIANPAINT": ASIANPAINT_DATA,
}


def get_sample_data(symbol: str) -> dict:
    """Get all sample data for a company."""
    return ALL_SAMPLE_DATA.get(symbol, {})


def get_sample_info(symbol: str) -> dict:
    """Get sample info dict."""
    data = ALL_SAMPLE_DATA.get(symbol, {})
    return data.get("info", {})


def get_sample_income_stmt(symbol: str) -> pd.DataFrame:
    """Get sample income statement DataFrame."""
    data = ALL_SAMPLE_DATA.get(symbol, {})
    raw = data.get("income_stmt", {})
    if not raw:
        return pd.DataFrame()
    return _build_income_stmt(raw)


def get_sample_balance_sheet(symbol: str) -> pd.DataFrame:
    """Get sample balance sheet DataFrame."""
    data = ALL_SAMPLE_DATA.get(symbol, {})
    raw = data.get("balance_sheet", {})
    if not raw:
        return pd.DataFrame()
    return _build_balance_sheet(raw)


def get_sample_cashflow(symbol: str) -> pd.DataFrame:
    """Get sample cash flow DataFrame."""
    data = ALL_SAMPLE_DATA.get(symbol, {})
    raw = data.get("cashflow", {})
    if not raw:
        return pd.DataFrame()
    return _build_cashflow(raw)


def get_sample_price_history(symbol: str) -> pd.DataFrame:
    """Get sample price history DataFrame."""
    data = ALL_SAMPLE_DATA.get(symbol, {})
    base_price = data.get("base_price", 1000.0)
    return _generate_price_history(base_price)


def get_sample_financial_text(symbol: str) -> str:
    """Get pre-built financial data as text for RAG indexing."""
    data = ALL_SAMPLE_DATA.get(symbol, {})
    if not data:
        return ""
    info = data.get("info", {})
    text_parts = [
        f"Financial Data for {info.get('longName', symbol)} ({symbol}):",
        f"  Sector: {info.get('sector', 'N/A')}",
        f"  Industry: {info.get('industry', 'N/A')}",
        f"  Market Cap: {info.get('marketCap', 0) / 1e12:.2f} Lakh Cr",
        f"  P/E Ratio (TTM): {info.get('trailingPE', 'N/A')}",
        f"  Forward P/E: {info.get('forwardPE', 'N/A')}",
        f"  P/B Ratio: {info.get('priceToBook', 'N/A')}",
        f"  ROE (%): {info.get('returnOnEquity', 0) * 100:.2f}%",
        f"  ROA (%): {info.get('returnOnAssets', 0) * 100:.2f}%",
        f"  Profit Margin: {info.get('profitMargins', 0) * 100:.2f}%",
        f"  Operating Margin: {info.get('operatingMargins', 0) * 100:.2f}%",
        f"  Debt/Equity: {info.get('debtToEquity', 'N/A')}",
        f"  Current Ratio: {info.get('currentRatio', 'N/A')}",
        f"  Dividend Yield: {(info.get('dividendYield', 0) or 0) * 100:.2f}%",
        f"  Beta: {info.get('beta', 'N/A')}",
        f"  52W High: {info.get('fiftyTwoWeekHigh', 'N/A')}",
        f"  52W Low: {info.get('fiftyTwoWeekLow', 'N/A')}",
    ]

    is_data = data.get("income_stmt", {})
    if is_data:
        text_parts.append("\nIncome Statement (Latest Year, Crores):")
        for key, vals in is_data.items():
            text_parts.append(f"  {key}: Rs {vals[0] / 1e7:,.2f} Cr")

    bs_data = data.get("balance_sheet", {})
    if bs_data:
        text_parts.append("\nBalance Sheet (Latest, Crores):")
        for key, vals in bs_data.items():
            text_parts.append(f"  {key}: Rs {vals[0] / 1e7:,.2f} Cr")

    cf_data = data.get("cashflow", {})
    if cf_data:
        text_parts.append("\nCash Flow (Latest, Crores):")
        for key, vals in cf_data.items():
            text_parts.append(f"  {key}: Rs {vals[0] / 1e7:,.2f} Cr")

    return "\n".join(text_parts)
