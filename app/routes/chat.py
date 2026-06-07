from app.services.rag_service import get_answer
from fastapi import APIRouter
from pydantic import BaseModel
from fastapi.responses import StreamingResponse

class ChatRequest(BaseModel):
    query:str
    session_id:str

router= APIRouter()

@router.post("/chat")
async def chat(request: ChatRequest):
    answer=get_answer(request.query,request.session_id)
    return StreamingResponse(answer,media_type="text/plain")