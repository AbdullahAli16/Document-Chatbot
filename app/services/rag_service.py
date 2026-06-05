import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
from app.services.embedding_service import retrieve
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent.parent / ".env")

def get_answer(query: str)-> str:
    client=InferenceClient(
        model="Qwen/Qwen2.5-7B-Instruct",
        provider="featherless-ai",
        api_key= os.getenv("HF_TOKEN")
    )
    relevent_chunks=retrieve(query)
    context_string="\n".join(relevent_chunks)
    prompt= f""" Answer the question based on the context below.
    
    Context:
    {context_string}
    
    Question: {query}
    """
    messages=[{"role":"user","content":prompt}]
    result=client.chat_completion(messages=messages)
    return result.choices[0].message.content
    