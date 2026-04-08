# agents/notes_agent.py

from tools.notes_tool import save_note, get_notes


def add_note(user_input: str):
    clean_note = user_input.replace("add note", "").strip()

    note = {"note": clean_note}
    save_note(note)

    return "📝 saved!"


def view_notes():
    notes = get_notes()

    if not notes:
        return "No notes available."

    result = "🗒️ Your Notes:\n"
    for i, n in enumerate(notes, 1):
        result += f"{i}. {n.get('note')}\n"

    return result