# vertex_ai/gemini.py

import os
import vertexai
from vertexai.generative_models import GenerativeModel
from config import PROJECT_ID, LOCATION, MODEL_NAME, SERVICE_ACCOUNT_FILE


# 🔹 Initialize Vertex AI
model = None
try:
    vertexai.init(project=PROJECT_ID, location=LOCATION)

    # ✅ Use correct Gemini model
    model = GenerativeModel(MODEL_NAME)

    print("✅ Vertex AI initialized successfully")

except Exception as e:
    print("❌ Vertex AI Init Error:", e)
    model = None


def generate_response(prompt: str) -> str:
    """
    Generate response using Gemini (Vertex AI)
    """
    try:
        if model is None:
            return "⚠️ AI model not initialized"

        response = model.generate_content(prompt)

        # ✅ Safe response handling
        if response and hasattr(response, "text") and response.text:
            return response.text.strip()

        return "⚠️ No response generated."

    except Exception as e:
        print("❌ Gemini Error:", e)
        return f"⚠️ Error generating response: {str(e)}"