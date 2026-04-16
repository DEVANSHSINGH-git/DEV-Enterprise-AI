"""
DEV — Deck Designer Avatar
Presentation outline generation with McKinsey-style structure.
"""
import streamlit as st
from avatars.base_avatar import BaseAvatar


class DeckDesignerAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("deck_designer")
        self.audiences = ["C-Suite / Board", "Internal Team", "Client / External", "Investors", "All-Hands"]
        self.industries = [
            "Technology", "Finance/Banking", "Healthcare", "Consulting",
            "E-commerce", "Manufacturing", "Education", "General"
        ]

    def render_extra_ui(self):
        """Render presentation-specific UI controls."""
        col1, col2, col3 = st.columns(3)
        with col1:
            st.selectbox("Audience", self.audiences, key="deck_audience")
        with col2:
            st.selectbox("Industry", self.industries, key="deck_industry")
        with col3:
            st.number_input("Number of slides", min_value=5, max_value=30, value=10, key="deck_slides")

        uploaded = st.file_uploader(
            "Upload brief/reference document (optional)",
            type=["pdf", "docx", "txt"],
            key="deck_upload",
        )
        if uploaded:
            from integrations.file_parser import parse_file
            content = parse_file(uploaded)
            if content:
                st.session_state["deck_doc"] = content

    def process_input(self, user_message: str, context: str = ""):
        """Add audience and formatting context."""
        audience = st.session_state.get("deck_audience", "Internal Team")
        industry = st.session_state.get("deck_industry", "General")
        slides = st.session_state.get("deck_slides", 10)

        prefix = f"Create a {slides}-slide presentation outline.\nAudience: {audience}\nIndustry: {industry}\n\n"

        doc = st.session_state.get("deck_doc", "")
        if doc:
            context = f"Reference document:\n\n{doc}"
            st.session_state["deck_doc"] = ""

        return prefix + user_message, context
