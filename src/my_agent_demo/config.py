
import os

from dotenv import load_dotenv


def load_config() -> str:

    # Load environment variables
    load_dotenv()

    # Read the Groq API key
    api_key = os.getenv("GROQ_API_KEY")

    # Validate the API key
    if not api_key:
        raise ValueError("GROQ_API_KEY is not configured")

    return api_key
