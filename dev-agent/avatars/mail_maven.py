"""
DEV — Mail Maven Avatar
Professional email drafting with tone control.
Integrations: Gmail (send/draft), Telegram, WhatsApp.
"""
import streamlit as st
from avatars.base_avatar import BaseAvatar


class MailMavenAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("mail_maven")
        self.tones = ["Formal", "Friendly", "Assertive", "Apologetic"]
        self.modes = ["Write Email", "Reply to Email", "Subject Line Suggestions"]

    def render_extra_ui(self):
        """Render email-specific UI controls."""
        col1, col2 = st.columns(2)
        with col1:
            st.selectbox(
                "Email Mode",
                self.modes,
                key="email_mode",
            )
        with col2:
            st.selectbox(
                "Tone",
                self.tones,
                key="email_tone",
            )

        if st.session_state.get("email_mode") == "Reply to Email":
            st.text_area(
                "Paste the email you received",
                key="received_email",
                height=120,
                placeholder="Paste the email you want to reply to...",
            )

        # Integration actions
        st.markdown("<p style='color: #6b7280; font-size: 0.75rem; margin-top: 0.5rem;'>📤 Send Output Via:</p>",
                    unsafe_allow_html=True)
        col_g, col_t, col_w = st.columns(3)
        with col_g:
            from integrations.gmail_service import is_gmail_configured
            from integrations.google_oauth import is_google_connected
            gmail_ready = is_gmail_configured() and is_google_connected()
            st.checkbox("Gmail", key="send_via_gmail", disabled=not gmail_ready,
                        help="Send via Gmail" if gmail_ready else "Connect Google OAuth in Settings")
        with col_t:
            from integrations.telegram_bot import is_telegram_configured
            st.checkbox("Telegram", key="send_via_telegram", disabled=not is_telegram_configured(),
                        help="Send via Telegram" if is_telegram_configured() else "Set TELEGRAM_BOT_TOKEN in .env")
        with col_w:
            from integrations.whatsapp_service import is_whatsapp_configured
            st.checkbox("WhatsApp", key="send_via_whatsapp", disabled=not is_whatsapp_configured(),
                        help="Send via WhatsApp" if is_whatsapp_configured() else "Set Twilio keys in .env")

        if st.session_state.get("send_via_gmail"):
            st.text_input("Recipient Email", key="gmail_recipient",
                          placeholder="recipient@example.com")

    def process_input(self, user_message: str, context: str = ""):
        """Add tone and mode context."""
        mode = st.session_state.get("email_mode", "Write Email")
        tone = st.session_state.get("email_tone", "Formal")

        if mode == "Reply to Email":
            received = st.session_state.get("received_email", "")
            if received:
                context = f"Email received that needs a reply:\n\n{received}"
            prefix = f"Generate 3 reply options in {tone} tone for this email.\n\n"
        elif mode == "Subject Line Suggestions":
            prefix = f"Generate 5 compelling email subject lines for:\n\n"
        else:
            prefix = f"Write a professional email in {tone} tone based on these points:\n\n"

        return prefix + user_message, context

    def post_process(self, response: str) -> str:
        """After receiving AI response, send via selected channels."""
        results = []

        if st.session_state.get("send_via_gmail"):
            recipient = st.session_state.get("gmail_recipient", "")
            if recipient:
                from integrations.gmail_service import create_draft
                result = create_draft(
                    to=recipient,
                    subject="[DEV] Email Draft",
                    body=response,
                )
                results.append(f"📧 Gmail: {result['message']}")

        if st.session_state.get("send_via_telegram"):
            from integrations.telegram_bot import send_message as tg_send
            result = tg_send(f"📧 *Mail Maven Output*\n\n{response}")
            results.append(f"✈️ Telegram: {result['message']}")

        if st.session_state.get("send_via_whatsapp"):
            from integrations.whatsapp_service import send_message as wa_send
            result = wa_send(f"📧 Mail Maven Output\n\n{response}")
            results.append(f"💬 WhatsApp: {result['message']}")

        if results:
            st.toast("\n".join(results), icon="📤")

        return response
