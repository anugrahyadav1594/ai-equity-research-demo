"""
Nifty 50 Company Master List with metadata.
This is the single source of truth for all companies in the demo.
"""

DEMO_COMPANIES = {
    "RELIANCE": {
        "name": "Reliance Industries Ltd",
        "symbol": "RELIANCE",
        "yf_ticker": "RELIANCE.NS",
        "sector": "Energy",
        "industry": "Oil & Gas - Integrated",
        "description": "Reliance Industries Limited is an Indian multinational conglomerate with business interests in energy, petrochemicals, natural gas, retail, telecommunications, mass media, and textiles."
    },
    "TCS": {
        "name": "Tata Consultancy Services Ltd",
        "symbol": "TCS",
        "yf_ticker": "TCS.NS",
        "sector": "Technology",
        "industry": "IT Services & Consulting",
        "description": "Tata Consultancy Services is an Indian multinational IT services and consulting company. It is the largest Indian company by market capitalization and a part of the Tata Group."
    },
    "HDFCBANK": {
        "name": "HDFC Bank Ltd",
        "symbol": "HDFCBANK",
        "yf_ticker": "HDFCBANK.NS",
        "sector": "Financial Services",
        "industry": "Private Sector Bank",
        "description": "HDFC Bank is India's largest private sector bank by assets. It offers a range of banking services including retail banking, wholesale banking, and treasury operations."
    },
    "INFY": {
        "name": "Infosys Ltd",
        "symbol": "INFY",
        "yf_ticker": "INFY.NS",
        "sector": "Technology",
        "industry": "IT Services & Consulting",
        "description": "Infosys Limited is a global leader in next-generation digital services and consulting, enabling clients in more than 56 countries to navigate their digital transformation."
    },
    "ICICIBANK": {
        "name": "ICICI Bank Ltd",
        "symbol": "ICICIBANK",
        "yf_ticker": "ICICIBANK.NS",
        "sector": "Financial Services",
        "industry": "Private Sector Bank",
        "description": "ICICI Bank is a leading Indian private sector bank offering a wide range of banking and financial services to corporate and retail customers."
    },
    "HINDUNILVR": {
        "name": "Hindustan Unilever Ltd",
        "symbol": "HINDUNILVR",
        "yf_ticker": "HINDUNILVR.NS",
        "sector": "FMCG",
        "industry": "Household & Personal Products",
        "description": "Hindustan Unilever Limited is India's largest FMCG company. It is a subsidiary of Unilever, one of the world's leading suppliers of food, home care, and personal care products."
    },
    "ITC": {
        "name": "ITC Ltd",
        "symbol": "ITC",
        "yf_ticker": "ITC.NS",
        "sector": "FMCG",
        "industry": "Diversified FMCG",
        "description": "ITC Limited is an Indian multinational conglomerate with diversified interests in FMCG, hotels, paperboards, packaging, agri-business, and information technology."
    },
    "BHARTIARTL": {
        "name": "Bharti Airtel Ltd",
        "symbol": "BHARTIARTL",
        "yf_ticker": "BHARTIARTL.NS",
        "sector": "Telecom",
        "industry": "Telecom Services",
        "description": "Bharti Airtel Limited is a leading global telecommunications company with operations in 18 countries across Asia and Africa. In India, it offers 2G, 4G, 4G+, and 5G wireless services."
    },
    "SBIN": {
        "name": "State Bank of India",
        "symbol": "SBIN",
        "yf_ticker": "SBIN.NS",
        "sector": "Financial Services",
        "industry": "Public Sector Bank",
        "description": "State Bank of India is the largest public sector bank in India and one of the largest banks in the world. It provides a wide range of banking products and financial services."
    },
    "ASIANPAINT": {
        "name": "Asian Paints Ltd",
        "symbol": "ASIANPAINT",
        "yf_ticker": "ASIANPAINT.NS",
        "sector": "Consumer Durables",
        "industry": "Paints & Coatings",
        "description": "Asian Paints Limited is India's largest and Asia's third-largest paint company, with a consolidated turnover spanning decorative and industrial coatings."
    },
}


def get_company(symbol: str) -> dict:
    """Get company info by symbol"""
    return DEMO_COMPANIES.get(symbol, {})


def get_company_names() -> dict:
    """Get mapping of company name -> symbol for dropdown"""
    return {v["name"]: k for k, v in DEMO_COMPANIES.items()}


def get_companies_by_sector(sector: str) -> list:
    """Get all companies in a sector"""
    return [v for v in DEMO_COMPANIES.values() if v["sector"] == sector]


def get_all_sectors() -> list:
    """Get all unique sectors"""
    return list(set(v["sector"] for v in DEMO_COMPANIES.values()))
