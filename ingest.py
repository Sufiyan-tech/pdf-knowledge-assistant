
from ingestion.config import (
    EXCLUDE_TOC_PAGES,
    TEST_RETRIEVAL_K
)

from ingestion.loader import load_pdf
from ingestion.cleaner import clean_documents
from ingestion.metadata import enrich_metadata
from ingestion.chunker import create_chunks

from ingestion.vector_store import (
    create_embeddings,
    create_vector_store
)


def run_ingestion():

    print("\n================================")
    print("      RAG INGESTION STARTED")
    print("================================\n")

    # STEP 1: Load PDF
    print("[1/7] Loading PDF...")

    documents = load_pdf()

    original_page_count = len(documents)

    # STEP 2: Exclude table of contents
    print("[2/7] Excluding TOC pages...")

    documents = [
        doc for doc in documents
        if doc.metadata["pdf_page"]
        not in EXCLUDE_TOC_PAGES
    ]

    print(
        f"Pages selected for indexing: "
        f"{len(documents)}"
    )

    # STEP 3: Clean PDF text
    print("[3/7] Cleaning text...")

    documents = clean_documents(documents)

    # STEP 4: Add lesson metadata
    print("[4/7] Adding metadata...")

    documents = enrich_metadata(documents)

    total_characters = sum(
        len(doc.page_content)
        for doc in documents
    )

    # STEP 5: Generate chunks
    print("[5/7] Creating chunks...")

    chunks = create_chunks(documents)

    if not chunks:
        raise RuntimeError(
            "No chunks generated. Check PDF extraction."
        )

    # STEP 6: Generate embeddings and store
    print("[6/7] Creating embeddings and ChromaDB...")

    embeddings = create_embeddings()

    vectorstore = create_vector_store(
        chunks,
        embeddings
    )

    # STEP 7: Validate retrieval
    print("[7/7] Testing retrieval...")

    test_question = "What are the types of start-ups?"

    results = vectorstore.similarity_search(
        test_question,
        k=min(TEST_RETRIEVAL_K, len(chunks))
    )

    if not results:
        raise RuntimeError(
            "Retrieval validation failed"
        )

    print("\nRetrieval test results:")

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")

        print(
            "Lesson:",
            result.metadata.get("lesson_number")
        )

        print(
            "Title:",
            result.metadata.get("lesson_title")
        )

        print(
            "Page:",
            result.metadata.get("pdf_page")
        )

        print(
            "Section:",
            result.metadata.get("section")
        )

        print(
            "Content:",
            result.page_content[:200]
        )

    # Final summary
    print("\n================================")
    print("      INGESTION SUMMARY")
    print("================================")

    print("Original PDF pages:", original_page_count)

    print("Indexed pages:", len(documents))

    print("Total characters:", total_characters)

    print("Total chunks:", len(chunks))

    print(
        "Stored vectors:",
        vectorstore._collection.count()
    )

    print("Embedding model: nomic-embed-text")

    print("Vector database: ChromaDB")

    print("Status: SUCCESS")

    print("================================")


if __name__ == "__main__":
    run_ingestion()
