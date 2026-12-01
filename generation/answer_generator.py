
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# LLM configuration
MODEL_NAME = "qwen2.5:3b"

OLLAMA_BASE_URL = "http://localhost:11434"


def get_llm():

    llm = ChatOllama(
        model=MODEL_NAME,
        base_url=OLLAMA_BASE_URL,
        temperature=0.1
    )

    return llm


def create_prompt():

    prompt = ChatPromptTemplate.from_messages([

        (
            "system",
            """
            You are a helpful AI assistant.

            Answer the user's question using ONLY the
            information provided in the context.

            Rules:
            1. Do not invent information.
            2. Do not use external knowledge.
            3. If the context does not contain enough
               information, clearly say so.
            4. Explain answers in simple and clear language.
            5. Organize answers using bullet points
               when appropriate.
            6. Cite the source labels provided in the
               context, such as [Source 1].
            """
        ),

        (
            "human",
            """
            Context:

            {context}

            Question:

            {question}

            Provide a clear answer based on the context.
            """
        )

    ])

    return prompt


def generate_answer(question: str, context: str):

    llm = get_llm()

    prompt = create_prompt()

    # Connect prompt -> LLM -> output parser
    chain = prompt | llm | StrOutputParser()

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    return answer
