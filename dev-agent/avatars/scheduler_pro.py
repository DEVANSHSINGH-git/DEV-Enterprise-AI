"""
DEV — Scheduler Pro Avatar
Natural language meeting scheduling and calendar management.
Integrations: Google Calendar, Gmail (invites), Telegram.
"""
import streamlit as st
import json
from datetime import datetime
from avatars.base_avatar import BaseAvatar


class SchedulerProAvatar(BaseAvatar):
    def __init__(self):
        super().__init__("scheduler_pro")

    def render_extra_ui(self):
        """Render scheduling-specific UI controls."""
        st.markdown(
            "<p style='color: #9ca3af; font-size: 0.85rem;'>"
            "💡 Just type naturally: <em>\"Set up a 1hr meeting with Rahul next Tuesday at 3pm about Q3 planning\"</em>"
            "</p>",
            unsafe_allow_html=True,
        )

        col1, col2 = st.columns(2)
        with col1:
            st.selectbox(
                "Default Meeting Type",
                ["Google Meet", "Zoom", "In-Person", "Phone Call", "Microsoft Teams"],
                key="meeting_type",
            )
        with col2:
            st.selectbox(
                "Timezone",
                ["IST (UTC+5:30)", "EST (UTC-5)", "PST (UTC-8)", "GMT (UTC+0)", "CET (UTC+1)"],
                key="meeting_tz",
            )

        # Calendar integration
        st.markdown("<p style='color: #6b7280; font-size: 0.75rem; margin-top: 0.5rem;'>📅 Integrations:</p>",
                    unsafe_allow_html=True)
        col_c, col_g, col_t = st.columns(3)
        with col_c:
            from integrations.google_calendar import is_calendar_configured
            from integrations.google_oauth import is_google_connected
            cal_ready = is_calendar_configured() and is_google_connected()
            st.checkbox("Add to Calendar", key="add_to_calendar", disabled=not cal_ready,
                        help="Create Google Calendar event" if cal_ready else "Connect Google OAuth in Settings")
        with col_g:
            from integrations.gmail_service import is_gmail_configured
            gmail_ready = is_gmail_configured() and is_google_connected()
            st.checkbox("Email Invite", key="send_invite_email", disabled=not gmail_ready,
                        help="Send invite via Gmail" if gmail_ready else "Connect Google OAuth in Settings")
        with col_t:
            from integrations.telegram_bot import is_telegram_configured
            st.checkbox("Notify Telegram", key="notify_telegram_cal", disabled=not is_telegram_configured(),
                        help="Send to Telegram" if is_telegram_configured() else "Set TELEGRAM_BOT_TOKEN in .env")

        # Show upcoming events if calendar connected
        if cal_ready:
            with st.expander("📋 Upcoming Events", expanded=False):
                from integrations.google_calendar import get_upcoming_events
                events = get_upcoming_events(max_results=5)
                if events:
                    for ev in events:
                        st.markdown(f"**{ev['summary']}** — {ev['start']}")
                else:
                    st.info("No upcoming events found")

    def process_input(self, user_message: str, context: str = ""):
        """Add date context for natural language parsing."""
        meeting_type = st.session_state.get("meeting_type", "Google Meet")
        tz = st.session_state.get("meeting_tz", "IST (UTC+5:30)")
        today = datetime.now().strftime("%A, %B %d, %Y")

        create_event = st.session_state.get("add_to_calendar", False)

        prefix = (
            f"Today's date: {today}\n"
            f"Default meeting platform: {meeting_type}\n"
            f"Timezone: {tz}\n\n"
            "Parse the following meeting request and provide structured output:\n\n"
        )

        if create_event:
            prefix += (
                "\nALSO output a JSON block at the end with the parsed event data in this exact format:\n"
                "```json\n"
                '{"title": "...", "date": "YYYY-MM-DD", "start_time": "HH:MM", '
                '"end_time": "HH:MM", "attendees": ["email1@...", ...], '
                '"location": "...", "description": "..."}\n'
                "```\n\n"
            )

        return prefix + user_message, context

    def post_process(self, response: str) -> str:
        """After response, create calendar event and send notifications."""
        results = []

        # Try to extract JSON event data from response
        if st.session_state.get("add_to_calendar"):
            event_data = self._extract_event_json(response)
            if event_data:
                from integrations.google_calendar import parse_and_create_event
                tz_map = {
                    "IST (UTC+5:30)": "Asia/Kolkata",
                    "EST (UTC-5)": "America/New_York",
                    "PST (UTC-8)": "America/Los_Angeles",
                    "GMT (UTC+0)": "Europe/London",
                    "CET (UTC+1)": "Europe/Berlin",
                }
                event_data["timezone"] = tz_map.get(
                    st.session_state.get("meeting_tz", "IST (UTC+5:30)"),
                    "Asia/Kolkata"
                )
                result = parse_and_create_event(event_data)
                results.append(f"📅 Calendar: {result['message']}")

        if st.session_state.get("notify_telegram_cal"):
            from integrations.telegram_bot import send_message as tg_send
            result = tg_send(f"📅 *Scheduler Pro*\n\n{response[:1000]}")
            results.append(f"✈️ Telegram: {result['message']}")

        if results:
            st.toast("\n".join(results), icon="📅")

        return response

    def _extract_event_json(self, text: str) -> dict:
        """Try to extract JSON event data from the LLM response."""
        try:
            # Look for JSON block in the response
            import re
            json_match = re.search(r'```json\s*(\{.*?\})\s*```', text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group(1))

            # Try finding raw JSON
            json_match = re.search(r'\{[^{}]*"title"[^{}]*\}', text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group(0))
        except (json.JSONDecodeError, AttributeError):
            pass
        return {}
