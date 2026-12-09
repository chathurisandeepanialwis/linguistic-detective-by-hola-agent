"""Advanced NLP metrics — TTR, hapax ratio, word length stats, bigrams, trigrams.

No external packages required.  Uses only the Python standard library.
"""

from collections import Counter

from unicode_processing import normalize_unicode, tokenize_grapheme_aware
from core_metrics import (
    word_frequency,
    detect_language,
    STOP_WORDS_EN,
    STOP_WORDS_SI,
)


# ---------------------------------------------------------------------------
# Lexical diversity (TTR)
# ---------------------------------------------------------------------------

def lexical_diversity(text, include_stop_words=False):
    """Return the Type-Token Ratio — unique words / total words.

    Values range from 0 (all repeats) to 1 (every word is unique).
    Higher values indicate more varied vocabulary.
    """
    text = normalize_unicode(text, "NFC")
    tokens = tokenize_grapheme_aware(text)

    if include_stop_words:
        # No filtering: count all tokens
        freq = Counter(t.lower() if detect_language(text) != "si" else t for t in tokens)
        total = len(tokens)
    else:
        # Filter stop words first, then compute TTR on filtered set only
        lang = detect_language(text)
        if lang == "si":
            filtered = [t for t in tokens if t not in STOP_WORDS_SI]
        else:
            filtered = [t for t in tokens if t.lower() not in STOP_WORDS_EN]
        freq = Counter(t.lower() for t in filtered)
        total = len(filtered)

    if total == 0:
        return 0.0
    return len(freq) / total


# ---------------------------------------------------------------------------
# Hapax legomena ratio
# ---------------------------------------------------------------------------

def hapax_legomena_ratio(text, include_stop_words=False):
    """Return the proportion of words that appear exactly once."""
    freq = word_frequency(text, include_stop_words=include_stop_words)
    total = sum(freq.values())
    if total == 0:
        return 0.0
    hapax = sum(1 for w, c in freq.items() if c == 1)
    return hapax / total


# ---------------------------------------------------------------------------
# Word length statistics
# ---------------------------------------------------------------------------

def word_length_stats(text):
    """Return statistics about word lengths.

    Returns a dict with keys:
      - average_length   : mean character count per word
      - median_length    : median character count
      - min_length       : shortest word length
      - max_length       : longest word length
      - length_distribution : Counter of {length: count}
    """
    text = normalize_unicode(text, "NFC")
    tokens = tokenize_grapheme_aware(text)
    if not tokens:
        return {
            "average_length": 0.0,
            "median_length": 0,
            "min_length": 0,
            "max_length": 0,
            "length_distribution": {},
        }
    lengths = [len(t) for t in tokens]
    lengths_sorted = sorted(lengths)
    mid = len(lengths_sorted) // 2
    median = (
        lengths_sorted[mid]
        if len(lengths_sorted) % 2 == 1
        else (lengths_sorted[mid - 1] + lengths_sorted[mid]) / 2
    )
    dist = Counter(lengths)
    return {
        "average_length": sum(lengths) / len(lengths),
        "median_length": median,
        "min_length": min(lengths),
        "max_length": max(lengths),
        "length_distribution": dist,
    }


# ---------------------------------------------------------------------------
# Bigrams & Trigrams
# ---------------------------------------------------------------------------

def bigrams(text):
    """Return adjacent word pairs (bigrams) as a Counter.

    Stop words are NOT filtered so that phrases like "natural language"
    are preserved.
    """
    text = normalize_unicode(text, "NFC")
    tokens = tokenize_grapheme_aware(text)
    if len(tokens) < 2:
        return Counter()
    pairs = [(tokens[i], tokens[i + 1]) for i in range(len(tokens) - 1)]
    return Counter(pairs)


def trigrams(text):
    """Return three-word sequences (trigrams) as a Counter."""
    text = normalize_unicode(text, "NFC")
    tokens = tokenize_grapheme_aware(text)
    if len(tokens) < 3:
        return Counter()
    triples = [(tokens[i], tokens[i + 1], tokens[i + 2]) for i in range(len(tokens) - 2)]
    return Counter(triples)


