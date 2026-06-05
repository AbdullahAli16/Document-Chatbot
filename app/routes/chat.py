from app.services.rag_service import get_answer
from fastapi import APIRouter
from pydantic import BaseModel

class ChatRequest(BaseModel):
    query:str

router= APIRouter()

@router.post("/chat")
async def chat(request: ChatRequest):
    answer=get_answer(request.query)
    return {"Reply":answer}
    