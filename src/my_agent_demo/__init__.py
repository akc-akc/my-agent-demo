# def main() -> None:
#     print("Hello from my-agent-demo!")


# import os

# from dotenv import load_dotenv
# from langchain_groq import ChatGroq


# def main() -> None:

#     # Step 1: Load environment variables
#     load_dotenv()

#     # Step 2: Validate API key
#     if not os.getenv("GROQ_API_KEY"):
#         raise ValueError("GROQ_API_KEY is not configured")

#     # Step 3: Initialize the LLM
#     llm = ChatGroq(
#         model="openai/gpt-oss-20b",
#         temperature=0,
#         reasoning_format="parsed",
#         max_retries=2
#     )

#     # Step 4: Invoke the LLM
#     response = llm.invoke(
#         "Explain LangGraph in three simple sentences."
#     )

#     # Step 5: Display the response
#     print(response.content)


"""Python AI application package."""

# from my_agent_demo.main import main
