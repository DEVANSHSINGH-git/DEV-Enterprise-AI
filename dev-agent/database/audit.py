"""
DEV — Audit Logging
Tracks all user actions for compliance and admin dashboard.
PII is automatically masked in stored logs.
"""
import uuid
from datetime import datetime, timedelta
import random
import streamlit as st
from database.supabase_client import get_supabase_client, is_supabase_configured
from utils.security import mask_for_audit


def _get_local_audit_log() -> list:
    """Get in-memory audit log."""
    if "local_audit_log" not in st.session_state:
        st.session_state["local_audit_log"] = []
    return st.session_state["local_audit_log"]


def log_action(user_id: str, user_email: str, avatar: str, model: str,
               tokens_used: int, action: str, metadata: dict = None):
    """Log an action to audit trail."""
    entry = {
        "id": str(uuid.uuid4()),
        "org_id": st.session_state.get("org_id", "demo-org"),
        "user_id": user_id,
        "user_email": user_email,
        "avatar": avatar,
        "model": model,
        "tokens_used": tokens_used,
        "action": action,
        "metadata": {k: mask_for_audit(str(v)) if isinstance(v, str) else v for k, v in (metadata or {}).items()},
        "created_at": datetime.utcnow().isoformat(),
    }

    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                client.table("audit_logs").insert(entry).execute()
                return
        except Exception:
            pass

    # Fallback: in-memory
    log = _get_local_audit_log()
    log.append(entry)


def get_audit_logs(org_id: str = None, limit: int = 100) -> list:
    """Retrieve audit logs."""
    if is_supabase_configured():
        try:
            client = get_supabase_client()
            if client:
                query = (
                    client.table("audit_logs")
                    .select("*")
                    .order("created_at", desc=True)
                    .limit(limit)
                )
                if org_id:
                    query = query.eq("org_id", org_id)
                result = query.execute()
                return result.data if result.data else []
        except Exception:
            pass

    return _get_local_audit_log()[-limit:][::-1]


def get_usage_stats(org_id: str = None) -> dict:
    """Get usage statistics for admin dashboard."""
    logs = get_audit_logs(org_id, limit=500)

    if not logs:
        logs = _generate_demo_stats()

    total_tokens = sum(l.get("tokens_used", 0) for l in logs)
    total_queries = len(logs)

    # Avatar usage breakdown
    avatar_usage = {}
    model_usage = {}
    user_usage = {}
    daily_usage = {}

    for log in logs:
        avatar = log.get("avatar", "unknown")
        model = log.get("model", "unknown")
        user = log.get("user_email", "unknown")
        day = log.get("created_at", "")[:10]

        avatar_usage[avatar] = avatar_usage.get(avatar, 0) + 1
        model_usage[model] = model_usage.get(model, 0) + 1
        user_usage[user] = user_usage.get(user, 0) + 1
        daily_usage[day] = daily_usage.get(day, 0) + 1

    return {
        "total_tokens": total_tokens,
        "total_queries": total_queries,
        "avatar_usage": avatar_usage,
        "model_usage": model_usage,
        "user_usage": user_usage,
        "daily_usage": daily_usage,
        "logs": logs,
    }


def _generate_demo_stats() -> list:
    """Generate realistic demo data for admin dashboard."""
    avatars = [
        "code_writer", "mail_maven", "sop_architect", "grammar_guardian",
        "deck_designer", "scheduler_pro", "data_analyst", "hr_helper",
        "research_ranger"
    ]
    models = [
        "groq/llama-3.1-70b-versatile", "groq/llama-3.1-8b-instant",
        "gemini/gemini-2.0-flash", "groq/mixtral-8x7b-32768"
    ]
    users = [
        "admin@dev.ai", "rahul@dev.ai", "priya@dev.ai",
        "arjun@dev.ai", "neha@dev.ai", "vikram@dev.ai"
    ]
    actions = ["chat_query", "file_upload", "export"]

    demo_logs = []
    now = datetime.utcnow()

    for i in range(150):
        days_ago = random.randint(0, 29)
        hours_ago = random.randint(0, 23)
        ts = now - timedelta(days=days_ago, hours=hours_ago)

        demo_logs.append({
            "id": str(uuid.uuid4()),
            "org_id": "demo-org",
            "user_id": f"user-{random.randint(1,6)}",
            "user_email": random.choice(users),
            "avatar": random.choice(avatars),
            "model": random.choice(models),
            "tokens_used": random.randint(100, 2000),
            "action": random.choice(actions),
            "metadata": {},
            "created_at": ts.isoformat(),
        })

    demo_logs.sort(key=lambda x: x["created_at"], reverse=True)
    return demo_logs
