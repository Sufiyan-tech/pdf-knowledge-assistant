
import re


def clean_text(text: str) -> str:

    if not text:
        return ""

    # Remove repeated PDF header
    text = re.sub(
        r"(?im)^\s*Entrepreneurship\s*[-—]+\s*MGT602.*$",
        "",
        text
    )

    # Remove copyright footer
    text = re.sub(
        r"(?im)^\s*©\s*Copyright Virtual University of Pakistan.*$",
        "",
        text
    )

    # Normalize Windows and Unix line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove excessive spaces
    text = re.sub(
        r"[ \t]+",
        " ",
        text
    )

    # Replace excessive blank lines
    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text
    )

    return text.strip()


def clean_documents(documents):

    cleaned_documents = []

    for document in documents:

        cleaned_content = clean_text(
            document.page_content
        )

        # Ignore completely empty pages
        if not cleaned_content:
            continue

        document.page_content = cleaned_content

        cleaned_documents.append(document)

    print(
        f"Documents after cleaning: "
        f"{len(cleaned_documents)}"
    )

    return cleaned_documents
