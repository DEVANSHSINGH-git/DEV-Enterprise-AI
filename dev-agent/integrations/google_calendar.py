"""
DEV — Google Calendar Integration
Create, read, and manage calendar events for Scheduler Pro.
"""
from datetime import datetime, timedelta
from config.settings import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_API_KEY


def is_calendar_configured() -> bool:
    """Check if Google Calendar API is usable."""
    return bool(GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET)


def is_calendar_api_available() -> bool:
    """Check if Google API key is set for basic operations."""
    return bool(GOOGLE_API_KEY)


def _get_calendar_service():
    """Build Calendar API service from session OAuth credentials."""
    import streamlit as st

    creds = st.session_state.get("google_credentials")
    if not creds:
        return None

    try:
        from googleapiclient.discovery import build
        from google.oauth2.credentials import Credentials

        credentials = Credentials(
            token=creds.get("token"),
            refresh_token=creds.get("refresh_token"),
            token_uri="https://oauth2.googleapis.com/token",
            client_id=GOOGLE_CLIENT_ID,
            client_secret=GOOGLE_CLIENT_SECRET,
            scopes=["https://www.googleapis.com/auth/calendar",
                     "https://www.googleapis.com/auth/calendar.events"],
        )
        service = build("calendar", "v3", credentials=credentials)
        return service
    except Exception:
        return None


def create_event(
    summary: str,
    start_time: str,
    end_time: str,
    description: str = "",
    location: str = "",
    attendees: list = None,
    timezone: str = "Asia/Kolkata",
    meeting_link: bool = True,
) -> dict:
    """
    Create a Google Calendar event.

    Args:
        summary: Event title
        start_time: ISO format datetime string (e.g., "2026-04-10T14:00:00")
        end_time: ISO format datetime string
        description: Event description/notes
        location: Physical or virtual location
        attendees: List of email addresses
        timezone: IANA timezone
        meeting_link: Whether to auto-add Google Meet link

    Returns:
        dict with 'success' (bool), 'message' (str), 'event_link' (str)
    """
    service = _get_calendar_service()
    if not service:
        return {
            "success": False,
            "message": "Google Calendar not connected. Sign in with Google OAuth to create events.",
            "event_link": "",
        }

    try:
        event_body = {
            "summary": summary,
            "description": description,
            "start": {
                "dateTime": start_time,
                "timeZone": timezone,
            },
            "end": {
                "dateTime": end_time,
                "timeZone": timezone,
            },
            "reminders": {
                "useDefault": False,
                "overrides": [
                    {"method": "popup", "minutes": 15},
                ],
            },
        }

        if location:
            event_body["location"] = location

        if attendees:
            event_body["attendees"] = [{"email": e} for e in attendees if e]

        if meeting_link:
            event_body["conferenceData"] = {
                "createRequest": {
                    "requestId": f"dev-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "conferenceSolutionKey": {"type": "hangoutsMeet"},
                }
            }

        event = service.events().insert(
            calendarId="primary",
            body=event_body,
            conferenceDataVersion=1 if meeting_link else 0,
            sendNotifications=True,
        ).execute()

        event_link = event.get("htmlLink", "")
        meet_link = event.get("conferenceData", {}).get("entryPoints", [{}])[0].get("uri", "")

        msg = f"Event created: {summary}"
        if meet_link:
            msg += f"\nGoogle Meet: {meet_link}"
        if event_link:
            msg += f"\nCalendar link: {event_link}"

        return {
            "success": True,
            "message": msg,
            "event_link": event_link,
            "meet_link": meet_link,
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to create event: {str(e)}",
            "event_link": "",
        }


def get_upcoming_events(max_results: int = 10) -> list:
    """
    Get upcoming calendar events.

    Returns:
        List of dicts with summary, start, end, link
    """
    service = _get_calendar_service()
    if not service:
        return []

    try:
        now = datetime.utcnow().isoformat() + "Z"
        result = service.events().list(
            calendarId="primary",
            timeMin=now,
            maxResults=max_results,
            singleEvents=True,
            orderBy="startTime",
        ).execute()

        events = []
        for item in result.get("items", []):
            start = item.get("start", {})
            start_time = start.get("dateTime", start.get("date", ""))
            end = item.get("end", {})
            end_time = end.get("dateTime", end.get("date", ""))

            events.append({
                "summary": item.get("summary", "(No title)"),
                "start": start_time,
                "end": end_time,
                "location": item.get("location", ""),
                "link": item.get("htmlLink", ""),
                "attendees": [a.get("email") for a in item.get("attendees", [])],
            })

        return events
    except Exception:
        return []


def check_conflicts(start_time: str, end_time: str, timezone: str = "Asia/Kolkata") -> list:
    """
    Check for scheduling conflicts in the given time range.

    Returns:
        List of conflicting event summaries
    """
    service = _get_calendar_service()
    if not service:
        return []

    try:
        body = {
            "timeMin": start_time,
            "timeMax": end_time,
            "timeZone": timezone,
            "items": [{"id": "primary"}],
        }
        result = service.freebusy().query(body=body).execute()
        busy_times = result.get("calendars", {}).get("primary", {}).get("busy", [])

        if busy_times:
            # Get actual event names for the conflicts
            events = service.events().list(
                calendarId="primary",
                timeMin=start_time,
                timeMax=end_time,
                singleEvents=True,
                orderBy="startTime",
            ).execute()
            return [e.get("summary", "Busy") for e in events.get("items", [])]

        return []
    except Exception:
        return []


def parse_and_create_event(parsed_data: dict) -> dict:
    """
    Create an event from LLM-parsed natural language data.

    Expected parsed_data keys:
        title, date, start_time, end_time, attendees, location, description
    """
    title = parsed_data.get("title", "Meeting")
    date = parsed_data.get("date", datetime.now().strftime("%Y-%m-%d"))
    start = parsed_data.get("start_time", "10:00")
    end = parsed_data.get("end_time", "11:00")
    attendees = parsed_data.get("attendees", [])
    location = parsed_data.get("location", "")
    description = parsed_data.get("description", "")
    timezone = parsed_data.get("timezone", "Asia/Kolkata")

    start_dt = f"{date}T{start}:00"
    end_dt = f"{date}T{end}:00"

    return create_event(
        summary=title,
        start_time=start_dt,
        end_time=end_dt,
        description=description,
        location=location,
        attendees=attendees,
        timezone=timezone,
    )
