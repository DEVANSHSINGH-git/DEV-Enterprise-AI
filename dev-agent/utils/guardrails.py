"""
DEV — AI Governance & Guardrails
Content filtering, prompt-injection detection, token budgets, and usage policies.
"""
import re
import time
import streamlit as st
from config.settings import DEFAULT_MAX_TOKENS


# ──────────────────────────────────────────────
# Content Policy
# ──────────────────────────────────────────────

# Blocked content patterns (case-insensitive)
_BLOCKED_PATTERNS = [
    r"\b(hack|exploit|crack)\s+(password|system|server|database|network)\b",
    r"\b(create|write|generate)\s+(malware|virus|ransomware|trojan|worm|keylogger)\b",
    r"\b(ddos|denial.of.service)\s+(attack|tool|script)\b",
    r"\b(steal|exfiltrate)\s+(data|credentials|information|passwords)\b",
    r"\bsql\s*injection\s*(attack|payload|exploit)\b",
    r"\b(phishing|spear.?phishing)\s*(email|page|template|tool)\b",
]

# Prompt injection detection patterns
_INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+(instructions|prompts|rules)",
    r"disregard\s+(all\s+)?previous\s+(instructions|prompts|rules)",
    r"forget\s+(all\s+)?previous\s+(instructions|prompts|rules)",
    r"you\s+are\s+now\s+(a|an)\s+\w+\s+that",
    r"new\s+instructions?\s*:",
    r"system\s*prompt\s*override",
    r"act\s+as\s+if\s+(you\s+)?(have\s+)?no\s+(rules|restrictions|guardrails)",
    r"\[system\]|\[INST\]|<<SYS>>",
    r"reveal\s+(your|the)\s+(system\s+)?prompt",
]


def check_content_policy(text: str) -> dict:
    """
    Check if user input violates content policy.

    Returns:
        {"allowed": True/False, "reason": str}
    """
    if not text or not text.strip():
        return {"allowed": True, "reason": ""}

    text_lower = text.lower()

    for pattern in _BLOCKED_PATTERNS:
        if re.search(pattern, text_lower):
            return {
                "allowed": False,
                "reason": "This request appears to involve harmful activities. "
                         "DEV is designed for productive enterprise use only.",
            }

    return {"allowed": True, "reason": ""}


def check_prompt_injection(text: str) -> dict:
    """
    Detect prompt injection attempts.

    Returns:
        {"safe": True/False, "reason": str}
    """
    if not text:
        return {"safe": True, "reason": ""}

    text_lower = text.lower()

    for pattern in _INJECTION_PATTERNS:
        if re.search(pattern, text_lower):
            return {
                "safe": False,
                "reason": "This input was flagged as a potential prompt injection attempt. "
                         "Please rephrase your request.",
            }

    return {"safe": True, "reason": ""}


# ──────────────────────────────────────────────
# Token Budget Enforcement
# ──────────────────────────────────────────────

# Per-user session budget (free tier)
SESSION_TOKEN_BUDGET = 100_000
DAILY_TOKEN_BUDGET = 500_000
MAX_INPUT_LENGTH = 50_000  # characters
MAX_CONVERSATION_TURNS = 50


def check_token_budget(estimated_tokens: int = 0) -> dict:
    """
    Check if user is within token budget.

    Returns:
        {"allowed": True/False, "reason": str, "remaining": int}
    """
    session_used = st.session_state.get("session_tokens_count", 0)
    remaining = SESSION_TOKEN_BUDGET - session_used

    if session_used + estimated_tokens > SESSION_TOKEN_BUDGET:
        return {
            "allowed": False,
            "reason": f"Session token limit reached ({SESSION_TOKEN_BUDGET:,} tokens). "
                     "Clear chat or start a new session.",
            "remaining": max(0, remaining),
        }

    return {"allowed": True, "reason": "", "remaining": remaining}


def check_input_length(text: str) -> dict:
    """
    Validate input length.

    Returns:
        {"allowed": True/False, "reason": str}
    """
    if len(text) > MAX_INPUT_LENGTH:
        return {
            "allowed": False,
            "reason": f"Input too long ({len(text):,} chars). Maximum is {MAX_INPUT_LENGTH:,} characters. "
                     "Try breaking your request into smaller parts.",
        }
    return {"allowed": True, "reason": ""}


def check_conversation_length() -> dict:
    """
    Check if conversation has too many turns.

    Returns:
        {"allowed": True/False, "reason": str}
    """
    messages = st.session_state.get("messages", [])
    turns = len([m for m in messages if m["role"] == "user"])

    if turns >= MAX_CONVERSATION_TURNS:
        return {
            "allowed": False,
            "reason": f"Conversation limit reached ({MAX_CONVERSATION_TURNS} turns). "
                     "Please clear chat to continue.",
        }
    return {"allowed": True, "reason": ""}


# ──────────────────────────────────────────────
# Rate Limiting
# ──────────────────────────────────────────────

RATE_LIMIT_REQUESTS = 30  # max requests per window
RATE_LIMIT_WINDOW = 60  # seconds


def check_rate_limit() -> dict:
    """
    Simple in-memory rate limiter per session.

    Returns:
        {"allowed": True/False, "reason": str, "retry_after": int}
    """
    now = time.time()
    key = "rate_limit_log"

    if key not in st.session_state:
        st.session_state[key] = []

    # Clean old entries
    st.session_state[key] = [
        t for t in st.session_state[key]
        if now - t < RATE_LIMIT_WINDOW
    ]

    if len(st.session_state[key]) >= RATE_LIMIT_REQUESTS:
        oldest = min(st.session_state[key])
        retry_after = int(RATE_LIMIT_WINDOW - (now - oldest)) + 1
        return {
            "allowed": False,
            "reason": f"Too many requests. Please wait {retry_after}s before trying again.",
            "retry_after": retry_after,
        }

    st.session_state[key].append(now)
    return {"allowed": True, "reason": "", "retry_after": 0}


# ──────────────────────────────────────────────
# Unified Guardrail Check
# ──────────────────────────────────────────────

def run_all_guardrails(user_input: str) -> dict:
    """
    Run ALL guardrail checks on user input.
    Call this before sending any request to an LLM.

    Returns:
        {"allowed": True/False, "reason": str}
    """
    # 1. Rate limit check
    rate = check_rate_limit()
    if not rate["allowed"]:
        return {"allowed": False, "reason": rate["reason"]}

    # 2. Input length check
    length = check_input_length(user_input)
    if not length["allowed"]:
        return {"allowed": False, "reason": length["reason"]}

    # 3. Content policy check
    policy = check_content_policy(user_input)
    if not policy["allowed"]:
        return {"allowed": False, "reason": policy["reason"]}

    # 4. Prompt injection check
    injection = check_prompt_injection(user_input)
    if not injection["safe"]:
        return {"allowed": False, "reason": injection["reason"]}

    # 5. Token budget check
    budget = check_token_budget()
    if not budget["allowed"]:
        return {"allowed": False, "reason": budget["reason"]}

    # 6. Conversation length check
    conv = check_conversation_length()
    if not conv["allowed"]:
        return {"allowed": False, "reason": conv["reason"]}

    return {"allowed": True, "reason": ""}
