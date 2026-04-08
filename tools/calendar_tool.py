# tools/calendar_tool.py

from database.db import save, get_all

COLLECTION_NAME = "calendar"


def save_event(event: dict):
    """
    Save a calendar event or schedule to Firestore
    Example:
    {
        "title": "Study Plan",
        "schedule": "10 AM - Study AI\n2 PM - Revision",
    }
    """
    try:
        save(COLLECTION_NAME, event)
        return "Event saved successfully"
    except Exception as e:
        return f"Error saving event: {str(e)}"


def get_events():
    """
    Retrieve all calendar events
    """
    try:
        return get_all(COLLECTION_NAME)
    except Exception as e:
        return []


def format_events():
    """
    Format events nicely for UI display
    """
    events = get_events()

    if not events:
        return "📭 No schedules found."

    result = "📅 Your Saved Schedules:\n\n"

    for i, event in enumerate(events, 1):
        title = event.get("title", "Untitled")
        schedule = event.get("schedule", "")

        result += f"{i}. {title}\n{schedule}\n\n"

    return result