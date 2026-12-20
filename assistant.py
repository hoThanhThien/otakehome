import os
import re
from urllib.parse import urlparse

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

_LIST_ITEM_RE = re.compile(r"^(\s*)(?:([-*•])|(\d+[.)]))\s+(.+)$")
_URL_RE = re.compile(r"https?://[^\s<>\"')]+")
_TRAILING_URL_PUNCT = ".,;:!?)]}>\"'"


def _parse_positive_int_env(name):
    raw = (os.getenv(name) or "").strip()
    if not raw:
        return None
    try:
        value = int(raw)
    except ValueError:
        return None
    return value if value > 0 else None


def parse_prompt_constraints(prompt=SYSTEM_PROMPT):
    text = prompt or ""

    max_bullets_match = re.search(r"max\s+(\d+)\s+bullet", text, re.IGNORECASE)
    max_bullets = int(max_bullets_match.group(1)) if max_bullets_match else 5
    env_bullets = _parse_positive_int_env("OPTIBOT_MAX_BULLETS")
    if env_bullets is not None:
        max_bullets = env_bullets

    max_citations_match = re.search(r"cite\s+up\s+to\s+(\d+)", text, re.IGNORECASE)
    max_citations = int(max_citations_match.group(1)) if max_citations_match else 3
    env_citations = _parse_positive_int_env("OPTIBOT_MAX_CITATIONS")
    if env_citations is not None:
        max_citations = env_citations

    label_match = re.search(r'"([^"]+:)"', text)
    citation_label = label_match.group(1).strip() if label_match else "Article URL:"

    return max_bullets, max_citations, citation_label


def _get_field(obj, key, default=None):
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def _clean_url(url):
    if not isinstance(url, str):
        return None
    cleaned = url.strip().rstrip(_TRAILING_URL_PUNCT)
    if cleaned.startswith(("http://", "https://")):
        return cleaned
    return None


def _dedupe_urls(urls):
    seen = set()
    ordered = []
    for raw in urls:
        cleaned = _clean_url(raw)
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            ordered.append(cleaned)
    return ordered


def extract_file_search_urls(response, citation_label="Article URL:"):
    output_items = _get_field(response, "output") or []
    label_pattern = re.compile(
        rf"{re.escape(citation_label)}\s*(https?://[^\s<>\"')]+)",
        re.IGNORECASE,
    )
    candidates = []

    for item in output_items:
        if _get_field(item, "type") != "file_search_call":
            continue
        results = _get_field(item, "results") or []
        indexed_results = []
        for idx, result in enumerate(results):
            score = _get_field(result, "score")
            numeric_score = float(score) if isinstance(score, (int, float)) else float("-inf")
            indexed_results.append((numeric_score, idx, result))

        indexed_results.sort(key=lambda entry: (-entry[0], entry[1]))
        for _, _, result in indexed_results:
            text = _get_field(result, "text") or ""
            for match in label_pattern.findall(text):
                candidates.append(match)

            attributes = _get_field(result, "attributes")
            if isinstance(attributes, dict):
                for key, value in attributes.items():
                    if "url" in str(key).lower() and isinstance(value, str):
                        if value.strip().startswith(("http://", "https://")):
                            candidates.append(value)

    return _dedupe_urls(candidates)


def extract_citation_urls_from_text(text, citation_label="Article URL:"):
    if not text:
        return []
    label_pattern = re.compile(
        rf"{re.escape(citation_label)}\s*(https?://[^\s<>\"')]+)",
        re.IGNORECASE,
    )
    return _dedupe_urls(label_pattern.findall(text))


def _extract_all_urls(text):
    if not text:
        return []
    return _dedupe_urls(_URL_RE.findall(text))


def _extract_doc_like_urls(text):
    if not text:
        return []
    lines = text.splitlines()
    non_list_with_path = []
    list_with_path = []
    non_list_root = []
    list_root = []

    for line in reversed(lines):
        found = _dedupe_urls(_URL_RE.findall(line))
        if not found:
            continue
        is_list = bool(_LIST_ITEM_RE.match(line))
        for url in found:
            has_path = bool(urlparse(url).path.strip("/"))
            if has_path:
                (list_with_path if is_list else non_list_with_path).append(url)
            else:
                (list_root if is_list else non_list_root).append(url)

    return _dedupe_urls(non_list_with_path + list_with_path + non_list_root + list_root)


