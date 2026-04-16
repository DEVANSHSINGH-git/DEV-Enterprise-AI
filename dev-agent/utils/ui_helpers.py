"""
DEV â€” UI Helpers & CSS Engine
Premium 2026 AI-grade DARK theme â€” Jarvis-inspired, cinematic glassmorphism, neon glows.
"""
import streamlit as st
import base64
import os
import io

# â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”
# Static asset helpers
# â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”

_STATIC_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "avatars")
_THUMB_DIR = os.path.join(_STATIC_DIR, "thumbs")
_THUMB_CACHE: dict[str, str] = {}


def _ensure_thumb(avatar_id: str, size: int = 220) -> str:
    """Create a JPEG thumbnail if it doesn't exist, return its path."""
    os.makedirs(_THUMB_DIR, exist_ok=True)
    thumb_path = os.path.join(_THUMB_DIR, f"{avatar_id}.jpg")
    if not os.path.exists(thumb_path):
        src = os.path.join(_STATIC_DIR, f"{avatar_id}.png")
        if not os.path.exists(src):
            return ""
        from PIL import Image
        img = Image.open(src)
        img.thumbnail((size, size), Image.LANCZOS)
        if img.mode in ("RGBA", "P"):
            bg = Image.new("RGB", img.size, (255, 255, 255))
            bg.paste(img, mask=img.split()[3] if img.mode == "RGBA" else None)
            img = bg
        img.save(thumb_path, "JPEG", quality=85, optimize=True)
    return thumb_path


