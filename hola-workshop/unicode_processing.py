"""
Unicode Text Processing for Sinhala and English

Handles:
  - Unicode normalization (NFC / NFD)
  - Grapheme-aware tokenization (combining characters, ZWJ sequences)
  - Script detection per character
  - Character-level analysis (diacritics, combining marks, script distribution)
  - Romanized transliteration (Sinhala -> ASCII approximation)

All stdlib — no external packages required.
"""

import re
import unicodedata
from collections import Counter


# ---------------------------------------------------------------------------
# Unicode block ranges for common scripts
# ---------------------------------------------------------------------------

SCRIPT_RANGES = {
    "Latin":      [(0x0041, 0x005A), (0x0061, 0x007A), (0x00C0, 0x024F)],
    "Sinhala":    [(0x0D80, 0x0DFF)],
    "Devanagari": [(0x0900, 0x097F)],
    "Tamil":      [(0x0B80, 0x0BFF)],
    "Telugu":     [(0x0C00, 0x0C7F)],
    "Kannada":    [(0x0C80, 0x0CFF)],
    "Malayalam":  [(0x0D00, 0x0D7F)],
    "Gurmukhi":   [(0x0A00, 0x0A7F)],
    "Arabic":     [(0x0600, 0x06FF), (0x0750, 0x077F), (0x08A0, 0x08FF)],
    "Cyrillic":   [(0x0400, 0x04FF), (0x0500, 0x052F)],
    "Greek":      [(0x0370, 0x03FF)],
    "Hebrew":     [(0x0590, 0x05FF)],
    "Thai":       [(0x0E00, 0x0E7F)],
    "Chinese":    [(0x4E00, 0x9FFF), (0x3000, 0x303F), (0x3300, 0x33FF)],
    "Japanese_Hiragana": [(0x3040, 0x309F)],
    "Japanese_Katakana": [(0x30A0, 0x30FF)],
}

# Combining / diacritical mark categories in Unicode
COMBINING_CATEGORIES = {
    "Mn",  # Non-spacing mark
    "Mc",  # Spacing combining mark
    "Me",  # Enclosing mark
}

# Zero-width characters that appear in complex scripts
ZW_CHARACTERS = {"\u200C", "\u200D", "\u200B", "\uFEFF"}


# ---------------------------------------------------------------------------
# Normalization
# ---------------------------------------------------------------------------

def normalize_unicode(text, form="NFC"):
    """Normalize text to NFC or NFD form.

    NFC composes characters (e.g. e + combining acute -> é).
    NFD decomposes them (é -> e + combining acute).

    This is critical for Sinhala because some inputs arrive in decomposed
    form with separate virama + consonant pairs.
    """
    if form not in ("NFC", "NFD"):
        raise ValueError("form must be 'NFC' or 'NFD'")
    return unicodedata.normalize(form, text)


def detect_normalization_form(text):
    """Return 'NFC', 'NFD', or 'mixed' based on whether combining marks are present."""
    has_composing = any(unicodedata.category(ch).startswith("M") for ch in text)
    normalized = normalize_unicode(text, "NFC")
    if normalized == text:
        return "NFC"
    return "NFD" if not has_composing else "mixed"


# ---------------------------------------------------------------------------
# Script detection
# ---------------------------------------------------------------------------

def detect_script(char):
    """Return the script name for a single character, or 'Unknown'."""
    cat = unicodedata.category(char)
    code = ord(char)

    # Combining marks belong to whatever script context they're in;
    # we classify them under the dominant script later.
    if cat in COMBINING_CATEGORIES:
        return "CombiningMark"

    if char in ZW_CHARACTERS:
        return "ZeroWidth"

    for script, ranges in SCRIPT_RANGES.items():
        for lo, hi in ranges:
            if lo <= code <= hi:
                return script

    if cat.startswith("L"):
        return "OtherLetter"
    return "Unknown"


def detect_scripts(text):
    """Return a dict mapping script names to their character counts."""
    scripts = Counter()
    for ch in text:
        scripts[detect_script(ch)] += 1
    return dict(scripts)


def dominant_script(text):
    """Return the most common script in *text*, or 'Unknown'."""
    scripts = detect_scripts(text)
    if not scripts:
        return "Unknown"
    return max(scripts, key=scripts.get)


# ---------------------------------------------------------------------------
# Grapheme-aware tokenization
# ---------------------------------------------------------------------------

def grapheme_split(text):
    """Split text into grapheme clusters.

    A grapheme cluster is what a user perceives as a single character.
    For Sinhala this means combining characters and ZWJ sequences stay
    attached to their base consonant instead of being split apart.

    Uses a simple state machine approach compatible with Python stdlib.
    """
    if not text:
        return []

    clusters = []
    current = text[0]

    for ch in text[1:]:
        cat = unicodedata.category(ch)
        # If the character is a combining mark, append it to the current cluster
        if cat in COMBINING_CATEGORIES:
            current += ch
        # Zero-width joiner: keep extending the cluster
        elif ch == "\u200D":
            current += ch
        # Zero-width non-joiner: break the cluster
        elif ch == "\u200C":
            if current:
                clusters.append(current)
            current = ""
        # Zero-width space: treat as separator
        elif ch == "\u200B":
            if current:
                clusters.append(current)
            current = ""
        else:
            if current:
                clusters.append(current)
            current = ch

    if current:
        clusters.append(current)
    return clusters


def tokenize_grapheme_aware(text):
    """Tokenize text into words using grapheme clusters.

    Splits on whitespace first, then ensures each word's internal
    combining characters and ZWJ sequences are kept together.
    """
    raw_tokens = text.split()
    tokens = []
    for raw in raw_tokens:
        clusters = grapheme_split(raw)
        cleaned = [c.strip(".,;:!?\"'()[]{}") for c in clusters]
        cleaned = [c for c in cleaned if c]
        # Rejoin clusters that belong to one word
        word = "".join(cleaned)
        if word:
            tokens.append(word)
    return tokens


