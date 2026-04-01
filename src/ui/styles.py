"""Custom CSS styles for the Streamlit app — dark theme optimized for Quantrelic Analytics"""

# Quantrelic brand color
BRAND_BLUE = "#2563eb"

# SVG Icons as inline data URIs (clean, scalable, professional)
ICONS = {
    "logo": f'''<svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect width="32" height="32" rx="8" fill="{BRAND_BLUE}"/>
        <path d="M8 22L13 14L18 18L24 10" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="24" cy="10" r="2.5" fill="white"/>
    </svg>''',
    
    "chart": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>
    </svg>''',
    
    "company": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M3 21h18"/><path d="M5 21V7l8-4v18"/><path d="M19 21V11l-6-4"/><path d="M9 9h1"/><path d="M9 13h1"/><path d="M9 17h1"/>
    </svg>''',
    
    "financial": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>
    </svg>''',
    
    "ratio": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="10" x2="16" y2="10"/><line x1="8" y1="14" x2="12" y2="14"/><line x1="8" y1="18" x2="10" y2="18"/>
    </svg>''',
    
    "ai": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 8V4H8"/><rect x="8" y="8" width="8" height="8" rx="2"/><path d="M12 16v4h4"/><path d="M8 12H4"/><path d="M20 12h-4"/>
    </svg>''',
    
    "document": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14,2 14,8 20,8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/>
    </svg>''',
    
    "news": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2Zm0 0a2 2 0 0 1-2-2v-9c0-1.1.9-2 2-2h2"/><path d="M18 14h-8"/><path d="M15 18h-5"/><path d="M10 6h8v4h-8V6Z"/>
    </svg>''',
    
    "target": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>
    </svg>''',
    
    "trending_up": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/>
    </svg>''',
    
    "trending_down": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="23 18 13.5 8.5 8.5 13.5 1 6"/><polyline points="17 18 23 18 23 12"/>
    </svg>''',
    
    "warning": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/>
    </svg>''',
    
    "info": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/>
    </svg>''',
    
    "rocket": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="M12 15l-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>
    </svg>''',
    
    "clock": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>
    </svg>''',
    
    "check": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="20 6 9 17 4 12"/>
    </svg>''',
    
    "dollar": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>
    </svg>''',
    
    "percent": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <line x1="19" y1="5" x2="5" y2="19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>
    </svg>''',
    
    "scale": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M16 16l3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1z"/><path d="M2 16l3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>
    </svg>''',
    
    "zap": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
    </svg>''',
    
    "tag": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/>
    </svg>''',
    
    "bank": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M3 21h18"/><path d="M3 10h18"/><path d="M5 6l7-3 7 3"/><path d="M4 10v11"/><path d="M20 10v11"/><path d="M8 14v3"/><path d="M12 14v3"/><path d="M16 14v3"/>
    </svg>''',
    
    "droplet": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"/>
    </svg>''',
    
    "activity": '''<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>
    </svg>''',
}

# Quantrelic Logo SVG (larger version for headers)
QUANTRELIC_LOGO = f'''
<div style="display: flex; align-items: center; gap: 12px; padding: 8px 0;">
    <svg width="40" height="40" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect width="32" height="32" rx="8" fill="{BRAND_BLUE}"/>
        <path d="M8 22L13 14L18 18L24 10" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="24" cy="10" r="2.5" fill="white"/>
    </svg>
    <div>
        <div style="color: #ffffff; font-size: 1.1rem; font-weight: 700; letter-spacing: -0.5px;">Quantrelic</div>
        <div style="color: {BRAND_BLUE}; font-size: 0.7rem; font-weight: 600; letter-spacing: 2px;">ANALYTICS</div>
    </div>
</div>
'''

QUANTRELIC_LOGO_LARGE = f'''
<div style="display: flex; flex-direction: column; align-items: center; gap: 16px; padding: 20px 0;">
    <svg width="64" height="64" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect width="32" height="32" rx="8" fill="{BRAND_BLUE}"/>
        <path d="M8 22L13 14L18 18L24 10" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="24" cy="10" r="2.5" fill="white"/>
    </svg>
    <div style="text-align: center;">
        <div style="color: #ffffff; font-size: 2rem; font-weight: 700; letter-spacing: -1px;">Quantrelic Analytics</div>
        <div style="color: #94a3b8; font-size: 1rem; margin-top: 4px;">AI-Powered Equity Research Platform</div>
    </div>
</div>
'''

# Favicon as data URI
FAVICON = f"data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='6' fill='%232563eb'/><text x='50%' y='55%' dominant-baseline='middle' text-anchor='middle' fill='white' font-family='Arial' font-size='16' font-weight='bold'>QA</text></svg>"


def get_icon(name: str, color: str = "#94a3b8", size: int = 20) -> str:
    """Get an SVG icon with custom color and size."""
    icon = ICONS.get(name, ICONS["chart"])
    icon = icon.replace('width="20"', f'width="{size}"')
    icon = icon.replace('height="20"', f'height="{size}"')
    icon = icon.replace('currentColor', color)
    return icon


