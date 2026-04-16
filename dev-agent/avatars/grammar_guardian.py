"""
DEV — Grammar Guardian Avatar
Grammar correction, tone adjustment, and readability analysis.
"""
import streamlit as st
from avatars.base_avatar import BaseAvatar


class GrammarGuardianAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("grammar_guardian")
        self.tone_options = [
            "Keep Original", "Make Formal", "Make Casual",
            "Make Technical", "Simplify"
        ]

    def render_extra_ui(self):
        """Render grammar-specific UI controls."""
        col1, col2 = st.columns(2)
        with col1:
            st.selectbox(
                "Tone Adjustment",
                self.tone_options,
                key="grammar_tone",
            )
        with col2:
            st.checkbox("Show readability stats", value=True, key="grammar_stats")

        uploaded = st.file_uploader(
            "Upload text file (optional)",
            type=["txt", "docx", "md"],
            key="grammar_upload",
        )
        if uploaded:
            from integrations.file_parser import parse_file
            content = parse_file(uploaded)
            if content:
                st.session_state["grammar_text"] = content
                with st.expander("📄 Uploaded text", expanded=False):
                    st.text(content[:2000])

    def process_input(self, user_message: str, context: str = ""):
        """Add tone and preferences."""
        tone = st.session_state.get("grammar_tone", "Keep Original")
        show_stats = st.session_state.get("grammar_stats", True)

        prefix = ""
        if tone != "Keep Original":
            prefix += f"Adjust tone to: {tone}\n"
        if show_stats:
            prefix += "Include readability statistics.\n"
        prefix += "\nCorrect and improve the following text:\n\n"

        # Include uploaded text
        doc_text = st.session_state.get("grammar_text", "")
        if doc_text:
            context = doc_text
            st.session_state["grammar_text"] = ""

        return prefix + user_message, context
