
from rag import answer_question


def main():

    print("\n================================")
    print("       LOCAL PDF RAG SYSTEM")
    print("================================")

    while True:

        question = input("\nAsk your question (or type exit): ")

        if question.lower().strip() == "exit":
            print("Exiting RAG application...")
            break

        if not question.strip():
            continue

        print("\nSearching your PDF documents...")

        try:

            result = answer_question(question)

            print("\n========== AI ANSWER ==========\n")

            print(result["answer"])

            print("\n========== SOURCES ==========\n")

            for source in result["sources"]:

                print(f"Source: {source['source']}")
                print(f"Page: {source['page']}")
                print(f"Lesson: {source['lesson']}")
                print("-" * 40)

        except Exception as error:

            print("\nAn error occurred:")
            print(error)


if __name__ == "__main__":
    main()
