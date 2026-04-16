"""
DEV — Streaming Response Handler
Handles streaming LLM responses for the Streamlit chat interface.
"""
from llm.router import stream_chat, chat_completion, count_response_tokens


def get_streaming_response(messages: list, model: str = None,
                           max_tokens: int = None, temperature: float = None):
    """
    Get a streaming response generator for Streamlit's st.write_stream().

    Args:
        messages: Full conversation messages including system prompt
        model: Model identifier
        max_tokens: Maximum response tokens
        temperature: Sampling temperature

    Returns:
        Generator yielding text chunks
    """
    return stream_chat(
        messages=messages,
        model=model,
        max_tokens=max_tokens,
        temperature=temperature,
    )


def get_complete_response(messages: list, model: str = None,
                          max_tokens: int = None, temperature: float = None) -> dict:
    """
    Get a complete (non-streaming) response.

    Returns:
        dict with "content" (str) and "tokens" (int)
    """
    try:
        response = chat_completion(
            messages=messages,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
            stream=False,
        )
        content = response.choices[0].message.content
        tokens = count_response_tokens(response)
        return {"content": content, "tokens": tokens}
    except ValueError:
        raise
    except Exception as e:
        return {"content": f"**Error:** {str(e)}", "tokens": 0}


def build_messages(system_prompt: str, chat_history: list,
                   user_message: str, context: str = "") -> list:
    """
    Build the messages array for an LLM request.

    Args:
        system_prompt: The avatar's system prompt
        chat_history: List of previous messages [{"role": "...", "content": "..."}]
        user_message: The new user message
        context: Optional additional context (file content, etc.)

    Returns:
        List of message dicts ready for the LLM
    """
    messages = [{"role": "system", "content": system_prompt}]

    # Add conversation history (last 10 exchanges to save tokens)
    recent_history = chat_history[-20:]  # 20 messages = 10 exchanges
    for msg in recent_history:
        messages.append({
            "role": msg["role"],
            "content": msg["content"],
        })

    # Build the user message with any additional context
    full_message = user_message
    if context:
        full_message = f"""Here is additional context for my request:

---
{context}
---

My request: {user_message}"""

    messages.append({"role": "user", "content": full_message})
    return messages
