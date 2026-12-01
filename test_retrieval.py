
from retrieval.retriever import (
    get_retriever,
    retrieve_documents
)


def main():

    print("Initializing Retriever...")

    retriever = get_retriever(k=5)

    print("Retriever initialized successfully!")

    question = input("\nEnter your question: ")

    print("\nSearching relevant documents...\n")

    documents = retriever.invoke(question)

    if not documents:
        print("No relevant documents found.")
        return

    print(f"Retrieved {len(documents)} documents")

    for index, document in enumerate(documents, start=1):

        print(f"\n========== RESULT {index} ==========")

        print("\nContent:")
        print(document.page_content)

        print("\nMetadata:")

        for key, value in document.metadata.items():
            print(f"{key}: {value}")

        print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