def _count_list_items(text, citation_label="Article URL:"):
    if not text:
        return 0
    label_lower = citation_label.lower()
    count = 0
    for line in text.splitlines():
        match = _LIST_ITEM_RE.match(line)
        if not match:
            continue
        body = match.group(4).strip()
        if body.lower().startswith(label_lower):
            continue
        count += 1
    return count


def _trim_blank_edges(lines):
    start = 0
    end = len(lines)
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return lines[start:end]


def _fold_sub_items(parent_text, sub_items):
    parent = parent_text.strip()
    cleaned_subs = [s.strip().rstrip(";").strip() for s in sub_items if s.strip()]
    if not cleaned_subs:
        return parent
    if parent.endswith(":"):
        parent_base = parent[:-1].rstrip()
        return f"{parent_base}: {'; '.join(cleaned_subs)}"
    parent_base = parent.rstrip(";").rstrip()
    return f"{parent_base}; {'; '.join(cleaned_subs)}"


def enforce_response_format(
    text,
    retrieved_urls=None,
    max_bullets=None,
    max_citations=None,
    citation_label=None,
):
    default_max_bullets, default_max_citations, default_label = parse_prompt_constraints()
    if max_bullets is None:
        max_bullets = default_max_bullets
    if max_citations is None:
        max_citations = default_max_citations
    if citation_label is None:
        citation_label = default_label

    if not text or not text.strip():
        return ""

    list_count = _count_list_items(text, citation_label=citation_label)
    explicit_urls = extract_citation_urls_from_text(text, citation_label=citation_label)
    clean_retrieved = _dedupe_urls(retrieved_urls or [])

    if clean_retrieved:
        retrieved_set = set(clean_retrieved)
        mentioned = _dedupe_urls(explicit_urls + _extract_all_urls(text))
        prioritized = [u for u in mentioned if u in retrieved_set]
        remaining = [u for u in clean_retrieved if u not in prioritized]
        final_urls = prioritized + remaining
    elif explicit_urls:
        final_urls = explicit_urls
    else:
        final_urls = _extract_doc_like_urls(text)

    final_urls = final_urls[:max_citations]

    if list_count <= max_bullets and (
        (final_urls and 1 <= len(explicit_urls) <= max_citations)
        or (not final_urls and len(explicit_urls) == 0)
    ):
        return text.strip()

    pure_citation_re = re.compile(
        rf"^\s*(?:[-*•]\s+)?{re.escape(citation_label)}\s*https?://\S+\s*$",
        re.IGNORECASE,
    )
    body_lines = [line for line in text.splitlines() if not pure_citation_re.match(line)]

    # Strip redundant trailing non-list reference lines containing any final citation URL.
    if final_urls and body_lines:
        candidate_lines = list(body_lines)
        while candidate_lines and not candidate_lines[-1].strip():
            candidate_lines.pop()
        while candidate_lines:
            last_line = candidate_lines[-1]
            if not last_line.strip():
                candidate_lines.pop()
                continue
            if _LIST_ITEM_RE.match(last_line):
                break
            if any(url in last_line for url in final_urls):
                candidate_lines.pop()
                continue
            break
        if any(line.strip() for line in candidate_lines):
            body_lines = candidate_lines

    body_lines = _trim_blank_edges(body_lines)

    if list_count > max_bullets:
        intro_lines = []
        top_items = []
        outro_lines = []
        top_indent = None
        top_is_numbered = False
        seen_list = False
        in_outro = False

        for line in body_lines:
            match = _LIST_ITEM_RE.match(line)
            if match:
                indent_str, bullet_marker, number_marker, content = match.groups()
                indent_len = len(indent_str.expandtabs(4))
                content = content.strip()
                seen_list = True
                in_outro = False

                is_sub = False
                if top_items:
                    if indent_len > top_indent:
                        is_sub = True
                    elif top_is_numbered and bullet_marker and indent_len >= top_indent:
                        is_sub = True

                if is_sub:
                    top_items[-1][1].append(content)
                else:
                    if top_indent is None:
                        top_indent = indent_len
                        top_is_numbered = bool(number_marker)
                    top_items.append([content, []])
                continue

            if not seen_list:
                intro_lines.append(line)
                continue

            if not line.strip():
                if in_outro:
                    outro_lines.append(line)
                continue

            indent_len = len(line) - len(line.lstrip())
            if not in_outro and top_items and indent_len > top_indent:
                if top_items[-1][1]:
                    top_items[-1][1][-1] = f"{top_items[-1][1][-1]} {line.strip()}"
                else:
                    top_items[-1][0] = f"{top_items[-1][0]} {line.strip()}"
            else:
                in_outro = True
                outro_lines.append(line)

        folded_items = [_fold_sub_items(parent, subs) for parent, subs in top_items]
        was_truncated = len(folded_items) > max_bullets
        if top_is_numbered:
            kept_items = [
                f"{idx}. {item}"
                for idx, item in enumerate(folded_items[:max_bullets], start=1)
            ]
        else:
            kept_items = [f"- {item}" for item in folded_items[:max_bullets]]

        sections = []
        intro_trimmed = _trim_blank_edges(intro_lines)
        if intro_trimmed:
            sections.append("\n".join(intro_trimmed))
        if kept_items:
            sections.append("\n".join(kept_items))
        if was_truncated and final_urls:
            sections.append("See the documentation link below for full details.")
        elif not was_truncated:
            outro_trimmed = _trim_blank_edges(outro_lines)
            if outro_trimmed:
                sections.append("\n".join(outro_trimmed))
        body_text = "\n\n".join(sections).strip()
    else:
        body_text = "\n".join(body_lines).strip()

    if final_urls:
        citations_block = "\n".join(f"{citation_label} {url}" for url in final_urls)
        if body_text:
            return f"{body_text}\n\n{citations_block}".strip()
        return citations_block

    return body_text


