from app.services.pdf_service import extract_text,chunk_text
from app.services.embedding_service import embed_and_store
from fastapi import APIRouter,UploadFile,File, HTTPException
import uuid


router= APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are accepted")

    file_bytes= await file.read()
    text= extract_text(file_bytes)
    chunks= chunk_text(text)
    session_id=str(uuid.uuid4())
    embed_and_store(chunks, session_id)
    return {"session_id":session_id,"message":"PDF processed successfully"}


