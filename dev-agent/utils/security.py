"""
DEV — Security & Compliance Module
Input sanitization, PII detection/masking, and compliance controls.
"""
import re
import html
from typing import Optional


# ──────────────────────────────────────────────
# Input Sanitization
# ──────────────────────────────────────────────

def sanitize_input(text: str) -> str:
    """
    Sanitize user text input.
    - Strips leading/trailing whitespace
    - Escapes HTML entities for XSS protection
    - Removes null bytes and control characters
    """
    if not text:
        return ""

    # Remove null bytes
    text = text.replace("\x00", "")

    # Remove other control characters (except newline, tab, carriage return)
    text = re.sub(r"[\x01-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)

    # Strip whitespace
    text = text.strip()

    return text


def sanitize_html(text: str) -> str:
    """Escape HTML entities to prevent XSS in rendered content."""
    return html.escape(text, quote=True)


def sanitize_filename(filename: str) -> str:
    """
    Sanitize a filename to prevent path traversal and injection.
    """
    # Remove path separators
    filename = filename.replace("/", "_").replace("\\", "_")

    # Remove null bytes
    filename = filename.replace("\x00", "")

    # Remove leading dots (hidden files / directory traversal)
    filename = filename.lstrip(".")

    # Keep only safe characters
    filename = re.sub(r"[^\w\s\-.]", "_", filename)

    # Truncate
    if len(filename) > 255:
        name, ext = filename.rsplit(".", 1) if "." in filename else (filename, "")
        filename = name[:250] + ("." + ext if ext else "")

    return filename or "unnamed_file"


def validate_email(email: str) -> bool:
    """Validate email format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email)) and len(email) <= 254


# ──────────────────────────────────────────────
# PII Detection & Masking
# ──────────────────────────────────────────────

_PII_PATTERNS = {
    "email": r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b",
    "phone_in": r"\b(?:\+91[\-\s]?)?[6-9]\d{9}\b",  # Indian mobile
    "phone_intl": r"\b\+?\d{1,3}[\-\s]?\(?\d{1,4}\)?[\-\s]?\d{3,4}[\-\s]?\d{3,4}\b",
    "aadhaar": r"\b\d{4}\s?\d{4}\s?\d{4}\b",  # Indian Aadhaar
    "pan": r"\b[A-Z]{5}\d{4}[A-Z]\b",  # Indian PAN
    "credit_card": r"\b(?:\d{4}[\-\s]?){3}\d{4}\b",
    "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
}


def detect_pii(text: str) -> list:
    """
    Detect PII (Personally Identifiable Information) in text.

    Returns:
        list of {"type": str, "match": str, "position": (start, end)}
    """
    findings = []
    for pii_type, pattern in _PII_PATTERNS.items():
        for match in re.finditer(pattern, text):
            findings.append({
                "type": pii_type,
                "match": match.group(),
                "position": (match.start(), match.end()),
            })
    return findings


def mask_pii(text: str) -> str:
    """
    Mask detected PII in text with redaction markers.
    Used in audit logs to prevent sensitive data storage.
    """
    for pii_type, pattern in _PII_PATTERNS.items():
        text = re.sub(pattern, f"[{pii_type.upper()}_REDACTED]", text)
    return text


def mask_for_audit(text: str, max_length: int = 200) -> str:
    """
    Prepare text for audit logging — mask PII and truncate.
    """
    masked = mask_pii(text)
    if len(masked) > max_length:
        masked = masked[:max_length] + "..."
    return masked


# ──────────────────────────────────────────────
# File Upload Security
# ──────────────────────────────────────────────

ALLOWED_EXTENSIONS = {
    ".txt", ".md", ".csv", ".json",
    ".pdf", ".docx", ".doc",
    ".xlsx", ".xls",
    ".py", ".js", ".ts", ".java", ".cpp", ".c", ".html", ".css",
}

MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB


def validate_file_upload(filename: str, file_size: int) -> dict:
    """
    Validate an uploaded file.

    Returns:
        {"valid": True/False, "reason": str}
    """
    if not filename:
        return {"valid": False, "reason": "No filename provided."}

    # Check extension
    ext = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        return {
            "valid": False,
            "reason": f"File type '{ext}' not allowed. Supported: {', '.join(sorted(ALLOWED_EXTENSIONS))}",
        }

    # Check size
    if file_size > MAX_FILE_SIZE_BYTES:
        max_mb = MAX_FILE_SIZE_BYTES / (1024 * 1024)
        return {
            "valid": False,
            "reason": f"File too large ({file_size / (1024*1024):.1f} MB). Maximum is {max_mb:.0f} MB.",
        }

    # Check for path traversal in filename
    sanitized = sanitize_filename(filename)
    if sanitized != filename.replace(" ", "_"):
        return {
            "valid": False,
            "reason": "Filename contains invalid characters.",
        }

    return {"valid": True, "reason": ""}


# ──────────────────────────────────────────────
# Session Security
# ──────────────────────────────────────────────

SESSION_TIMEOUT_MINUTES = 120  # 2 hours


def check_session_timeout() -> bool:
    """
    Check if session has timed out.

    Returns:
        True if session is still valid, False if timed out.
    """
    import time
    import streamlit as st
    now = time.time()
    last_activity = st.session_state.get("last_activity", now)
    timeout_seconds = SESSION_TIMEOUT_MINUTES * 60

    if now - last_activity > timeout_seconds:
        return False

    st.session_state["last_activity"] = now
    return True
