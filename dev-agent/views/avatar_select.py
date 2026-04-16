"""
DEV — Avatar Selection Page
Premium 5x2 grid with real PNG character portraits using native Streamlit image rendering.
No filters, no categories — just beautiful cards.
"""
import streamlit as st
import os
from config.avatars import get_all_avatars
from auth.auth_handler import is_admin


_THUMB_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "avatars", "thumbs")


def render_avatar_select():
    """Render the avatar selection grid — premium, visual, reliable."""

    # Page-specific CSS for premium grid card styling
    st.markdown("""
    <style>
        /* Prevent default Streamlit container styling */
        .element-container {
            margin: 0 !important;
            padding: 0 !important;
        }
        
        /* Compact layout — fit on 1 page */
        .main {
            padding: 0.3rem 0.5rem !important;
        }
        .stColumn {
            padding: 0.15rem !important;
        }

        /* Avatar card containers — premium dark glass with 3D depth */
        .avatar-card {
            background: linear-gradient(135deg, rgba(17, 17, 40, 0.85), rgba(17, 17, 40, 0.65)) !important;
            border: 2px solid rgba(167, 139, 250, 0.2) !important;
            border-radius: 32px !important;
            padding: 1rem 0.7rem !important;
            transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
            display: flex !important;
            flex-direction: column !important;
            align-items: center !important;
            text-align: center !important;
            box-shadow: 
                0 20px 60px rgba(0, 0, 0, 0.4),
                inset 0 1px 3px rgba(167, 139, 250, 0.12),
                0 0 100px rgba(124, 58, 237, 0.08) !important;
            min-height: 400px !important;
            position: relative !important;
            overflow: visible !important;
            perspective: 1000px;
            backdrop-filter: blur(30px);
            max-width: 100% !important;
            width: 100% !important;
        }
        .avatar-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 2px;
            background: linear-gradient(90deg, transparent, rgba(167, 139, 250, 0.3), transparent);
            z-index: 1;
            animation: borderGlow 3s ease-in-out infinite;
        }
        @keyframes borderGlow {
            0%, 100% { opacity: 0.4; }
            50% { opacity: 1; }
        }
        .avatar-card:hover {
            background: linear-gradient(135deg, rgba(17, 17, 40, 0.95), rgba(17, 17, 40, 0.75)) !important;
            border-color: rgba(167, 139, 250, 0.35) !important;
            box-shadow: 
                0 30px 80px rgba(124, 58, 237, 0.35),
                inset 0 1px 4px rgba(167, 139, 250, 0.2),
                0 0 150px rgba(124, 58, 237, 0.2) !important;
            transform: translateY(-12px) scale(1.02) !important;
        }
        @keyframes glowPulse {
            0%, 100% { box-shadow: 0 20px 60px rgba(0, 0, 0, 0.4), inset 0 1px 3px rgba(167, 139, 250, 0.12), 0 0 100px rgba(124, 58, 237, 0.08); }
            50% { box-shadow: 0 20px 60px rgba(0, 0, 0, 0.4), inset 0 1px 3px rgba(167, 139, 250, 0.12), 0 0 150px rgba(124, 58, 237, 0.18); }
        }
        .avatar-card {
            animation: glowPulse 5s ease-in-out infinite;
        }

        /* Streamlit column wrapper */
        [data-testid="stVerticalBlockBorderWrapper"] {
            transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
            margin: 0 !important;
            padding: 0 !important;
            max-width: 100% !important;
            width: 100% !important;
            overflow: hidden !important;
        }
        
        [data-testid="stColumn"] {
            max-width: 100% !important;
            overflow: hidden !important;
        }

        /* Avatar image containers — UNIFIED DARK BACKGROUND */
        [data-testid="stImage"] {
            border-radius: 24px !important;
            overflow: hidden !important;
            width: 160px !important;
            height: 160px !important;
            margin: 0 auto 0.9rem !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            box-shadow: 
                0 15px 50px rgba(0, 0, 0, 0.4),
                inset 0 2px 4px rgba(255, 255, 255, 0.12),
                0 0 80px rgba(124, 58, 237, 0.15);
            transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
            border: 2.5px solid rgba(167, 139, 250, 0.25) !important;
            position: relative;
            z-index: 10;
            background: linear-gradient(135deg, #0D0D28 0%, #151540 50%, #0D0D28 100%) !important;
        }
        [data-testid="stImage"]:hover {
            transform: scale(1.18) rotateY(-5deg);
            box-shadow: 
                0 25px 70px rgba(124, 58, 237, 0.4),
                inset 0 2px 6px rgba(255, 255, 255, 0.2),
                0 0 120px rgba(124, 58, 237, 0.25);
            border-color: #A78BFA;
        }
        [data-testid="stImage"] img {
            border-radius: 24px !important;
            width: 100% !important;
            height: 100% !important;
            object-fit: contain !important;
            padding: 8px !important;
            filter: contrast(1.1) brightness(1.0) saturate(1.05) !important;
            z-index: 2;
        }
        [data-testid="stImage"] picture {
            display: contents !important;
        }

        /* Professional typography */
        .avatar-name {
            font-size: 1rem !important;
            font-weight: 800 !important;
            letter-spacing: -0.015em !important;
            margin: 0.3rem 0 0.15rem 0 !important;
            line-height: 1.1 !important;
            position: relative;
            z-index: 2;
        }

        .avatar-tagline {
            font-size: 0.7rem !important;
            color: #A5A3C0 !important;
            line-height: 1.3 !important;
            margin: 0 0 0.5rem 0 !important;
            height: 1.3em !important;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
            position: relative;
            z-index: 2;
        }

        .avatar-pills {
            display: flex !important;
            flex-wrap: wrap !important;
            justify-content: flex-start !important;
            gap: 0.2rem !important;
            margin-bottom: 0.7rem !important;
            max-width: 100% !important;
            position: relative;
            z-index: 2;
        }

        .avatar-pill {
            padding: 0.15rem 0.4rem !important;
            border-radius: 14px !important;
            font-size: 0.58rem !important;
            font-weight: 700 !important;
            border: 1px solid !important;
            white-space: nowrap !important;
            max-width: 100%;
            overflow: hidden;
            text-overflow: ellipsis;
            display: inline-block;
        }

        /* Ultra-cool animated select button */
        [data-testid="stButton"] {
            width: 100% !important;
            margin-top: auto !important;
            position: relative;
            z-index: 10;
        }
        
        [data-testid="stButton"] button {
            background: linear-gradient(135deg, rgba(124, 58, 237, 0.7), rgba(106, 90, 205, 0.55)) !important;
            border: 2px solid rgba(167, 139, 250, 0.3) !important;
            box-shadow: 
                0 8px 25px rgba(124, 58, 237, 0.25),
                inset 0 1px 2px rgba(255, 255, 255, 0.15),
                0 0 40px rgba(124, 58, 237, 0.1) !important;
            font-weight: 700 !important;
            position: relative;
            overflow: visible !important;
            transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            font-size: 0.8rem !important;
        }
        
        [data-testid="stButton"] button::before {
            content: '';
            position: absolute;
            top: -2px;
            left: -2px;
            right: -2px;
            bottom: -2px;
            background: linear-gradient(45deg, #7C3AED, #06B6D4, #EC4899, #7C3AED);
            background-size: 300% 300%;
            border-radius: 16px;
            opacity: 0;
            z-index: -1;
            animation: gradientShift 3s ease infinite;
            transition: opacity 0.3s ease;
        }
        
        [data-testid="stButton"] button:hover::before {
            opacity: 0.3;
        }
        
        [data-testid="stButton"] button:hover {
            transform: translateY(-4px) scale(1.05);
            box-shadow: 
                0 15px 50px rgba(124, 58, 237, 0.5),
                inset 0 1px 3px rgba(255, 255, 255, 0.2),
                0 0 80px rgba(124, 58, 237, 0.3) !important;
            background: linear-gradient(135deg, rgba(124, 58, 237, 0.85), rgba(106, 90, 205, 0.75)) !important;
            border-color: rgba(167, 139, 250, 0.6) !important;
        }
        
        [data-testid="stButton"] button:active {
            transform: translateY(-2px) scale(0.98);
        }
        
        [data-testid="stButton"] button:disabled {
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.5), rgba(16, 185, 129, 0.35)) !important;
            box-shadow: 
                0 8px 25px rgba(16, 185, 129, 0.2),
                inset 0 1px 2px rgba(255, 255, 255, 0.1),
                0 0 40px rgba(16, 185, 129, 0.08) !important;
            border-color: rgba(16, 185, 129, 0.4) !important;
            color: #E2E0F0 !important;
            text-decoration: none;
        }
        
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Animation keyframes */
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        @keyframes slideUp {
            from { 
                opacity: 0;
                transform: translateY(20px);
            }
            to { 
                opacity: 1;
                transform: translateY(0);
            }
        }
    </style>
    """, unsafe_allow_html=True)

    # Ultra-premium header with gradient animation
    st.markdown("""
    <div style="text-align: center; margin: 1rem 0 0.5rem 0; animation: slideUp 0.7s ease;">
        <div style="
            font-size: 2.2rem; font-weight: 900;
            background: linear-gradient(135deg, #7C3AED, #06B6D4, #EC4899);
            background-size: 200% 200%;
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: gradientShift 4s ease infinite;
            letter-spacing: -0.03em; margin-bottom: 0.2rem;
        ">⚡ Select Your AI Specialist</div>
        <p style="color: #A5A3C0; font-size: 0.9rem; margin: 0; letter-spacing: 0.05em;">
            10 domain-expert agents | Enterprise-grade AI
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Build grid using native Streamlit components
    all_avatars = list(get_all_avatars().items())
    current_avatar = st.session_state.get("current_avatar")

    # Row 1: avatars 0-4 — clean alignment
    row1 = st.columns(5, gap="large")
    for idx, (avatar_id, avatar) in enumerate(all_avatars[:5]):
        with row1[idx]:
            is_active = current_avatar == avatar_id
            color = avatar["color"]

            # Active badge at top
            if is_active:
                st.markdown(f"""
                <div style="text-align:center; margin-bottom:0.5rem; animation: fadeIn 0.3s ease;">
                    <span style="background:{color}; color:white; padding:0.15rem 0.7rem;
                    border-radius:14px; font-size:0.62rem; font-weight:700;
                    letter-spacing:0.08em; text-transform:uppercase; display:inline-block;">✓ Active</span>
                </div>
                """, unsafe_allow_html=True)

            # Avatar image
            thumb_path = os.path.join(_THUMB_DIR, f"{avatar_id}.jpg")
            if os.path.exists(thumb_path):
                st.image(thumb_path, width=160)
            else:
                # Fallback gradient emoji
                st.markdown(f"""
                <div style="width:140px;height:140px;border-radius:20px;margin:0 auto 1rem;
                    background:linear-gradient(135deg,{color},{color}80);
                    display:flex;align-items:center;justify-content:center;font-size:4rem;
                    box-shadow: 0 8px 32px rgba(0,0,0,0.35), inset 0 1px 2px rgba(255,255,255,0.08);
                    border: 2.5px solid rgba(167,139,250,0.18);">
                    {avatar['emoji']}
                </div>
                """, unsafe_allow_html=True)

            # Avatar name — avatar colored
            st.markdown(f"""
            <div class="avatar-name" style="color:{color};">{avatar['name']}</div>
            """, unsafe_allow_html=True)

            # Tagline — compact
            tagline_text = avatar['tagline'][:50]
            st.markdown(f"""
            <div class="avatar-tagline">{tagline_text}</div>
            """, unsafe_allow_html=True)

            # Pills — specialty tags with consistent styling
            pills_html = "".join(
                f'<span class="avatar-pill" style="background:{color}14;color:{color};border-color:{color}26;">{tag}</span>'
                for tag in avatar.get("best_for", [])[:2]  # Limit to 2 tags to prevent wrapping
            )
            st.markdown(f"""
            <div class="avatar-pills">{pills_html}</div>
            """, unsafe_allow_html=True)

            # Selection button — always clickable for easy switching
            if st.button(
                "🔄 Switch" if is_active else "Enter Chat",
                key=f"sel_r1_{avatar_id}",
                use_container_width=True,
                disabled=False
            ):
                # Fast state update without full rerun
                st.session_state["current_avatar"] = avatar_id
                st.session_state["messages"] = []
                st.session_state["current_page"] = "chat"
                st.rerun()

    # Minimal spacer
    st.markdown("<div style='height: 0.4rem;'></div>", unsafe_allow_html=True)

    # Row 2: avatars 5-9 — clean alignment
    row2 = st.columns(5, gap="large")
    for idx, (avatar_id, avatar) in enumerate(all_avatars[5:10]):
        with row2[idx]:
            is_active = current_avatar == avatar_id
            color = avatar["color"]

            # Active badge at top
            if is_active:
                st.markdown(f"""
                <div style="text-align:center; margin-bottom:0.5rem; animation: fadeIn 0.3s ease;">
                    <span style="background:{color}; color:white; padding:0.15rem 0.7rem;
                    border-radius:14px; font-size:0.62rem; font-weight:700;
                    letter-spacing:0.08em; text-transform:uppercase; display:inline-block;">✓ Active</span>
                </div>
                """, unsafe_allow_html=True)

            # Avatar image
            thumb_path = os.path.join(_THUMB_DIR, f"{avatar_id}.jpg")
            if os.path.exists(thumb_path):
                st.image(thumb_path, width=160)
            else:
                # Fallback gradient emoji
                st.markdown(f"""
                <div style="width:140px;height:140px;border-radius:20px;margin:0 auto 1rem;
                    background:linear-gradient(135deg,{color},{color}80);
                    display:flex;align-items:center;justify-content:center;font-size:4rem;
                    box-shadow: 0 8px 32px rgba(0,0,0,0.35), inset 0 1px 2px rgba(255,255,255,0.08);
                    border: 2.5px solid rgba(167,139,250,0.18);">
                    {avatar['emoji']}
                </div>
                """, unsafe_allow_html=True)

            # Avatar name — avatar colored
            st.markdown(f"""
            <div class="avatar-name" style="color:{color};">{avatar['name']}</div>
            """, unsafe_allow_html=True)

            # Tagline — proper truncation
            tagline_text = avatar['tagline'][:50]
            st.markdown(f"""
            <div class="avatar-tagline">{tagline_text}</div>
            """, unsafe_allow_html=True)

            # Pills — specialty tags with consistent styling
            pills_html = "".join(
                f'<span class="avatar-pill" style="background:{color}14;color:{color};border-color:{color}26;">{tag}</span>'
                for tag in avatar.get("best_for", [])[:2]  # Limit to 2 tags to prevent wrapping
            )
            st.markdown(f"""
            <div class="avatar-pills">{pills_html}</div>
            """, unsafe_allow_html=True)

            # Selection button — always clickable for easy switching
            if st.button(
                "🔄 Switch" if is_active else "Enter Chat",
                key=f"sel_r2_{avatar_id}",
                use_container_width=True,
                disabled=False
            ):
                # Fast state update without full rerun
                st.session_state["current_avatar"] = avatar_id
                st.session_state["messages"] = []
                st.session_state["current_page"] = "chat"
                st.rerun()

    # Bottom Navigation
    st.markdown("""
    <hr style="border: none; height: 1px;
        background: linear-gradient(90deg, transparent, rgba(124,58,237,0.12), transparent);
        margin: 1rem 0;">
    """, unsafe_allow_html=True)

    if is_admin():
        c1, c2, c3 = st.columns(3, gap="small")
        with c1:
            if st.button("Admin Dashboard", use_container_width=True, key="nav_admin"):
                st.session_state["current_page"] = "admin"
                st.rerun()
        with c2:
            if st.button("Settings", use_container_width=True, key="nav_settings"):
                st.session_state["current_page"] = "settings"
                st.rerun()
        with c3:
            if st.button("Sign Out", use_container_width=True, key="nav_logout"):
                from auth.auth_handler import logout
                logout()
                st.session_state["current_page"] = "landing"
                st.rerun()
    else:
        c1, c2 = st.columns(2, gap="small")
        with c1:
            if st.button("⚙️ Settings", use_container_width=True, key="nav_settings_user"):
                st.session_state["current_page"] = "settings"
                st.rerun()
        with c2:
            if st.button("🚪 Sign Out", use_container_width=True, key="nav_logout_user"):
                from auth.auth_handler import logout
                logout()
                st.session_state["current_page"] = "landing"
                st.rerun()
