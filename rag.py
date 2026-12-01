
from retrieval.retriever import retrieve_documents
from generation.answer_generator import generate_answer


def format_context(documents):

    context_parts = []

    for index, document in enumerate(documents, start=1):

        metadata = document.metadata

        source = metadata.get("source", "Unknown source")

        page = metadata.get(
            "pdf_page",
            metadata.get("page_number", "Unknown")
        )

        lesson = metadata.get("lesson_title", "Unknown lesson")

        content = document.page_content

        formatted_content = f"""
[Source {index}]
Source: {source}
Page: {page}
Lesson: {lesson}

Content:
{content}
"""

        context_parts.append(formatted_content)

    return "\n\n".join(context_parts)


def answer_question(question: str):

    # STEP 1: Retrieve relevant documents
    documents = retrieve_documents(
        question=question,
        k=5
    )

    if not documents:
        return {
            "answer": "I could not find relevant information in the documents.",
            "sources": []
        }

    # STEP 2: Format retrieved documents
    context = format_context(documents)

    # STEP 3: Generate answer using LLM
    answer = generate_answer(
        question=question,
        context=context
    )

    # STEP 4: Prepare source information
    sources = []

    for index, document in enumerate(documents, start=1):

        metadata = document.metadata

        sources.append({
            "source_label": f"Source {index}",
            "source": metadata.get("source", "Unknown source"),
            "page": metadata.get(
                "pdf_page",
                metadata.get("page_number", "Unknown")
            ),
            "lesson": metadata.get("lesson_title", "Unknown lesson")
        })

    return {
        "answer": answer,
        "sources": sources
    }
