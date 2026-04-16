"""
⚡ DEV - Enterprise AI Productivity Agent
Main Application Entry Point

Run with: streamlit run app.py
"""
import streamlit as st

# Initialize auth state early (before page config)
from auth.auth_handler import init_auth_state, is_authenticated
init_auth_state()

# Initialize page state
if "current_page" not in st.session_state:
    st.session_state["current_page"] = "landing"
if "session_tokens_count" not in st.session_state:
    st.session_state["session_tokens_count"] = 0

# Determine sidebar visibility BEFORE set_page_config
_sidebar_state = "collapsed" if (
    not is_authenticated() or st.session_state.get("current_page") == "landing"
) else "expanded"

# Must be FIRST and ONLY Streamlit command
st.set_page_config(
    page_title="DEV - AI Productivity Agent",
    page_icon="\u26A1",
    layout="wide",
    initial_sidebar_state=_sidebar_state,
    menu_items={
        "About": "DEV - Enterprise AI Productivity Agent | 2026"
    }
)

# Inject custom CSS
from utils.ui_helpers import inject_custom_css
inject_custom_css()


def main():
    """Main application router."""
    # Session timeout check
    from utils.security import check_session_timeout
    if is_authenticated() and not check_session_timeout():
        from auth.auth_handler import logout
        logout()
        st.session_state["current_page"] = "landing"
        st.warning("Session expired. Please log in again.")

    page = st.session_state.get("current_page", "landing")

    # If not authenticated, force landing page
    if not is_authenticated() and page != "landing":
        st.session_state["current_page"] = "landing"
        page = "landing"

    # Route to the correct page
    if page == "landing":
        from views.landing import render_landing_page
        render_landing_page()

    elif page == "avatar_select":
        from views.avatar_select import render_avatar_select
        render_avatar_select()

    elif page == "chat":
        if not st.session_state.get("current_avatar"):
            st.session_state["current_page"] = "avatar_select"
            st.rerun()
        from views.chat import render_chat_page
        render_chat_page()

    elif page == "admin":
        from views.admin import render_admin_page
        render_admin_page()

    elif page == "settings":
        from views.settings_page import render_settings_page
        render_settings_page()

    else:
        st.session_state["current_page"] = "landing"
        st.rerun()


if __name__ == "__main__":
    main()
