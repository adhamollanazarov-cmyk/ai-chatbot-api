from pydantic import BaseModel
from datetime import datetime
import uuid


class ChatRequest(BaseModel):
    message: str
    session_id: str = str(uuid.uuid4())  # Auto-generate if not provided

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Hello! What can you help me with?",
                "session_id": "my-session-123"
            }
        }


class ChatResponse(BaseModel):
    session_id: str
    message: str
    reply: str


class MessageResponse(BaseModel):
    id: int
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class SessionResponse(BaseModel):
    id: int
    session_id: str
    created_at: datetime

    class Config:
        from_attributes = True
