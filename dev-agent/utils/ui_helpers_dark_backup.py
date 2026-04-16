"""
DEV â€” UI Helpers & CSS Engine
Premium 2026 AI-grade dark theme with 3D effects, glassmorphism, and smooth animations.
"""
import streamlit as st
import base64


def inject_custom_css():
    """Inject the complete custom CSS theme into Streamlit."""
    st.markdown(MASTER_CSS, unsafe_allow_html=True)


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Avatar SVG Icons (AI-generated style, inline)
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

AVATAR_ICONS = {
    "code_writer": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="cw" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#3B82F6"/><stop offset="100%" style="stop-color:#1D4ED8"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#cw)"/><text x="14" y="32" fill="#fff" font-size="11" font-weight="700" font-family="monospace">&lt;/&gt;</text><rect x="16" y="38" width="28" height="3" rx="1.5" fill="rgba(255,255,255,0.7)"/><rect x="16" y="44" width="22" height="3" rx="1.5" fill="rgba(255,255,255,0.4)"/><rect x="16" y="50" width="32" height="3" rx="1.5" fill="rgba(255,255,255,0.5)"/><rect x="16" y="56" width="18" height="3" rx="1.5" fill="rgba(255,255,255,0.3)"/><circle cx="60" cy="55" r="14" fill="rgba(255,255,255,0.15)"/><text x="54" y="60" fill="#fff" font-size="16" font-weight="700">AI</text></svg>""",
    "mail_maven": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="mm" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#8B5CF6"/><stop offset="100%" style="stop-color:#6D28D9"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#mm)"/><rect x="15" y="24" width="50" height="35" rx="6" fill="rgba(255,255,255,0.2)" stroke="rgba(255,255,255,0.5)" stroke-width="1.5"/><polyline points="15,24 40,44 65,24" fill="none" stroke="rgba(255,255,255,0.7)" stroke-width="2" stroke-linecap="round"/><circle cx="58" cy="22" r="10" fill="#10B981"/><text x="53" y="26" fill="#fff" font-size="10" font-weight="700">&#x2713;</text></svg>""",
    "sop_architect": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="sa" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#10B981"/><stop offset="100%" style="stop-color:#059669"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#sa)"/><rect x="18" y="14" width="44" height="52" rx="5" fill="rgba(255,255,255,0.2)" stroke="rgba(255,255,255,0.4)" stroke-width="1.5"/><rect x="24" y="22" width="20" height="3" rx="1.5" fill="rgba(255,255,255,0.8)"/><rect x="24" y="30" width="32" height="2" rx="1" fill="rgba(255,255,255,0.4)"/><rect x="24" y="36" width="28" height="2" rx="1" fill="rgba(255,255,255,0.4)"/><circle cx="27" cy="45" r="3" fill="#fff" opacity="0.6"/><rect x="34" y="43" width="22" height="2" rx="1" fill="rgba(255,255,255,0.4)"/><circle cx="27" cy="53" r="3" fill="#fff" opacity="0.6"/><rect x="34" y="51" width="18" height="2" rx="1" fill="rgba(255,255,255,0.4)"/></svg>""",
    "grammar_guardian": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="gg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#F59E0B"/><stop offset="100%" style="stop-color:#D97706"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#gg)"/><text x="18" y="40" fill="rgba(255,255,255,0.9)" font-size="26" font-weight="800" font-family="serif">Aa</text><path d="M 18 50 Q 30 42 42 50 Q 54 58 66 50" fill="none" stroke="rgba(255,255,255,0.5)" stroke-width="2" stroke-dasharray="4,3"/><rect x="50" y="16" width="16" height="18" rx="3" fill="rgba(255,255,255,0.2)"/><text x="53" y="30" fill="#fff" font-size="11" font-weight="700">&#x2713;</text></svg>""",
    "deck_designer": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="dd" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#EC4899"/><stop offset="100%" style="stop-color:#BE185D"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#dd)"/><rect x="12" y="22" width="42" height="28" rx="4" fill="rgba(255,255,255,0.2)" stroke="rgba(255,255,255,0.5)" stroke-width="1.5"/><rect x="20" y="28" width="26" height="3" rx="1.5" fill="rgba(255,255,255,0.7)"/><rect x="20" y="34" width="18" height="2" rx="1" fill="rgba(255,255,255,0.4)"/><rect x="20" y="39" width="22" height="2" rx="1" fill="rgba(255,255,255,0.4)"/><rect x="26" y="18" width="42" height="28" rx="4" fill="rgba(255,255,255,0.1)" stroke="rgba(255,255,255,0.3)" stroke-width="1"/><circle cx="60" cy="58" r="12" fill="rgba(255,255,255,0.15)"/><text x="55" y="63" fill="#fff" font-size="14" font-weight="700">&#9654;</text></svg>""",
    "scheduler_pro": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="sp" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#06B6D4"/><stop offset="100%" style="stop-color:#0891B2"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#sp)"/><rect x="15" y="20" width="50" height="44" rx="6" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.4)" stroke-width="1.5"/><rect x="15" y="20" width="50" height="12" rx="6" fill="rgba(255,255,255,0.25)"/><circle cx="25" cy="26" r="2" fill="#fff"/><circle cx="33" cy="26" r="2" fill="#fff"/><circle cx="41" cy="26" r="2" fill="#fff"/><rect x="22" y="38" width="8" height="8" rx="2" fill="rgba(255,255,255,0.3)"/><rect x="36" y="38" width="8" height="8" rx="2" fill="#06B6D4" opacity="0.7"/><rect x="50" y="38" width="8" height="8" rx="2" fill="rgba(255,255,255,0.3)"/><rect x="22" y="50" width="8" height="8" rx="2" fill="rgba(255,255,255,0.3)"/><rect x="36" y="50" width="8" height="8" rx="2" fill="rgba(255,255,255,0.3)"/></svg>""",
    "data_analyst": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="da" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#14B8A6"/><stop offset="100%" style="stop-color:#0D9488"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#da)"/><rect x="16" y="52" width="10" height="14" rx="2" fill="rgba(255,255,255,0.6)"/><rect x="30" y="38" width="10" height="28" rx="2" fill="rgba(255,255,255,0.5)"/><rect x="44" y="28" width="10" height="38" rx="2" fill="rgba(255,255,255,0.7)"/><rect x="58" y="18" width="10" height="48" rx="2" fill="rgba(255,255,255,0.4)"/><polyline points="21,48 35,34 49,24 63,14" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="21" cy="48" r="3" fill="#fff"/><circle cx="35" cy="34" r="3" fill="#fff"/><circle cx="49" cy="24" r="3" fill="#fff"/><circle cx="63" cy="14" r="3" fill="#fff"/></svg>""",
    "hr_helper": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="hh" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#F472B6"/><stop offset="100%" style="stop-color:#DB2777"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#hh)"/><circle cx="32" cy="28" r="10" fill="rgba(255,255,255,0.3)"/><circle cx="32" cy="24" r="5" fill="rgba(255,255,255,0.6)"/><path d="M 22 38 Q 32 45 42 38" fill="rgba(255,255,255,0.25)" stroke="none"/><circle cx="54" cy="32" r="8" fill="rgba(255,255,255,0.2)"/><circle cx="54" cy="29" r="4" fill="rgba(255,255,255,0.5)"/><path d="M 46 40 Q 54 46 62 40" fill="rgba(255,255,255,0.15)" stroke="none"/><rect x="18" y="50" width="44" height="12" rx="4" fill="rgba(255,255,255,0.15)"/><rect x="24" y="54" width="14" height="3" rx="1.5" fill="rgba(255,255,255,0.5)"/><rect x="42" y="54" width="14" height="3" rx="1.5" fill="rgba(255,255,255,0.5)"/></svg>""",
    "research_ranger": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="rr" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#A855F7"/><stop offset="100%" style="stop-color:#7C3AED"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#rr)"/><circle cx="34" cy="34" r="16" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="3"/><line x1="46" y1="46" x2="62" y2="62" stroke="rgba(255,255,255,0.7)" stroke-width="4" stroke-linecap="round"/><circle cx="34" cy="34" r="8" fill="rgba(255,255,255,0.15)"/><circle cx="34" cy="34" r="2" fill="rgba(255,255,255,0.5)"/><circle cx="60" cy="18" r="6" fill="rgba(255,255,255,0.15)"/></svg>""",
    "customer_support": """<svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="cs" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" style="stop-color:#EF4444"/><stop offset="100%" style="stop-color:#DC2626"/></linearGradient></defs><rect width="80" height="80" rx="20" fill="url(#cs)"/><circle cx="40" cy="30" r="12" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="2.5"/><circle cx="40" cy="30" r="5" fill="rgba(255,255,255,0.4)"/><path d="M 28 30 Q 22 30 22 24 Q 22 18 28 18" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="2.5" stroke-linecap="round"/><path d="M 52 30 Q 58 30 58 24 Q 58 18 52 18" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="2.5" stroke-linecap="round"/><line x1="40" y1="42" x2="40" y2="50" stroke="rgba(255,255,255,0.5)" stroke-width="2"/><rect x="20" y="54" width="40" height="12" rx="4" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/><circle cx="28" cy="60" r="2" fill="#10B981"/><rect x="34" y="58" width="18" height="3" rx="1.5" fill="rgba(255,255,255,0.5)"/></svg>""",
}


