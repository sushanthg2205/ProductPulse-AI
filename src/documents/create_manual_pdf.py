
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER


PROJECT_ROOT = Path(__file__).resolve().parents[2]

TEXT_FILE = (
    PROJECT_ROOT
    / "data"
    / "pdfs"
    / "samsung_galaxy_s24_manual.txt"
)

PDF_FILE = (
    PROJECT_ROOT
    / "data"
    / "pdfs"
    / "samsung_galaxy_s24_manual.pdf"
)


def create_pdf():

    print("Creating product manual PDF...")

    text = TEXT_FILE.read_text(encoding="utf-8")

    document = SimpleDocTemplate(
        str(PDF_FILE),
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ManualTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        spaceAfter=20
    )

    heading_style = styles["Heading2"]
    body_style = styles["BodyText"]

    story = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            story.append(Spacer(1, 8))

        elif line.startswith("SAMSUNG GALAXY"):
            story.append(
                Paragraph(line, title_style)
            )

        elif line[0].isdigit() and "." in line[:3]:
            story.append(
                Paragraph(line, heading_style)
            )

        else:
            story.append(
                Paragraph(line, body_style)
            )

    document.build(story)

    print("PDF created successfully!")
    print("PDF location:", PDF_FILE)


if __name__ == "__main__":
    create_pdf()

