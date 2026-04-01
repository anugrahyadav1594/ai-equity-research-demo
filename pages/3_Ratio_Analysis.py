"""Ratio Analysis Page — with color-coded cards and clear text"""

import streamlit as st
from src.data.stock_data import IndianStockData
from src.data.company_list import get_company
from src.analysis.ratio_engine import RatioEngine
from src.ai.financial_analyst import AIFinancialAnalyst
from src.ui.charts import create_ratio_radar_chart
from src.ui.styles import CUSTOM_CSS, QUANTRELIC_LOGO, FAVICON, get_icon

st.set_page_config(page_title="Ratio Analysis | Quantrelic", page_icon=FAVICON, layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown(QUANTRELIC_LOGO, unsafe_allow_html=True)
st.sidebar.markdown("---")

symbol = st.session_state.get("selected_symbol", "RELIANCE")
company_info = get_company(symbol)

st.markdown(
    f"<h1 style='display:flex; align-items:center; gap:12px;'>"
    f"{get_icon('ratio', '#2563eb', 32)} Ratio Analysis: {company_info.get('name', symbol)}"
    f"</h1>",
    unsafe_allow_html=True,
)
st.markdown("---")


@st.cache_data(ttl=3600, show_spinner="Calculating ratios...")
def fetch_ratios(sym):
    stock = IndianStockData(sym)
    is_ = stock.get_income_statement()
    bs = stock.get_balance_sheet()
    cf = stock.get_cashflow()
    engine = RatioEngine(is_, bs, cf, stock.info)
    return engine.get_all_ratios()


all_ratios = fetch_ratios(symbol)

# Category icons and colors
CATEGORY_STYLE = {
    "Profitability": {"icon": "dollar", "accent": "#4ade80"},
    "Liquidity": {"icon": "droplet", "accent": "#60a5fa"},
    "Leverage": {"icon": "scale", "accent": "#fbbf24"},
    "Efficiency": {"icon": "zap", "accent": "#a78bfa"},
    "Valuation": {"icon": "tag", "accent": "#f472b6"},
    "Cash Flow": {"icon": "bank", "accent": "#34d399"},
}


def render_ratio_card(name, value, accent_color):
    """Render a single ratio card with HTML."""
    display = str(value) if value is not None else "N/A"

    # Color code based on value quality
    val_color = "#ffffff"
    if display == "N/A":
        val_color = "#64748b"

    st.markdown(
        f"""<div style="
            background: linear-gradient(135deg, #1a1f36 0%, #1e2840 100%);
            border: 1px solid #2d3a5c;
            border-left: 4px solid {accent_color};
            border-radius: 10px;
            padding: 16px 18px;
            margin: 6px 0;
            min-height: 85px;
        ">
            <div style="color: #94a3b8; font-size: 0.82rem; font-weight: 500;
                         letter-spacing: 0.3px; margin-bottom: 6px;">
                {name}
            </div>
            <div style="color: {val_color}; font-size: 1.6rem; font-weight: 700;">
                {display}
            </div>
        </div>""",
        unsafe_allow_html=True,
    )


# ===== LAYOUT: Left ratios, Right radar =====
col_left, col_right = st.columns([3, 2])

with col_right:
    st.markdown(
        f"<h3 style='display:flex; align-items:center; gap:10px;'>"
        f"{get_icon('target', '#2563eb', 24)} Financial Health Radar"
        f"</h3>",
        unsafe_allow_html=True,
    )
    flat_ratios = {}
    for cat_ratios in all_ratios.values():
        flat_ratios.update(cat_ratios)

    radar_fig = create_ratio_radar_chart(
        flat_ratios, company_info.get("name", symbol)
    )
    if radar_fig.data:
        st.plotly_chart(radar_fig, use_container_width=True)
    else:
        st.info("Not enough data for radar chart.")

    # Quick summary box
    st.markdown(
        f"""<div style="background:#0d2137; border:1px solid #2a5a8c;
            border-radius:10px; padding:16px; margin-top:10px;">
            <div style="color:#2563eb; font-weight:600; margin-bottom:8px; display:flex; align-items:center; gap:8px;">
                {get_icon('info', '#2563eb', 18)} How to read this radar
            </div>
            <div style="color:#94a3b8; font-size:0.85rem; line-height:1.6;">
                Larger area = stronger financials<br>
                Each axis scaled 0-100 relative to benchmarks<br>
                "Low Debt" inverted — higher is better<br>
                Compare across companies for insights
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

with col_left:
    for category, ratios in all_ratios.items():
        style = CATEGORY_STYLE.get(category, {"icon": "chart", "accent": "#60a5fa"})
        accent = style["accent"]
        icon_name = style["icon"]

        st.markdown(
            f"<div style='display:flex; align-items:center; gap:10px; "
            f"padding:10px 0; margin-top:20px; "
            f"border-bottom:2px solid {accent}30;'>"
            f"<span style='color:{accent};'>{get_icon(icon_name, accent, 24)}</span>"
            f"<span style='color:#e8edf5; font-size:1.2rem; font-weight:600;'>"
            f"{category}</span>"
            f"</div>",
            unsafe_allow_html=True,
        )

        ratio_items = list(ratios.items())
        rows = [ratio_items[i:i+3] for i in range(0, len(ratio_items), 3)]

        for row in rows:
            cols = st.columns(3)
            for idx, (ratio_name, value) in enumerate(row):
                with cols[idx]:
                    render_ratio_card(ratio_name, value, accent)

st.markdown("---")

# ===== AI ANALYSIS =====
st.markdown(
    f"<h3 style='display:flex; align-items:center; gap:10px;'>"
    f"{get_icon('ai', '#f59e0b', 24)} AI Ratio Interpretation"
    f"</h3>",
    unsafe_allow_html=True,
)
st.markdown(
    "<div style='color:#94a3b8; margin-bottom:16px;'>"
    "Get AI-powered analysis of what these ratios mean for the company's health and outlook."
    "</div>",
    unsafe_allow_html=True,
)

if st.button("Generate AI Analysis of Ratios", type="primary"):
    with st.spinner("Mistral is analyzing the ratios... (takes 30-60 seconds)"):
        try:
            analyst = AIFinancialAnalyst()
            analysis_result = analyst.analyze_ratios(symbol)
            st.markdown(
                f"<div style='background:#141824; border:1px solid #2d3a5c; "
                f"border-radius:12px; padding:24px; margin-top:12px; "
                f"color:#c8d6e5; line-height:1.8;'>{analysis_result}</div>",
                unsafe_allow_html=True,
            )
            st.markdown(
                f"<div style='display:flex; align-items:center; gap:8px; color:#fbbf24; margin-top:12px;'>"
                f"{get_icon('warning', '#fbbf24', 18)} This is AI-generated analysis. Not investment advice."
                f"</div>",
                unsafe_allow_html=True,
            )
        except Exception as e:
            st.error(f"Error generating analysis: {str(e)}. Make sure Ollama is running: `ollama serve`")