def get_avatar_icon_html(avatar_id: str, size: int = 48) -> str:
    """Get inline SVG icon for an avatar."""
    svg = AVATAR_ICONS.get(avatar_id, "")
    if not svg:
        return ""
    return f'<div style="width:{size}px;height:{size}px;display:inline-block;vertical-align:middle;">{svg}</div>'


def get_avatar_icon_base64(avatar_id: str) -> str:
    """Get base64-encoded avatar icon for use in img tags."""
    svg = AVATAR_ICONS.get(avatar_id, "")
    if not svg:
        return ""
    encoded = base64.b64encode(svg.encode()).decode()
    return f"data:image/svg+xml;base64,{encoded}"


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Master CSS â€” 2026 Premium Dark AI Theme
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

MASTER_CSS = """
<style>
/* ============================================
   DEV â€” 2026 Premium AI Dark Theme
   Glassmorphism + 3D + Fluid Animations
   ============================================ */

:root {
    --bg-primary: #050510;
    --bg-surface: #0c0c24;
    --bg-surface-light: #141438;
    --bg-glass: rgba(255, 255, 255, 0.035);
    --bg-glass-hover: rgba(255, 255, 255, 0.07);
    --color-primary: #7C3AED;
    --color-primary-light: #A78BFA;
    --color-accent: #06B6D4;
    --color-accent-light: #22D3EE;
    --color-success: #10B981;
    --color-warning: #F59E0B;
    --color-error: #EF4444;
    --color-text: #F1F5F9;
    --color-text-secondary: #94A3B8;
    --color-text-muted: #64748B;
    --border-glass: rgba(255, 255, 255, 0.06);
    --border-glow: rgba(124, 58, 237, 0.25);
    --shadow-glow: 0 0 40px rgba(124, 58, 237, 0.12);
    --shadow-card: 0 8px 32px rgba(0, 0, 0, 0.4);
    --radius-xl: 24px;
    --radius-lg: 16px;
    --radius-md: 12px;
    --radius-sm: 8px;
    --transition-smooth: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

/* Hide Streamlit defaults */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden !important;}
.stDeployButton {display: none;}
[data-testid="stToolbar"] {display: none !important;}
[data-testid="stDecoration"] {display: none !important;}
[data-testid="stSidebarNav"] {display: none !important;}
[data-testid="stSidebarNavItems"] {display: none !important;}
section[data-testid="stSidebar"] nav {display: none !important;}

.block-container {
    padding-top: 0.5rem !important;
    padding-bottom: 1rem !important;
    max-width: 1400px !important;
}

/* Main animated background */
.stApp {
    background:
        radial-gradient(ellipse at 20% 50%, rgba(124, 58, 237, 0.08) 0%, transparent 50%),
        radial-gradient(ellipse at 80% 20%, rgba(6, 182, 212, 0.06) 0%, transparent 50%),
        radial-gradient(ellipse at 50% 80%, rgba(236, 72, 153, 0.04) 0%, transparent 50%),
        linear-gradient(180deg, #050510 0%, #0a0a20 50%, #050510 100%) !important;
    background-attachment: fixed !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: rgba(10, 10, 30, 0.92) !important;
    backdrop-filter: blur(30px) saturate(150%) !important;
    -webkit-backdrop-filter: blur(30px) saturate(150%) !important;
    border-right: 1px solid rgba(124, 58, 237, 0.1) !important;
    box-shadow: 4px 0 30px rgba(0, 0, 0, 0.3) !important;
}
[data-testid="stSidebar"] .stMarkdown { color: var(--color-text) !important; }
[data-testid="stSidebar"] > div:first-child { padding-top: 0.5rem !important; }

/* Inputs */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: var(--radius-md) !important;
    color: var(--color-text) !important;
    transition: var(--transition-smooth) !important;
    font-size: 0.95rem !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--color-primary) !important;
    box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.15), 0 0 30px rgba(124, 58, 237, 0.1) !important;
    background: rgba(255, 255, 255, 0.06) !important;
}

/* Selectboxes */
.stSelectbox > div > div {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: var(--radius-md) !important;
}

/* Primary Buttons */
.stButton > button {
    background: linear-gradient(135deg, #7C3AED 0%, #6D28D9 50%, #5B21B6 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-md) !important;
    padding: 0.65rem 1.5rem !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.02em !important;
    transition: var(--transition-smooth) !important;
    box-shadow: 0 4px 20px rgba(124, 58, 237, 0.3), inset 0 1px 0 rgba(255,255,255,0.1) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(124, 58, 237, 0.5), inset 0 1px 0 rgba(255,255,255,0.15) !important;
    background: linear-gradient(135deg, #8B5CF6 0%, #7C3AED 50%, #6D28D9 100%) !important;
}
.stButton > button:active { transform: translateY(0) scale(0.98) !important; }
.stButton > button[kind="secondary"] {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    box-shadow: none !important;
    color: var(--color-text-secondary) !important;
}

/* Chat Messages */
[data-testid="stChatMessage"] {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.06) !important;
    border-radius: var(--radius-lg) !important;
    padding: 1.2rem 1.4rem !important;
    margin-bottom: 0.8rem !important;
    backdrop-filter: blur(15px) !important;
    transition: var(--transition-smooth) !important;
    animation: slideUp 0.4s ease;
}
[data-testid="stChatMessage"]:hover {
    border-color: rgba(124, 58, 237, 0.2) !important;
    box-shadow: 0 4px 30px rgba(124, 58, 237, 0.08) !important;
}

/* Chat Input */
[data-testid="stChatInput"] {
    border-color: rgba(255, 255, 255, 0.08) !important;
    background: rgba(255, 255, 255, 0.03) !important;
    border-radius: var(--radius-lg) !important;
}
[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: var(--color-text) !important;
}

/* Metrics */
[data-testid="stMetricValue"] {
    color: var(--color-primary-light) !important;
    font-weight: 700 !important;
}

/* Expanders */
.streamlit-expanderHeader {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.06) !important;
    border-radius: var(--radius-md) !important;
}

/* Dataframes */
.stDataFrame {
    border: 1px solid rgba(255, 255, 255, 0.06) !important;
    border-radius: var(--radius-md) !important;
}

/* Tabs â€” Pill Style */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
    background: rgba(255, 255, 255, 0.02) !important;
    padding: 0.3rem !important;
    border-radius: var(--radius-md) !important;
    border: 1px solid rgba(255, 255, 255, 0.04) !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-radius: var(--radius-sm) !important;
    color: var(--color-text-muted) !important;
    padding: 0.6rem 1.2rem !important;
    font-weight: 500 !important;
    transition: var(--transition-smooth) !important;
}
.stTabs [data-baseweb="tab"]:hover {
    color: var(--color-text-secondary) !important;
    background: rgba(255, 255, 255, 0.04) !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(124, 58, 237, 0.15) !important;
    color: var(--color-primary-light) !important;
    box-shadow: 0 2px 12px rgba(124, 58, 237, 0.2) !important;
}
.stTabs [data-baseweb="tab-highlight"] { background-color: transparent !important; }
.stTabs [data-baseweb="tab-border"] { display: none !important; }

/* File Uploader */
[data-testid="stFileUploader"] {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 2px dashed rgba(124, 58, 237, 0.2) !important;
    border-radius: var(--radius-lg) !important;
    padding: 1.5rem !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(124, 58, 237, 0.25); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(124, 58, 237, 0.45); }

/* Animations */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(15px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes slideUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes glowPulse {
    0%, 100% { box-shadow: 0 0 20px rgba(124, 58, 237, 0.15); }
    50% { box-shadow: 0 0 50px rgba(124, 58, 237, 0.35); }
}
@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
@keyframes float {
    0%, 100% { transform: translateY(0px); }
    33% { transform: translateY(-8px); }
    66% { transform: translateY(-4px); }
}
@keyframes shimmer {
    0% { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}
@keyframes scaleIn {
    from { opacity: 0; transform: scale(0.9); }
    to { opacity: 1; transform: scale(1); }
}
@keyframes borderGlow {
    0%, 100% { border-color: rgba(124, 58, 237, 0.2); }
    50% { border-color: rgba(124, 58, 237, 0.5); }
}
@keyframes orbit {
    from { transform: rotate(0deg) translateX(80px) rotate(0deg); }
    to { transform: rotate(360deg) translateX(80px) rotate(-360deg); }
}

/* 3D helpers */
.perspective-container { perspective: 1000px; transform-style: preserve-3d; }
.card-3d {
    transform: rotateX(2deg) rotateY(-2deg);
    transition: transform 0.5s ease;
}
.card-3d:hover { transform: rotateX(0deg) rotateY(0deg) translateZ(10px); }

/* Divider */
hr {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(90deg, transparent, rgba(124, 58, 237, 0.15), rgba(6, 182, 212, 0.15), transparent) !important;
    margin: 1.5rem 0 !important;
}

/* Code blocks */
pre {
    background: rgba(0, 0, 0, 0.5) !important;
    border: 1px solid rgba(255, 255, 255, 0.06) !important;
    border-radius: var(--radius-md) !important;
    padding: 1.2rem !important;
}
code { color: var(--color-accent-light) !important; }

/* Links */
a { color: var(--color-primary-light) !important; text-decoration: none !important; }
a:hover { color: var(--color-accent) !important; }

/* Alerts */
.stAlert {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: var(--radius-md) !important;
}

/* Download Button */
.stDownloadButton > button {
    background: rgba(16, 185, 129, 0.15) !important;
    border: 1px solid rgba(16, 185, 129, 0.3) !important;
    color: #10B981 !important;
    box-shadow: none !important;
}

/* Form Submit */
[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #7C3AED 0%, #5B21B6 100%) !important;
    font-size: 0.95rem !important;
    padding: 0.7rem 2rem !important;
}

/* Nav bar */
.dev-nav-bar {
    display: flex; align-items: center; justify-content: space-between;
    padding: 0.6rem 1.2rem;
    background: rgba(10, 10, 30, 0.8);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 0 0 16px 16px;
    margin-bottom: 1rem;
    animation: slideUp 0.5s ease;
}

/* Voice Assistant — recording pulse */
@keyframes voicePulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(124, 58, 237, 0.4); }
    50% { box-shadow: 0 0 0 12px rgba(124, 58, 237, 0); }
}
/* Style the audio-recorder component button */
iframe[title="audio_recorder_streamlit.audio_recorder"] {
    border: none !important;
    border-radius: 12px !important;
}
/* Style native audio players for TTS */
audio {
    filter: hue-rotate(260deg) saturate(1.3) brightness(0.95);
    border-radius: 10px;
}
/* Voice toggle highlight */
[data-testid="stToggle"] label span {
    font-size: 0.85rem !important;
    color: #94A3B8 !important;
}
</style>
"""


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Reusable UI Components
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def render_logo():
    """Render the DEV logo with gradient animation."""
    st.markdown("""
    <div style="text-align: center; margin: 1.5rem 0 2rem 0; animation: fadeIn 0.8s ease;">
        <div style="
            font-size: 3.8rem; font-weight: 900;
            background: linear-gradient(135deg, #7C3AED, #06B6D4, #EC4899, #7C3AED);
            background-size: 300% 300%;
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
            animation: gradientShift 4s ease infinite;
            margin-bottom: 0.3rem; letter-spacing: -0.03em;
            filter: drop-shadow(0 0 30px rgba(124, 58, 237, 0.3));
        ">&#9889; DEV</div>
        <p style="color: #94A3B8; font-size: 1.05rem; font-weight: 400; letter-spacing: 0.15em; text-transform: uppercase;">
            Enterprise AI Productivity Agent</p>
    </div>
    """, unsafe_allow_html=True)


