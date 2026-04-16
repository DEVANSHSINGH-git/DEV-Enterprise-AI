"""
DEV - Landing / Login Page
Premium 2026 AI-themed login experience with animated backgrounds and glass cards.
Enterprise-grade authentication and authorization interface.
"""
import streamlit as st
from utils.ui_helpers import render_glass_card, get_avatar_image_html
from auth.auth_handler import login_user, register_user, init_auth_state
from integrations.google_oauth import is_google_oauth_configured, get_google_auth_url, handle_oauth_callback


# Animated background is now handled by MASTER_CSS on .stApp
# No complex HTML needed — the CSS deep-space gradient and animations handle it.


def render_landing_page():
    """Render the premium landing/login page."""
    init_auth_state()

    # Handle Google OAuth callback (code arrives via query params)
    query_params = st.query_params
    auth_code = query_params.get("code")
    if auth_code and not st.session_state.get("_google_auth_processed"):
        st.session_state["_google_auth_processed"] = True
        result = handle_oauth_callback(auth_code)
        if result.get("success"):
            g_email = result.get("email", "")
            g_name = result.get("name", "Google User")
            # Auto-login: try existing account or register
            if not login_user(g_email, "google_oauth_sso"):
                register_user(g_email, "google_oauth_sso", g_name)
                login_user(g_email, "google_oauth_sso")
            st.session_state["current_page"] = "avatar_select"
            st.query_params.clear()
            st.rerun()
        else:
            st.query_params.clear()
            st.toast("Google sign-in failed. Please try again.", icon="⚠️")

    # Center content
    col_left, col_center, col_right = st.columns([1.2, 2, 1.2])

    with col_center:
        # === HERO SECTION ===
        st.markdown("""
        <div style="text-align: center; margin-top: 2.5rem; animation: fadeIn 1s ease;">
            <!-- Logo with neon glow -->
            <div style="
                font-size: 5rem; font-weight: 900;
                background: linear-gradient(135deg, #7C3AED, #06B6D4, #EC4899, #7C3AED);
                background-size: 300% 300%;
                -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                background-clip: text;
                animation: gradientShift 4s ease infinite, neonPulse 3s ease-in-out infinite;
                margin-bottom: 0.5rem; letter-spacing: -0.05em;
            ">&#9889; DEV</div>
            <h2 style="
                color: #A5A3C0; font-size: 1.4rem; font-weight: 700;
                margin-bottom: 0.3rem; letter-spacing: 0.02em;
            ">Enterprise AI Productivity Agent</h2>
            <p style="color: #706E8A; font-size: 0.9rem; letter-spacing: 0.05em; margin-bottom: 1.8rem;
                animation: textGlow 4s ease-in-out infinite;">
                Intelligent Automation &bull; Role-Based AI Avatars &bull; Enterprise-Grade Security
            </p>
        </div>
        """, unsafe_allow_html=True)

        # === CAPABILITY SHOWCASE ===
        st.markdown("""
        <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.8rem; margin-bottom: 2rem; animation: slideUp 0.8s ease 0.2s both;">
            <div style="background: rgba(124, 58, 237, 0.08); border: 1px solid rgba(124, 58, 237, 0.15);
                border-radius: 18px; padding: 1.1rem; text-align: center; transition: all 0.4s ease;
                backdrop-filter: blur(20px); position: relative; overflow: hidden;"
                onmouseover="this.style.transform='translateY(-4px)'; this.style.boxShadow='0 12px 32px rgba(124,58,237,0.15)'"
                onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='none'">
                <div style="position:absolute;top:0;left:0;right:0;height:2px;
                    background:linear-gradient(90deg,transparent,#7C3AED,transparent);opacity:0.6;"></div>
                <div style="font-size: 2.2rem; margin-bottom: 0.4rem; animation: float 6s ease-in-out infinite;">&#129302;</div>
                <div style="color: #E2E0F0; font-size: 0.82rem; font-weight: 700; margin-bottom: 0.15rem;">10 Specialist Avatars</div>
                <div style="color: #706E8A; font-size: 0.7rem;">Domain-expert AI agents</div>
            </div>
            <div style="background: rgba(6, 182, 212, 0.08); border: 1px solid rgba(6, 182, 212, 0.15);
                border-radius: 18px; padding: 1.1rem; text-align: center; transition: all 0.4s ease;
                backdrop-filter: blur(20px); position: relative; overflow: hidden;"
                onmouseover="this.style.transform='translateY(-4px)'; this.style.boxShadow='0 12px 32px rgba(6,182,212,0.15)'"
                onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='none'">
                <div style="position:absolute;top:0;left:0;right:0;height:2px;
                    background:linear-gradient(90deg,transparent,#06B6D4,transparent);opacity:0.6;"></div>
                <div style="font-size: 2.2rem; margin-bottom: 0.4rem; animation: float 7s ease-in-out 1s infinite;">&#129504;</div>
                <div style="color: #E2E0F0; font-size: 0.82rem; font-weight: 700; margin-bottom: 0.15rem;">Multi-LLM Engine</div>
                <div style="color: #706E8A; font-size: 0.7rem;">Best model per task</div>
            </div>
            <div style="background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.15);
                border-radius: 18px; padding: 1.1rem; text-align: center; transition: all 0.4s ease;
                backdrop-filter: blur(20px); position: relative; overflow: hidden;"
                onmouseover="this.style.transform='translateY(-4px)'; this.style.boxShadow='0 12px 32px rgba(16,185,129,0.15)'"
                onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='none'">
                <div style="position:absolute;top:0;left:0;right:0;height:2px;
                    background:linear-gradient(90deg,transparent,#10B981,transparent);opacity:0.6;"></div>
                <div style="font-size: 2.2rem; margin-bottom: 0.4rem; animation: float 8s ease-in-out 2s infinite;">&#128274;</div>
                <div style="color: #E2E0F0; font-size: 0.82rem; font-weight: 700; margin-bottom: 0.15rem;">Enterprise Security</div>
                <div style="color: #706E8A; font-size: 0.7rem;">Org-controlled data</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # === LOGIN CARD ===
        st.markdown("""
        <div style="
            background: rgba(17, 17, 40, 0.7); backdrop-filter: blur(30px) saturate(150%);
            border: 1px solid rgba(167, 139, 250, 0.12); border-radius: 24px;
            padding: 0.3rem; animation: scaleIn 0.6s ease 0.3s both;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3), 0 0 50px rgba(124, 58, 237, 0.06);
            position: relative; overflow: hidden;
        ">
        """, unsafe_allow_html=True)

        tab_login, tab_register, tab_demo = st.tabs([
            "🔐  Sign In", "✨  Create Account", "⚡  Demo Access"
        ])

        with tab_login:
            st.markdown("""
            <div style="text-align: center; margin: 0.5rem 0 0.8rem 0;">
                <p style="color: #A5A3C0; font-size: 0.88rem;">Welcome back - sign in to your workspace</p>
            </div>
            """, unsafe_allow_html=True)

            with st.form("login_form", clear_on_submit=False):
                email = st.text_input(
                    "Corporate Email",
                    placeholder="you@company.com",
                    key="login_email",
                )
                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password",
                    key="login_pass",
                )
                submitted = st.form_submit_button(
                    "🔓  Sign In to DEV", use_container_width=True
                )

                if submitted:
                    if email and password:
                        if login_user(email, password):
                            st.session_state["current_page"] = "avatar_select"
                            st.rerun()
                        else:
                            st.error("Invalid credentials - please verify your email and password")
                    else:
                        st.warning("Please provide both email and password")

            # Google Sign-In (outside form)
            if is_google_oauth_configured():
                st.markdown("""
                <div style="display: flex; align-items: center; gap: 0.8rem; margin: 0.8rem 0;">
                    <div style="flex: 1; height: 1px; background: rgba(124,58,237,0.1);"></div>
                    <span style="color: #706E8A; font-size: 0.75rem; font-weight: 500;">OR</span>
                    <div style="flex: 1; height: 1px; background: rgba(167,139,250,0.12);"></div>
                </div>
                """, unsafe_allow_html=True)
                google_url = get_google_auth_url()
                if google_url:
                    st.markdown(f"""
                    <a href="{google_url}" target="_self" style="
                        display: flex; align-items: center; justify-content: center; gap: 0.5rem;
                        width: 100%; padding: 0.7rem 1.5rem;
                        background: rgba(17,17,40,0.5);
                        border: 1px solid rgba(167,139,250,0.1);
                        border-radius: 12px; color: #E2E0F0 !important;
                        font-weight: 600; font-size: 0.9rem;
                        text-decoration: none !important;
                        transition: all 0.3s ease; cursor: pointer;
                    " onmouseover="this.style.background='rgba(17,17,40,0.7)'" onmouseout="this.style.background='rgba(17,17,40,0.5)'">
                        <svg width="18" height="18" viewBox="0 0 24 24"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92a5.06 5.06 0 0 1-2.2 3.32v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.1z"/><path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/><path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/><path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/></svg>
                        Sign in with Google
                    </a>
                    """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div style="text-align: center; margin-top: 0.6rem;">
                    <span style="color: #706E8A; font-size: 0.7rem;">
                        Google SSO available when GOOGLE_CLIENT_ID is configured
                    </span>
                </div>
                """, unsafe_allow_html=True)

        with tab_register:
            st.markdown("""
            <div style="text-align: center; margin: 0.5rem 0 0.8rem 0;">
                <p style="color: #A5A3C0; font-size: 0.88rem;">Join your team on DEV - create your account</p>
            </div>
            """, unsafe_allow_html=True)

            with st.form("register_form", clear_on_submit=False):
                reg_name = st.text_input(
                    "Full Name", placeholder="e.g. Arun Sharma", key="reg_name"
                )
                reg_email = st.text_input(
                    "Corporate Email", placeholder="you@company.com", key="reg_email"
                )
                reg_pass = st.text_input(
                    "Create Password",
                    type="password",
                    placeholder="Minimum 6 characters",
                    key="reg_pass",
                )
                reg_submit = st.form_submit_button(
                    "✨  Create Account", use_container_width=True
                )

                if reg_submit:
                    if reg_name and reg_email and reg_pass:
                        if len(reg_pass) < 6:
                            st.error("Password must be at least 6 characters")
                        elif register_user(reg_email, reg_pass, reg_name):
                            st.session_state["current_page"] = "avatar_select"
                            st.rerun()
                        else:
                            st.error("This email is already registered")
                    else:
                        st.warning("All fields are required")

        with tab_demo:
            st.markdown("""
            <div style="text-align: center; margin: 0.5rem 0 1rem 0;">
                <p style="color: #A5A3C0; font-size: 0.88rem;">Experience DEV instantly with a pre-configured demo account</p>
            </div>
            """, unsafe_allow_html=True)

            demo_accounts = {
                "🛡️  Admin Dashboard Access": ("admin@dev.ai", "admin123", "Full admin privileges with analytics"),
                "💻  Developer Workspace": ("dev@dev.ai", "dev123", "Code Writer & Data Analyst focus"),
                "👥  HR Operations Suite": ("hr@dev.ai", "hr123", "HR Helper & Mail Maven focus"),
            }

            for label, (email, pwd, desc) in demo_accounts.items():
                st.markdown(f"""
                <div style="
                    background: rgba(124,58,237,0.06);
                    border: 1px solid rgba(124,58,237,0.12);
                    border-radius: 12px; padding: 0.5rem 0.8rem; margin-bottom: 0.4rem;
                ">
                    <div style="font-size: 0.7rem; color: #A5A3C0;">{desc}</div>
                </div>
                """, unsafe_allow_html=True)
                if st.button(label, key=f"demo_{email}", use_container_width=True):
                    login_user(email, pwd)
                    st.session_state["current_page"] = "avatar_select"
                    st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

        # === FOOTER ===
        st.markdown("""
        <div style="text-align: center; margin-top: 2.5rem; padding: 1rem 0; animation: fadeIn 1s ease 0.5s both;">
            <div style="display: flex; justify-content: center; gap: 2rem; margin-bottom: 0.8rem;">
                <div style="color: #706E8A; font-size: 0.72rem; display: flex; align-items: center; gap: 0.3rem;">
                    <span style="color: #10B981;">&#x2713;</span> SOC 2 Compliant Architecture
                </div>
                <div style="color: #706E8A; font-size: 0.72rem; display: flex; align-items: center; gap: 0.3rem;">
                    <span style="color: #10B981;">&#x2713;</span> PII Auto-Masking
                </div>
                <div style="color: #706E8A; font-size: 0.72rem; display: flex; align-items: center; gap: 0.3rem;">
                    <span style="color: #10B981;">&#x2713;</span> Zero Data Retention
                </div>
            </div>
            <p style="color: #706E8A; font-size: 0.7rem; letter-spacing: 0.05em;">
                DEV v1.0 &bull; Enterprise AI Productivity Platform &bull; College Major Project 2026
            </p>
        </div>
        """, unsafe_allow_html=True)
