"""
Chat API Router
Handles conversational queries about crops, diseases, pesticides, and farming.
"""

from typing import List, Dict
from fastapi import APIRouter
from pydantic import BaseModel
from server.engine.chat_engine import generate_response

router = APIRouter(prefix="/api", tags=["chat"])


class ChatRequest(BaseModel):
    message: str
    language: str = "en"


class ChatResponse(BaseModel):
    response: str
    suggestions: List[str] = []
    related_diseases: List[Dict] = []
    recommended_pesticides: List[Dict] = []
    detected_entities: Dict = {}


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process a chat message and return an intelligent agricultural response.
    
    The engine:
    1. Extracts crops, intents, and symptoms from the message
    2. Cross-references crop, disease, and pesticide databases
    3. Returns structured advice with actionable recommendations
    """
    result = generate_response(request.message, request.language)
    return ChatResponse(**result)
