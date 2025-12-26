from pydantic import BaseModel

class ChatRequest(BaseModel):
    session_id: str
    mode: str        # "CHAT" | "LEARNING"
    text: str
