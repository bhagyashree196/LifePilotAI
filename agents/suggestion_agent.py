# agents/suggestion_agent.py

from vertex_ai.gemini import generate_response


def get_suggestion(user_input: str):

    prompt = f"""
    User asked: {user_input}

    Give a helpful and short response like a smart assistant.
    """

    return generate_response(prompt)