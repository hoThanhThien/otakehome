import os

from openai import OpenAI

from syncer import (
    _get_api_key,
    _get_env_store_id,
    _store_env_var_name,
    get_stored_vector_store_id,
    resolve_provider,
)

SYSTEM_PROMPT = (
    "You are OptiBot, the customer-support bot for OptiSigns.com.\n"
    "• Tone: helpful, factual, concise.\n"
    "• Only answer using the uploaded docs.\n"
    "• Max 5 bullet points; else link to the doc.\n"
    '• Cite up to 3 "Article URL:" lines per reply.'
)


def _create_gemini_client(api_key):
    from google import genai

    return genai.Client(api_key=api_key)


def ask_assistant(question, client=None, data_dir=None, provider=None):
    active_provider = resolve_provider(provider)
    store_id = (
        _get_env_store_id(active_provider)
        or get_stored_vector_store_id(active_provider, data_dir=data_dir)
    )
    if not store_id:
        env_var = _store_env_var_name(active_provider)
        raise RuntimeError(
            f"Set {env_var} (or run sync first so manifest.json stores it)."
        )

    if client is None:
        api_key = _get_api_key(active_provider)
        if not api_key:
            expected = "GEMINI_API_KEY" if active_provider == "gemini" else "OPENAI_API_KEY"
            raise RuntimeError(f"Set {expected} (or API_KEY) first.")
        if active_provider == "gemini":
            client = _create_gemini_client(api_key)
        else:
            client = OpenAI(api_key=api_key)

    if active_provider == "gemini":
        model = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")
        interaction = client.interactions.create(
            model=model,
            system_instruction=SYSTEM_PROMPT,
            input=question,
            tools=[{
                "type": "file_search",
                "file_search_store_names": [store_id],
            }],
        )
        return interaction.output_text or ""

    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    response = client.responses.create(
        model=model,
        instructions=SYSTEM_PROMPT,
        input=question,
        tools=[{
            "type": "file_search",
            "vector_store_ids": [store_id],
            "max_num_results": 5,
        }],
        include=["file_search_call.results"],
    )
    return response.output_text
