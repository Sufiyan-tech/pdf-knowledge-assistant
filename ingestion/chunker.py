
from collections import defaultdict
import re

from langchain_text_splitters import RecursiveCharacterTextSplitter

from ingestion.config import CHUNK_SIZE, CHUNK_OVERLAP


def detect_section(text: str):

    """
    Best-effort detection of an uppercase section heading.
    This is not a replacement for a full document structure parser.
    """

    lines = text.splitlines()

    headings = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if (
            len(line) <= 120
            and len(line) >= 4
            and line.isupper()
            and any(char.isalpha() for char in line)
        ):
            headings.append(line)

    if headings:
        return headings[-1]

    return "Not detected"


def create_chunks(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        add_start_index=True,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    chunks = splitter.split_documents(documents)

    page_chunk_counter = defaultdict(int)

    for chunk in chunks:

        page = chunk.metadata["pdf_page"]

        page_chunk_counter[page] += 1

        chunk_number = page_chunk_counter[page]

        chunk_id = (
            f"notes_p{page:04d}_"
            f"c{chunk_number:04d}"
        )

        start_index = chunk.metadata.get(
            "start_index", 0
        )

        # Find the nearest previous heading
        page_text = next(
            (
                doc.page_content
                for doc in documents
                if doc.metadata["pdf_page"] == page
            ),
            ""
        )

        preceding_text = page_text[:start_index + 1]

        chunk.metadata.update({
            "chunk_id": chunk_id,
            "section": detect_section(preceding_text)
        })

    print(f"Total chunks created: {len(chunks)}")

    return chunks
