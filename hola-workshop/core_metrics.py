"""Core NLP metrics — word count, sentence count, unique words, frequency.

No external packages required.  Uses only the Python standard library.
"""

import re
from collections import Counter

from unicode_processing import (
    normalize_unicode,
    tokenize_grapheme_aware,
)
from language_detection import detect_language

# ---------------------------------------------------------------------------
# Stop-word lists (extensible)
# ---------------------------------------------------------------------------

STOP_WORDS_EN = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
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
    "only", "own", "same", "too", "very", "just", "because", "also",
}

STOP_WORDS_SI = {
    # Common particles & connectors
    "හැම", "එක", "විට", "සහ", "නම්", "ද", "පණ", "ග", "ත්", "වා",
    "යි", "හ", "ක", "ල", "න", "ර", "ස", "ත", "දේ", "අය", "ව",
    "එ", "ඔ", "ම", "නේ", "ප", "බ", "ගේ", "ට", "තුළ", "අතින්",
    "මෙන්", "යුතු", "ලා", "කියන", "පමණ", "වැනි", "දක්වා",
    # Additional common stop words
    "අ", "ඉ", "උ", "ඊ", "ඔ", "ආ", "ඇ", "ඈ", "ඌ", "ඍ", "ඎ", "ඏ",
    "හැ", "එ", "ඒ", "මේ", "ඒ", "ඕ", "කී", "යන", "වූ", "වන",
    "කර", "ගන්නා", "ගත්", "ලද", "ලැබ", "මෙන්ම", "පමණක්",
    "සඳහා", "අධික", "වැඩි", "අඩු", "නො", "නැත", " ඇත",
}


def _filter_stop_words(tokens, lang):
    """Remove stop words from *tokens* based on detected language."""
    if lang == "si":
        return [t for t in tokens if t not in STOP_WORDS_SI]
    return [t for t in tokens if t not in STOP_WORDS_EN]


# ---------------------------------------------------------------------------
# Word count
# ---------------------------------------------------------------------------

def word_count(text):
    """Return the number of words in *text*.

    Uses grapheme-aware tokenisation so Sinhala combining characters
    and ZWJ sequences are kept together.  Punctuation is stripped.
    """
    text = normalize_unicode(text, "NFC")
    tokens = tokenize_grapheme_aware(text)
    return len(tokens)


# ---------------------------------------------------------------------------
# Sentence count
# ---------------------------------------------------------------------------

_SENTENCE_ENDINGS = re.compile(
    r'[.!?\u2026\u0DF4]'  # Latin . ! ? … + Sinhala purna virama (U+0DF4)
)


def sentence_count(text):
    """Return the number of sentences in *text*.

    Splits on ``.``, ``!``, ``?`` plus Sinhala-specific terminators
    (U+0964 devanagari danda, U+0D71 sinhala kanna, U+0D85 al-kanna).
    If the text has no trailing punctuation but is non-empty it counts
    as one sentence.
    """
    text = normalize_unicode(text, "NFC").strip()
    if not text:
        return 0
    endings = _SENTENCE_ENDINGS.findall(text)
    count = len(endings)
    if count == 0 and text.strip():
        count = 1
    return count


# ---------------------------------------------------------------------------
# Word frequency
# ---------------------------------------------------------------------------

def word_frequency(text, include_stop_words=False):
    """Return a Counter mapping each word to its occurrence count.

    English words are lower-cased for case-insensitive counting.
    Sinhala is used as-is (no case distinction).  Stop words are
    excluded by default.
    """
    text = normalize_unicode(text, "NFC")
    tokens = tokenize_grapheme_aware(text)
    lang = detect_language(text)

    if lang == "en":
        tokens = [t.lower() for t in tokens]

    if not include_stop_words:
        tokens = _filter_stop_words(tokens, lang)

    return Counter(tokens)


# ---------------------------------------------------------------------------
# Unique word count
# ---------------------------------------------------------------------------

def unique_word_count(text, include_stop_words=False):
    """Return the number of distinct words in *text*.

    Stop words are excluded by default.
    """
    freq = word_frequency(text, include_stop_words=include_stop_words)
    return len(freq)


# ---------------------------------------------------------------------------
# Top words
# ---------------------------------------------------------------------------

def top_words(text, n=10, include_stop_words=False):
    """Return the *n* most frequent words as a list of ``(word, count)`` tuples."""
    freq = word_frequency(text, include_stop_words=include_stop_words)
    return freq.most_common(n)