def render_small_logo():
    """Render a compact logo for sidebar/header."""
    st.markdown("""
    <div style="text-align: center; padding: 0.6rem 0; animation: fadeIn 0.5s ease;">
        <span style="
            font-size: 1.6rem; font-weight: 900;
            background: linear-gradient(135deg, #7C3AED, #06B6D4);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
            filter: drop-shadow(0 0 8px rgba(124, 58, 237, 0.3));
        ">&#9889; DEV</span>
        <div style="font-size: 0.6rem; color: #64748B; letter-spacing: 0.15em; text-transform: uppercase; margin-top: 0.1rem;">
            AI PRODUCTIVITY</div>
    </div>
    """, unsafe_allow_html=True)


def render_glass_card(content: str, padding: str = "1.5rem", animate: bool = True):
    """Render a glassmorphism card."""
    anim = "animation: fadeIn 0.6s ease;" if animate else ""
    st.markdown(f"""
    <div style="
        background: rgba(255, 255, 255, 0.035); backdrop-filter: blur(25px) saturate(150%);
        -webkit-backdrop-filter: blur(25px) saturate(150%);
        border: 1px solid rgba(255, 255, 255, 0.06); border-radius: 16px;
        padding: {padding}; margin: 0.5rem 0;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1); {anim}
    ">{content}</div>
    """, unsafe_allow_html=True)


