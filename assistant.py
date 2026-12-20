import os

from openai import OpenAI

from syncer import load_manifest

SYSTEM_PROMPT = (
    "You are OptiBot, the customer-support bot for OptiSigns.com.\n"
    "• Tone: helpful, factual, concise.\n"
    "• Only answer using the uploaded docs.\n"
    "• Max 5 bullet points; else link to the doc.\n"
    '• Cite up to 3 "Article URL:" lines per reply.'
)


def ask_assistant(question, client=None, data_dir=None):
    vector_store_id = (
        os.getenv("OPENAI_VECTOR_STORE_ID", "").strip()
        or (load_manifest(data_dir).get("vector_store_id") or "").strip()
    )
    if not vector_store_id:
        raise RuntimeError(
            "Set OPENAI_VECTOR_STORE_ID (or run sync first so manifest.json stores it)."
        )

    if client is None:
        api_key = (os.getenv("OPENAI_API_KEY") or os.getenv("API_KEY") or "").strip()
        if not api_key:
            raise RuntimeError("Set OPENAI_API_KEY (or API_KEY) first.")
        client = OpenAI(api_key=api_key)

    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    response = client.responses.create(
        model=model,
        instructions=SYSTEM_PROMPT,
        input=question,
        tools=[{
            "type": "file_search",
            "vector_store_ids": [vector_store_id],
            "max_num_results": 5,
        }],
        include=["file_search_call.results"],
    )
    return response.output_text
