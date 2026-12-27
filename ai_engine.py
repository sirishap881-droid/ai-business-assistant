from openai import OpenAI
from config import OPENAI_API_KEY


def ask_ai(question: str) -> str:
    if not question.strip():
        raise ValueError("Enter a question before generating an answer.")
    if not OPENAI_API_KEY or not OPENAI_API_KEY.strip():
        raise RuntimeError(
            "OPENAI_API_KEY is missing. Add it to the project-root .env file."
        )

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=question
    )

    return response.output_text
