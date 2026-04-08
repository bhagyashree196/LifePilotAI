# models/schema.py

from pydantic import BaseModel


class UserRequest(BaseModel):
    user_input: str


class AIResponse(BaseModel):
    status: str
    reply: str