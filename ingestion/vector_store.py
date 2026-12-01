
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

from ingestion.config import (
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL,
    CHROMA_DIR,
    COLLECTION_NAME
)


def create_embeddings():

    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL
    )

    # Test Ollama connectivity and model availability
    test_vector = embeddings.embed_query(
        "Testing local embedding generation"
    )

    if not test_vector:
        raise RuntimeError(
            "Embedding generation failed"
        )

    print(
        f"Embedding model ready: {EMBEDDING_MODEL}"
    )

    print(
        f"Embedding dimensions: {len(test_vector)}"
    )

    return embeddings


def create_vector_store(chunks, embeddings):

    if not chunks:
        raise ValueError("No chunks available")

    CHROMA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Rebuild the collection for a fresh ingestion run
    existing_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    existing_store.delete_collection()

    # Stable IDs prevent duplicate records within this ingestion
    ids = [
        chunk.metadata["chunk_id"]
        for chunk in chunks
    ]

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        ids=ids,
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR)
    )

    stored_count = vectorstore._collection.count()

    if stored_count != len(chunks):
        raise RuntimeError(
            f"Storage mismatch. "
            f"Expected {len(chunks)}, "
            f"stored {stored_count}"
        )

    print(f"Stored vectors: {stored_count}")

    return vectorstore
