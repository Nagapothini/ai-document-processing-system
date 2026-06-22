from fastapi import FastAPI
from app.models import DocumentRequest, DocumentResponse
from app.services.processor import process_document

app = FastAPI(
    title="AI Document Processing System",
    description="Classifies documents and extracts structured fields from text.",
    version="1.0.0",
)

@app.get("/")
def health_check():
    return {"status": "running", "service": "AI Document Processing System"}

@app.post("/process-document", response_model=DocumentResponse)
def process_document_endpoint(request: DocumentRequest):
    return process_document(request)