def render_avatar_card(avatar_id: str, avatar: dict, selected: bool = False):
    """Render a single avatar selection card as HTML."""
    border_color = avatar["color"] if selected else "rgba(255, 255, 255, 0.06)"
    glow = f"0 0 35px {avatar['color']}30" if selected else "none"
    icon_html = get_avatar_icon_html(avatar_id, size=44)

    return f"""
    <div class="perspective-container" style="animation: fadeIn 0.5s ease;">
        <div class="card-3d" style="
            background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(20px);
            border: 2px solid {border_color}; border-radius: 20px; padding: 1.5rem;
            cursor: pointer; transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: {glow}; height: 100%;
        ">
            <div style="margin-bottom: 0.8rem;">{icon_html}</div>
            <div style="font-size: 1.05rem; font-weight: 700; color: {avatar['color']}; margin-bottom: 0.3rem;">{avatar['name']}</div>
            <div style="font-size: 0.8rem; color: #94A3B8; margin-bottom: 0.8rem; line-height: 1.4;">{avatar['description'][:80]}...</div>
            <div style="display: flex; flex-wrap: wrap; gap: 0.3rem;">
                {''.join(f'<span style="background: {avatar["color"]}15; color: {avatar["color"]}; padding: 0.15rem 0.5rem; border-radius: 20px; font-size: 0.65rem; font-weight: 500; border: 1px solid {avatar["color"]}25;">{tag}</span>' for tag in avatar['best_for'][:3])}
            </div>
        </div>
    </div>
    """


