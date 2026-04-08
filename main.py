# main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os

# Import your main agent
from agents.main_agent import handle

app = FastAPI(title="LifePilotAI")

# 🔹 Allow frontend to connect (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins (frontend)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 📩 Request Schema
class UserRequest(BaseModel):
    user_input: str

# 🔹 Serve frontend files
# Static files for CSS and JS
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Serve index.html at root
@app.get("/")
def root():
    return FileResponse(os.path.join("frontend", "index.html"))

# 🤖 AI endpoint
@app.post("/ask")
def ask_ai(request: UserRequest):
    try:
        user_input = request.user_input

        # Call main agent
        response = handle(user_input)

        return {
            "status": "success",
            "input": user_input,
            "reply": response
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

# 📋 Optional: Health check
@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))  # Cloud Run provides this
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=port)