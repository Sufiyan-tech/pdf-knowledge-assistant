
import streamlit as st

from rag import answer_question


# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="PDF RAG Assistant",
    page_icon="📚",
    layout="centered"
)


# =====================================
# 2. APPLICATION HEADER
# =====================================

st.title("📚 PDF Knowledge Assistant")

st.caption(
    "Ask questions about your entrepreneurship PDF. "
    "Answers are generated using your local RAG system."
)


# =====================================
# 3. SESSION STATE
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# =====================================
# 4. SIDEBAR
# =====================================

with st.sidebar:

    st.header("Settings")

    st.success("Knowledge Base: Connected")

    st.write("**Embedding Model:** nomic-embed-text")

    st.write("**LLM:** Qwen 2.5 3B")

    st.write("**Vector Database:** ChromaDB")

    st.divider()

    if st.button("Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()


# =====================================
# 5. DISPLAY PREVIOUS MESSAGES
# =====================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Display sources for assistant messages
        if message["role"] == "assistant":

            sources = message.get("sources", [])

            if sources:

                with st.expander("View Sources"):

                    for source in sources:

                        st.markdown(
                            f"""
                            **{source['source_label']}**

                            - Document: {source['source']}
                            - Page: {source['page']}
                            - Lesson: {source['lesson']}
                            """
                        )


# =====================================
# 6. USER INPUT
# =====================================

question = st.chat_input(
    "Ask something about your PDF..."
)


# =====================================
# 7. PROCESS USER QUESTION
# =====================================

if question:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)


    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner(
            "Searching your PDF and generating an answer..."
        ):

            try:

                result = answer_question(question)

                answer = result["answer"]

                sources = result.get("sources", [])

                st.markdown(answer)

                # Display source documents
                if sources:

                    with st.expander("View Sources"):

                        for source in sources:

                            st.markdown(
                                f"""
                                **{source['source_label']}**

                                - Document: {source['source']}
                                - Page: {source['page']}
                                - Lesson: {source['lesson']}
                                """
                            )

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:

                error_message = (
                    "Something went wrong while generating "
                    "your answer. Please check your backend "
                    "and Ollama connection."
                )

                st.error(error_message)

                st.exception(error)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })
