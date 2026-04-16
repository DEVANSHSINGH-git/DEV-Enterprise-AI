"""
DEV — Conversation Storage
Handles saving/loading chat history (Supabase or in-memory fallback).
"""
import uuid
from datetime import datetime
import streamlit as st
from database.supabase_client import get_supabase_client, is_supabase_configured


def _get_local_conversations() -> dict:
    """Get in-memory conversation store."""
    if "local_conversations" not in st.session_state:
        st.session_state["local_conversations"] = {}
    return st.session_state["local_conversations"]


def save_conversation(user_id: str, avatar: str, title: str, messages: list,
                      model_used: str = "", tokens_used: int = 0,
                      conversation_id: str = None) -> str:
    """Save or update a conversation."""
    conv_id = conversation_id or str(uuid.uuid4())

    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                data = {
                    "id": conv_id,
                    "user_id": user_id,
                    "org_id": st.session_state.get("org_id", "demo-org"),
                    "avatar": avatar,
                    "title": title,
                    "messages": messages,
                    "model_used": model_used,
                    "tokens_used": tokens_used,
                    "updated_at": datetime.utcnow().isoformat(),
                }
                client.table("conversations").upsert(data).execute()
                return conv_id
        except Exception:
            pass

    # Fallback: in-memory storage
    store = _get_local_conversations()
    store[conv_id] = {
        "id": conv_id,
        "user_id": user_id,
        "avatar": avatar,
        "title": title,
        "messages": messages,
        "model_used": model_used,
        "tokens_used": tokens_used,
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat(),
    }
    return conv_id


def load_conversations(user_id: str, avatar: str = None, limit: int = 50) -> list:
    """Load user's conversations, optionally filtered by avatar."""
    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                query = (
                    client.table("conversations")
                    .select("*")
                    .eq("user_id", user_id)
                    .order("updated_at", desc=True)
                    .limit(limit)
                )
                if avatar:
                    query = query.eq("avatar", avatar)
                result = query.execute()
                return result.data if result.data else []
        except Exception:
            pass

    # Fallback: in-memory
    store = _get_local_conversations()
    convs = [c for c in store.values() if c["user_id"] == user_id]
    if avatar:
        convs = [c for c in convs if c["avatar"] == avatar]
    convs.sort(key=lambda x: x.get("updated_at", ""), reverse=True)
    return convs[:limit]


def load_conversation(conversation_id: str) -> dict:
    """Load a single conversation by ID."""
    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                result = (
                    client.table("conversations")
                    .select("*")
                    .eq("id", conversation_id)
                    .single()
                    .execute()
                )
                return result.data if result.data else {}
        except Exception:
            pass

    store = _get_local_conversations()
    return store.get(conversation_id, {})


def delete_conversation(conversation_id: str) -> bool:
    """Delete a conversation."""
    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                client.table("conversations").delete().eq("id", conversation_id).execute()
                return True
        except Exception:
            pass

    store = _get_local_conversations()
    if conversation_id in store:
        del store[conversation_id]
        return True
    return False
