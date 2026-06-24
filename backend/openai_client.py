import os
from typing import Optional

try:
    import openai
except ImportError:
    openai = None

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")


def get_openai_response(prompt: str, temperature: float = 0.0) -> Optional[str]:
    if openai is None or not OPENAI_API_KEY:
        return None
    openai.api_key = OPENAI_API_KEY
    response = openai.ChatCompletion.create(
        model="gpt-4.1",
        messages=[
            {"role": "system", "content": "Convert the given product requirement prompt into structured JSON intent."},
            {"role": "user", "content": prompt},
        ],
        temperature=temperature,
        max_tokens=400,
    )
    return response.choices[0].message.content.strip()
