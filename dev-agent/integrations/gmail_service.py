"""
DEV — Gmail Integration
Send emails drafted by Mail Maven via Gmail API.
Supports both API Key (read-only) and OAuth (full send) modes.
"""
import base64
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config.settings import GOOGLE_API_KEY, GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET


def is_gmail_configured() -> bool:
    """Check if Gmail sending is possible (needs OAuth credentials)."""
    return bool(GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET)


def is_gmail_api_available() -> bool:
    """Check if at least the Google API key is set (for read-only operations)."""
    return bool(GOOGLE_API_KEY)


def _get_gmail_service():
    """Build the Gmail API service using OAuth2 credentials from session."""
    import streamlit as st

    creds = st.session_state.get("google_credentials")
    if not creds:
        return None

    try:
        from googleapiclient.discovery import build
        from google.oauth2.credentials import Credentials

        credentials = Credentials(
            token=creds.get("token"),
            refresh_token=creds.get("refresh_token"),
            token_uri="https://oauth2.googleapis.com/token",
            client_id=GOOGLE_CLIENT_ID,
            client_secret=GOOGLE_CLIENT_SECRET,
            scopes=["https://www.googleapis.com/auth/gmail.send",
                     "https://www.googleapis.com/auth/gmail.readonly"],
        )
        service = build("gmail", "v1", credentials=credentials)
        return service
    except Exception:
        return None


def send_email(to: str, subject: str, body: str, html: bool = False) -> dict:
    """
    Send an email via Gmail API.

    Args:
        to: Recipient email address
        subject: Email subject line
        body: Email body (plain text or HTML)
        html: Whether the body is HTML

    Returns:
        dict with 'success' (bool) and 'message' (str)
    """
    service = _get_gmail_service()
    if not service:
        return {
            "success": False,
            "message": "Gmail not connected. Sign in with Google OAuth to enable sending."
        }

    try:
        if html:
            message = MIMEMultipart("alternative")
            message["to"] = to
            message["subject"] = subject
            message.attach(MIMEText(body, "html"))
        else:
            message = MIMEText(body)
            message["to"] = to
            message["subject"] = subject

        raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
        result = service.users().messages().send(
            userId="me",
            body={"raw": raw}
        ).execute()

        return {
            "success": True,
            "message": f"Email sent successfully! Message ID: {result.get('id', 'N/A')}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to send email: {str(e)}"
        }


def create_draft(to: str, subject: str, body: str) -> dict:
    """
    Create an email draft in Gmail (doesn't send).

    Returns:
        dict with 'success' (bool) and 'message' (str)
    """
    service = _get_gmail_service()
    if not service:
        return {
            "success": False,
            "message": "Gmail not connected. Sign in with Google OAuth to create drafts."
        }

    try:
        message = MIMEText(body)
        message["to"] = to
        message["subject"] = subject

        raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
        draft = service.users().drafts().create(
            userId="me",
            body={"message": {"raw": raw}}
        ).execute()

        return {
            "success": True,
            "message": f"Draft created! Draft ID: {draft.get('id', 'N/A')}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to create draft: {str(e)}"
        }


def get_recent_emails(max_results: int = 5) -> list:
    """
    Fetch recent emails from Gmail inbox.

    Returns:
        List of dicts with sender, subject, snippet
    """
    service = _get_gmail_service()
    if not service:
        return []

    try:
        results = service.users().messages().list(
            userId="me",
            maxResults=max_results,
            labelIds=["INBOX"],
        ).execute()

        messages = results.get("messages", [])
        emails = []

        for msg_ref in messages:
            msg = service.users().messages().get(
                userId="me",
                id=msg_ref["id"],
                format="metadata",
                metadataHeaders=["From", "Subject", "Date"],
            ).execute()

            headers = {h["name"]: h["value"] for h in msg.get("payload", {}).get("headers", [])}
            emails.append({
                "id": msg_ref["id"],
                "from": headers.get("From", "Unknown"),
                "subject": headers.get("Subject", "(No subject)"),
                "date": headers.get("Date", ""),
                "snippet": msg.get("snippet", ""),
            })

        return emails
    except Exception:
        return []