def render_metric_card(label: str, value: str, icon: str = "📊", color: str = "#7C3AED"):
    """Render a styled metric card."""
    st.markdown(f"""
    <div style="
        background: rgba(255, 255, 255, 0.035); backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.06); border-radius: 20px;
        padding: 1.3rem; text-align: center; transition: all 0.4s ease; animation: fadeIn 0.5s ease;
    ">
        <div style="font-size: 1.6rem; margin-bottom: 0.4rem; filter: drop-shadow(0 0 8px {color}40);">{icon}</div>
        <div style="font-size: 1.8rem; font-weight: 800; color: {color}; margin-bottom: 0.2rem; letter-spacing: -0.02em;">{value}</div>
        <div style="font-size: 0.75rem; color: #64748B; text-transform: uppercase; letter-spacing: 0.08em; font-weight: 600;">{label}</div>
    </div>
    """, unsafe_allow_html=True)


def render_status_badge(text: str, color: str = "#10B981"):
    """Render a status badge."""
    return f'<span style="background: {color}18; color: {color}; padding: 0.2rem 0.7rem; border-radius: 20px; font-size: 0.75rem; font-weight: 600; border: 1px solid {color}30;">{text}</span>'


def render_page_header(title: str, subtitle: str = "", icon: str = ""):
    """Render a styled page header."""
    st.markdown(f"""
    <div style="margin-bottom: 1.8rem; animation: slideUp 0.5s ease;">
        <h2 style="color: #F1F5F9; font-weight: 800; font-size: 1.9rem; margin-bottom: 0.3rem; letter-spacing: -0.02em;">{icon} {title}</h2>
        <p style="color: #64748B; font-size: 0.95rem; margin: 0; font-weight: 400;">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def render_chat_header(avatar: dict):
    """Render the chat page header with avatar info."""
    from config.avatars import get_all_avatars
    avatar_id = None
    for aid, av in get_all_avatars().items():
        if av['name'] == avatar['name']:
            avatar_id = aid
            break
    icon_html = get_avatar_icon_html(avatar_id, size=52) if avatar_id else f'<span style="font-size:2.5rem">{avatar["emoji"]}</span>'

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, {avatar['color']}10, {avatar['color']}05, rgba(255,255,255,0.02));
        border: 1px solid {avatar['color']}25; border-radius: 20px;
        padding: 1.1rem 1.5rem; margin-bottom: 1rem;
        display: flex; align-items: center; gap: 1rem;
        animation: slideUp 0.4s ease; backdrop-filter: blur(10px);
    ">
        <div style="flex-shrink:0;">{icon_html}</div>
        <div style="flex: 1;">
            <div style="font-size: 1.15rem; font-weight: 700; color: {avatar['color']}; letter-spacing: -0.01em;">{avatar['name']}</div>
            <div style="font-size: 0.85rem; color: #94A3B8;">{avatar['tagline']} &middot; <span style="color: {avatar['color']}80">Specialist AI Agent</span></div>
        </div>
        <div style="background: {avatar['color']}15; border: 1px solid {avatar['color']}30; border-radius: 20px;
            padding: 0.3rem 0.8rem; font-size: 0.7rem; color: {avatar['color']}; font-weight: 600;
            text-transform: uppercase; letter-spacing: 0.05em;">Active</div>
    </div>
    """, unsafe_allow_html=True)


