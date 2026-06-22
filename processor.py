import re
from app.models import DocumentRequest, DocumentResponse

def classify_document(text: str) -> tuple[str, float]:
    lowered = text.lower()

    if "invoice" in lowered or "amount due" in lowered:
        return "invoice", 0.91
    if "resume" in lowered or "experience" in lowered or "education" in lowered:
        return "resume", 0.86
    if "contract" in lowered or "agreement" in lowered:
        return "contract", 0.84

    return "general_document", 0.65

def extract_fields(text: str) -> dict[str, str]:
    fields = {}

    invoice_match = re.search(r"INV[-\w]+", text, re.IGNORECASE)
    amount_match = re.search(r"\$\s?\d+(?:,\d{3})*(?:\.\d{2})?", text)

    if invoice_match:
        fields["invoice_number"] = invoice_match.group(0)

    if amount_match:
        fields["amount"] = amount_match.group(0)

    return fields

def process_document(request: DocumentRequest) -> DocumentResponse:
    document_type, confidence = classify_document(request.text)
    extracted_fields = extract_fields(request.text)

    return DocumentResponse(
        document_id=request.document_id,
        document_type=document_type,
        confidence=confidence,
        extracted_fields=extracted_fields,
    )
