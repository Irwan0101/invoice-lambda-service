from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_invoice_pdf(data)-> BytesIO:
    buffer = BytesIO()
    c= canvas.Canvas(buffer, pagesize=A4)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, 800, "INVOICE")

    c.setFont("Helvetica", 12)
    c.drawString(50, 760, f"Customer Name    : {data.customer_name}")
    c.drawString(50, 740, f"Guide Name       : {data.guide_name}")
    c.drawString(50, 720, f"Booking Date     : {data.date}")

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 680, f"Total Price      : {data.currency} {data.price:.2f}")
    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer