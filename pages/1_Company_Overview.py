"""Company Overview Page — Clean Dark Theme"""

import streamlit as st
from src.data.stock_data import IndianStockData
from src.data.company_list import get_company
from src.data.news_fetcher import NewsFetcher
from src.ui.charts import create_candlestick_chart
from src.ui.styles import CUSTOM_CSS, QUANTRELIC_LOGO, FAVICON, get_icon

st.set_page_config(page_title="Company Overview | Quantrelic", page_icon=FAVICON, layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown(QUANTRELIC_LOGO, unsafe_allow_html=True)
st.sidebar.markdown("---")

symbol = st.session_state.get("selected_symbol", "RELIANCE")
company_info = get_company(symbol)


@st.cache_data(ttl=3600, show_spinner="Loading data...")
def fetch_overview_data(sym):
    stock = IndianStockData(sym)
    return {
        "info": stock.get_company_info(),
        "ratios": stock.get_key_ratios(),
        "history": stock.get_historical_prices("1y"),
        "price": stock.get_current_price(),
    }


data = fetch_overview_data(symbol)
ratios = data["ratios"]

# ===== HEADER =====
st.markdown(
    f"<h1 style='display:flex; align-items:center; gap:12px;'>"
    f"{get_icon('company', '#2563eb', 32)} {company_info.get('name', symbol)}"
    f"</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    f"<span style='color: #94a3b8; font-size: 1rem;'>"
    f"NSE: {symbol}.NS &nbsp;|&nbsp; "
    f"Sector: {company_info.get('sector', 'N/A')} &nbsp;|&nbsp; "
    f"Industry: {company_info.get('industry', 'N/A')}"
    f"</span>",
    unsafe_allow_html=True,
)
st.markdown("---")

# ===== KEY METRICS ROW =====
m1, m2, m3, m4, m5, m6 = st.columns(6)
m1.metric("Market Cap", ratios.get("Market Cap (INR Cr)", "N/A"))
m2.metric("P/E (TTM)", ratios.get("P/E Ratio (TTM)", "N/A"))
m3.metric("P/B Ratio", ratios.get("P/B Ratio", "N/A"))
m4.metric("ROE", ratios.get("ROE (%)", "N/A"))
m5.metric("Debt/Equity", ratios.get("Debt/Equity", "N/A"))
m6.metric("Div Yield", ratios.get("Dividend Yield (%)", "N/A"))

st.markdown("")

# ===== PRICE CHART =====
st.markdown(
    f"<h3 style='display:flex; align-items:center; gap:10px;'>"
    f"{get_icon('trending_up', '#2563eb', 24)} Price Chart (1 Year)"
    f"</h3>",
    unsafe_allow_html=True,
)
history = data["history"]
if history is not None and not history.empty:
    fig = create_candlestick_chart(history, company_info.get("name", symbol))
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Price data not available.")

st.markdown("---")

# ===== VALUATION & PRICE DATA =====
col_left, col_right = st.columns(2)

with col_left:
    st.markdown(
        f"<h3 style='display:flex; align-items:center; gap:10px;'>"
        f"{get_icon('target', '#10b981', 24)} Valuation & Growth"
        f"</h3>",
        unsafe_allow_html=True,
    )
    val_items = [
        ("Forward P/E", ratios.get("Forward P/E", "N/A")),
        ("EV/EBITDA", ratios.get("EV/EBITDA", "N/A")),
        ("PEG Ratio", ratios.get("PEG Ratio", "N/A")),
        ("Revenue Growth", ratios.get("Revenue Growth (%)", "N/A")),
        ("Earnings Growth", ratios.get("Earnings Growth (%)", "N/A")),
    ]
    for label, val in val_items:
        st.markdown(
            f"<div style='display:flex; justify-content:space-between; "
            f"padding:10px 14px; margin:4px 0; background:#141824; "
            f"border-radius:8px; border:1px solid #1e2a3a;'>"
            f"<span style='color:#94a3b8;'>{label}</span>"
            f"<span style='color:#ffffff; font-weight:600;'>{val}</span>"
            f"</div>",
            unsafe_allow_html=True,
        )

with col_right:
    st.markdown(
        f"<h3 style='display:flex; align-items:center; gap:10px;'>"
        f"{get_icon('activity', '#f59e0b', 24)} Price Data"
        f"</h3>",
        unsafe_allow_html=True,
    )
    price_items = [
        ("52-Week High", f"INR {ratios.get('52W High', 'N/A')}"),
        ("52-Week Low", f"INR {ratios.get('52W Low', 'N/A')}"),
        ("50-Day MA", f"INR {ratios.get('50D MA', 'N/A')}"),
        ("200-Day MA", f"INR {ratios.get('200D MA', 'N/A')}"),
        ("Beta", ratios.get("Beta", "N/A")),
    ]
    for label, val in price_items:
        st.markdown(
            f"<div style='display:flex; justify-content:space-between; "
            f"padding:10px 14px; margin:4px 0; background:#141824; "
            f"border-radius:8px; border:1px solid #1e2a3a;'>"
            f"<span style='color:#94a3b8;'>{label}</span>"
            f"<span style='color:#ffffff; font-weight:600;'>{val}</span>"
            f"</div>",
            unsafe_allow_html=True,
        )

st.markdown("---")

# ===== NEWS =====
st.markdown(
    f"<h3 style='display:flex; align-items:center; gap:10px;'>"
    f"{get_icon('news', '#8b5cf6', 24)} Recent News"
    f"</h3>",
    unsafe_allow_html=True,
)
news_fetcher = NewsFetcher()
articles = news_fetcher.fetch_company_news(
    company_info.get("name", symbol), num_articles=5
)

if articles:
    for article in articles:
        link = article.get('link', '#')
        st.markdown(
            f"<div style='background:#141824; border:1px solid #1e2a3a; "
            f"border-radius:10px; padding:14px 18px; margin:8px 0;'>"
            f"<div style='color:#e8edf5; font-weight:600; font-size:0.95rem;'>"
            f"<a href='{link}' target='_blank' style='color:#e8edf5; text-decoration:none;'>"
            f"{article['title']}</a></div>"
            f"<div style='color:#64748b; font-size:0.8rem; margin-top:6px;'>"
            f"{article['source']} &nbsp;|&nbsp; {article['published']}</div>"
            f"</div>",
            unsafe_allow_html=True,
        )
else:
    st.info("No recent news found.")

st.markdown("---")

# ===== ABOUT =====
st.markdown(
    f"<h3 style='display:flex; align-items:center; gap:10px;'>"
    f"{get_icon('info', '#06b6d4', 24)} About the Company"
    f"</h3>",
    unsafe_allow_html=True,
)
description = company_info.get('description', data['info'].get('Description', 'No description available.'))
st.markdown(
    f"<div style='background:#141824; border:1px solid #1e2a3a; "
    f"border-radius:10px; padding:20px; color:#c8d6e5; line-height:1.7;'>"
    f"{description}"
    f"</div>",
    unsafe_allow_html=True,
)
