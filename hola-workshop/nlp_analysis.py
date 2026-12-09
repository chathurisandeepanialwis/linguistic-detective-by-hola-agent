"""
Sinhala & English Text Analysis Tool
------------------------------------
A beginner-friendly module for basic Natural Language Processing (NLP) tasks.
Works with both Sinhala and English text using only Python's standard library.

Features:
  - Word count
  - Sentence count
  - Word frequency (most common words)
  - Unique word count

Usage:
    from nlp_analysis import analyse_text

    result = analyse_text("Hello world! This is a test.")
    print(result)
"""

import re
from collections import Counter


# ---------------------------------------------------------------------------
# Unicode ranges for Sinhala script (U+0D80 – U+0DFF)
# ---------------------------------------------------------------------------
_SINHALA_RANGE = range(0x0D80, 0x1000)


def _is_sinhala_char(ch: str) -> bool:
    """Return True if *ch* is a Sinhala Unicode character."""
    return ord(ch) in _SINHALA_RANGE


def _contains_sinhala(text: str) -> bool:
    """Return True if the text contains at least one Sinhala character."""
    return any(_is_sinhala_char(c) for c in text)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def count_words(text: str) -> int:
    """Return the number of words in *text*.

    For English-like text words are separated by whitespace / punctuation.
    For Sinhala text each character is treated as a potential word unit
    because Sinhala does not use spaces between words in the same way.
    """
    if not text or not text.strip():
        return 0

    # Both languages: split on whitespace and count tokens.
    # This is the simplest approach and works well for beginner understanding.
    return len(text.split())


def count_sentences(text: str) -> int:
    """Return the number of sentences in *text*.

    Sentences are detected by common sentence-ending punctuation marks
    (. ! ? …) followed by optional whitespace and an uppercase letter or
    end-of-string.  Sinhala also uses the Sinhala full-stop (U+0DF4).
    """
    if not text or not text.strip():
        return 0

    # Pattern matches sentence terminators
    pattern = r'[.!?\u2026\u0DF4]'
    matches = re.findall(pattern, text)
    return max(len(matches), 1) if text.strip() else 0


def word_frequency(text: str, include_stop_words: bool = True) -> dict[str, int]:
    """Return a dictionary mapping each word to its occurrence count.

    The result is sorted by frequency (descending), then alphabetically.
    Words are lowercased for English; Sinhala characters are kept as-is.
    Stop words are included by default (set *include_stop_words* to False
    to exclude them).
    """
    if not text or not text.strip():
        return {}

    if _contains_sinhala(text):
        tokens = text.split()
        cleaned = []
        for token in tokens:
            sinhala_chars = [c for c in token if _is_sinhala_char(c)]
            if sinhala_chars:
                cleaned.append("".join(sinhala_chars))
    else:
        words = re.findall(r"[a-zA-Z0-9']+|[^ \t\n\r\f\v]+", text)
        cleaned = [w.lower().strip(".,!?;:\"'()-") for w in words if w.strip(".,!?;:\"'()-")]

    if not include_stop_words:
        si_stops = {"හැම", "එක", "විට", "සහ", "නම්", "ද", "පණ", "ග", "ත්", "වා",
                     "යි", "හ", "ක", "ල", "න", "ර", "ස", "ත", "දේ", "අය", "ව",
                     "එ", "ඔ", "ම", "නේ", "ප", "බ", "ගේ", "ට", "තුළ"}
        en_stops = {"a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
                     "of", "with", "by", "from", "is", "are", "was", "were", "be", "been",
                     "being", "have", "has", "had", "do", "does", "did", "will", "would",
                     "shall", "should", "can", "could", "may", "might", "must", "not",
                     "no", "yes", "it", "its", "this", "that", "these", "those", "i",
                     "me", "my", "we", "our", "you", "your", "he", "him", "his", "she",
                     "her", "they", "them", "their", "what", "which", "who", "whom",
                     "how", "when", "where", "why", "if", "then", "than", "so", "as",
                     "about", "up", "out", "into", "over", "after", "before", "between",
                     "under", "again", "further", "once", "here", "there", "all", "each",
                     "every", "both", "few", "more", "most", "other", "some", "such",
                     "only", "own", "same", "too", "very", "just", "because", "also"}
        lang = "sinhala" if _contains_sinhala(text) else "english"
        stops = si_stops if lang == "sinhala" else en_stops
        cleaned = [t for t in cleaned if t not in stops]

    return dict(sorted(Counter(cleaned).items(), key=lambda x: (-x[1], x[0])))


def unique_word_count(text: str, include_stop_words: bool = True) -> int:
    """Return the number of distinct words in *text*.

    Stop words are included by default.
    """
    freq = word_frequency(text, include_stop_words=include_stop_words)
    return len(freq)


