from app.pdf_generator import generate_invoice_pdf
from app.models import InvoiceRequest

def test_pdf_generate():
    payload = InvoiceRequest(
        customer_name="Test",
        guide_name="Guide",
        date="2026-04-05",
        price=100,
        currency="USD"
    )

    pdf = generate_invoice_pdf(payload)

    assert pdf.getvalue().startswith(b"%PDF")
