
from langchain_groq import ChatGroq

from my_agent_demo.config import load_config


def get_llm() -> ChatGroq:

    # Step 1: Load and validate configuration
    api_key = load_config()

    # Step 2: Initialize the LLM
    llm = ChatGroq(
        api_key=api_key,
        model="openai/gpt-oss-20b",
        temperature=0,
        reasoning_format="parsed",
        max_retries=2
    )

    # Step 3: Return the initialized LLM
    return llm