def render_feature_pills(features: list, color: str = "#7C3AED"):
    """Render feature tags as pills."""
    pills = " ".join(
        f'<span style="background: {color}12; color: {color}; padding: 0.2rem 0.7rem; '
        f'border-radius: 20px; font-size: 0.75rem; font-weight: 500; '
        f'border: 1px solid {color}25;">{f}</span>'
        for f in features
    )
    st.markdown(f'<div style="display: flex; flex-wrap: wrap; gap: 0.4rem; margin: 0.5rem 0;">{pills}</div>',
                unsafe_allow_html=True)


def render_empty_state(message: str, icon: str = "💬"):
    """Render a centered empty state message."""
    st.markdown(f"""
    <div style="text-align: center; padding: 4rem 1.5rem; color: #64748B; animation: fadeIn 0.8s ease;">
        <div style="font-size: 3.5rem; margin-bottom: 1rem; opacity: 0.4; animation: float 4s ease-in-out infinite;">{icon}</div>
        <p style="font-size: 1.05rem; line-height: 1.6; max-width: 500px; margin: 0 auto; color: #94A3B8;">{message}</p>
    </div>
    """, unsafe_allow_html=True)


def render_nav_header(current_page: str = ""):
    """Render a top navigation bar for context."""
    user_name = st.session_state.get("user_name", "User")
    user_initial = (user_name[0] if user_name else "U").upper()
    avatar_id = st.session_state.get("current_avatar", "")

    from config.avatars import get_avatar
    av = get_avatar(avatar_id) if avatar_id else None
    avatar_badge = ""
    if av:
        avatar_badge = f"""
        <div style="display: flex; align-items: center; gap: 0.4rem; padding: 0.3rem 0.7rem;
            background: {av['color']}12; border: 1px solid {av['color']}25; border-radius: 8px;">
            <span style="font-size: 0.85rem;">{av['emoji']}</span>
            <span style="font-size: 0.75rem; color: {av['color']}; font-weight: 600;">{av['name']}</span>
        </div>
        """

    st.markdown(f"""
    <div class="dev-nav-bar">
        <div style="display: flex; align-items: center; gap: 0.8rem;">
            <span style="font-size: 1.2rem; font-weight: 900; background: linear-gradient(135deg, #7C3AED, #06B6D4);
                -webkit-background-clip: text; -webkit-text-fill-color: transparent;">&#9889; DEV</span>
            {avatar_badge}
        </div>
        <div style="display: flex; align-items: center; gap: 0.5rem;">
            <span style="font-size: 0.8rem; color: #94A3B8; font-weight: 500;">{user_name}</span>
            <div style="width: 32px; height: 32px; border-radius: 10px;
                background: linear-gradient(135deg, #7C3AED, #06B6D4);
                display: flex; align-items: center; justify-content: center;
                font-size: 0.8rem; color: white; font-weight: 700;">{user_initial}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
