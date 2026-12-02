
from pathlib import Path
from pypdf import PdfReader


PROJECT_ROOT = Path(__file__).resolve().parents[2]

PDF_DIR = PROJECT_ROOT / "data" / "pdfs"

OUTPUT_DIR = PROJECT_ROOT / "data" / "extracted"


def extract_pdf_text():

    print("Starting PDF text extraction...")

    pdf_file = PDF_DIR / "samsung_galaxy_s24_manual.pdf"

    # Read PDF
    reader = PdfReader(str(pdf_file))

    extracted_text = ""

    # Extract text from every page
    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        extracted_text += (
            f"\n--- Page {page_number} ---\n"
            f"{page_text}\n"
        )

    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Save extracted text
    output_file = (
        OUTPUT_DIR / "samsung_galaxy_s24_extracted.txt"
    )

    output_file.write_text(
        extracted_text,
        encoding="utf-8"
    )

    print("\nPDF extraction completed!")
    print("Total pages:", len(reader.pages))
    print("Extracted characters:", len(extracted_text))
    print("Saved to:", output_file)


if __name__ == "__main__":
    extract_pdf_text()

