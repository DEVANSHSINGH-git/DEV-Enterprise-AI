"""
DEV — WhatsApp Integration via Twilio
Send messages and outputs from any avatar to WhatsApp.
Uses Twilio WhatsApp Sandbox (free for testing) or Business API.
"""
import httpx
from config.settings import (
    TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN,
    TWILIO_WHATSAPP_FROM, TWILIO_WHATSAPP_TO,
)
from utils.http_client import get_http_client

TWILIO_API_URL = "https://api.twilio.com/2010-04-01/Accounts/{sid}/Messages.json"


def is_whatsapp_configured() -> bool:
    """Check if WhatsApp/Twilio is configured."""
    return bool(TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_WHATSAPP_FROM)


def send_message(body: str, to: str = None) -> dict:
    """
    Send a WhatsApp message via Twilio.

    Args:
        body: Message text (max ~1600 chars for WhatsApp)
        to: WhatsApp number in format 'whatsapp:+91XXXXXXXXXX'

    Returns:
        dict with 'success' (bool) and 'message' (str)
    """
    if not is_whatsapp_configured():
        return {"success": False, "message": "WhatsApp/Twilio not configured"}

    target = to or TWILIO_WHATSAPP_TO
    if not target:
        return {"success": False, "message": "No WhatsApp recipient configured"}

    # WhatsApp message limit
    if len(body) > 1500:
        body = body[:1497] + "..."

    url = TWILIO_API_URL.format(sid=TWILIO_ACCOUNT_SID)
    data = {
        "From": TWILIO_WHATSAPP_FROM,
        "To": target,
        "Body": body,
    }

    try:
        with get_http_client() as client:
            response = client.post(
                url,
                data=data,
                auth=(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN),
            )

        if response.status_code in (200, 201):
            result = response.json()
            return {
                "success": True,
                "message": f"WhatsApp message sent! SID: {result.get('sid', 'N/A')}"
            }
        else:
            try:
                err = response.json()
                return {"success": False, "message": f"Twilio error: {err.get('message', response.text[:200])}"}
            except Exception:
                return {"success": False, "message": f"HTTP {response.status_code}: {response.text[:200]}"}
    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}


def send_notification(title: str, body: str, avatar: str = "", to: str = None) -> dict:
    """
    Send a formatted notification from a DEV avatar via WhatsApp.
    """
    text = f"⚡ DEV Notification\n"
    if avatar:
        text += f"🤖 {avatar}\n"
    text += f"{'─' * 20}\n"
    text += f"*{title}*\n\n"
    text += body

    return send_message(text, to=to)


def test_whatsapp_connection() -> tuple:
    """Test WhatsApp/Twilio connection. Returns (success, message)."""
    if not is_whatsapp_configured():
        return False, "Not configured"

    # Verify Twilio account
    url = f"https://api.twilio.com/2010-04-01/Accounts/{TWILIO_ACCOUNT_SID}.json"
    try:
        with get_http_client() as client:
            response = client.get(
                url,
                auth=(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN),
            )
        if response.status_code == 200:
            account = response.json()
            return True, f"Connected: {account.get('friendly_name', 'Twilio Account')}"
        else:
            return False, f"Auth failed (HTTP {response.status_code})"
    except Exception as e:
        return False, f"Connection error: {str(e)}"
