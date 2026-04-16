"""
DEV — User Operations
"""
import streamlit as st
from database.supabase_client import get_supabase_client, is_supabase_configured


def get_user_by_email(email: str) -> dict:
    """Look up user by email."""
    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                result = (
                    client.table("users")
                    .select("*")
                    .eq("email", email)
                    .single()
                    .execute()
                )
                return result.data if result.data else {}
        except Exception:
            pass
    return {}


def update_user_tokens(user_id: str, tokens: int):
    """Increment user's total token usage."""
    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                current = (
                    client.table("users")
                    .select("tokens_used")
                    .eq("id", user_id)
                    .single()
                    .execute()
                )
                if current.data:
                    new_total = current.data["tokens_used"] + tokens
                    client.table("users").update(
                        {"tokens_used": new_total}
                    ).eq("id", user_id).execute()
        except Exception:
            pass

    # Track in session state
    if "session_tokens" not in st.session_state:
        st.session_state["session_tokens"] = 0
    st.session_state["session_tokens"] += tokens


def get_org_users(org_id: str) -> list:
    """Get all users in an organization."""
    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                result = (
                    client.table("users")
                    .select("*")
                    .eq("org_id", org_id)
                    .execute()
                )
                return result.data if result.data else []
        except Exception:
            pass

    # Demo data
    return [
        {"email": "admin@dev.ai", "name": "Admin User", "role": "admin", "tokens_used": 15420},
        {"email": "rahul@dev.ai", "name": "Rahul Sharma", "role": "user", "tokens_used": 8750},
        {"email": "priya@dev.ai", "name": "Priya Patel", "role": "power_user", "tokens_used": 12300},
        {"email": "arjun@dev.ai", "name": "Arjun Kumar", "role": "user", "tokens_used": 5600},
        {"email": "neha@dev.ai", "name": "Neha Singh", "role": "user", "tokens_used": 9200},
        {"email": "vikram@dev.ai", "name": "Vikram Reddy", "role": "user", "tokens_used": 7100},
    ]
