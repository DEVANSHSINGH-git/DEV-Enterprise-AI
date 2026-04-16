"""
DEV — Export Utilities
Export chat conversations as Markdown or text files.
"""
import io
from datetime import datetime


def export_as_markdown(messages: list, avatar_name: str = "DEV",
                       title: str = "Conversation") -> str:
    """
    Export chat messages as a Markdown string.

    Args:
        messages: List of message dicts with "role" and "content"
        avatar_name: Name of the avatar used
        title: Conversation title

    Returns:
        Markdown-formatted string
    """
    lines = [
        f"# {title}",
        f"**Avatar:** {avatar_name}",
        f"**Exported:** {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"**Messages:** {len(messages)}",
        "",
        "---",
        "",
    ]

    for msg in messages:
        role = msg.get("role", "unknown")
        content = msg.get("content", "")

        if role == "user":
            lines.append(f"### 👤 You")
        elif role == "assistant":
            lines.append(f"### 🤖 {avatar_name}")
        else:
            lines.append(f"### {role.title()}")

        lines.append(content)
        lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def export_as_text(messages: list, avatar_name: str = "DEV") -> str:
    """Export chat messages as plain text."""
    lines = []
    for msg in messages:
        role = "You" if msg.get("role") == "user" else avatar_name
        content = msg.get("content", "")
        lines.append(f"[{role}]:")
        lines.append(content)
        lines.append("")
    return "\n".join(lines)


def get_download_buffer(content: str, filename: str) -> io.BytesIO:
    """Create a downloadable buffer from string content."""
    buffer = io.BytesIO()
    buffer.write(content.encode("utf-8"))
    buffer.seek(0)
    return buffer
