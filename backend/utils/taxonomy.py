from typing import Any, Dict, List


def infer_tags(title: str, abstract: str) -> List[str]:
    text = f"{title} {abstract}".lower()
    candidates: Dict[str, List[str]] = {
        "LLM": ["llm", "language model", "transformer", "gpt"],
        "Alignment": ["alignment", "safety", "rlhf", "constitutional"],
        "Vision": ["vision", "image", "video", "multimodal"],
        "RL": ["reinforcement", "policy", "reward", "agent"],
        "Systems": ["systems", "inference", "serving", "efficiency", "latency"],
    }
    tags: List[str] = []
    for tag, keywords in candidates.items():
        if any(keyword in text for keyword in keywords):
            tags.append(tag)
    return tags or ["General"]


def empty_summary() -> Dict[str, Any]:
    return {
        "tldr": "",
        "core_contribution": "",
        "why_it_matters": "",
        "limitations": "",
        "future_direction": "",
    }
