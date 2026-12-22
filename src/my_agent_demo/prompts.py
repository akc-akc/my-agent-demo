
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    BaseMessage
)


# System-level instructions
SYSTEM_PROMPT = """
You are an expert AI and Python tutor.
Explain concepts in simple language.
Use practical examples whenever appropriate.
"""


def get_prompt(topic: str) -> list[BaseMessage]:

    system_message = SystemMessage(
        content=SYSTEM_PROMPT
    )

    human_message = HumanMessage(
        content=f"Explain {topic} in three simple sentences."
    )

    return [system_message, human_message]
