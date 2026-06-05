import fitz

def extract_text(file_bytes: bytes)-> str:    
    document= fitz.open(stream=file_bytes, filetype="pdf")
    text=""
    for page in document:
        text+=page.get_text()
    return text

def chunk_text(text:str , chunk_size=1000, overlap=100)-> list[str]:
    chunks=[]
    start=0
    while start<len(text):
        end= start+chunk_size
        chunks.append(text[start:end])
        start= end - overlap
    return chunks