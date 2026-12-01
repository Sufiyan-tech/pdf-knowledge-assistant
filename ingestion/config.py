
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DOCUMENTS_DIR = PROJECT_ROOT / "documents"
CHROMA_DIR = PROJECT_ROOT / "chroma_db"

# PDF configuration
PDF_NAME = "Notes.pdf"
PDF_PATH = DOCUMENTS_DIR / PDF_NAME

# ChromaDB configuration
COLLECTION_NAME = "entrepreneurship_notes"

# Ollama configuration
EMBEDDING_MODEL = "nomic-embed-text"
OLLAMA_BASE_URL = "http://localhost:11434"

# Chunking configuration
CHUNK_SIZE = 900
CHUNK_OVERLAP = 120

# PDF configuration
EXPECTED_PAGES = 110

# Ingestion configuration
EXCLUDE_TOC_PAGES = [1, 2]

# Retrieval validation
TEST_RETRIEVAL_K = 5