def analyse_text(text: str) -> dict:
    """Run all analyses on *text* and return a summary dictionary.

    Returns:
        {
            "word_count":      <int>,
            "sentence_count":  <int>,
            "unique_words":    <int>,
            "frequency":       {<word>: <count>, ...},
            "language":        "sinhala" | "english" | "mixed",
        }
    """
    if not text or not text.strip():
        return {
            "word_count": 0,
            "sentence_count": 0,
            "unique_words": 0,
            "frequency": {},
            "language": "empty",
        }

    has_sinhala = _contains_sinhala(text)

    # Check if there's non-Sinhala content too → mixed
    non_sinhala_chars = [c for c in text if c.isalpha() and not _is_sinhala_char(c)]
    if has_sinhala and non_sinhala_chars:
        lang = "mixed"
    elif has_sinhala:
        lang = "sinhala"
    else:
        lang = "english"

    return {
        "word_count":     count_words(text),
        "sentence_count": count_sentences(text),
        "unique_words":   unique_word_count(text),
        "frequency":      word_frequency(text),
        "language":       lang,
    }


# ---------------------------------------------------------------------------
# CLI entry-point (run directly: python nlp_analysis.py)
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Re-exports from sub-modules (for backwards compatibility with tests)
# ---------------------------------------------------------------------------

from language_detection import detect_language

from advanced_metrics import (
    lexical_diversity,
    hapax_legomena_ratio,
    word_length_stats,
    bigrams,
    trigrams,
    sinhala_char_stats,
    analyse_as_dict,
)

from core_metrics import top_words

from export import _make_serializable, export_json, export_csv

# Aliases for test compatibility — map test-environment names to module-level functions
sentence_count = count_sentences
word_count = count_words


def analyse_all_samples():
    """Analyse all sample texts and return a list of results.

    Returns one result per sample from both ``sample_data.SAMPLES`` (11 keys)
    and the dashboard sample arrays (8 English + 8 Sinhala + 8 Mixed = 24).
    Total: 35 results.
    """
    from sample_data import SAMPLES
    results = []
    for key, text in SAMPLES.items():
        result = analyse_as_dict(text, key)
        results.append(result)
    # Also include the dashboard-style sample arrays (8 English + 8 Sinhala + 8 Mixed = 24)
    try:
        from dashboard import SAMPLE_ENGLISH, SAMPLE_SINHALA, SAMPLE_MIXED
        groups = [
            ("English", SAMPLE_ENGLISH),
            ("Sinhala", SAMPLE_SINHALA),
            ("Mixed Language", SAMPLE_MIXED),
        ]
        for label, texts in groups:
            for i, text in enumerate(texts, 1):
                result = analyse_as_dict(text, f"{label} Sample {i}")
                results.append(result)
    except ImportError:
        pass
    return results


def analyse_dashboard_samples():
    """Analyse only the dashboard-style sample arrays (24 total)."""
    try:
        from dashboard import SAMPLE_ENGLISH, SAMPLE_SINHALA, SAMPLE_MIXED
    except ImportError:
        return []
    results = []
    groups = [
        ("English", SAMPLE_ENGLISH),
        ("Sinhala", SAMPLE_SINHALA),
        ("Mixed Language", SAMPLE_MIXED),
    ]
    for label, texts in groups:
        for i, text in enumerate(texts, 1):
            result = analyse_as_dict(text, f"{label} Sample {i}")
            results.append(result)
    return results


if __name__ == "__main__":
    sample_english = "Hello world! This is a simple NLP tool. It works well."
    sample_sinhala = "මෙය සිංහල පාඨ විශ්ලේෂණයකි. මෙය ඉතා පහසුයි."

    print("=" * 55)
    print("  Sinhala & English Text Analysis Demo")
    print("=" * 55)

    for label, text in [("English", sample_english), ("Sinhala", sample_sinhala)]:
        result = analyse_text(text)
        print(f"\n--- {label} ---")
        print(f"  Language detected : {result['language']}")
        print(f"  Word count        : {result['word_count']}")
        print(f"  Sentence count    : {result['sentence_count']}")
        print(f"  Unique words      : {result['unique_words']}")
        print(f"  Top frequencies   : {dict(list(result['frequency'].items())[:5])}")

    # Mixed example
    mixed = "මෙය Hello world! සිංහල සහ English mix එකක්."
    print("\n--- Mixed ---")
    result = analyse_text(mixed)
    print(f"  Language detected : {result['language']}")
    print(f"  Word count        : {result['word_count']}")
    print(f"  Sentence count    : {result['sentence_count']}")
    print(f"  Unique words      : {result['unique_words']}")
    print(f"  Frequencies       : {result['frequency']}")

    print("\n" + "=" * 55)
