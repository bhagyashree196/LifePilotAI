# tools/task_tool.py

from database.db import save, get_all


COLLECTION_NAME = "tasks"


def save_task(task: dict):
    """
    Save a task to Firestore
    """
    save(COLLECTION_NAME, task)


def get_tasks():
    """
    Get all tasks from Firestore
    """
    return get_all(COLLECTION_NAME)