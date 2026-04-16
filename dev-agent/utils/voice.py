"""
DEV — Voice Assistant Module
Speech-to-Text (STT) and Text-to-Speech (TTS) for the personal voice assistant.

STT: Google Speech Recognition (free, English)
TTS: Google Text-to-Speech (gTTS, free, natural voice)
"""
import io
import re
import base64
import hashlib


def speech_to_text(audio_bytes: bytes) -> dict:
    """
    Convert recorded audio bytes (WAV) to text using Google Speech Recognition.

    Returns:
        dict with keys: success (bool), text (str), error (str|None)
    """
    import speech_recognition as sr

    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300
    recognizer.dynamic_energy_threshold = True

    try:
        audio_file = io.BytesIO(audio_bytes)
        with sr.AudioFile(audio_file) as source:
            audio_data = recognizer.record(source)

        text = recognizer.recognize_google(audio_data, language="en-US")
        return {"success": True, "text": text.strip(), "error": None}

    except sr.UnknownValueError:
        return {
            "success": False,
            "text": "",
            "error": "Could not understand audio. Please speak clearly and try again.",
        }
    except sr.RequestError as e:
        return {
            "success": False,
            "text": "",
            "error": f"Speech recognition service unavailable: {e}",
        }
    except Exception as e:
        return {
            "success": False,
            "text": "",
            "error": f"Voice processing error: {e}",
        }


def text_to_speech(text: str, lang: str = "en") -> bytes:
    """
    Convert text to MP3 audio bytes using Google Text-to-Speech.

    Args:
        text: The text to speak.
        lang: Language code (default: English).

    Returns:
        MP3 audio bytes, or empty bytes on failure.
    """
    from gtts import gTTS

    try:
        clean = _clean_text_for_tts(text)
        if not clean:
            return b""

        # gTTS limit is ~5000 chars for reliability
        if len(clean) > 5000:
            clean = clean[:5000] + "... Response truncated for audio playback."

        tts = gTTS(text=clean, lang=lang, slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return buf.read()
    except Exception:
        return b""


def get_audio_player_html(audio_bytes: bytes, autoplay: bool = False) -> str:
    """Generate an HTML5 audio player for TTS output."""
    if not audio_bytes:
        return ""
    b64 = base64.b64encode(audio_bytes).decode()
    auto = "autoplay" if autoplay else ""
    return (
        f'<audio {auto} controls style="width:100%;height:40px;margin-top:0.5rem;'
        f'border-radius:10px;opacity:0.92;">'
        f'<source src="data:audio/mp3;base64,{b64}" type="audio/mp3">'
        f"</audio>"
    )


def audio_hash(audio_bytes: bytes) -> str:
    """Return a short hash to detect duplicate recordings."""
    return hashlib.md5(audio_bytes).hexdigest()


# ── Internal helpers ──

def _clean_text_for_tts(text: str) -> str:
    """Strip Markdown / code artifacts so TTS reads naturally."""
    # Remove code blocks entirely (replace with spoken placeholder)
    text = re.sub(r"```[\s\S]*?```", " code block omitted ", text)
    # Remove inline code backticks
    text = re.sub(r"`([^`]+)`", r"\1", text)
    # Remove markdown headers
    text = re.sub(r"#+\s*", "", text)
    # Remove bold / italic markers
    text = re.sub(r"[*_~]{1,3}", "", text)
    # Convert markdown links to just the label
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # Remove HTML tags
    text = re.sub(r"<[^>]+>", "", text)
    # Collapse whitespace
    text = re.sub(r"\s+", " ", text).strip()
    return text
