import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from src.prompts import SYSTEM_PROMPT, build_review_prompt

load_dotenv()


def get_client() -> OpenAI:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_openai_api_key_here":
        raise ValueError("Please set a valid OPENAI_API_KEY in your .env file.")
    return OpenAI(api_key=api_key)


def review_code(code: str) -> dict:
    """Send code to OpenAI and return structured review results."""
    client = get_client()

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_review_prompt(code)},
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
    )

    raw = response.choices[0].message.content
    result = json.loads(raw)
    return result