CUSTOM_CSS = """
<style>
    /* ===== GLOBAL ===== */
    .stApp {
        background-color: #0e1117;
    }

    /* ===== SIDEBAR ===== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f1923 0%, #1a1a2e 50%, #16213e 100%);
        border-right: 1px solid #1e3a5f;
    }
    [data-testid="stSidebar"] .stMarkdown {
        color: #e0e0e0;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #2563eb !important;
    }

    /* ===== METRIC CARDS (Ratio Analysis) ===== */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #1a1f36 0%, #232a45 100%);
        border: 1px solid #2d3a5c;
        border-radius: 12px;
        padding: 16px 20px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s, box-shadow 0.2s;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(37, 99, 235, 0.15);
        border-color: #2563eb;
    }
    [data-testid="stMetric"] label {
        color: #94a3b8 !important;
        font-size: 0.85rem !important;
        font-weight: 500 !important;
        letter-spacing: 0.3px;
    }
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 1.8rem !important;
        font-weight: 700 !important;
    }
    [data-testid="stMetric"] [data-testid="stMetricDelta"] {
      color: #4ade80 !important;
    }

    /* ===== HEADERS ===== */
    h1 {
        color: #ffffff !important;
        font-weight: 700 !important;
    }
    h2 {
        color: #e8edf5 !important;
        font-weight: 600 !important;
        border-bottom: 2px solid #2d3a5c;
        padding-bottom: 8px;
    }
    h3 {
        color: #c8d6e5 !important;
        font-weight: 600 !important;
    }

    /* ===== TABS ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #141824;
        border-radius: 10px;
        padding: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        color: #94a3b8;
        font-weight: 500;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1e3a5f !important;
        color: #2563eb !important;
    }

    /* ===== BUTTONS ===== */
    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.2s;
    }
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #1d4ed8 0%, #2563eb 100%);
        border: none;
    }
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #1e40af 0%, #1d4ed8 100%);
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.4);
    }

    /* ===== DATA FRAMES ===== */
    [data-testid="stDataFrame"] {
        border: 1px solid #2d3a5c;
        border-radius: 10px;
        overflow: hidden;
    }

    /* ===== EXPANDER ===== */
    .streamlit-expanderHeader {
        background-color: #1a1f36;
        border-radius: 8px;
        color: #c8d6e5 !important;
    }

    /* ===== CHAT ===== */
    [data-testid="stChatMessage"] {
        background-color: #141824;
        border: 1px solid #2d3a5c;
        border-radius: 12px;
        padding: 16px;
    }

    /* ===== DIVIDERS ===== */
    hr {
        border-color: #2d3a5c !important;
    }

    /* ===== INFO/WARNING BOXES ===== */
    .stAlert {
        border-radius: 10px;
    }

    /* ===== CUSTOM RATIO CARD CLASS ===== */
    .ratio-card {
        background: linear-gradient(135deg, #1a1f36 0%, #232a45 100%);
        border: 1px solid #2d3a5c;
        border-radius: 12px;
        padding: 20px;
        margin: 8px 0;
        transition: transform 0.2s;
    }
    .ratio-card:hover {
        transform: translateY(-2px);
        border-color: #2563eb;
    }
    .ratio-label {
        color: #94a3b8;
        font-size: 0.82rem;
        font-weight: 500;
        margin-bottom: 4px;
        letter-spacing: 0.3px;
    }
    .ratio-value {
        color: #ffffff;
        font-size: 1.6rem;
        font-weight: 700;
    }
    .ratio-value.good { color: #4ade80; }
    .ratio-value.warning { color: #fbbf24; }
    .ratio-value.bad { color: #f87171; }
    .ratio-value.neutral { color: #60a5fa; }

    /* ===== SECTION HEADERS WITH ICONS ===== */
    .section-header {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 12px 0;
        margin-top: 16px;
        margin-bottom: 8px;
        border-bottom: 2px solid #2d3a5c;
    }
    .section-header .icon {
        color: #2563eb;
    }
    .section-header .title {
        color: #e8edf5;
        font-size: 1.3rem;
        font-weight: 600;
    }

    /* ===== KEY METRIC HIGHLIGHT ===== */
    .key-metric {
        background: linear-gradient(135deg, #0d2137 0%, #1a3a5c 100%);
        border: 1px solid #2a5a8c;
        border-radius: 14px;
        padding: 20px;
        text-align: center;
    }
    .key-metric .value {
        color: #2563eb;
        font-size: 2rem;
        font-weight: 800;
    }
    .key-metric .label {
        color: #94a3b8;
        font-size: 0.85rem;
        margin-top: 4px;
    }

    /* ===== NEWS CARDS ===== */
    .news-card {
        background: #141824;
        border: 1px solid #2d3a5c;
        border-radius: 10px;
        padding: 16px;
        margin: 8px 0;
        transition: border-color 0.2s;
    }
    .news-card:hover {
        border-color: #2563eb;
    }

    /* ===== ICON STYLES ===== */
    .icon-inline {
        display: inline-flex;
        align-items: center;
        vertical-align: middle;
        margin-right: 6px;
    }
    .icon-inline svg {
        display: block;
    }
</style>
"""
