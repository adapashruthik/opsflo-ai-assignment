import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

REFUSAL = "The knowledge base does not contain enough information to answer this."
SYSTEM_PROMPT = f"""You are an industrial maintenance assistant.
Answer using ONLY the context. Do not use outside knowledge.
Name the source file for your answer.
If the context does not answer the question, reply exactly: {REFUSAL}"""


def answer(question: str, chunks: list[dict]) -> str:
    client = OpenAI(api_key=os.environ["LLM_API_KEY"],
                    base_url=os.getenv("LLM_BASE_URL") or None)
    context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in chunks)
    response = client.chat.completions.create(
        model=os.environ["LLM_MODEL"],
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    )
    return response.choices[0].message.content
