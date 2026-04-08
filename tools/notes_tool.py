# tools/notes_tool.py

from database.db import save, get_all


COLLECTION_NAME = "notes"


def save_note(note: dict):
    """
    Save a note to Firestore
    """
    save(COLLECTION_NAME, note)


def get_notes():
    """
    Get all notes from Firestore
    """
    return get_all(COLLECTION_NAME)