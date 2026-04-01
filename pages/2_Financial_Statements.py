"""Financial Statements Page — Clean Dark Theme"""

import streamlit as st
import pandas as pd
from src.data.stock_data import IndianStockData
from src.data.company_list import get_company
from src.ui.charts import (
    create_revenue_profit_chart,
    create_margin_trend_chart,
    create_cashflow_chart,
)
from src.ui.styles import CUSTOM_CSS, QUANTRELIC_LOGO, FAVICON, get_icon

st.set_page_config(page_title="Financial Statements | Quantrelic", page_icon=FAVICON, layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown(QUANTRELIC_LOGO, unsafe_allow_html=True)
st.sidebar.markdown("---")

symbol = st.session_state.get("selected_symbol", "RELIANCE")
company_info = get_company(symbol)

st.markdown(
    f"<h1 style='display:flex; align-items:center; gap:12px;'>"
    f"{get_icon('financial', '#2563eb', 32)} Financial Statements: {company_info.get('name', symbol)}"
    f"</h1>",
    unsafe_allow_html=True,
)
st.markdown("---")


@st.cache_data(ttl=3600, show_spinner="Loading financial statements...")
def fetch_financials(sym):
    stock = IndianStockData(sym)
    return {
        "income_stmt": stock.get_income_statement(),
        "balance_sheet": stock.get_balance_sheet(),
        "cashflow": stock.get_cashflow(),
        "income_stmt_q": stock.get_income_statement(quarterly=True),
    }


data = fetch_financials(symbol)

view_type = st.radio("View", ["Annual", "Quarterly"], horizontal=True)

tab1, tab2, tab3 = st.tabs([
    "Income Statement", "Balance Sheet", "Cash Flow"
])


def format_statement(df, title):
    """Format and display a financial statement."""
    if df is None or df.empty:
        st.info(f"{title} data not available for {symbol}.")
        return

    formatted = (df / 1e7).round(2)
    formatted.columns = [
        col.strftime('%b %Y') if hasattr(col, 'strftime') else str(col)
        for col in formatted.columns
    ]

    st.dataframe(
        formatted.style.format("{:,.2f}").set_properties(
            **{"color": "#c8d6e5", "background-color": "#141824"}
        ),
        use_container_width=True,
        height=500,
    )


with tab1:
    st.markdown(
        f"<h4 style='display:flex; align-items:center; gap:8px;'>"
        f"{get_icon('chart', '#10b981', 20)} Income Statement (INR Crores)"
        f"</h4>",
        unsafe_allow_html=True,
    )
    if view_type == "Quarterly":
        is_data = data["income_stmt_q"]
    else:
        is_data = data["income_stmt"]
    format_statement(is_data, "Income Statement")

    if data["income_stmt"] is not None:
        st.markdown("---")
        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            rev_chart = create_revenue_profit_chart(data["income_stmt"])
            if rev_chart:
                st.plotly_chart(rev_chart, use_container_width=True)

        with chart_col2:
            margin_chart = create_margin_trend_chart(data["income_stmt"])
            if margin_chart:
                st.plotly_chart(margin_chart, use_container_width=True)

with tab2:
    st.markdown(
        f"<h4 style='display:flex; align-items:center; gap:8px;'>"
        f"{get_icon('bank', '#f59e0b', 20)} Balance Sheet (INR Crores)"
        f"</h4>",
        unsafe_allow_html=True,
    )
    format_statement(data["balance_sheet"], "Balance Sheet")

with tab3:
    st.markdown(
        f"<h4 style='display:flex; align-items:center; gap:8px;'>"
        f"{get_icon('dollar', '#8b5cf6', 20)} Cash Flow Statement (INR Crores)"
        f"</h4>",
        unsafe_allow_html=True,
    )
    format_statement(data["cashflow"], "Cash Flow")

    if data["cashflow"] is not None:
        st.markdown("---")
        cf_chart = create_cashflow_chart(data["cashflow"])
        if cf_chart:
            st.plotly_chart(cf_chart, use_container_width=True)
