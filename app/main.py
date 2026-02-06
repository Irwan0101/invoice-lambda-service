from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from mangum import Mangum
from app.models import InvoiceRequest
from app.pdf_generator import generate_invoice_pdf
app = FastAPI()


@app.post("/generate-invoice")
def generate_invoice(payload: InvoiceRequest):
    pdf_buffer = generate_invoice_pdf(payload)
    return StreamingResponse(
        pdf_buffer,
        media_type="application/pdf",
        headers={
            "Content-Disposition" : "attachment; filename=invoice.pdf"
        }
    )
handler = Mangum(app)