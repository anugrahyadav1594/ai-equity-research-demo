"""
AI Equity Research Platform - Home Page
Quantrelic Analytics
"""

import streamlit as st
from src.ui.styles import CUSTOM_CSS, QUANTRELIC_LOGO, QUANTRELIC_LOGO_LARGE, FAVICON, get_icon
from src.data.company_list import DEMO_COMPANIES, get_company_names

st.set_page_config(
    page_title="Quantrelic Analytics",
    page_icon=FAVICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ===== SIDEBAR =====
st.sidebar.markdown(QUANTRELIC_LOGO, unsafe_allow_html=True)
st.sidebar.markdown("---")

company_names = get_company_names()
selected_name = st.sidebar.selectbox(
    "Select Company",
    options=list(company_names.keys()),
    index=0,
)
selected_symbol = company_names[selected_name]

st.session_state["selected_symbol"] = selected_symbol
st.session_state["selected_name"] = selected_name

st.sidebar.markdown("---")
st.sidebar.markdown(
    f"<div style='background:#0d2137; border:1px solid #2a5a8c; "
    f"border-radius:10px; padding:14px;'>"
    f"<div style='color:#2563eb; font-weight:600;'>Selected</div>"
    f"<div style='color:#ffffff; font-size:1.1rem; margin-top:4px;'>{selected_name}</div>"
    f"<div style='color:#94a3b8; margin-top:2px;'>{selected_symbol}.NS</div>"
    f"</div>",
    unsafe_allow_html=True,
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    f"<div style='display:flex; align-items:center; gap:8px; color:#94a3b8; font-size:0.85rem;'>"
    f"<span class='icon-inline'>{get_icon('warning', '#fbbf24', 16)}</span>"
    f"Demo only. Not investment advice."
    f"</div>",
    unsafe_allow_html=True,
)

# ===== MAIN CONTENT =====
st.markdown(QUANTRELIC_LOGO_LARGE, unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center; color:#64748b; font-size:1rem; margin-bottom:40px;'>"
    "Intelligent research analysis for Indian Markets (NSE/BSE)"
    "</p>",
    unsafe_allow_html=True,
)

st.markdown("---")

# ===== FEATURE CARDS =====
features = [
    ("chart", "Company Overview", "Key metrics, price charts, news, company info", "#2563eb"),
    ("trending_up", "Financial Statements", "Auto-generated P&L, Balance Sheet, Cash Flow", "#10b981"),
    ("ratio", "Ratio Analysis", "30+ financial ratios with AI interpretation", "#8b5cf6"),
    ("ai", "AI Chat", "Ask any question about any company", "#f59e0b"),
    ("document", "Research Notes", "AI-generated comprehensive analysis reports", "#ec4899"),
]

cols = st.columns(5)
for idx, (icon_name, title, desc, accent) in enumerate(features):
    with cols[idx]:
        st.markdown(
            f"""<div style="
                background: linear-gradient(135deg, #1a1f36 0%, #1e2840 100%);
                border: 1px solid #2d3a5c;
                border-top: 3px solid {accent};
                border-radius: 14px;
                padding: 24px 16px;
                text-align: center;
                min-height: 180px;
                transition: transform 0.2s, border-color 0.2s;
            ">
                <div style="margin-bottom: 12px; color: {accent};">{get_icon(icon_name, accent, 32)}</div>
                <div style="color: #ffffff; font-size: 1rem; font-weight: 600;
                             margin-bottom: 8px;">{title}</div>
                <div style="color: #64748b; font-size: 0.82rem; line-height: 1.5;">
                    {desc}</div>
            </div>""",
            unsafe_allow_html=True,
        )

st.markdown("")
st.markdown("")

# ===== HOW TO USE =====
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown(
        f"""<div style="background:#141824; border:1px solid #2d3a5c;
            border-radius:14px; padding:24px;">
            <h3 style="color:#2563eb; margin-top:0; display:flex; align-items:center; gap:10px;">
                {get_icon('rocket', '#2563eb', 24)} How to Use
            </h3>
            <div style="color:#c8d6e5; line-height:2.2; margin-top:16px;">
                <div style="display:flex; align-items:center; gap:10px; margin-bottom:8px;">
                    <span style="background:#2563eb; color:white; width:24px; height:24px; 
                           border-radius:50%; display:flex; align-items:center; justify-content:center;
                           font-size:0.8rem; font-weight:600;">1</span>
                    <b>Select a company</b> from the sidebar dropdown
                </div>
                <div style="display:flex; align-items:center; gap:10px; margin-bottom:8px;">
                    <span style="background:#2563eb; color:white; width:24px; height:24px; 
                           border-radius:50%; display:flex; align-items:center; justify-content:center;
                           font-size:0.8rem; font-weight:600;">2</span>
                    <b>Navigate</b> using the pages in the sidebar
                </div>
                <div style="display:flex; align-items:center; gap:10px; margin-bottom:8px;">
                    <span style="background:#2563eb; color:white; width:24px; height:24px; 
                           border-radius:50%; display:flex; align-items:center; justify-content:center;
                           font-size:0.8rem; font-weight:600;">3</span>
                    <b>Ask questions</b> in the AI Chat page
                </div>
                <div style="display:flex; align-items:center; gap:10px;">
                    <span style="background:#2563eb; color:white; width:24px; height:24px; 
                           border-radius:50%; display:flex; align-items:center; justify-content:center;
                           font-size:0.8rem; font-weight:600;">4</span>
                    <b>Generate reports</b> in the Research Note page
                </div>
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        f"### <span style='display:inline-flex; align-items:center; gap:8px;'>{get_icon('company', '#c8d6e5', 24)} Demo Companies</span>",
        unsafe_allow_html=True,
    )

    # Two-column company list
    company_list = list(DEMO_COMPANIES.items())
    left_half = company_list[:5]
    right_half = company_list[5:]

    c1, c2 = st.columns(2)
    with c1:
        for sym, info in left_half:
            sector_color = {
                "Energy": "#f97316",
                "Technology": "#8b5cf6",
                "Financial Services": "#22c55e",
                "FMCG": "#ec4899",
                "Telecom": "#06b6d4",
                "Consumer Durables": "#eab308",
            }.get(info["sector"], "#60a5fa")

            st.markdown(
                f"<div style='padding:6px 0;'>"
                f"<span style='color:#ffffff; font-weight:500;'>{info['name']}</span><br>"
                f"<span style='color:{sector_color}; font-size:0.78rem;'>"
                f"{info['sector']}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )

    with c2:
        for sym, info in right_half:
            sector_color = {
                "Energy": "#f97316",
                "Technology": "#8b5cf6",
                "Financial Services": "#22c55e",
                "FMCG": "#ec4899",
                "Telecom": "#06b6d4",
                "Consumer Durables": "#eab308",
            }.get(info["sector"], "#60a5fa")

            st.markdown(
                f"<div style='padding:6px 0;'>"
                f"<span style='color:#ffffff; font-weight:500;'>{info['name']}</span><br>"
                f"<span style='color:{sector_color}; font-size:0.78rem;'>"
                f"{info['sector']}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )

st.markdown("---")

# ===== DISCLAIMER =====
st.markdown(
    f"""<div style="background:#1a1520; border:1px solid #5a3a3a;
        border-radius:10px; padding:16px; margin-top:10px; display:flex; align-items:flex-start; gap:12px;">
        <span style="color:#fbbf24; flex-shrink:0; margin-top:2px;">{get_icon('warning', '#fbbf24', 20)}</span>
        <div>
            <span style="color:#fbbf24; font-weight:600;">Disclaimer:</span>
            <span style="color:#c8a0a0; font-size:0.9rem;">
            This is an AI-powered research tool for informational and educational
            purposes only. It does NOT constitute investment advice. All analysis is
            AI-generated and may contain errors. Always conduct your own due diligence.
            The creators are not SEBI-registered investment advisors.
            </span>
        </div>
    </div>""",
    unsafe_allow_html=True,
)
