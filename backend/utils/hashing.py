import hashlib
from typing import Iterable


def normalize_text(value: str) -> str:
    return " ".join((value or "").strip().lower().split())


def compute_content_hash(title: str, abstract: str, authors: Iterable[str]) -> str:
    normalized_authors = "|".join(sorted(a.strip().lower() for a in (authors or [])))
    base = f"{normalize_text(title)}|{normalize_text(abstract)}|{normalized_authors}"
    return hashlib.sha256(base.encode("utf-8")).hexdigest()
