from app.services.pdf_service import extract_text,chunk_text
from app.services.embedding_service import embed_and_store
from fastapi import APIRouter,UploadFile,File, HTTPException



router= APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are accepted")

    file_bytes= await file.read()
    text= extract_text(file_bytes)
    chunks= chunk_text(text)
    embed_and_store(chunks)
    return {"message":"Text converted into vector chunks and stored successfully"}


