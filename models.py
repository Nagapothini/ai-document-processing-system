from typing import Dict
from pydantic import BaseModel, Field

class DocumentRequest(BaseModel):
    document_id: str = Field(..., example="DOC-1001")
    text: str = Field(..., example="Invoice Number INV-2026-001. Amount due $1250.")

class DocumentResponse(BaseModel):
    document_id: str
    document_type: str
    confidence: float
    extracted_fields: Dict[str, str]
