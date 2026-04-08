# agents/calendar_agent.py

from vertex_ai.gemini import generate_response


def create_schedule(user_input: str):

    prompt = f"""
    Create a simple daily schedule for the following request:
    {user_input}

    Keep it short and clear with time slots.
    """

    response = generate_response(prompt)

    return "📅 Your Schedule:\n\n" + response