from fastapi import APIRouter
from pydantic import BaseModel

from app.services.orchestrator import process_message

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    reply = process_message(request.message)

    return ChatResponse(
        reply=reply
    )