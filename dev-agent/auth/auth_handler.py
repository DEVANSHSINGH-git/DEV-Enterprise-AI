"""
DEV — Authentication Handler
Supports: Google OAuth (when configured) + Simple email/password fallback
"""
import hashlib
import hmac
import json
import os
import secrets
import streamlit as st
from config.settings import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, APP_SECRET

# Persistent user storage file
_USERS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "users.json")


def _load_persistent_users() -> dict:
    """Load registered users from persistent JSON file."""
    try:
        if os.path.exists(_USERS_FILE):
            with open(_USERS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
    except (json.JSONDecodeError, IOError):
        pass
    return {}


def _save_persistent_users(users: dict):
    """Save registered users to persistent JSON file."""
    os.makedirs(os.path.dirname(_USERS_FILE), exist_ok=True)
    with open(_USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2, ensure_ascii=False)


def init_auth_state():
    """Initialize authentication session state."""
    defaults = {
        "authenticated": False,
        "user_id": None,
        "user_email": None,
        "user_name": None,
        "user_role": "user",
        "org_id": "demo-org",
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def hash_password(password: str) -> str:
    """Hash a password with HMAC-SHA256."""
    return hmac.new(
        APP_SECRET.encode(), password.encode(), hashlib.sha256
    ).hexdigest()


def verify_password(password: str, password_hash: str) -> bool:
    """Verify a password against its hash."""
    return hmac.compare_digest(hash_password(password), password_hash)


def get_demo_users() -> dict:
    """Demo user accounts for project demonstration."""
    return {
        "admin@dev.ai": {
            "name": "Admin User",
            "password_hash": hash_password("admin123"),
            "role": "admin",
        },
        "user@dev.ai": {
            "name": "Demo User",
            "password_hash": hash_password("user123"),
            "role": "user",
        },
        "hr@dev.ai": {
            "name": "HR Manager",
            "password_hash": hash_password("hr123"),
            "role": "power_user",
        },
        "dev@dev.ai": {
            "name": "Developer",
            "password_hash": hash_password("dev123"),
            "role": "user",
        },
    }


def login_user(email: str, password: str) -> bool:
    """Authenticate user with email/password."""
    # Check persistent registered users
    persistent_users = _load_persistent_users()
    if email in persistent_users:
        user = persistent_users[email]
        if verify_password(password, user.get("password_hash", "")):
            _set_session(
                user_id=user.get("id", email),
                email=email,
                name=user.get("name", email.split("@")[0]),
                role=user.get("role", "user"),
            )
            return True

    # Check demo users
    demo_users = get_demo_users()
    if email in demo_users:
        user = demo_users[email]
        if verify_password(password, user["password_hash"]):
            _set_session(
                user_id=email,
                email=email,
                name=user["name"],
                role=user["role"],
            )
            return True

    return False


def register_user(email: str, password: str, name: str) -> bool:
    """Register a new user (persisted to JSON file)."""
    persistent_users = _load_persistent_users()

    if email in persistent_users or email in get_demo_users():
        return False

    new_user = {
        "id": secrets.token_hex(16),
        "name": name,
        "email": email,
        "password_hash": hash_password(password),
        "role": "user",
    }

    persistent_users[email] = new_user
    _save_persistent_users(persistent_users)

    _set_session(
        user_id=new_user["id"],
        email=email,
        name=name,
        role="user",
    )
    return True


def _set_session(user_id: str, email: str, name: str, role: str):
    """Set authenticated session state."""
    st.session_state["authenticated"] = True
    st.session_state["user_id"] = user_id
    st.session_state["user_email"] = email
    st.session_state["user_name"] = name
    st.session_state["user_role"] = role
    st.session_state["org_id"] = "demo-org"


def logout():
    """Clear authentication state."""
    keys_to_clear = [
        "authenticated", "user_id", "user_email", "user_name",
        "user_role", "org_id", "current_avatar", "messages",
        "current_conversation_id",
    ]
    for key in keys_to_clear:
        if key in st.session_state:
            del st.session_state[key]
    st.session_state["authenticated"] = False


def is_authenticated() -> bool:
    """Check if user is currently authenticated."""
    return st.session_state.get("authenticated", False)


def is_admin() -> bool:
    """Check if current user is an admin."""
    return st.session_state.get("user_role") == "admin"


def get_current_user() -> dict:
    """Get current user info."""
    return {
        "id": st.session_state.get("user_id"),
        "email": st.session_state.get("user_email"),
        "name": st.session_state.get("user_name"),
        "role": st.session_state.get("user_role"),
        "org_id": st.session_state.get("org_id"),
    }


def has_google_oauth() -> bool:
    """Check if Google OAuth is configured."""
    return bool(GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET)
