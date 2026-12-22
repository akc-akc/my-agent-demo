
from my_agent_demo.llm import get_llm
from my_agent_demo.prompts import get_prompt


def main() -> None:

    # Step 1: Initialize the LLM
    llm = get_llm()

    # Step 2: Define the topic
    topic = "LangGraph"

    # Step 3: Generate prompt messages
    messages = get_prompt(topic)

    # Step 4: Invoke the LLM
    response = llm.invoke(messages)

    # Step 5: Display the response
    print(response.content)


if __name__ == "__main__":
    main()
