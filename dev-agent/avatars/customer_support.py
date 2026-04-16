"""
DEV — Customer Support Agent Avatar
AI-powered customer support with ticket management, FAQ handling,
escalation workflows, and multi-channel response drafting.
"""
import streamlit as st
from avatars.base_avatar import BaseAvatar


class CustomerSupportAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("customer_support")
        self.ticket_types = [
            "General Inquiry",
            "Technical Issue",
            "Billing / Payment",
            "Account Access",
            "Feature Request",
            "Bug Report",
            "Complaint / Escalation",
        ]
        self.priorities = ["Low", "Medium", "High", "Urgent"]
        self.channels = ["Email", "Live Chat", "Phone Script", "Social Media"]
        self.tones = ["Professional", "Empathetic", "Concise", "Friendly"]

    def render_extra_ui(self):
        """Render customer-support-specific UI controls."""
        col1, col2 = st.columns(2)
        with col1:
            st.selectbox(
                "Ticket Type",
                self.ticket_types,
                key="cs_ticket_type",
            )
        with col2:
            st.selectbox(
                "Priority",
                self.priorities,
                index=1,
                key="cs_priority",
            )

        col3, col4 = st.columns(2)
        with col3:
            st.selectbox(
                "Response Channel",
                self.channels,
                key="cs_channel",
            )
        with col4:
            st.selectbox(
                "Tone",
                self.tones,
                key="cs_tone",
            )

        st.toggle(
            "Include FAQ suggestions",
            value=True,
            key="cs_include_faq",
            help="Append common FAQ answers if relevant",
        )

        st.toggle(
            "Generate follow-up template",
            value=False,
            key="cs_follow_up",
            help="Add a follow-up message template after the main response",
        )

    def process_input(self, user_message: str, context: str = ""):
        """Enrich the user message with support context."""
        ticket_type = st.session_state.get("cs_ticket_type", "General Inquiry")
        priority = st.session_state.get("cs_priority", "Medium")
        channel = st.session_state.get("cs_channel", "Email")
        tone = st.session_state.get("cs_tone", "Professional")
        include_faq = st.session_state.get("cs_include_faq", True)
        follow_up = st.session_state.get("cs_follow_up", False)

        prefix_parts = [
            f"Draft a {tone.lower()} customer support response for a {channel.lower()} channel.",
            f"Ticket type: {ticket_type} | Priority: {priority}.",
        ]

        if include_faq:
            prefix_parts.append(
                "If the query matches common FAQs, include a relevant FAQ section at the end."
            )
        if follow_up:
            prefix_parts.append(
                "After the main response, add a follow-up message template the agent can send 24-48 hours later."
            )

        prefix = " ".join(prefix_parts) + "\n\nCustomer message:\n"
        return prefix + user_message, context

    def get_extra_context(self) -> str:
        """Provide additional support context."""
        ticket_type = st.session_state.get("cs_ticket_type", "General Inquiry")
        priority = st.session_state.get("cs_priority", "Medium")
        return (
            f"Active support context — Ticket type: {ticket_type}, "
            f"Priority: {priority}. Follow company tone guidelines and "
            "ensure the response is empathetic, solution-oriented, and "
            "includes clear next steps for the customer."
        )

    def post_process(self, response: str) -> str:
        """Add support metadata footer."""
        channel = st.session_state.get("cs_channel", "Email")
        priority = st.session_state.get("cs_priority", "Medium")
        ticket_type = st.session_state.get("cs_ticket_type", "General Inquiry")

        footer = (
            f"\n\n---\n"
            f"📋 **Ticket Metadata** · Type: {ticket_type} · "
            f"Priority: {priority} · Channel: {channel}"
        )
        return response + footer