def get_avatar_image_base64(avatar_id: str) -> str:
    """Return base64-encoded JPEG thumbnail for an avatar image (~30-60KB)."""
    if avatar_id in _THUMB_CACHE:
        return _THUMB_CACHE[avatar_id]
    thumb = _ensure_thumb(avatar_id)
    if thumb and os.path.exists(thumb):
        with open(thumb, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        _THUMB_CACHE[avatar_id] = b64
        return b64
    return ""


def get_avatar_image_html(avatar_id: str, size: int = 80) -> str:
    """Get HTML img tag for an avatar image, base64 encoded."""
    b64 = get_avatar_image_base64(avatar_id)
    if b64:
        return f'<img src="data:image/jpeg;base64,{b64}" width="{size}" height="{size}" style="border-radius:50%; object-fit:cover; box-shadow:0 4px 16px rgba(124,58,237,0.12);" />'
    return f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:linear-gradient(135deg,#7C3AED,#06B6D4);display:flex;align-items:center;justify-content:center;font-size:{size//2}px;">&#129302;</div>'


def inject_custom_css():
    """Inject the complete custom CSS theme into Streamlit."""
    st.markdown(MASTER_CSS, unsafe_allow_html=True)


# â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”
# Avatar SVG Icons (small sidebar icons)
# â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”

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


# â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”
# Master CSS â€” 2026 Premium DARK AI Theme
# Jarvis-inspired, neon accents, deep space aesthetic
# â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”

MASTER_CSS = """
<style>
/* ============================================
   DEV â€” 2026 Ultra-Premium DARK AI Theme
   Deep space, neon glows, holographic accents,
   Jarvis-inspired glassmorphism
   ============================================ */

:root {
    --bg-primary: #0A0A1A;
    --bg-surface: #111128;
    --bg-surface-light: #1A1A3E;
    --bg-glass: rgba(17, 17, 40, 0.75);
    --bg-glass-hover: rgba(26, 26, 62, 0.85);
    --color-primary: #A78BFA;
    --color-primary-light: #C4B5FD;
    --color-primary-dark: #7C3AED;
    --color-accent: #06B6D4;
    --color-accent-light: #22D3EE;
    --color-magenta: #EC4899;
    --color-success: #10B981;
    --color-warning: #F59E0B;
    --color-error: #EF4444;
    --color-text: #E2E0F0;
    --color-text-secondary: #A5A3C0;
    --color-text-muted: #706E8A;
    --border-glass: rgba(167, 139, 250, 0.12);
    --border-glow: rgba(167, 139, 250, 0.3);
    --shadow-soft: 0 4px 24px rgba(0, 0, 0, 0.3);
    --shadow-card: 0 8px 32px rgba(0, 0, 0, 0.4);
    --shadow-glow: 0 0 50px rgba(124, 58, 237, 0.15);
    --shadow-neon: 0 0 30px rgba(167, 139, 250, 0.2), 0 0 60px rgba(6, 182, 212, 0.1);
    --radius-xl: 24px;
    --radius-lg: 16px;
    --radius-md: 12px;
    --radius-sm: 8px;
    --transition-smooth: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    --transition-bounce: all 0.5s cubic-bezier(0.34, 1.56, 0.64, 1);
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

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   DEEP SPACE BACKGROUND
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.stApp {
    background:
        radial-gradient(ellipse 800px 500px at 15% 20%, rgba(124, 58, 237, 0.08) 0%, transparent 70%),
        radial-gradient(ellipse 600px 600px at 85% 15%, rgba(6, 182, 212, 0.06) 0%, transparent 70%),
        radial-gradient(ellipse 500px 400px at 50% 85%, rgba(236, 72, 153, 0.05) 0%, transparent 70%),
        radial-gradient(ellipse 400px 400px at 70% 55%, rgba(245, 158, 11, 0.03) 0%, transparent 70%),
        linear-gradient(175deg, #0A0A1A 0%, #0D0D28 25%, #0A0A1A 50%, #0B1120 75%, #0A0A1A 100%) !important;
    background-attachment: fixed !important;
    min-height: 100vh;
    color: var(--color-text) !important;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   FROSTED GLASS SIDEBAR â€” Dark
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,
        rgba(17, 17, 40, 0.95) 0%,
        rgba(13, 13, 35, 0.92) 50%,
        rgba(11, 17, 32, 0.95) 100%
    ) !important;
    backdrop-filter: blur(40px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(40px) saturate(180%) !important;
    border-right: 1px solid rgba(167, 139, 250, 0.1) !important;
    box-shadow: 4px 0 40px rgba(0, 0, 0, 0.4) !important;
}
[data-testid="stSidebar"] .stMarkdown { color: var(--color-text) !important; }
[data-testid="stSidebar"] > div:first-child { padding-top: 0.5rem !important; }

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   PREMIUM INPUTS â€” Neon Glow Borders
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: rgba(17, 17, 40, 0.8) !important;
    border: 1.5px solid rgba(167, 139, 250, 0.15) !important;
    border-radius: var(--radius-md) !important;
    color: var(--color-text) !important;
    transition: var(--transition-smooth) !important;
    font-size: 0.95rem !important;
    backdrop-filter: blur(10px) !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--color-primary) !important;
    box-shadow: 0 0 0 3px rgba(167, 139, 250, 0.15), 0 0 30px rgba(167, 139, 250, 0.1) !important;
    background: rgba(26, 26, 62, 0.9) !important;
}
.stTextInput > div > div > input::placeholder,
.stTextArea > div > div > textarea::placeholder {
    color: var(--color-text-muted) !important;
}

/* Selectboxes */
.stSelectbox > div > div {
    background: rgba(17, 17, 40, 0.8) !important;
    border: 1.5px solid rgba(167, 139, 250, 0.12) !important;
    border-radius: var(--radius-md) !important;
    color: var(--color-text) !important;
    backdrop-filter: blur(10px) !important;
}
.stSelectbox > div > div > div { color: var(--color-text) !important; }

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   NEON GRADIENT BUTTONS
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.stButton > button {
    background: linear-gradient(135deg, #7C3AED 0%, #6D28D9 30%, #5B21B6 60%, #4C1D95 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius-md) !important;
    padding: 0.65rem 1.5rem !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.02em !important;
    transition: var(--transition-bounce) !important;
    box-shadow: 0 4px 20px rgba(124, 58, 237, 0.4), 0 0 40px rgba(124, 58, 237, 0.15),
                inset 0 1px 0 rgba(255,255,255,0.15) !important;
    position: relative;
    overflow: hidden;
}
.stButton > button::before {
    content: '';
    position: absolute;
    top: 0; left: -100%; width: 100%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.12), transparent);
    transition: left 0.5s ease;
}
.stButton > button:hover::before { left: 100%; }
.stButton > button:hover {
    transform: translateY(-3px) scale(1.01) !important;
    box-shadow: 0 8px 32px rgba(124, 58, 237, 0.5), 0 0 60px rgba(167, 139, 250, 0.2),
                inset 0 1px 0 rgba(255,255,255,0.2) !important;
}
.stButton > button:active { transform: translateY(0) scale(0.98) !important; }
.stButton > button[kind="secondary"] {
    background: rgba(17, 17, 40, 0.7) !important;
    border: 1.5px solid rgba(167, 139, 250, 0.2) !important;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.3) !important;
    color: var(--color-text-secondary) !important;
    backdrop-filter: blur(10px) !important;
}
.stButton > button[kind="secondary"]:hover {
    background: rgba(26, 26, 62, 0.8) !important;
    border-color: rgba(167, 139, 250, 0.4) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 20px rgba(124, 58, 237, 0.15) !important;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   CHAT MESSAGES â€” Dark Glass with Neon Edge
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
[data-testid="stChatMessage"] {
    background: rgba(17, 17, 40, 0.7) !important;
    backdrop-filter: blur(20px) saturate(150%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(150%) !important;
    border: 1px solid rgba(167, 139, 250, 0.08) !important;
    border-radius: var(--radius-lg) !important;
    padding: 1.2rem 1.4rem !important;
    margin-bottom: 0.8rem !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3), 0 0 40px rgba(124, 58, 237, 0.04) !important;
    transition: var(--transition-smooth) !important;
    animation: slideUp 0.4s ease;
    color: var(--color-text) !important;
}
[data-testid="stChatMessage"]:hover {
    border-color: rgba(167, 139, 250, 0.2) !important;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4), 0 0 50px rgba(124, 58, 237, 0.08) !important;
    transform: translateY(-1px);
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] div {
    color: var(--color-text) !important;
}

/* Chat Input â€” floating dark glass bar */
[data-testid="stChatInput"] {
    border-color: rgba(167, 139, 250, 0.12) !important;
    background: rgba(17, 17, 40, 0.85) !important;
    border-radius: var(--radius-lg) !important;
    box-shadow: 0 -8px 32px rgba(0, 0, 0, 0.3) !important;
    backdrop-filter: blur(20px) !important;
}
[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: var(--color-text) !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: rgba(167, 139, 250, 0.3) !important;
    box-shadow: 0 -8px 40px rgba(124, 58, 237, 0.12), 0 0 0 2px rgba(167, 139, 250, 0.1) !important;
}

/* Metrics â€” neon gradient */
[data-testid="stMetricValue"] {
    background: linear-gradient(135deg, var(--color-primary), var(--color-accent));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-weight: 800 !important;
}

/* Expanders â€” dark glass */
.streamlit-expanderHeader {
    background: rgba(17, 17, 40, 0.6) !important;
    border: 1px solid rgba(167, 139, 250, 0.1) !important;
    border-radius: var(--radius-md) !important;
    color: var(--color-text) !important;
    backdrop-filter: blur(10px) !important;
}

/* Dataframes  */
.stDataFrame {
    border: 1px solid rgba(167, 139, 250, 0.1) !important;
    border-radius: var(--radius-md) !important;
}

/* Tabs â€” Dark Pill Style */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
    background: rgba(17, 17, 40, 0.6) !important;
    padding: 0.35rem !important;
    border-radius: var(--radius-md) !important;
    border: 1px solid rgba(167, 139, 250, 0.08) !important;
    backdrop-filter: blur(10px) !important;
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
    background: rgba(167, 139, 250, 0.06) !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(124, 58, 237, 0.2) !important;
    color: var(--color-primary-light) !important;
    box-shadow: 0 4px 16px rgba(124, 58, 237, 0.2), 0 0 30px rgba(124, 58, 237, 0.08) !important;
    font-weight: 600 !important;
}
.stTabs [data-baseweb="tab-highlight"] { background-color: transparent !important; }
.stTabs [data-baseweb="tab-border"] { display: none !important; }

/* File Uploader â€” dark dashed border */
[data-testid="stFileUploader"] {
    background: rgba(17, 17, 40, 0.5) !important;
    border: 2px dashed rgba(167, 139, 250, 0.2) !important;
    border-radius: var(--radius-lg) !important;
    padding: 1.5rem !important;
    transition: var(--transition-smooth) !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: rgba(167, 139, 250, 0.4) !important;
    background: rgba(17, 17, 40, 0.7) !important;
}

/* Premium Scrollbar â€” dark neon */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: rgba(10, 10, 26, 0.5); }
::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, rgba(167, 139, 250, 0.3), rgba(6, 182, 212, 0.25));
    border-radius: 3px;
}
::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(180deg, rgba(167, 139, 250, 0.5), rgba(6, 182, 212, 0.4));
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   CINEMATIC ANIMATIONS
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes slideUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes glowPulse {
    0%, 100% { box-shadow: 0 0 20px rgba(167, 139, 250, 0.15); }
    50% { box-shadow: 0 0 50px rgba(167, 139, 250, 0.35), 0 0 80px rgba(6, 182, 212, 0.15); }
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
    from { opacity: 0; transform: scale(0.92); }
    to { opacity: 1; transform: scale(1); }
}
@keyframes borderGlow {
    0%, 100% { border-color: rgba(167, 139, 250, 0.15); }
    50% { border-color: rgba(167, 139, 250, 0.4); }
}
@keyframes orbit {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}
@keyframes pulse-ring {
    0% { transform: scale(0.9); opacity: 1; }
    100% { transform: scale(1.5); opacity: 0; }
}
@keyframes voice-wave {
    0%, 100% { height: 8px; }
    50% { height: 28px; }
}
@keyframes neonPulse {
    0%, 100% { filter: drop-shadow(0 0 8px rgba(167, 139, 250, 0.4)); }
    50% { filter: drop-shadow(0 0 20px rgba(167, 139, 250, 0.7)) drop-shadow(0 0 40px rgba(6, 182, 212, 0.3)); }
}
@keyframes textGlow {
    0%, 100% { text-shadow: 0 0 10px rgba(167, 139, 250, 0.2); }
    50% { text-shadow: 0 0 25px rgba(167, 139, 250, 0.5), 0 0 50px rgba(6, 182, 212, 0.2); }
}
@keyframes scanLine {
    0% { top: -100%; }
    100% { top: 200%; }
}

/* 3D helpers */
.perspective-container { perspective: 1000px; transform-style: preserve-3d; }
.card-3d {
    transform: rotateX(1deg) rotateY(-1deg);
    transition: transform 0.5s ease;
}
.card-3d:hover { transform: rotateX(0deg) rotateY(0deg) translateZ(8px); }

/* Divider â€” neon gradient */
hr {
    border: none !important;
    height: 1px !important;
    background: linear-gradient(90deg, transparent, rgba(167, 139, 250, 0.2), rgba(6, 182, 212, 0.2), rgba(236, 72, 153, 0.15), transparent) !important;
    margin: 1.5rem 0 !important;
    box-shadow: 0 0 10px rgba(167, 139, 250, 0.08);
}

/* Code blocks â€” deep glass */
pre {
    background: linear-gradient(135deg, #0D0D28, #151540) !important;
    border: 1px solid rgba(167, 139, 250, 0.15) !important;
    border-radius: var(--radius-md) !important;
    padding: 1.2rem !important;
    color: #C4B5FD !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3), inset 0 1px 0 rgba(167, 139, 250, 0.05) !important;
}
code { color: #A78BFA !important; }
pre code { color: #C4B5FD !important; }

/* Links â€” neon underline */
a {
    color: var(--color-primary) !important;
    text-decoration: none !important;
    background: linear-gradient(90deg, var(--color-primary), var(--color-accent));
    background-size: 0% 2px;
    background-position: 0 100%;
    background-repeat: no-repeat;
    transition: background-size 0.3s ease !important;
}
a:hover {
    background-size: 100% 2px;
    color: var(--color-accent) !important;
}

/* Alerts â€” dark glass */
.stAlert, [data-testid="stAlert"] {
    background: rgba(17, 17, 40, 0.7) !important;
    border: 1px solid rgba(167, 139, 250, 0.1) !important;
    border-radius: var(--radius-md) !important;
    backdrop-filter: blur(10px) !important;
    color: var(--color-text) !important;
}

/* Download Button â€” success gradient */
.stDownloadButton > button {
    background: linear-gradient(135deg, rgba(16, 185, 129, 0.15), rgba(6, 182, 212, 0.12)) !important;
    border: 1.5px solid rgba(16, 185, 129, 0.3) !important;
    color: #34D399 !important;
    box-shadow: 0 2px 12px rgba(16, 185, 129, 0.12) !important;
}

/* Form Submit â€” neon purple */
[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, #7C3AED, #6D28D9, #5B21B6) !important;
    font-size: 0.95rem !important;
    padding: 0.7rem 2rem !important;
    box-shadow: 0 4px 24px rgba(124, 58, 237, 0.4) !important;
}

/* Nav bar â€” frosted dark */
.dev-nav-bar {
    display: flex; align-items: center; justify-content: space-between;
    padding: 0.6rem 1.2rem;
    background: rgba(17, 17, 40, 0.8);
    backdrop-filter: blur(30px) saturate(180%);
    border-bottom: 1px solid rgba(167, 139, 250, 0.08);
    border-radius: 0 0 16px 16px;
    margin-bottom: 1rem;
    animation: slideUp 0.5s ease;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
}

/* Voice / Audio */
@keyframes voicePulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(167, 139, 250, 0.5); }
    50% { box-shadow: 0 0 0 16px rgba(167, 139, 250, 0); }
}
iframe[title="audio_recorder_streamlit.audio_recorder"] { border: none !important; border-radius: 12px !important; }
audio { filter: hue-rotate(260deg) saturate(1.2) brightness(0.9); border-radius: 10px; }
[data-testid="stToggle"] label span { font-size: 0.85rem !important; color: #A5A3C0 !important; }

/* Toast â€” dark glass */
[data-testid="stToast"] {
    background: rgba(17, 17, 40, 0.92) !important;
    border: 1px solid rgba(167, 139, 250, 0.15) !important;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4) !important;
    color: var(--color-text) !important;
    backdrop-filter: blur(20px) !important;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   WIDGET OVERRIDES â€” Dark Theme
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */

/* Multiselect */
.stMultiSelect > div > div {
    background: rgba(17, 17, 40, 0.8) !important;
    border: 1.5px solid rgba(167, 139, 250, 0.12) !important;
    border-radius: var(--radius-md) !important;
    color: var(--color-text) !important;
}
.stMultiSelect [data-baseweb="tag"] {
    background: rgba(124, 58, 237, 0.2) !important;
    border: 1px solid rgba(167, 139, 250, 0.3) !important;
    border-radius: 8px !important;
    color: var(--color-primary-light) !important;
}

/* Radio / Checkbox / Slider */
.stRadio > div, .stRadio label { color: var(--color-text) !important; }
.stRadio [data-baseweb="radio"] span { color: var(--color-text) !important; }
.stCheckbox label, .stCheckbox label span { color: var(--color-text) !important; }
.stSlider > div > div { color: var(--color-text) !important; }
.stSlider [data-baseweb="slider"] div { color: var(--color-text) !important; }

/* Number / Date / Time Input */
.stNumberInput > div > div > input,
.stDateInput > div > div > input,
.stTimeInput > div > div > input {
    background: rgba(17, 17, 40, 0.8) !important;
    border: 1.5px solid rgba(167, 139, 250, 0.12) !important;
    border-radius: var(--radius-md) !important;
    color: var(--color-text) !important;
}

/* Widget labels */
.stTextInput label, .stTextArea label, .stSelectbox label,
.stMultiSelect label, .stNumberInput label, .stDateInput label,
.stTimeInput label, .stSlider label, .stFileUploader label,
.stColorPicker label, .stToggle label {
    color: var(--color-text) !important;
    font-weight: 500 !important;
}

/* Dropdown menus â€” dark */
[data-baseweb="popover"] {
    background: rgba(17, 17, 40, 0.96) !important;
    border: 1px solid rgba(167, 139, 250, 0.15) !important;
    border-radius: var(--radius-md) !important;
    box-shadow: 0 12px 48px rgba(0, 0, 0, 0.5) !important;
    backdrop-filter: blur(20px) !important;
}
[data-baseweb="popover"] li { color: var(--color-text) !important; }
[data-baseweb="popover"] li:hover {
    background: rgba(124, 58, 237, 0.12) !important;
}
[data-baseweb="menu"] { background: rgba(17, 17, 40, 0.96) !important; }
[data-baseweb="menu"] li { color: var(--color-text) !important; }

/* Progress bar â€” neon animated */
.stProgress > div > div {
    background: rgba(167, 139, 250, 0.08) !important;
    border-radius: 8px !important;
}
.stProgress > div > div > div {
    background: linear-gradient(90deg, var(--color-primary-dark), var(--color-accent), var(--color-magenta), var(--color-primary-dark)) !important;
    background-size: 300% 100%;
    animation: gradientShift 3s ease infinite;
    border-radius: 8px !important;
}

/* Spinner */
.stSpinner > div { color: var(--color-text-secondary) !important; }
.stSpinner svg { color: var(--color-primary) !important; }

/* Markdown text */
[data-testid="stMarkdownContainer"] { color: var(--color-text) !important; }
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4,
[data-testid="stMarkdownContainer"] h5 { color: #E2E0F0 !important; }
[data-testid="stMarkdownContainer"] p { color: #D0CEE8 !important; }

/* Column / Image */
[data-testid="column"] { background: transparent !important; }
[data-testid="stImage"] { border-radius: var(--radius-md) !important; overflow: hidden; }

/* Sidebar toggle */
[data-testid="collapsedControl"] {
    background: rgba(17, 17, 40, 0.85) !important;
    border: 1px solid rgba(167, 139, 250, 0.1) !important;
    border-radius: 10px !important;
    color: var(--color-text) !important;
    backdrop-filter: blur(10px) !important;
}
[data-testid="collapsedControl"]:hover {
    background: rgba(26, 26, 62, 0.9) !important;
    box-shadow: 0 4px 16px rgba(124, 58, 237, 0.15) !important;
}

/* Running status */
[data-testid="stStatusWidget"] {
    background: rgba(17, 17, 40, 0.9) !important;
    border: 1px solid rgba(167, 139, 250, 0.1) !important;
    border-radius: var(--radius-md) !important;
    color: var(--color-text) !important;
}

/* Tooltip */
[data-baseweb="tooltip"] {
    background: linear-gradient(135deg, #1A1A3E, #252550) !important;
    color: white !important;
    border-radius: 8px !important;
    font-size: 0.8rem !important;
    box-shadow: 0 4px 16px rgba(0,0,0,0.4) !important;
}

/* Modal / Dialog */
[data-testid="stModal"] > div {
    background: rgba(17, 17, 40, 0.96) !important;
    border: 1px solid rgba(167, 139, 250, 0.15) !important;
    border-radius: var(--radius-xl) !important;
    backdrop-filter: blur(30px) !important;
    box-shadow: 0 24px 64px rgba(0, 0, 0, 0.5) !important;
    color: var(--color-text) !important;
}

/* Forms */
[data-testid="stForm"] {
    background: transparent !important;
    border: 1px solid rgba(167, 139, 250, 0.08) !important;
    border-radius: var(--radius-lg) !important;
    padding: 1rem !important;
}

/* Table / Dataframe */
.stDataFrame thead th {
    background: rgba(124, 58, 237, 0.1) !important;
    color: var(--color-text) !important;
    font-weight: 600 !important;
}
.stDataFrame tbody td { color: var(--color-text) !important; }

/* Plotly */
.stPlotlyChart { border-radius: var(--radius-lg) !important; overflow: hidden; }

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    background: linear-gradient(90deg, transparent, rgba(167, 139, 250, 0.2), rgba(6, 182, 212, 0.15), transparent) !important;
}

/* Captions, Gap, Text color */
.stCaption { color: var(--color-text-muted) !important; }
[data-testid="stHorizontalBlock"] { gap: 0.8rem; }
p, span, div, label, td, th, li { color: inherit; }
body { color: var(--color-text); }
</style>
"""


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Reusable UI Components (dark theme)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def render_logo():
    """Render the DEV logo with neon gradient animation."""
    st.markdown("""
    <div style="text-align: center; margin: 1.5rem 0 2rem 0; animation: fadeIn 0.8s ease;">
        <div style="
            font-size: 4rem; font-weight: 900;
            background: linear-gradient(135deg, #A78BFA, #06B6D4, #EC4899, #A78BFA);
            background-size: 300% 300%;
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: gradientShift 4s ease infinite, neonPulse 3s ease-in-out infinite;
            margin-bottom: 0.3rem; letter-spacing: -0.04em;
        ">&#9889; DEV</div>
        <p style="color: #A5A3C0; font-size: 1rem; font-weight: 500; letter-spacing: 0.18em; text-transform: uppercase;
            animation: textGlow 4s ease-in-out infinite;">
            Enterprise AI Productivity Agent</p>
    </div>
    """, unsafe_allow_html=True)


def render_small_logo():
    """Render a compact logo for sidebar/header."""
    st.markdown("""
    <div style="text-align: center; padding: 0.6rem 0; animation: fadeIn 0.5s ease;">
        <span style="
            font-size: 1.6rem; font-weight: 900;
            background: linear-gradient(135deg, #A78BFA, #06B6D4, #EC4899);
            background-size: 200% 200%;
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: gradientShift 4s ease infinite;
        ">&#9889; DEV</span>
        <div style="font-size: 0.6rem; color: #706E8A; letter-spacing: 0.15em; text-transform: uppercase; margin-top: 0.1rem;">
            AI PRODUCTIVITY</div>
    </div>
    """, unsafe_allow_html=True)


def render_glass_card(content: str, padding: str = "1.5rem", animate: bool = True):
    """Render a premium dark glassmorphism card."""
    anim = "animation: fadeIn 0.6s ease;" if animate else ""
    st.markdown(f"""
    <div style="
        background: rgba(17, 17, 40, 0.7); backdrop-filter: blur(30px) saturate(180%);
        -webkit-backdrop-filter: blur(30px) saturate(180%);
        border: 1px solid rgba(167, 139, 250, 0.1); border-radius: 20px;
        padding: {padding}; margin: 0.5rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3), 0 0 40px rgba(124, 58, 237, 0.04);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1); {anim}
        color: #E2E0F0;
    " onmouseover="this.style.boxShadow='0 12px 40px rgba(0,0,0,0.4), 0 0 50px rgba(124,58,237,0.08)'"
       onmouseout="this.style.boxShadow='0 8px 32px rgba(0,0,0,0.3), 0 0 40px rgba(124,58,237,0.04)'"
    >{content}</div>
    """, unsafe_allow_html=True)


def render_avatar_card(avatar_id: str, avatar: dict, selected: bool = False):
    """Render a single avatar selection card as HTML."""
    border_color = avatar["color"] if selected else "rgba(167, 139, 250, 0.1)"
    glow = f"0 0 30px {avatar['color']}30" if selected else "0 4px 24px rgba(0,0,0,0.3)"
    icon_html = get_avatar_icon_html(avatar_id, size=44)

    return f"""
    <div class="perspective-container" style="animation: fadeIn 0.5s ease;">
        <div class="card-3d" style="
            background: rgba(17, 17, 40, 0.75); border: 2px solid {border_color}; border-radius: 20px; padding: 1.5rem;
            cursor: pointer; transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: {glow}; height: 100%; backdrop-filter: blur(20px);
        ">
            <div style="margin-bottom: 0.8rem;">{icon_html}</div>
            <div style="font-size: 1.05rem; font-weight: 700; color: {avatar['color']}; margin-bottom: 0.3rem;">{avatar['name']}</div>
            <div style="font-size: 0.8rem; color: #A5A3C0; margin-bottom: 0.8rem; line-height: 1.4;">{avatar['description'][:80]}...</div>
            <div style="display: flex; flex-wrap: wrap; gap: 0.3rem;">
                {''.join(f'<span style="background: {avatar["color"]}15; color: {avatar["color"]}; padding: 0.15rem 0.5rem; border-radius: 20px; font-size: 0.65rem; font-weight: 500; border: 1px solid {avatar["color"]}25;">{tag}</span>' for tag in avatar['best_for'][:3])}
            </div>
        </div>
    </div>
    """


def render_metric_card(label: str, value: str, icon: str = "📊", color: str = "#A78BFA"):
    """Render a premium metric card with neon accent."""
    st.markdown(f"""
    <div style="
        background: rgba(17, 17, 40, 0.7); backdrop-filter: blur(20px) saturate(150%);
        border: 1px solid {color}20; border-radius: 20px;
        padding: 1.3rem; text-align: center; transition: all 0.4s ease; animation: fadeIn 0.5s ease;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3), 0 0 30px {color}08;
        position: relative; overflow: hidden;
    " onmouseover="this.style.transform='translateY(-4px)'; this.style.boxShadow='0 8px 32px rgba(0,0,0,0.4), 0 0 50px {color}15'"
       onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='0 4px 20px rgba(0,0,0,0.3), 0 0 30px {color}08'">
        <div style="position:absolute;top:0;left:0;right:0;height:3px;
            background:linear-gradient(90deg,transparent,{color},{color}80,transparent);opacity:0.6;"></div>
        <div style="font-size: 1.6rem; margin-bottom: 0.4rem; animation: float 5s ease-in-out infinite;">{icon}</div>
        <div style="font-size: 1.8rem; font-weight: 800; background: linear-gradient(135deg, {color}, {color}CC);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
            margin-bottom: 0.2rem; letter-spacing: -0.02em;">{value}</div>
        <div style="font-size: 0.72rem; color: #706E8A; text-transform: uppercase; letter-spacing: 0.08em; font-weight: 600;">{label}</div>
    </div>
    """, unsafe_allow_html=True)


def render_status_badge(text: str, color: str = "#10B981"):
    """Render a status badge."""
    return f'<span style="background: {color}15; color: {color}; padding: 0.2rem 0.7rem; border-radius: 20px; font-size: 0.75rem; font-weight: 600; border: 1px solid {color}25;">{text}</span>'


def render_page_header(title: str, subtitle: str = "", icon: str = ""):
    """Render a premium page header with gradient text."""
    st.markdown(f"""
    <div style="margin-bottom: 1.8rem; animation: slideUp 0.5s ease;">
        <h2 style="font-weight: 800; font-size: 1.9rem; margin-bottom: 0.3rem; letter-spacing: -0.02em;
            background: linear-gradient(135deg, #E2E0F0, #A78BFA); -webkit-background-clip: text;
            -webkit-text-fill-color: transparent; background-clip: text;">{icon} {title}</h2>
        <p style="color: #706E8A; font-size: 0.95rem; margin: 0; font-weight: 400;">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def render_chat_header(avatar: dict):
    """Render the chat page header with LARGE avatar image + info — premium 3D glass style."""
    from config.avatars import get_all_avatars
    avatar_id = None
    for aid, av in get_all_avatars().items():
        if av['name'] == avatar['name']:
            avatar_id = aid
            break

    avatar_img_html = get_avatar_image_html(avatar_id, size=160) if avatar_id else f'<div style="width:160px;height:160px;border-radius:50%;background:linear-gradient(135deg,{avatar["color"]},#06B6D4);display:flex;align-items:center;justify-content:center;font-size:5rem;animation:float 5s ease-in-out infinite;">{avatar["emoji"]}</div>'
    
    # Build skills tags with actual skill names
    skills_html = ""
    for skill in avatar.get('best_for', [])[:5]:
        skills_html += f'<span style="background:{avatar["color"]}12;border:1px solid {avatar["color"]}20;color:{avatar["color"]};padding:0.3rem 0.8rem;border-radius:16px;font-size:0.75rem;font-weight:600;text-transform:uppercase;letter-spacing:0.04em;transition:all 0.3s ease;margin-right:0.4rem;display:inline-block;" onmouseover="this.style.background=\'{avatar["color"]}20\';this.style.borderColor=\'{avatar["color"]}30\';this.style.transform=\'translateY(-2px)\';" onmouseout="this.style.background=\'{avatar["color"]}12\';this.style.borderColor=\'{avatar["color"]}20\';this.style.transform=\'translateY(0)\';">{skill}</span>'

    header_html = f"""
    <div style="background:linear-gradient(135deg,rgba(17,17,40,0.85),{avatar['color']}12,rgba(17,17,40,0.75));backdrop-filter:blur(30px) saturate(180%);border:1.5px solid {avatar['color']}25;border-radius:28px;padding:2rem;margin-bottom:1.5rem;animation:slideUp 0.5s ease,glowPulse 5s ease-in-out infinite;box-shadow:0 20px 60px rgba(0,0,0,0.4),inset 0 1px 3px rgba(255,255,255,0.08),0 0 100px {avatar['color']}15;position:relative;overflow:hidden;">
        <div style="position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,{avatar['color']},{avatar['color']}80,transparent);opacity:0.6;"></div>
        <div style="position:relative;z-index:1;">
            <div style="display:flex;align-items:center;gap:2rem;flex-wrap:wrap;justify-content:center;">
                <div style="display:flex;flex-direction:column;align-items:center;gap:0.8rem;perspective:1000px;">
                    <div style="position:relative;width:160px;height:160px;border-radius:28px;border:2.5px solid {avatar['color']}25;box-shadow:0 20px 60px rgba(0,0,0,0.4),inset 0 1px 3px rgba(255,255,255,0.1),0 0 80px {avatar['color']}20;overflow:hidden;transform:rotateX(5deg) rotateY(-2deg);transition:transform 0.6s cubic-bezier(0.4,0,0.2,1);animation:slideUp 0.6s ease,neonPulse 4s ease-in-out infinite;background:linear-gradient(135deg,{avatar['color']}15,transparent);" onmouseover="this.style.transform='rotateX(0deg) rotateY(0deg) translateZ(8px)';this.style.boxShadow='0 30px 80px rgba(0,0,0,0.5),inset 0 1px 3px rgba(255,255,255,0.15),0 0 120px {avatar['color']}30';" onmouseout="this.style.transform='rotateX(5deg) rotateY(-2deg)';this.style.boxShadow='0 20px 60px rgba(0,0,0,0.4),inset 0 1px 3px rgba(255,255,255,0.1),0 0 80px {avatar['color']}20';">
                        <div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;">{avatar_img_html}</div>
                    </div>
                    <div style="background:linear-gradient(135deg,{avatar['color']}20,{avatar['color']}10);border:1px solid {avatar['color']}30;border-radius:20px;padding:0.4rem 1rem;font-size:0.7rem;color:{avatar['color']};font-weight:700;text-transform:uppercase;letter-spacing:0.08em;animation:glowPulse 3s ease-in-out infinite;display:flex;align-items:center;gap:0.35rem;">
                        <span style="width:6px;height:6px;background:{avatar['color']};border-radius:50%;animation:pulse 2s ease-in-out infinite;"></span>
                        Online &amp; Ready
                    </div>
                </div>
                <div style="flex:1;min-width:280px;text-align:left;">
                    <div style="font-size:1.6rem;font-weight:900;background:linear-gradient(135deg,{avatar['color']},{avatar['color']}CC);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;letter-spacing:-0.02em;margin-bottom:0.3rem;animation:slideUp 0.6s ease 0.1s both;">{avatar['emoji']} {avatar['name']}</div>
                    <div style="font-size:0.95rem;color:#A5A3C0;line-height:1.5;margin-bottom:1rem;animation:slideUp 0.6s ease 0.2s both;">{avatar['tagline']}</div>
                    <div style="display:flex;flex-wrap:wrap;gap:0.5rem;animation:slideUp 0.6s ease 0.3s both;">{skills_html}</div>
                    <div style="height:1px;background:linear-gradient(90deg,transparent,{avatar['color']}20,transparent);margin:1.2rem 0;"></div>
                    <div style="font-size:0.85rem;color:#D0CEE8;line-height:1.6;display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
                        <div>
                            <div style="color:#706E8A;font-size:0.7rem;text-transform:uppercase;letter-spacing:0.06em;font-weight:600;margin-bottom:0.2rem;">Status</div>
                            <div style="color:#10B981;font-weight:600;">✓ Specialist Ready</div>
                        </div>
                        <div>
                            <div style="color:#706E8A;font-size:0.7rem;text-transform:uppercase;letter-spacing:0.06em;font-weight:600;margin-bottom:0.2rem;">Expertise Level</div>
                            <div style="color:#F59E0B;font-weight:600;">⚡ Enterprise Grade</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """
    st.markdown(header_html, unsafe_allow_html=True)


def render_feature_pills(features: list, color: str = "#A78BFA"):
    """Render feature tags as pills."""
    pills = " ".join(
        f'<span style="background: {color}15; color: {color}; padding: 0.2rem 0.7rem; '
        f'border-radius: 20px; font-size: 0.75rem; font-weight: 500; '
        f'border: 1px solid {color}20;">{f}</span>'
        for f in features
    )
    st.markdown(f'<div style="display: flex; flex-wrap: wrap; gap: 0.4rem; margin: 0.5rem 0;">{pills}</div>',
                unsafe_allow_html=True)


def render_empty_state(message: str, icon: str = "💬"):
    """Render a premium centered empty state."""
    st.markdown(f"""
    <div style="text-align: center; padding: 4rem 1.5rem; animation: fadeIn 0.8s ease;">
        <div style="font-size: 3.5rem; margin-bottom: 1rem; animation: float 4s ease-in-out infinite, neonPulse 4s ease-in-out infinite;">{icon}</div>
        <p style="font-size: 1.05rem; line-height: 1.6; max-width: 500px; margin: 0 auto; color: #A5A3C0;">{message}</p>
        <div style="margin-top: 1.5rem; width: 120px; height: 3px; margin-left: auto; margin-right: auto;
            background: linear-gradient(90deg, #7C3AED, #06B6D4, #EC4899);
            background-size: 200% 100%; animation: gradientShift 3s ease infinite;
            border-radius: 4px; opacity: 0.5;"></div>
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
            background: {av['color']}15; border: 1px solid {av['color']}20; border-radius: 8px;">
            <span style="font-size: 0.85rem;">{av['emoji']}</span>
            <span style="font-size: 0.75rem; color: {av['color']}; font-weight: 600;">{av['name']}</span>
        </div>
        """

    st.markdown(f"""
    <div class="dev-nav-bar">
        <div style="display: flex; align-items: center; gap: 0.8rem;">
            <span style="font-size: 1.2rem; font-weight: 900; background: linear-gradient(135deg, #A78BFA, #06B6D4);
                -webkit-background-clip: text; -webkit-text-fill-color: transparent;">&#9889; DEV</span>
            {avatar_badge}
        </div>
        <div style="display: flex; align-items: center; gap: 0.5rem;">
            <span style="font-size: 0.8rem; color: #A5A3C0; font-weight: 500;">{user_name}</span>
            <div style="width: 32px; height: 32px; border-radius: 10px;
                background: linear-gradient(135deg, #7C3AED, #06B6D4);
                display: flex; align-items: center; justify-content: center;
                font-size: 0.8rem; color: white; font-weight: 700;">{user_initial}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