# ---------------------------------------------------------------------------
# Character-level analysis
# ---------------------------------------------------------------------------

def count_combining_marks(text):
    """Return the number of combining/diacritical characters in *text*."""
    return sum(1 for ch in text if unicodedata.category(ch) in COMBINING_CATEGORIES)


def count_zero_width_chars(text):
    """Return the number of zero-width characters (ZWJ, ZWNJ, BOM)."""
    return sum(1 for ch in text if ch in ZW_CHARACTERS)


def character_distribution(text):
    """Return a detailed breakdown of character properties.

    Returns a dict with keys:
      - total_characters
      - alphabetic
      - digits
      - punctuation
      - whitespace
      - combining_marks
      - zero_width
      - other
      - unique_characters (count)
      - scripts (dict from detect_scripts)
    """
    cats = Counter(unicodedata.category(ch) for ch in text)
    return {
        "total_characters": len(text),
        "alphabetic": cats.get("Lu", 0) + cats.get("Ll", 0) + cats.get("Lt", 0),
        "digits": cats.get("Nd", 0),
        "punctuation": cats.get("Pc", 0) + cats.get("Pd", 0) + cats.get("Ps", 0) + cats.get("Pe", 0) + cats.get("Pi", 0) + cats.get("Pf", 0) + cats.get("Po", 0),
        "whitespace": cats.get("Zs", 0) + cats.get("Zl", 0) + cats.get("Zp", 0),
        "combining_marks": sum(cats.get(c, 0) for c in COMBINING_CATEGORIES),
        "zero_width": count_zero_width_chars(text),
        "other": sum(v for k, v in cats.items() if k[0] not in "ALPDZ"),
        "unique_characters": len(set(text)),
        "scripts": detect_scripts(text),
    }


# ---------------------------------------------------------------------------
# Transliteration (Sinhala -> Romanized ASCII approximation)
# ---------------------------------------------------------------------------

SINHALA_ROMAN_MAP = {
    # Vowels
    "අ": "a", "ආ": "ā", "ඇ": "æ", "ඈ": "ē", "ඉ": "i",
    "ඊ": "ī", "උ": "u", "ඌ": "ū", "ඍ": "ṛ", "ඎ": "ṝ",
    "ඏ": "ḷ", "ඐ": "ḹ",
    # Consonants
    "ක": "k", "ඛ": "kh", "ග": "g", "ඝ": "gh", "ඟ": "ṅ",
    "ච": "c", "ඡ": "ch", "ජ": "j", "ඣ": "jh", "ඤ": "ñ",
    "ට": "ṭ", "ඨ": "ṭh", "ඩ": "ḍ", "ඪ": "ḍh", "ණ": "ṇ",
    "ත": "t", "ථ": "th", "ද": "d", "ධ": "dh", "න": "n",
    "ප": "p", "ඵ": "ph", "බ": "b", "භ": "bh", "ම": "m",
    "ය": "y", "ර": "r", "ල": "l", "ව": "v", "ශ": "ś",
    "ෂ": "ṣ", "ස": "s", "හ": "h", "ළ": "ḷ", "ෆ": "f",
    # Special
    "්": "",  # virama (suppresses inherent vowel)
}


def transliterate_sinhala_to_roman(text):
    """Approximate Romanization of Sinhala text.

    Simple character-by-character substitution. Does not handle
    complex conjunct logic perfectly but gives a reasonable
    approximation for research purposes.
    Combining marks are stripped from the output for readability.
    """
    result = []
    i = 0
    while i < len(text):
        ch = text[i]
        cat = unicodedata.category(ch)
        if cat in COMBINING_CATEGORIES:
            # Skip combining marks in transliteration output
            pass
        elif ch in SINHALA_ROMAN_MAP:
            result.append(SINHALA_ROMAN_MAP[ch])
        elif ch in ZW_CHARACTERS:
            pass
        else:
            result.append(ch)
        i += 1
    return "".join(result)


# ---------------------------------------------------------------------------
# Convenience wrapper
# ---------------------------------------------------------------------------

def analyze_unicode_properties(text, label="Text"):
    """Run all Unicode analyses and print results."""
    print(f"\n{'=' * 50}")
    print(f"  Unicode Analysis: {label}")
    print(f"{'=' * 50}")

    norm = detect_normalization_form(text)
    print(f"  Normalization form : {norm}")

    dist = character_distribution(text)
    print(f"  Total characters   : {dist['total_characters']}")
    print(f"  Unique characters  : {dist['unique_characters']}")
    print(f"  Alphabetic         : {dist['alphabetic']}")
    print(f"  Digits             : {dist['digits']}")
    print(f"  Punctuation        : {dist['punctuation']}")
    print(f"  Whitespace         : {dist['whitespace']}")
    print(f"  Combining marks    : {dist['combining_marks']}")
    print(f"  Zero-width chars   : {dist['zero_width']}")

    scripts = dist["scripts"]
    if scripts:
        print(f"  Scripts found:")
        for script, count in sorted(scripts.items(), key=lambda x: -x[1]):
            print(f"    {script}: {count}")

    dom = dominant_script(text)
    print(f"  Dominant script    : {dom}")

    # Grapheme-aware tokenization
    tokens = tokenize_grapheme_aware(text)
    print(f"  Grapheme tokens    : {len(tokens)}")
    if tokens:
        print(f"  Tokens: {tokens[:10]}")

    # Transliteration if Sinhala detected
    if dom == "Sinhala":
        roman = transliterate_sinhala_to_roman(text)
        print(f"  Romanized          : {roman[:100]}")
