
# AI Legal Document Extraction API

An AI-powered legal document extraction service built with FastAPI, LangGraph, and Docker.
It processes PDF, DOCX, and image-based legal documents and extracts structured information such as:

- Parties involved
- Important dates
- Legal clauses

The service uses OCR for scanned documents and AI (LLM) for semantic extraction.

---

# Features

- Upload PDF, DOCX, or images
- OCR for scanned documents
- AI extraction of:
  - Parties
  - Dates
  - Clauses
- Structured JSON response
- Dockerized deployment
- Easy API integration

---

# Architecture

User Upload
     |
     v
FastAPI Endpoint
     |
     v
Document Parser (PDF / DOCX / Image)
     |
     v
OCR (Tesseract for scanned docs)
     |
     v
AI Extraction (GPT / LangGraph)
     |
     v
Structured JSON Output

---

# Project Structure

legal_doc_extractor/
│
├── app/
│   ├── main.py
│   ├── schemas.py
│   ├── utils.py
│   └── extraction_pipeline.py
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env

---

# Requirements

- Docker
- Docker Compose
- OpenAI API Key

---

# Setup

1. Extract the project

unzip legal_doc_extractor.zip
cd legal_doc_extractor

2. Add API Key

Edit the `.env` file:

OPENAI_API_KEY=your_openai_api_key_here

---

# Run with Docker

docker-compose up --build

The API will be available at:

http://localhost:8000

---

# API Documentation

FastAPI automatically generates documentation:

http://localhost:8000/docs

---

# API Usage

Endpoint:

POST /extract/

Example request using curl:

curl -X POST "http://localhost:8000/extract/" -F "file=@contract.pdf"

Supported formats:

- PDF
- DOCX
- PNG
- JPG
- TXT

---

# Example Response

{
  "parties": [
    "Alice Corp",
    "Bob LLC"
  ],
  "dates": [
    "2026-03-15"
  ],
  "clauses": [
    {
      "title": "Confidentiality",
      "content": "All parties agree to maintain confidentiality..."
    },
    {
      "title": "Termination",
      "content": "This agreement may be terminated under certain conditions..."
    }
  ]
}

---

# OCR Support

For scanned documents the system uses:

Tesseract OCR

Installed automatically in the Docker container.

---

# Extending the System

Possible improvements:

- Add vector search (FAISS / Pinecone)
- Add clause classification
- Add PostgreSQL or MongoDB storage
- Add authentication (JWT)

---

# Development Mode (without Docker)

Install dependencies:

pip install -r requirements.txt

Run API:

uvicorn app.main:app --reload

---

# Security Notes

- Never commit `.env` files
- Store API keys securely
- Add authentication for production use

---

# License

MIT License
