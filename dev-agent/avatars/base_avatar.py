"""
DEV — Base Avatar Class
All avatars inherit from this for consistent behavior.
"""
import streamlit as st
from config.avatars import get_avatar
from llm.prompts import get_system_prompt
from llm.streaming import get_streaming_response, build_messages
from database.audit import log_action
from database.conversations import save_conversation
from utils.token_counter import estimate_tokens


class BaseAvatar:
    """Base class for all DEV avatars."""

    def __init__(self, avatar_id: str):
        self.avatar_id = avatar_id
        self.config = get_avatar(avatar_id)
        self.system_prompt = get_system_prompt(avatar_id)
        self.name = self.config.get("name", "Assistant")
        self.emoji = self.config.get("emoji", "🤖")
        self.default_model = self.config.get("default_model", "groq/llama-3.1-70b-versatile")
        self.fallback_model = self.config.get("fallback_model", "")

    def get_model(self) -> str:
        """Get the current model (user override or default)."""
        return st.session_state.get("selected_model", self.default_model)

    def process_input(self, user_message: str, context: str = "") -> str:
        """
        Process a user message and return a streaming response.
        Override in subclasses for avatar-specific pre/post processing.
        """
        return user_message, context

    def get_extra_context(self) -> str:
        """Override in subclasses to add extra context (e.g., uploaded file content)."""
        return ""

    def render_extra_ui(self):
        """Override in subclasses to add avatar-specific UI elements."""
        pass

    def post_process(self, response: str) -> str:
        """Override in subclasses for avatar-specific post-processing."""
        return response

    def chat(self, user_message: str, chat_history: list, context: str = ""):
        """
        Main chat method — handles the full request/response cycle.
        Returns a generator for streaming.
        """
        # Pre-process
        processed_message, processed_context = self.process_input(user_message, context)

        # Add any extra context from avatar-specific sources
        extra = self.get_extra_context()
        if extra:
            processed_context = f"{processed_context}\n\n{extra}" if processed_context else extra

        # Build messages
        messages = build_messages(
            system_prompt=self.system_prompt,
            chat_history=chat_history,
            user_message=processed_message,
            context=processed_context,
        )

        # Get streaming response
        model = self.get_model()
        return get_streaming_response(messages=messages, model=model)

    def log(self, user_message: str, tokens: int = 0):
        """Log the interaction for audit."""
        log_action(
            user_id=st.session_state.get("user_id", "anonymous"),
            user_email=st.session_state.get("user_email", "anonymous"),
            avatar=self.avatar_id,
            model=self.get_model(),
            tokens_used=tokens,
            action="chat_query",
            metadata={"message_preview": user_message[:100]},
        )
