"""AI Research Chat Interface"""

import streamlit as st
from src.data.company_list import get_company
from src.ai.financial_analyst import AIFinancialAnalyst
from src.ai.rag_engine import FinancialRAGEngine
from src.ui.styles import CUSTOM_CSS, QUANTRELIC_LOGO, FAVICON, get_icon

st.set_page_config(page_title="AI Chat | Quantrelic", page_icon=FAVICON, layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown(QUANTRELIC_LOGO, unsafe_allow_html=True)
st.sidebar.markdown("---")

symbol = st.session_state.get("selected_symbol", "RELIANCE")
company_info = get_company(symbol)

st.markdown(
    f"<h1 style='display:flex; align-items:center; gap:12px;'>"
    f"{get_icon('ai', '#2563eb', 32)} AI Research Chat: {company_info.get('name', symbol)}"
    f"</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    f"Ask any research question about **{company_info.get('name', symbol)}**"
)
st.markdown("---")


@st.cache_resource
def get_analyst():
    return AIFinancialAnalyst()


@st.cache_resource
def get_rag():
    return FinancialRAGEngine()


analyst = get_analyst()
rag = get_rag()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_company" not in st.session_state:
    st.session_state.current_company = symbol

if st.session_state.current_company != symbol:
    st.session_state.messages = []
    st.session_state.current_company = symbol

st.markdown("**Try these questions:**")
example_cols = st.columns(2)

example_questions = [
    f"What are the key risks for {company_info.get('name', symbol)}?",
    f"How are the profit margins trending?",
    f"What did management say about growth outlook?",
    f"Is the company overvalued based on P/E ratio?",
    f"Analyze the debt situation and balance sheet health",
    f"What is the competitive advantage of this company?",
]

for i, q in enumerate(example_questions):
    col = example_cols[i % 2]
    if col.button(q, key=f"example_{i}", use_container_width=True):
        st.session_state.messages.append({"role": "user", "content": q})

st.markdown("---")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about this company..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing..."):
            rag_result = rag.query(
                prompt, company=company_info.get("name", symbol)
            )

            if rag_result["sources"]:
                response = rag_result["answer"]

                st.markdown(response)
                with st.expander("Sources"):
                    for src in rag_result["sources"]:
                        st.markdown(
                            f"- **{src['source_type']}** "
                            f"({src['company']} {src.get('quarter', '')}): "
                            f"*{src['content'][:150]}...*"
                        )
            else:
                response = analyst.chat(prompt, symbol)
                st.markdown(response)

            st.markdown(
                f"<div style='display:flex; align-items:center; gap:6px; color:#64748b; font-size:0.85rem; margin-top:8px;'>"
                f"{get_icon('info', '#64748b', 14)} AI-generated analysis. Not investment advice."
                f"</div>",
                unsafe_allow_html=True,
            )

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
