"""Language detection and mixed-language handling.

No external packages required.  Uses only the Python standard library.
"""

from collections import Counter


def detect_language(text):
    """Return 'si' for Sinhala, 'en' for English, or 'unknown'.

    We check whether any character falls inside the Unicode blocks used by
    each script.  This requires no external libraries.
    """
    si_chars = sum(1 for ch in text if "\u0D80" <= ch <= "\u0DFF")
    en_chars = sum(1 for ch in text.lower() if ch.isascii() and ch.isalpha())

    total = si_chars + en_chars
    if total == 0:
        return "unknown"
    ratio_si = si_chars / total
    if ratio_si > 0.5:
        return "si"
    return "en"


def detect_language_segments(text):
    """Detect contiguous language segments within *text*.

    Returns a list of ``(segment_text, language_code)`` tuples where
    ``language_code`` is 'si', 'en', or 'unknown'.  Whitespace between
    segments is collapsed so that adjacent same-language words are merged.
    """
    if not text.strip():
        return []

    tokens = text.split()
    if not tokens:
        return []

    segments = []
    current_lang = detect_language(tokens[0])
    current_tokens = [tokens[0]]

    for token in tokens[1:]:
        lang = detect_language(token)
        if lang != current_lang:
            segments.append((" ".join(current_tokens), current_lang))
            current_lang = lang
            current_tokens = [token]
        else:
            current_tokens.append(token)

    segments.append((" ".join(current_tokens), current_lang))
    return segments


def per_script_word_frequency(text):
    """Return word frequencies separated by script.

    Returns a dict with keys 'si' (Sinhala words) and 'en' (English words),
    each mapping to a Counter of word -> count.
    """
    from unicode_processing import normalize_unicode, tokenize_grapheme_aware
    from core_metrics import STOP_WORDS_SI, STOP_WORDS_EN

    text = normalize_unicode(text, "NFC")
    tokens = tokenize_grapheme_aware(text)

    freq_si = Counter()
    freq_en = Counter()

    for token in tokens:
        si_count = sum(1 for ch in token if "\u0D80" <= ch <= "\u0DFF")
        en_count = sum(1 for ch in token if ch.isascii() and ch.isalpha())

        if si_count > en_count:
            freq_si[token] += 1
        elif en_count > 0:
            freq_en[token.lower()] += 1

    if freq_si:
        freq_si = Counter({w: c for w, c in freq_si.items() if w not in STOP_WORDS_SI})
    if freq_en:
        freq_en = Counter({w: c for w, c in freq_en.items() if w not in STOP_WORDS_EN})

    return {"si": freq_si, "en": freq_en}


def mixed_language_report(text):
    """Produce a detailed report for mixed-language (code-switching) text."""
    from unicode_processing import detect_scripts, normalize_unicode

    text_clean = normalize_unicode(text, "NFC")
    si_chars = sum(1 for ch in text_clean if "\u0D80" <= ch <= "\u0DFF")
    en_chars = sum(1 for ch in text_clean.lower() if ch.isascii() and ch.isalpha())
    total_alpha = si_chars + en_chars

    segments = detect_language_segments(text_clean)
    freq = per_script_word_frequency(text_clean)

    return {
        "dominant_language": detect_language(text_clean),
        "has_mixed_language": len(segments) > 1,
        "segments": segments,
        "script_distribution": detect_scripts(text_clean),
        "si_words": freq["si"],
        "en_words": freq["en"],
        "total_si_chars": si_chars,
        "total_en_chars": en_chars,
        "mixing_ratio": si_chars / total_alpha if total_alpha > 0 else 0.0,
    }
