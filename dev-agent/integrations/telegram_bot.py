"""
DEV — Telegram Bot Integration
Send messages, notifications, and outputs from any avatar to Telegram.
"""
import httpx
from config.settings import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from utils.http_client import http_post, http_get

TELEGRAM_API_URL = "https://api.telegram.org/bot{token}/{method}"


def is_telegram_configured() -> bool:
    """Check if Telegram bot is configured."""
    return bool(TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID)


def _api_call(method: str, data: dict) -> dict:
    """Make a Telegram Bot API call."""
    if not TELEGRAM_BOT_TOKEN:
        return {"ok": False, "description": "Telegram bot token not configured"}

    url = TELEGRAM_API_URL.format(token=TELEGRAM_BOT_TOKEN, method=method)
    try:
        response = http_post(url, json=data)
        return response.json()
    except Exception as e:
        return {"ok": False, "description": str(e)}


def send_message(text: str, chat_id: str = None, parse_mode: str = "Markdown") -> dict:
    """
    Send a text message via Telegram Bot.

    Args:
        text: Message content (supports Markdown)
        chat_id: Target chat ID (defaults to configured TELEGRAM_CHAT_ID)
        parse_mode: "Markdown" or "HTML"

    Returns:
        dict with 'success' (bool) and 'message' (str)
    """
    target_chat = chat_id or TELEGRAM_CHAT_ID
    if not target_chat:
        return {"success": False, "message": "No Telegram chat ID configured"}

    # Telegram has a 4096 char limit per message
    if len(text) > 4000:
        # Split long messages
        chunks = [text[i:i+4000] for i in range(0, len(text), 4000)]
        results = []
        for chunk in chunks:
            result = _api_call("sendMessage", {
                "chat_id": target_chat,
                "text": chunk,
                "parse_mode": parse_mode,
            })
            results.append(result)

        if all(r.get("ok") for r in results):
            return {"success": True, "message": f"Sent in {len(chunks)} messages"}
        else:
            return {"success": False, "message": "Some message chunks failed to send"}

    result = _api_call("sendMessage", {
        "chat_id": target_chat,
        "text": text,
        "parse_mode": parse_mode,
    })

    if result.get("ok"):
        return {"success": True, "message": "Message sent to Telegram"}
    else:
        err = result.get("description", "Unknown error")
        # If Markdown parsing fails, retry as plain text
        if "parse" in err.lower():
            result = _api_call("sendMessage", {
                "chat_id": target_chat,
                "text": text,
            })
            if result.get("ok"):
                return {"success": True, "message": "Message sent to Telegram (plain text)"}
        return {"success": False, "message": f"Telegram error: {err}"}


def send_document(content: str, filename: str, caption: str = "", chat_id: str = None) -> dict:
    """
    Send a text file as a Telegram document.

    Args:
        content: File content as string
        filename: Name for the file
        caption: Optional caption

    Returns:
        dict with 'success' and 'message'
    """
    target_chat = chat_id or TELEGRAM_CHAT_ID
    if not target_chat or not TELEGRAM_BOT_TOKEN:
        return {"success": False, "message": "Telegram not configured"}

    url = TELEGRAM_API_URL.format(token=TELEGRAM_BOT_TOKEN, method="sendDocument")
    try:
        files = {"document": (filename, content.encode("utf-8"), "text/plain")}
        data = {"chat_id": target_chat}
        if caption:
            data["caption"] = caption[:1024]

        response = httpx.post(url, data=data, files=files, timeout=30.0)
        result = response.json()

        if result.get("ok"):
            return {"success": True, "message": f"Document '{filename}' sent to Telegram"}
        else:
            return {"success": False, "message": f"Failed: {result.get('description', 'Unknown')}"}
    except Exception as e:
        return {"success": False, "message": f"Error: {str(e)}"}


def send_notification(title: str, body: str, avatar: str = "", chat_id: str = None) -> dict:
    """
    Send a formatted notification from a DEV avatar.

    Args:
        title: Notification title
        body: Notification body
        avatar: Avatar name (for formatting)
    """
    text = f"⚡ *DEV Notification*\n"
    if avatar:
        text += f"🤖 {avatar}\n"
    text += f"━━━━━━━━━━━━━━━━━━\n"
    text += f"*{title}*\n\n"
    text += body

    return send_message(text, chat_id=chat_id)


def get_bot_info() -> dict:
    """Get information about the configured Telegram bot."""
    result = _api_call("getMe", {})
    if result.get("ok"):
        bot = result.get("result", {})
        return {
            "success": True,
            "name": bot.get("first_name", "Unknown"),
            "username": bot.get("username", ""),
        }
    return {"success": False, "name": "", "username": ""}


def test_telegram_connection() -> tuple:
    """Test Telegram bot connection. Returns (success, message)."""
    if not is_telegram_configured():
        return False, "Not configured"
    info = get_bot_info()
    if info.get("success"):
        return True, f"Connected as @{info['username']}"
    return False, "Failed to connect"
