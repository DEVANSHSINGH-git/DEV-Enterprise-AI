"""
DEV — Settings Page
User settings, connected accounts, service dashboard, and app configuration.
"""
import streamlit as st
from utils.ui_helpers import render_page_header, render_glass_card, render_small_logo, render_nav_header
from config.settings import (
    GROQ_API_KEY, GEMINI_API_KEY, OPENAI_API_KEY, ANTHROPIC_API_KEY,
    TAVILY_API_KEY, SUPABASE_URL, has_any_llm_key, APP_VERSION,
)
from auth.auth_handler import get_current_user


def render_settings_page():
    """Render the settings page."""
    with st.sidebar:
        render_small_logo()
        st.markdown("---")
        if st.button("🤖 Avatars", use_container_width=True, key="settings_avatars"):
            st.session_state["current_page"] = "avatar_select"
            st.rerun()
        if st.session_state.get("current_avatar"):
            if st.button("💬 Chat", use_container_width=True, key="settings_chat"):
                st.session_state["current_page"] = "chat"
                st.rerun()
        from auth.auth_handler import is_admin
        if is_admin():
            if st.button("Admin Dashboard", use_container_width=True, key="settings_admin"):
                st.session_state["current_page"] = "admin"
                st.rerun()
        if st.button("🚪 Logout", use_container_width=True, key="settings_logout"):
            from auth.auth_handler import logout
            logout()
            st.session_state["current_page"] = "landing"
            st.rerun()

    render_page_header("Settings", "Configure your DEV experience", "⚙️")

    user = get_current_user()

    tab_profile, tab_services, tab_google, tab_about = st.tabs([
        "👤 Profile", "🔌 Service Dashboard", "🔐 Google Connect", "ℹ️ About"
    ])

    with tab_profile:
        render_glass_card(f"""
        <div style="display: flex; align-items: center; gap: 1rem;">
            <div style="
                width: 60px; height: 60px;
                background: linear-gradient(135deg, #7C3AED, #06B6D4);
                border-radius: 50%;
                display: flex; align-items: center; justify-content: center;
                font-size: 1.5rem; color: white; font-weight: 700;
            ">{(user.get('name') or 'U')[0].upper()}</div>
            <div>
                <div style="font-size: 1.1rem; font-weight: 700; color: #1E293B;">{user.get('name', 'User')}</div>
                <div style="font-size: 0.85rem; color: #64748B;">{user.get('email', 'Not set')}</div>
                <div style="font-size: 0.75rem; color: #7C3AED; text-transform: uppercase; font-weight: 600;">{user.get('role', 'user')}</div>
            </div>
        </div>
        """)

        st.markdown("<div style='margin-top: 1rem;'></div>", unsafe_allow_html=True)

        # Session stats
        st.markdown("### 📊 Session Statistics")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Messages", len(st.session_state.get("messages", [])))
        with col2:
            st.metric("Session Tokens", st.session_state.get("session_tokens_count", 0))
        with col3:
            st.metric("Avatar", st.session_state.get("current_avatar", "None"))

    with tab_services:
        st.markdown("### 🔌 Service Dashboard")
        st.markdown("<p style='color: #64748B; font-size: 0.85rem;'>All external services and their connection status. Keys are read from <code>.env</code>.</p>",
                    unsafe_allow_html=True)

        from integrations.service_manager import get_all_service_status, get_connection_summary

        summary = get_connection_summary()
        scol1, scol2, scol3 = st.columns(3)
        with scol1:
            st.metric("Total Services", summary["total"])
        with scol2:
            st.metric("Connected", summary["connected"])
        with scol3:
            st.metric("Coverage", f"{summary['percentage']}%")

        st.markdown("---")

        services = get_all_service_status()
        categories = {}
        for sid, svc in services.items():
            cat = svc["category"]
            if cat not in categories:
                categories[cat] = []
            categories[cat].append((sid, svc))

        for cat_name, cat_services in categories.items():
            st.markdown(f"**{cat_name}**")
            for sid, svc in cat_services:
                is_ok = svc["configured"]
                color = "#10B981" if is_ok else "#6b7280"
                status_icon = "✅" if is_ok else "⚪"

                st.markdown(f"""
                <div style="
                    background: rgba(17, 17, 40, 0.7);
                    border: 1px solid {'rgba(16, 185, 129, 0.2)' if is_ok else 'rgba(167,139,250,0.1)'};
                    border-radius: 10px;
                    padding: 0.7rem 1rem;
                    margin-bottom: 0.4rem;
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.15);
                ">
                    <div>
                        <span style="font-size: 1rem;">{svc['icon']}</span>
                        <span style="color: #E2E0F0; font-weight: 600; font-size: 0.9rem; margin-left: 0.4rem;">{svc['name']}</span>
                        {f'<span style="color: #EF4444; font-size: 0.7rem; margin-left: 0.3rem;">REQUIRED</span>' if svc.get('required') and not is_ok else ''}
                    </div>
                    <div style="text-align: right;">
                        <span style="color: {color}; font-size: 0.8rem;">{status_icon} {svc['status']}</span>
                        {f'<br><a href="{svc["help_url"]}" target="_blank" style="color: #7C3AED; font-size: 0.7rem; text-decoration: none;">{svc["help_text"]} →</a>' if not is_ok else ''}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            st.markdown("")

        if not has_any_llm_key():
            st.markdown("---")
            st.error("⚠️ No LLM API keys found! Add at least one key to `.env` to enable chat.")
            st.code("GROQ_API_KEY=your-groq-key-here", language="bash")

    with tab_google:
        st.markdown("### 🔐 Google Account Connection")
        st.markdown("<p style='color: #64748B; font-size: 0.85rem;'>Connect your Google account to enable Gmail sending, Calendar events, and Google Meet links.</p>",
                    unsafe_allow_html=True)

        from integrations.google_oauth import (
            is_google_oauth_configured, is_google_connected,
            get_google_auth_url, get_connected_google_email,
            disconnect_google, handle_oauth_callback,
        )

        if is_google_connected():
            email = get_connected_google_email()
            user_info = st.session_state.get("google_user", {})
            render_glass_card(f"""
            <div style="display: flex; align-items: center; gap: 1rem;">
                <div style="
                    width: 50px; height: 50px;
                    background: linear-gradient(135deg, #4285F4, #34A853);
                    border-radius: 50%;
                    display: flex; align-items: center; justify-content: center;
                    font-size: 1.2rem; color: white;
                ">G</div>
                <div>
                    <div style="color: #10B981; font-weight: 700;">✅ Connected</div>
                    <div style="color: #1E293B; font-size: 0.9rem;">{user_info.get('name', email)}</div>
                    <div style="color: #64748B; font-size: 0.8rem;">{email}</div>
                </div>
            </div>
            """)

            st.markdown("")
            st.markdown("**Enabled features:**")
            st.markdown("- 📧 Gmail: Send emails & create drafts from Mail Maven")
            st.markdown("- 📅 Calendar: Create events & check conflicts from Scheduler Pro")
            st.markdown("- 🎥 Google Meet: Auto-generate meeting links")

            if st.button("🔓 Disconnect Google Account", type="secondary"):
                disconnect_google()
                st.rerun()

        elif is_google_oauth_configured():
            st.info("Google OAuth is configured. Click below to connect your account.")

            # Handle callback if code is in URL params
            params = st.query_params
            auth_code = params.get("code")
            if auth_code:
                with st.spinner("Completing Google sign-in..."):
                    result = handle_oauth_callback(auth_code)
                    if result["success"]:
                        st.success(f"Connected as {result['email']}!")
                        st.query_params.clear()
                        st.rerun()
                    else:
                        st.error(result.get("message", "OAuth failed"))

            auth_url = get_google_auth_url()
            if auth_url:
                st.markdown(f"""
                <a href="{auth_url}" target="_self" style="
                    display: inline-block;
                    background: linear-gradient(135deg, #4285F4, #1a73e8);
                    color: white;
                    padding: 0.7rem 2rem;
                    border-radius: 8px;
                    text-decoration: none;
                    font-weight: 600;
                    font-size: 0.95rem;
                    margin-top: 1rem;
                ">
                    🔐 Sign in with Google
                </a>
                """, unsafe_allow_html=True)
        else:
            st.warning("Google OAuth is not configured.")
            st.markdown("""
            **To enable Google integrations:**
            1. Go to [Google Cloud Console](https://console.cloud.google.com/apis/credentials)
            2. Create an OAuth 2.0 Client ID
            3. Add redirect URI: `http://localhost:8501`
            4. Copy Client ID and Secret to your `.env` file:
            """)
            st.code("""GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret""", language="bash")

    with tab_about:
        st.markdown(f"""
        ### ⚡ DEV — Enterprise AI Productivity Agent

        **Version:** {APP_VERSION}

        DEV is an enterprise AI plugin that provides role-based AI avatars for every team
        in an organization. Built with data privacy, compliance, and multi-LLM routing.

        ---

        **Tech Stack:**
        - 🐍 Python + Streamlit
        - 🧠 LiteLLM (Multi-model routing)
        - 🗄️ Supabase (PostgreSQL + Auth)
        - 🔒 Org-controlled API keys
        - 📊 Plotly (Analytics)

        **Models:**
        - Groq (Llama 3.1 70B, 8B, Mixtral) — FREE
        - Google Gemini (2.0 Flash, 1.5 Flash) — FREE
        - OpenAI GPT-4o Mini — Paid
        - Anthropic Claude — Paid

        ---

        Built as a College Major Project 2026
        """)
