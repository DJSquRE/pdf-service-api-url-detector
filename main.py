from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

app = FastAPI()


# Request Body Model
class ReportData(BaseModel):
    url: str
    score: int
    risk: str


@app.get("/")
def home():
    return {"message": "PDF Service Running"}


@app.post("/generate-pdf")
def generate_pdf(data: ReportData):

    filename = "security_report.pdf"

    # Create PDF
    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    # Title
    elements.append(
        Paragraph("Website Security Report", styles['Title'])
    )

    elements.append(Spacer(1, 20))

    # Report Data
    elements.append(
        Paragraph(f"URL: {data.url}", styles['BodyText'])
    )

    elements.append(
        Paragraph(f"Security Score: {data.score}", styles['BodyText'])
    )

    elements.append(
        Paragraph(f"Risk Level: {data.risk}", styles['BodyText'])
    )

    # Build PDF
    doc.build(elements)

    # Return PDF
    return FileResponse(
        path=filename,
        media_type='application/pdf',
        filename=filename
    )