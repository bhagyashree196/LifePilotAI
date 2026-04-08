# agents/main_agent.py

from agents.task_agent import add_task, view_tasks
from agents.notes_agent import add_note, view_notes
from agents.calendar_agent import create_schedule
from agents.suggestion_agent import get_suggestion


def handle(user_input: str):

    user_input = user_input.lower()

    # 🔹 Task related
    if "task" in user_input or "todo" in user_input:
        if "view" in user_input or "show" in user_input:
            return view_tasks()
        else:
            return add_task(user_input)

    # 🔹 Notes
    elif "note" in user_input:
        if "view" in user_input or "show" in user_input:
            return view_notes()
        else:
            return add_note(user_input)

    # 🔹 Schedule / calendar
    elif "schedule" in user_input or "plan" in user_input:
        return create_schedule(user_input)

    # 🔹 Default → AI suggestion
    else:
        return get_suggestion(user_input)