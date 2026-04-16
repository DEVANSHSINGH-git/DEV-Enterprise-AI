"""
DEV — Google OAuth Handler
Handles Google Sign-In flow for Gmail, Calendar, and other Google APIs.
"""
import streamlit as st
from config.settings import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REDIRECT_URI

# Scopes needed for DEV integrations
GOOGLE_SCOPES = [
    "openid",
    "https://www.googleapis.com/auth/userinfo.email",
    "https://www.googleapis.com/auth/userinfo.profile",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/calendar.events",
]


def is_google_oauth_configured() -> bool:
    """Check if Google OAuth credentials are set."""
    return bool(GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET)


def get_google_auth_url() -> str:
    """Generate the Google OAuth authorization URL."""
    if not is_google_oauth_configured():
        return ""

    try:
        from google_auth_oauthlib.flow import Flow

        flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": GOOGLE_CLIENT_ID,
                    "client_secret": GOOGLE_CLIENT_SECRET,
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                    "redirect_uris": [GOOGLE_REDIRECT_URI],
                }
            },
            scopes=GOOGLE_SCOPES,
        )
        flow.redirect_uri = GOOGLE_REDIRECT_URI

        auth_url, state = flow.authorization_url(
            access_type="offline",
            include_granted_scopes="true",
            prompt="consent",
        )

        st.session_state["google_oauth_state"] = state
        return auth_url
    except Exception as e:
        return ""


def handle_oauth_callback(auth_code: str) -> dict:
    """
    Exchange the authorization code for tokens.

    Args:
        auth_code: The code from Google's redirect

    Returns:
        dict with 'success', 'email', 'name'
    """
    if not is_google_oauth_configured():
        return {"success": False, "message": "OAuth not configured"}

    try:
        from google_auth_oauthlib.flow import Flow

        flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": GOOGLE_CLIENT_ID,
                    "client_secret": GOOGLE_CLIENT_SECRET,
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                    "redirect_uris": [GOOGLE_REDIRECT_URI],
                }
            },
            scopes=GOOGLE_SCOPES,
        )
        flow.redirect_uri = GOOGLE_REDIRECT_URI
        flow.fetch_token(code=auth_code)

        credentials = flow.credentials

        # Store credentials in session
        st.session_state["google_credentials"] = {
            "token": credentials.token,
            "refresh_token": credentials.refresh_token,
            "token_uri": credentials.token_uri,
            "client_id": credentials.client_id,
            "client_secret": credentials.client_secret,
            "scopes": list(credentials.scopes) if credentials.scopes else [],
        }

        # Get user info
        from googleapiclient.discovery import build
        service = build("oauth2", "v2", credentials=credentials)
        user_info = service.userinfo().get().execute()

        st.session_state["google_user"] = {
            "email": user_info.get("email", ""),
            "name": user_info.get("name", ""),
            "picture": user_info.get("picture", ""),
        }

        return {
            "success": True,
            "email": user_info.get("email", ""),
            "name": user_info.get("name", ""),
        }
    except Exception as e:
        return {"success": False, "message": f"OAuth error: {str(e)}"}


def is_google_connected() -> bool:
    """Check if user has active Google OAuth session."""
    return bool(st.session_state.get("google_credentials"))


def disconnect_google():
    """Remove Google OAuth session."""
    for key in ["google_credentials", "google_user", "google_oauth_state"]:
        st.session_state.pop(key, None)


def get_connected_google_email() -> str:
    """Get the email of the connected Google account."""
    return st.session_state.get("google_user", {}).get("email", "")
