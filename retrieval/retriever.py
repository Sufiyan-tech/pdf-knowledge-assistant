
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


# Database configuration
PERSIST_DIRECTORY = r"D:\AI\pdf-rag\chroma_db"

COLLECTION_NAME = "entrepreneurship_notes"

EMBEDDING_MODEL = "nomic-embed-text"

OLLAMA_BASE_URL = "http://localhost:11434"


def get_vector_store():

    # Initialize the embedding model
    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL
    )

    # Connect to existing ChromaDB
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=embeddings
    )

    return vector_store


def get_retriever(k: int = 5):

    # Get existing vector database
    vector_store = get_vector_store()

    # Convert vector store into a LangChain Retriever
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": k
        }
    )

    return retriever


def retrieve_documents(question: str, k: int = 5):

    # Get configured retriever
    retriever = get_retriever(k=k)

    # Execute retrieval
    documents = retriever.invoke(question)

    return documents
