from app.models import DocumentRequest
from app.services.processor import process_document

def test_invoice_processing():
    request = DocumentRequest(
        document_id="DOC-1001",
        text="Invoice Number INV-2026-001. Amount due $1250."
    )

    response = process_document(request)

    assert response.document_type == "invoice"
    assert response.extracted_fields["invoice_number"] == "INV-2026-001"
    assert response.extracted_fields["amount"] == "$1250"
