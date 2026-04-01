"""AI Research Note Generator"""

import streamlit as st
from src.data.company_list import get_company
from src.data.transcript_loader import TranscriptLoader
from src.ai.financial_analyst import AIFinancialAnalyst
from src.ui.styles import CUSTOM_CSS, QUANTRELIC_LOGO, FAVICON, get_icon

st.set_page_config(page_title="Research Note | Quantrelic", page_icon=FAVICON, layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown(QUANTRELIC_LOGO, unsafe_allow_html=True)
st.sidebar.markdown("---")

symbol = st.session_state.get("selected_symbol", "RELIANCE")
company_info = get_company(symbol)

st.markdown(
    f"<h1 style='display:flex; align-items:center; gap:12px;'>"
    f"{get_icon('document', '#2563eb', 32)} AI Research Note: {company_info.get('name', symbol)}"
    f"</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "Generate comprehensive, institutional-grade research analysis using AI."
)
st.markdown("---")

analyst = AIFinancialAnalyst()
transcript_loader = TranscriptLoader()

tab1, tab2 = st.tabs(["Full Research Note", "Earnings Call Analysis"])

with tab1:
    st.markdown(
        f"<h3 style='display:flex; align-items:center; gap:10px;'>"
        f"{get_icon('rocket', '#10b981', 24)} Generate Full Research Note"
        f"</h3>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""<div style="background:#141824; border:1px solid #2d3a5c; border-radius:10px; 
            padding:20px; margin:16px 0; color:#c8d6e5;">
        This will generate a comprehensive research note covering:
        <ul style="margin-top:12px; margin-bottom:0; padding-left:20px; line-height:1.8;">
            <li>Business quality assessment</li>
            <li>Financial health analysis</li>
            <li>Key ratio interpretation</li>
            <li>Growth outlook</li>
            <li>Risk factors</li>
            <li>Fair value estimation (Bull / Base / Bear cases)</li>
        </ul>
        </div>""",
        unsafe_allow_html=True,
    )

    if st.button("Generate Research Note", type="primary", key="gen_note"):
        with st.spinner("AI is analyzing all available data... This may take 30-60 seconds."):
            try:
                note = analyst.generate_research_note(symbol)
                st.markdown("---")
                st.markdown(note)
                st.download_button(
                    label="Download as Text",
                    data=note,
                    file_name=f"{symbol}_Research_Note.txt",
                    mime="text/plain",
                )
            except Exception as e:
                st.error(f"Error generating research note: {str(e)}. Make sure Ollama is running: `ollama serve`")

    st.markdown(
        f"""<div style="background:#1a1520; border:1px solid #5a3a3a;
            border-radius:10px; padding:16px; margin-top:20px; display:flex; align-items:flex-start; gap:12px;">
            <span style="color:#fbbf24; flex-shrink:0; margin-top:2px;">{get_icon('warning', '#fbbf24', 20)}</span>
            <div>
                <span style="color:#fbbf24; font-weight:600;">Disclaimer:</span>
                <span style="color:#c8a0a0; font-size:0.9rem;">
                This is AI-generated research analysis for informational and
                educational purposes only. It is NOT investment advice. The AI may make errors
                or have incomplete data. Always conduct your own due diligence. The creators
                are not SEBI-registered investment advisors.
                </span>
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

with tab2:
    st.markdown(
        f"<h3 style='display:flex; align-items:center; gap:10px;'>"
        f"{get_icon('clock', '#f59e0b', 24)} Earnings Call Transcript Analysis"
        f"</h3>",
        unsafe_allow_html=True,
    )

    available = transcript_loader.get_available_transcripts(symbol)

    if available and available[0] != "No transcripts available":
        selected_quarter = st.selectbox("Select Quarter", available)

        with st.expander("View Raw Transcript"):
            transcript = transcript_loader.get_transcript(symbol, selected_quarter)
            if transcript:
                st.text_area("Transcript", transcript, height=400)
            else:
                st.info("Transcript not available.")

        if st.button("Analyze Earnings Call", type="primary", key="analyze_call"):
            with st.spinner("AI is analyzing the earnings call... (30-60 seconds)"):
                try:
                    call_analysis = analyst.analyze_earnings_call(symbol, selected_quarter)
                    st.markdown("---")
                    st.markdown(call_analysis)
                    st.download_button(
                        label="Download Analysis",
                        data=call_analysis,
                        file_name=f"{symbol}_{selected_quarter}_Analysis.txt",
                        mime="text/plain",
                    )
                except Exception as e:
                    st.error(f"Error analyzing earnings call: {str(e)}. Make sure Ollama is running: `ollama serve`")
    else:
        st.markdown(
            f"""<div style="background:#141824; border:1px solid #2d3a5c; border-radius:10px; 
                padding:20px; color:#94a3b8;">
                <span style="display:flex; align-items:center; gap:8px;">
                    {get_icon('info', '#60a5fa', 20)}
                    <span>No earnings call transcripts available for
                    <strong style="color:#ffffff;">{company_info.get('name', symbol)}</strong> in the demo.</span>
                </span>
                <br>
                <span style="color:#64748b;">Available transcripts in demo: Reliance, TCS, HDFC Bank (Q3 FY26)</span>
            </div>""",
            unsafe_allow_html=True,
        )
