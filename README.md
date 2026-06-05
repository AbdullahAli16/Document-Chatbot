---
title: Document Chatbot
emoji: 📄
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
---

# Document Chatbot

A RAG-based Document Q&A API built with FastAPI. Upload any PDF and ask questions about it.

## Tech Stack
- FastAPI
- PyMuPDF
- sentence-transformers
- FAISS
- HuggingFace InferenceClient
- Docker

## Endpoints
- `POST /upload` — Upload a PDF
- `POST /chat` — Ask a question about the uploaded document

## Live Demo
[Try it here](https://abdullahali16-document-chatbot.hf.space/docs)