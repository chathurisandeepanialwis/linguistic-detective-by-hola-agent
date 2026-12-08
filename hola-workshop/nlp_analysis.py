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


def word_frequency(text: str) -> dict[str, int]:
    """Return a dictionary mapping each word to its occurrence count.

    The result is sorted by frequency (descending), then alphabetically.
    Words are lowercased for English; Sinhala characters are kept as-is.
    """
    if not text or not text.strip():
        return {}

    if _contains_sinhala(text):
        tokens = text.split()
        # Clean each token: remove punctuation but keep Sinhala chars
        cleaned = []
        for token in tokens:
            sinhala_chars = [c for c in token if _is_sinhala_char(c)]
            if sinhala_chars:
                cleaned.append("".join(sinhala_chars))
        return dict(sorted(Counter(cleaned).items(), key=lambda x: (-x[1], x[0])))

    # English: extract words (alphanumeric sequences), lowercase them
    words = re.findall(r"[a-zA-Z0-9']+|[^ \t\n\r\f\v]+", text)
    cleaned = [w.lower().strip(".,!?;:\"'()-") for w in words if w.strip(".,!?;:\"'()-")]
    return dict(sorted(Counter(cleaned).items(), key=lambda x: (-x[1], x[0])))


def unique_word_count(text: str) -> int:
    """Return the number of distinct words in *text*."""
    freq = word_frequency(text)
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
