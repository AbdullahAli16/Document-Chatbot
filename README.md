---
title: Document Chatbot
emoji: 📄
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
---

# Document Chatbot

A RAG-based Document Q&A API built with FastAPI. Upload any PDF and ask questions about it. Answers stream back token by token via StreamingResponse.

## How It Works

1. POST a PDF to `/upload` — receive a `session_id` in the response
2. Use that `session_id` with every POST to `/chat` alongside your query
3. Answers stream back token by token via `StreamingResponse`

## Tech Stack
- FastAPI
- PyMuPDF
- sentence-transformers
- FAISS
- HuggingFace InferenceClient
- Docker

## Endpoints
- `POST /upload` — Upload a PDF, returns a `session_id`
- `POST /chat` — Send a query and `session_id`, receive a streamed answer