"""
DEV — Service Manager
Central hub for checking and managing all external service connections.
"""
from integrations.gmail_service import is_gmail_configured, is_gmail_api_available
from integrations.google_calendar import is_calendar_configured
from integrations.telegram_bot import is_telegram_configured, test_telegram_connection
from integrations.whatsapp_service import is_whatsapp_configured, test_whatsapp_connection
from integrations.web_search import is_web_search_available
from integrations.google_oauth import is_google_oauth_configured, is_google_connected
from database.supabase_client import is_supabase_configured
from config.settings import GROQ_API_KEY, GEMINI_API_KEY, has_any_llm_key


def get_all_service_status() -> dict:
    """
    Get a comprehensive status of all external services.

    Returns:
        dict mapping service name to status dict
    """
    services = {}

    # LLM Providers
    services["groq"] = {
        "name": "Groq (LLM)",
        "category": "AI Models",
        "configured": bool(GROQ_API_KEY),
        "status": "Connected" if GROQ_API_KEY else "Not configured",
        "icon": "🧠",
        "required": True,
        "help_url": "https://console.groq.com",
        "help_text": "Get FREE API key",
    }
    services["gemini"] = {
        "name": "Google Gemini (LLM)",
        "category": "AI Models",
        "configured": bool(GEMINI_API_KEY),
        "status": "Connected" if GEMINI_API_KEY else "Not configured",
        "icon": "✨",
        "required": False,
        "help_url": "https://aistudio.google.com/apikey",
        "help_text": "Get FREE API key",
    }

    # Database
    services["supabase"] = {
        "name": "Supabase (Database)",
        "category": "Storage",
        "configured": is_supabase_configured(),
        "status": "Connected" if is_supabase_configured() else "Using local storage",
        "icon": "🗄️",
        "required": False,
        "help_url": "https://supabase.com",
        "help_text": "Create FREE project",
    }

    # Google OAuth + Services
    services["google_oauth"] = {
        "name": "Google OAuth",
        "category": "Authentication",
        "configured": is_google_oauth_configured(),
        "status": "Active session" if is_google_connected() else (
            "Configured (not signed in)" if is_google_oauth_configured() else "Not configured"
        ),
        "icon": "🔐",
        "required": False,
        "help_url": "https://console.cloud.google.com/apis/credentials",
        "help_text": "Setup OAuth credentials",
    }
    services["gmail"] = {
        "name": "Gmail (Send/Read)",
        "category": "Communication",
        "configured": is_gmail_configured(),
        "status": "Ready" if is_google_connected() else (
            "Needs OAuth sign-in" if is_gmail_configured() else "Not configured"
        ),
        "icon": "📧",
        "required": False,
        "help_url": "https://console.cloud.google.com/apis/library/gmail.googleapis.com",
        "help_text": "Enable Gmail API",
    }
    services["calendar"] = {
        "name": "Google Calendar",
        "category": "Productivity",
        "configured": is_calendar_configured(),
        "status": "Ready" if is_google_connected() else (
            "Needs OAuth sign-in" if is_calendar_configured() else "Not configured"
        ),
        "icon": "📅",
        "required": False,
        "help_url": "https://console.cloud.google.com/apis/library/calendar-json.googleapis.com",
        "help_text": "Enable Calendar API",
    }

    # Messaging
    services["telegram"] = {
        "name": "Telegram Bot",
        "category": "Messaging",
        "configured": is_telegram_configured(),
        "status": "Not configured",
        "icon": "✈️",
        "required": False,
        "help_url": "https://t.me/BotFather",
        "help_text": "Create bot with @BotFather",
    }
    if is_telegram_configured():
        success, msg = test_telegram_connection()
        services["telegram"]["status"] = msg if success else f"Error: {msg}"

    services["whatsapp"] = {
        "name": "WhatsApp (Twilio)",
        "category": "Messaging",
        "configured": is_whatsapp_configured(),
        "status": "Not configured",
        "icon": "💬",
        "required": False,
        "help_url": "https://www.twilio.com/try-twilio",
        "help_text": "Sign up for Twilio (free trial)",
    }
    if is_whatsapp_configured():
        success, msg = test_whatsapp_connection()
        services["whatsapp"]["status"] = msg if success else f"Error: {msg}"

    # Web Search
    services["tavily"] = {
        "name": "Tavily (Web Search)",
        "category": "Research",
        "configured": is_web_search_available(),
        "status": "Connected" if is_web_search_available() else "Not configured",
        "icon": "🔍",
        "required": False,
        "help_url": "https://tavily.com",
        "help_text": "Get FREE API key (1000/month)",
    }

    return services


def get_avatar_integrations(avatar_id: str) -> dict:
    """
    Get relevant integrations for a specific avatar.

    Returns:
        dict of service_id -> service_status for integrations relevant to this avatar
    """
    avatar_services = {
        "mail_maven": ["gmail", "telegram", "whatsapp"],
        "scheduler_pro": ["calendar", "gmail", "telegram"],
        "research_ranger": ["tavily", "telegram", "whatsapp"],
        "code_writer": ["telegram", "whatsapp"],
        "sop_architect": ["gmail", "telegram"],
        "grammar_guardian": ["gmail", "telegram"],
        "deck_designer": ["gmail", "telegram"],
        "data_analyst": ["telegram", "whatsapp"],
        "hr_helper": ["gmail", "telegram", "whatsapp"],
    }

    relevant = avatar_services.get(avatar_id, [])
    all_services = get_all_service_status()

    return {sid: all_services[sid] for sid in relevant if sid in all_services}


def get_connection_summary() -> dict:
    """Get a quick summary of connection status."""
    all_services = get_all_service_status()
    total = len(all_services)
    connected = sum(1 for s in all_services.values() if s["configured"])
    return {
        "total": total,
        "connected": connected,
        "percentage": int((connected / total) * 100) if total > 0 else 0,
    }
