\"\"\"Simple quality signals (placeholder for Phase 2).\"\"\"

from __future__ import annotations


def basic_stats(text: str) -> dict[str, float]:
    """Very lightweight surface metrics. Will be expanded later."""
    words = text.split()
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    avg_sentence_len = len(words) / max(len(sentences), 1)
    return {
        "word_count": float(len(words)),
        "sentence_count": float(len(sentences)),
        "avg_sentence_length": avg_sentence_len,
    }
