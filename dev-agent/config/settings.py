"""
DEV — Application Configuration & Settings
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ──────────────────────────────────────────────
# App Identity
# ──────────────────────────────────────────────
APP_NAME = os.getenv("APP_NAME", "DEV")
APP_ENV = os.getenv("APP_ENV", "development")
APP_SECRET = os.getenv("APP_SECRET_KEY", "dev-secret-change-me")
APP_VERSION = "1.0.0"
APP_TAGLINE = "Your intelligent co-worker, for every team"

# ──────────────────────────────────────────────
# LLM API Keys
# ──────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# ──────────────────────────────────────────────
# Supabase
# ──────────────────────────────────────────────
SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_ANON_KEY = os.getenv("SUPABASE_ANON_KEY", "")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY", "")

# ──────────────────────────────────────────────
# Google OAuth
# ──────────────────────────────────────────────
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "")
GOOGLE_REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI", "http://localhost:8501")

# ──────────────────────────────────────────────
# Google API Key (for Gmail, Calendar read-only)
# ──────────────────────────────────────────────
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# ──────────────────────────────────────────────
# Integrations
# ──────────────────────────────────────────────
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")

# Telegram Bot
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# WhatsApp (Twilio)
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")
TWILIO_WHATSAPP_TO = os.getenv("TWILIO_WHATSAPP_TO", "")

# ──────────────────────────────────────────────
# Model Configuration
# ──────────────────────────────────────────────
DEFAULT_MAX_TOKENS = 2048
DEFAULT_TEMPERATURE = 0.7
MAX_FILE_SIZE_MB = 10
MAX_CONVERSATION_HISTORY = 50

# Available models (free tier first)
AVAILABLE_MODELS = {
    "groq": {
        "llama-3.3-70b-versatile": {
            "name": "Llama 3.3 70B (Groq)",
            "provider": "groq",
            "model_id": "groq/llama-3.3-70b-versatile",
            "cost": "FREE",
            "speed": "Ultra Fast",
            "best_for": "Complex reasoning, writing, analysis",
            "max_tokens": 4096,
        },
        "llama-3.1-8b-instant": {
            "name": "Llama 3.1 8B (Groq)",
            "provider": "groq",
            "model_id": "groq/llama-3.1-8b-instant",
            "cost": "FREE",
            "speed": "Blazing Fast",
            "best_for": "Quick tasks, grammar, simple queries",
            "max_tokens": 4096,
        },
        "qwen3-32b": {
            "name": "Qwen3 32B (Groq)",
            "provider": "groq",
            "model_id": "groq/qwen/qwen3-32b",
            "cost": "FREE",
            "speed": "Very Fast",
            "best_for": "Code, reasoning, multilingual",
            "max_tokens": 4096,
        },
    },
    "gemini": {
        "gemini-2.0-flash": {
            "name": "Gemini 2.0 Flash",
            "provider": "gemini",
            "model_id": "gemini/gemini-2.0-flash",
            "cost": "FREE",
            "speed": "Fast",
            "best_for": "Structured extraction, summarization",
            "max_tokens": 4096,
        },
        "gemini-1.5-flash": {
            "name": "Gemini 1.5 Flash",
            "provider": "gemini",
            "model_id": "gemini/gemini-1.5-flash",
            "cost": "FREE",
            "speed": "Fast",
            "best_for": "General tasks, calendar parsing",
            "max_tokens": 4096,
        },
    },
}

# Models requiring paid keys (future scope)
PAID_MODELS = {
    "openai": {
        "gpt-4o-mini": {
            "name": "GPT-4o Mini",
            "provider": "openai",
            "model_id": "gpt-4o-mini",
            "cost": "$0.15/1M tokens",
        },
    },
    "anthropic": {
        "claude-3-5-haiku-20241022": {
            "name": "Claude 3.5 Haiku",
            "provider": "anthropic",
            "model_id": "claude-3-5-haiku-20241022",
            "cost": "$0.25/1M tokens",
        },
    },
}

# ──────────────────────────────────────────────
# UI Theme Colors
# ──────────────────────────────────────────────
COLORS = {
    "background": "#FFFFFF",
    "surface": "#F8FAFC",
    "surface_light": "#F1F5F9",
    "primary": "#7C3AED",
    "primary_light": "#A78BFA",
    "accent": "#06B6D4",
    "accent_light": "#22D3EE",
    "success": "#10B981",
    "warning": "#F59E0B",
    "error": "#EF4444",
    "text": "#1E293B",
    "text_muted": "#94A3B8",
    "border": "rgba(0, 0, 0, 0.06)",
    "glass": "rgba(255, 255, 255, 0.7)",
}


def get_available_models():
    """Return only models whose API keys are configured."""
    models = {}
    if GROQ_API_KEY:
        for key, val in AVAILABLE_MODELS.get("groq", {}).items():
            models[val["model_id"]] = val
    if GEMINI_API_KEY:
        for key, val in AVAILABLE_MODELS.get("gemini", {}).items():
            models[val["model_id"]] = val
    if OPENAI_API_KEY:
        for key, val in PAID_MODELS.get("openai", {}).items():
            models[val["model_id"]] = val
    if ANTHROPIC_API_KEY:
        for key, val in PAID_MODELS.get("anthropic", {}).items():
            models[val["model_id"]] = val
    return models


def get_default_model():
    """Return the best available free model."""
    if GROQ_API_KEY:
        return "groq/llama-3.3-70b-versatile"
    if GEMINI_API_KEY:
        return "gemini/gemini-2.0-flash"
    if OPENAI_API_KEY:
        return "gpt-4o-mini"
    if ANTHROPIC_API_KEY:
        return "claude-3-5-haiku-20241022"
    return None


def has_any_llm_key():
    """Check if at least one LLM API key is configured."""
    return bool(GROQ_API_KEY or GEMINI_API_KEY or OPENAI_API_KEY or ANTHROPIC_API_KEY)
