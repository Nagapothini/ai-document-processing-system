# AI Document Processing System

## Overview
This project demonstrates a Python and FastAPI-based document processing API. It accepts document text, classifies the document type, extracts key fields, and returns a structured JSON response.

This project is inspired by enterprise document processing workflows such as classification, extraction, summarization, and automation.

## Features
- FastAPI REST API
- Document type classification
- Basic field extraction
- Confidence scoring
- Modular Python structure
- Unit-test friendly design

## Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn
- Regex / NLP-style processing

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Example Request

```json
{
  "document_id": "DOC-1001",
  "text": "Invoice Number INV-2026-001. Amount due $1250. Vendor: ABC Solutions."
}
```

## Example Response

```json
{
  "document_id": "DOC-1001",
  "document_type": "invoice",
  "confidence": 0.91,
  "extracted_fields": {
    "invoice_number": "INV-2026-001",
    "amount": "$1250"
  }
}
```