def _condense_with_model(
    draft_text,
    question,
    retrieved_urls,
    client,
    provider,
    model,
    max_bullets,
    max_citations,
    citation_label,
):
    clean_urls = _dedupe_urls(retrieved_urls or [])
    urls_section = ""
    if clean_urls:
        urls_lines = "\n".join(f"- {url}" for url in clean_urls)
        urls_section = f"\nAllowed source URLs:\n{urls_lines}\n"

    rewrite_prompt = (
        f"Rewrite the draft answer below for the user question using only facts from the draft.\n"
        f"Requirements:\n"
        f"- Start with a brief bold lead-in (e.g., **To ...:**) when appropriate.\n"
        f"- Output at most {max_bullets} concise, flat items (merge trivial micro-steps like logging in + navigating into one step; keep each item to 1 short sentence).\n"
        f"- Use flat numbered steps (1., 2., ...) for step-by-step / how-to instructions (or when the draft uses numbered steps); use flat '- ' bullets for non-sequential facts.\n"
        f"- Bold UI paths/labels using **...** when present in the draft.\n"
        f"- Do NOT use sub-bullets or nested lists.\n"
        f"- Do NOT invent facts or URLs.\n"
        f"- End with 1 to {max_citations} lines formatted exactly as "
        f'"{citation_label} <url>" using only the provided URLs.\n'
        f"\nUser question: {question}\n"
        f"{urls_section}"
        f"\nDraft answer:\n{draft_text}"
    )

    try:
        if provider == "gemini":
            interaction = client.interactions.create(
                model=model,
                system_instruction=SYSTEM_PROMPT,
                input=rewrite_prompt,
            )
            rewritten = interaction.output_text or ""
        else:
            kwargs = {
                "model": model,
                "instructions": SYSTEM_PROMPT,
                "input": rewrite_prompt,
            }
            raw_temp = (os.getenv("OPENAI_TEMPERATURE") or "").strip()
            if raw_temp:
                try:
                    kwargs["temperature"] = float(raw_temp)
                except ValueError:
                    pass
            response = client.responses.create(**kwargs)
            rewritten = response.output_text or ""
    except Exception:
        return draft_text

    return rewritten.strip() or draft_text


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

    max_bullets, max_citations, citation_label = parse_prompt_constraints(SYSTEM_PROMPT)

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
        raw_text = interaction.output_text or ""
        retrieved_urls = []
    else:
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
        raw_text = response.output_text or ""
        retrieved_urls = extract_file_search_urls(response, citation_label=citation_label)

    candidate_text = raw_text
    if _count_list_items(raw_text, citation_label=citation_label) > max_bullets:
        candidate_text = _condense_with_model(
            draft_text=raw_text,
            question=question,
            retrieved_urls=retrieved_urls,
            client=client,
            provider=active_provider,
            model=model,
            max_bullets=max_bullets,
            max_citations=max_citations,
            citation_label=citation_label,
        )

    return enforce_response_format(
        candidate_text,
        retrieved_urls=retrieved_urls,
        max_bullets=max_bullets,
        max_citations=max_citations,
        citation_label=citation_label,
    )
