# agents/task_agent.py

from tools.task_tool import save_task, get_tasks


def add_task(user_input: str):
    clean_task = user_input.replace("add task", "").strip()

    task = {"task": clean_task}
    save_task(task)

    return "✅ Task added successfully!"

def view_tasks():
    tasks = get_tasks()

    if not tasks:
        return "No tasks found."

    result = "📋 Your Tasks:\n"
    for i, t in enumerate(tasks, 1):
        result += f"{i}. {t.get('task')}\n"

    return result