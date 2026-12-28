import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import ValidationError

from models import Classification, ComplaintRecord
from prompt import SYSTEM_PROMPT

load_dotenv()


def classify(complaint: str, attempts: int = 2) -> ComplaintRecord:
    client = OpenAI(api_key=os.environ["LLM_API_KEY"],
                    base_url=os.getenv("LLM_BASE_URL") or None)
    error = None
    for _ in range(attempts):
        response = client.chat.completions.create(
            model=os.environ["LLM_MODEL"],
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": complaint},
            ],
        )
        try:
            result = Classification.model_validate_json(
                response.choices[0].message.content or "")
            return ComplaintRecord(complaint=complaint, **result.model_dump())
        except ValidationError as exc:
            error = exc  # invalid output: ask again
    raise ValueError(f"The model returned invalid output: {error}")
