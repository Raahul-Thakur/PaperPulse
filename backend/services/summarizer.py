import json
from typing import Dict
from openai import OpenAI
from ..config import get_settings
from ..utils.taxonomy import empty_summary


PROMPT = """
You are an expert AI research analyst.
Return strict JSON with keys: tldr, core_contribution, why_it_matters, limitations, future_direction.
Keep each field concise and factual.
""".strip()


def summarize_paper(title: str, abstract: str) -> Dict:
    settings = get_settings()
    if not settings.openai_api_key:
        return empty_summary()

    client = OpenAI(api_key=settings.openai_api_key)
    response = client.responses.create(
        model=settings.openai_model,
        input=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": f"Title: {title}\nAbstract: {abstract}"},
        ],
        temperature=0.2,
    )

    text = response.output_text.strip()
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        return empty_summary()

    summary = empty_summary()
    summary.update({k: str(v) for k, v in parsed.items() if k in summary})
    return summary