# ---------------------------------------------------------------------------
# Sinhala character-level statistics
# ---------------------------------------------------------------------------

# Sinhala vowels (U+0D85–U+0D96)
SINHALA_VOWELS = set(range(0x0D85, 0x0D97))
# Sinhala consonants (U+0D9A–U+0DEF)
SINHALA_CONSONANTS = set(range(0x0D9A, 0x0EFF))
# Sinhala digits (U+0DE6–U+0DE9)
SINHALA_DIGITS = set(range(0x0DE6, 0x0DEA))


def sinhala_char_stats(text):
    """Return character-level statistics for Sinhala text.

    Returns a dict with:
      - total_sinhala_chars : number of characters in the Sinhala Unicode block
      - vowels             : count of Sinhala vowel characters
      - consonants         : count of Sinhala consonant characters
      - digits             : count of Sinhala digit characters
      - other              : count of other Sinhala characters (virama, punctuation, etc.)
      - vowel_ratio        : proportion of vowels among Sinhala chars
      - consonant_ratio    : proportion of consonants among Sinhala chars
    """
    si_chars = [ch for ch in text if 0x0D80 <= ord(ch) <= 0x0FFF]
    total = len(si_chars)
    if total == 0:
        return {
            "total_sinhala_chars": 0,
            "vowels": 0,
            "consonants": 0,
            "digits": 0,
            "other": 0,
            "vowel_ratio": 0.0,
            "consonant_ratio": 0.0,
        }
    vowels = sum(1 for ch in si_chars if ord(ch) in SINHALA_VOWELS)
    consonants = sum(1 for ch in si_chars if ord(ch) in SINHALA_CONSONANTS)
    digits = sum(1 for ch in si_chars if ord(ch) in SINHALA_DIGITS)
    other = total - vowels - consonants - digits
    return {
        "total_sinhala_chars": total,
        "vowels": vowels,
        "consonants": consonants,
        "digits": digits,
        "other": other,
        "vowel_ratio": round(vowels / total, 4),
        "consonant_ratio": round(consonants / total, 4),
    }


# ---------------------------------------------------------------------------
# Convenience wrapper
# ---------------------------------------------------------------------------

def analyse_as_dict(text, label="Text"):
    """Return all analysis results as a JSON-serializable dict."""
    from unicode_processing import detect_scripts
    from language_detection import detect_language, detect_language_segments, per_script_word_frequency
    from core_metrics import word_frequency, word_count, sentence_count, unique_word_count

    lang = detect_language(text)
    lang_name = {"si": "Sinhala", "en": "English", "unknown": "Unknown"}.get(lang, lang)

    segments = detect_language_segments(text)
    script_freq = per_script_word_frequency(text)
    freq = word_frequency(text)
    ttr = lexical_diversity(text)
    hlr = hapax_legomena_ratio(text)
    wl = word_length_stats(text)
    bgs = bigrams(text)
    tris = trigrams(text)

    return {
        "label": label,
        "language": lang_name,
        "language_code": lang,
        "text_preview": text[:200],
        "word_count": word_count(text),
        "sentence_count": sentence_count(text),
        "unique_word_count": unique_word_count(text),
        "mixed_language_detected": len(segments) > 1,
        "language_segments": [{"text": s[0][:100], "language": s[1]} for s in segments],
        "si_words": dict(script_freq["si"].most_common(10)),
        "en_words": dict(script_freq["en"].most_common(10)),
        "top_words": [(w, c) for w, c in freq.most_common(20)],
        "lexical_diversity_ttr": round(ttr, 4),
        "hapax_legomena_ratio": round(hlr, 4),
        "word_length_avg": round(wl["average_length"], 2),
        "word_length_median": wl["median_length"],
        "word_length_min": wl["min_length"],
        "word_length_max": wl["max_length"],
        "length_distribution": {str(k): v for k, v in sorted(wl["length_distribution"].items())},
        "bigrams": [({"first": b[0][0], "second": b[0][1]}, b[1]) for b in bgs.most_common(10)],
        "trigrams": [({"first": t[0][0], "second": t[0][1], "third": t[0][2]}, t[1]) for t in tris.most_common(10)] if tris else [],
    }
