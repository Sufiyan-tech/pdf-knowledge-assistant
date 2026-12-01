
from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader

from ingestion.config import PDF_PATH, EXPECTED_PAGES


def validate_pdf():

    if not PDF_PATH.exists():
        raise FileNotFoundError(
            f"PDF not found: {PDF_PATH}"
        )

    if PDF_PATH.suffix.lower() != ".pdf":
        raise ValueError("Input file must be a PDF")

    if PDF_PATH.stat().st_size == 0:
        raise ValueError("PDF file is empty")

    print(f"PDF found: {PDF_PATH.name}")

    print(
        f"File size: "
        f"{PDF_PATH.stat().st_size / 1024:.2f} KB"
    )


def load_pdf():

    validate_pdf()

    loader = PyMuPDFLoader(str(PDF_PATH))

    documents = loader.load()

    if not documents:
        raise ValueError("No pages extracted from PDF")

    actual_pages = len(documents)

    print(f"Pages extracted: {actual_pages}")

    if actual_pages != EXPECTED_PAGES:
        print(
            f"WARNING: Expected {EXPECTED_PAGES} pages "
            f"but found {actual_pages}"
        )

    # Normalize metadata
    for index, document in enumerate(documents):

        # Convert zero-based page to one-based page
        pdf_page = int(
            document.metadata.get("page", index)
        ) + 1

        document.metadata["pdf_page"] = pdf_page

        document.metadata["source"] = PDF_PATH.name

    return documents
