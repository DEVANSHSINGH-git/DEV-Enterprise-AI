"""
DEV — LLM Router
Routes requests to the appropriate LLM provider via LiteLLM.
"""
import os
import ssl
import litellm
from config.settings import (
    GROQ_API_KEY, GEMINI_API_KEY, OPENAI_API_KEY, ANTHROPIC_API_KEY,
    DEFAULT_MAX_TOKENS, DEFAULT_TEMPERATURE, APP_ENV
)

# Configure LiteLLM
litellm.drop_params = True

# Disable SSL verification in development (corporate/proxy networks)
if APP_ENV == "development":
    litellm.ssl_verify = False
    ssl._create_default_https_context = ssl._create_unverified_context

# Set API keys in environment (LiteLLM reads from env)
if GROQ_API_KEY:
    os.environ["GROQ_API_KEY"] = GROQ_API_KEY
if GEMINI_API_KEY:
    os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY
if OPENAI_API_KEY:
    os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
if ANTHROPIC_API_KEY:
    os.environ["ANTHROPIC_API_KEY"] = ANTHROPIC_API_KEY


def chat_completion(messages: list, model: str = None, max_tokens: int = None,
                    temperature: float = None, stream: bool = False):
    """
    Send a chat completion request via LiteLLM.

    Args:
        messages: List of message dicts [{"role": "...", "content": "..."}]
        model: Model identifier (e.g., "groq/llama-3.1-70b-versatile")
        max_tokens: Max response tokens
        temperature: Sampling temperature
        stream: Whether to stream the response

    Returns:
        If stream=False: Complete response object
        If stream=True: Generator yielding response chunks
    """
    if model is None:
        from config.settings import get_default_model
        model = get_default_model()
        if model is None:
            raise ValueError("No LLM API key configured. Please add at least one API key to .env")

    max_tokens = max_tokens or DEFAULT_MAX_TOKENS
    temperature = temperature if temperature is not None else DEFAULT_TEMPERATURE

    try:
        response = litellm.completion(
            model=model,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
            stream=stream,
        )
        return response
    except litellm.exceptions.AuthenticationError:
        raise ValueError(f"Invalid API key for model: {model}. Check your .env file.")
    except litellm.exceptions.RateLimitError:
        raise ValueError(f"Rate limit reached for {model}. Wait a moment and retry.")
    except Exception as e:
        raise ValueError(f"LLM Error ({model}): {str(e)}")


def stream_chat(messages: list, model: str = None, max_tokens: int = None,
                temperature: float = None):
    """
    Stream a chat completion, yielding text chunks.

    Yields:
        str: Text chunks as they arrive
    """
    try:
        response = chat_completion(
            messages=messages,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            stream=True,
        )
        for chunk in response:
            if chunk and chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
    except ValueError:
        raise
    except Exception as e:
        yield f"\n\n**Error:** {str(e)}"


def count_response_tokens(response) -> int:
    """Extract token count from a LiteLLM response."""
    try:
        if hasattr(response, "usage") and response.usage:
            return response.usage.total_tokens
    except Exception:
        pass
    return 0


def get_model_display_name(model_id: str) -> str:
    """Get a human-readable name for a model ID."""
    names = {
        "groq/llama-3.3-70b-versatile": "Llama 3.3 70B (Groq)",
        "groq/llama-3.1-8b-instant": "Llama 3.1 8B (Groq)",
        "groq/qwen/qwen3-32b": "Qwen3 32B (Groq)",
        "gemini/gemini-2.0-flash": "Gemini 2.0 Flash",
        "gemini/gemini-1.5-flash": "Gemini 1.5 Flash",
        "gpt-4o-mini": "GPT-4o Mini",
        "claude-3-5-haiku-20241022": "Claude 3.5 Haiku",
    }
    return names.get(model_id, model_id)
