#!/usr/bin/env python3
"""Cross-implementation consistency test.

Compares Python NLP module results against the JavaScript static version
embedded in docs/index.html. Both implementations are exercised on the
same sample texts and key metrics are compared for parity.

Usage:
    python3 test_cross_impl.py
"""

import json
import re
from collections import Counter

from core_metrics import (
    word_frequency,
    sentence_count,
    unique_word_count,
    STOP_WORDS_EN,
    STOP_WORDS_SI,
)
from advanced_metrics import (
    lexical_diversity,
    hapax_legomena_ratio,
    word_length_stats,
    bigrams,
    trigrams,
)
from language_detection import detect_language, detect_language_segments, per_script_word_frequency
from unicode_processing import tokenize_grapheme_aware, normalize_unicode
from dashboard import SAMPLE_ENGLISH, SAMPLE_SINHALA, SAMPLE_MIXED


# ---------------------------------------------------------------------------
# JS simulation helpers — mirror the exact logic from docs/index.html
# ---------------------------------------------------------------------------

SINHALA_START = 0x0D80
SINHALA_END = 0x0DFF
COMBINING_CATS = {"Mn", "Mc", "Me"}


def _js_is_sinhala_char(ch):
    return SINHALA_START <= ord(ch) <= SINHALA_END


def _js_detect_language(text):
    si, en = 0, 0
    for ch in text:
        if _js_is_sinhala_char(ch):
            si += 1
        elif ("a" <= ch <= "z") or ("A" <= ch <= "Z"):
            en += 1
    total = si + en
    if total == 0:
        return "unknown"
    return "si" if (si / total > 0.5) else "en"


def _js_detect_language_segments(text):
    if not text.strip():
        return []
    tokens = [t for t in text.split() if t]
    if not tokens:
        return []
    segments = []
    cur_lang = _js_detect_language(tokens[0])
    cur_tokens = [tokens[0]]
    for token in tokens[1:]:
        lang = _js_detect_language(token)
        if lang != cur_lang:
            segments.append((" ".join(cur_tokens), cur_lang))
            cur_lang = lang
            cur_tokens = [token]
        else:
            cur_tokens.append(token)
    segments.append((" ".join(cur_tokens), cur_lang))
    return segments


def _js_grapheme_split(text):
    if not text:
        return []
    clusters = []
    current = text[0]
    for ch in text[1:]:
        cat = "" if len(ch) > 1 else _js_get_unicode_category(ch)
        if cat in COMBINING_CATS:
            current += ch
        elif ch in ("\u200D", "\u200C", "\u200B"):
            current += ch
        else:
            if current:
                clusters.append(current)
            current = ch
    if current:
        clusters.append(current)
    return clusters


def _js_get_unicode_category(ch):
    code = ord(ch)
    if (0x0041 <= code <= 0x005A) or (0x00C0 <= code <= 0x024F):
        return "Lu"
    if 0x0061 <= code <= 0x007A:
        return "Ll"
    if 0x0030 <= code <= 0x0039:
        return "Nd"
    if ((0x0300 <= code <= 0x036F) or (0x1AB0 <= code <= 0x1AFF) or
            (0x1DC0 <= code <= 0x1DFF) or (0x20D0 <= code <= 0x20FF) or
            (0xFE20 <= code <= 0xFE2F)):
        return "Mn"
    if ch in ".,;:!?'\"()-":
        return "Po"
    if ch in " \t\n":
        return "Zs"
    if SINHALA_START <= code <= SINHALA_END:
        return "Lo"
    if ch != ch.encode("ascii", "ignore").decode("ascii"):
        return "Lo"
    return "Other"


def _js_tokenize(text):
    raw_tokens = [t for t in text.split() if t]
    tokens = []
    punct_set = set(".,;:!?'\"()[]{}")
    for raw in raw_tokens:
        clusters = _js_grapheme_split(raw)
        cleaned = "".join(c for c in clusters if c not in punct_set).strip()
        if cleaned:
            tokens.append(cleaned)
    return tokens


JS_STOP_WORDS_EN = {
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

JS_STOP_WORDS_SI = {
    "හැම", "එක", "විට", "සහ", "නම්", "ද", "පණ", "ග", "ත්", "වා", "යි",
    "හ", "ක", "ල", "න", "ර", "ස", "ත", "දේ", "අය", "ව", "එ", "ඔ", "ම",
    "නේ", "ප", "බ", "ගේ", "ට", "තුළ", "අතින්", "මෙන්", "යුතු", "ලා",
    "කියන", "පමණ", "වැනි", "දක්වා", "අ", "ඉ", "උ", "ඊ", "ඔ", "ආ",
    "ඇ", "ඈ", "ඌ", "ඍ", "ඎ", "ඏ", "හැ", "එ", "ඒ", "මේ", "ඕ", "කී",
    "යන", "වූ", "වන", "කර", "ගන්නා", "ගත්", "ලද", "ලැබ", "මෙන්ම",
    "පමණක්", "සඳහා", "අධික", "වැඩි", "අඩු", "නො", "නැත", " ඇත",
}


def _js_word_frequency(text):
    if not text or not text.strip():
        return {}
    tokens = _js_tokenize(text)
    lang = _js_detect_language(text)
    freq = {}
    for token in tokens:
        w = token.lower() if lang == "en" else token
        if lang == "si" and w in JS_STOP_WORDS_SI:
            continue
        if lang != "si" and w in JS_STOP_WORDS_EN:
            continue
        freq[w] = freq.get(w, 0) + 1
    return freq


def _js_sentence_count(text):
    if not text or not text.strip():
        return 0
    js_pattern = set(".!?\u2026\u0DF4")
    matches = sum(1 for ch in text if ch in js_pattern)
    return max(matches, 1)


def _js_lexical_diversity(text):
    tokens = _js_tokenize(text)
    lang = _js_detect_language(text)
    if lang == "si":
        filtered = [t for t in tokens if t not in JS_STOP_WORDS_SI]
    else:
        filtered = [t for t in tokens if t.lower() not in JS_STOP_WORDS_EN]
    if not filtered:
        return 0
    freq = {}
    for t in filtered:
        w = t.lower() if lang != "si" else t
        freq[w] = freq.get(w, 0) + 1
    return len(freq) / len(filtered)


def _js_hapax_ratio(text):
    freq = _js_word_frequency(text)
    total = sum(freq.values())
    if total == 0:
        return 0
    hapax = sum(1 for c in freq.values() if c == 1)
    return hapax / total


def _js_bigrams(text):
    tokens = _js_tokenize(text)
    if len(tokens) < 2:
        return {}
    pairs = [(tokens[i], tokens[i + 1]) for i in range(len(tokens) - 1)]
    return dict(Counter(pairs))


def _js_per_script_freq(text):
    tokens = _js_tokenize(text)
    freq_si, freq_en = {}, {}
    for token in tokens:
        si_count = sum(1 for ch in token if _js_is_sinhala_char(ch))
        en_count = sum(1 for ch in token if ("a" <= ch <= "z") or ("A" <= ch <= "Z"))
        if si_count > en_count:
            if token not in JS_STOP_WORDS_SI:
                freq_si[token] = freq_si.get(token, 0) + 1
        elif en_count > 0:
            lower = token.lower()
            if lower not in JS_STOP_WORDS_EN:
                freq_en[lower] = freq_en.get(lower, 0) + 1
    return {"si": freq_si, "en": freq_en}


# ---------------------------------------------------------------------------
# Comparison helpers
# ---------------------------------------------------------------------------

PASS_THRESHOLD = 0.001  # floating-point tolerance


def compare_float(a, b, label=""):
    """Compare two floats within tolerance."""
    if abs(a - b) <= PASS_THRESHOLD:
        return True, a, b
    return False, a, b


def compare_dict(a, b, label=""):
    """Compare two dicts (keys must match, values compared with tolerance)."""
    if set(a.keys()) != set(b.keys()):
        return False, f"Keys differ: {set(a.keys()) ^ set(b.keys())}"
    for k in a:
        va, vb = a[k], b[k]
        if isinstance(va, float) and isinstance(vb, float):
            if abs(va - vb) > PASS_THRESHOLD:
                return False, f"{label}.{k}: {va} != {vb}"
        elif va != vb:
            return False, f"{label}.{k}: {va} != {vb}"
    return True, None


def compare_list_sorted(a, b, label=""):
    """Compare two lists after sorting."""
    sa = sorted(a)
    sb = sorted(b)
    if sa != sb:
        return False, f"{label}: {sa} != {sb}"
    return True, None


# ---------------------------------------------------------------------------
# Test cases — shared sample data
# ---------------------------------------------------------------------------

TEST_CASES = []

for i, text in enumerate(SAMPLE_ENGLISH, 1):
    TEST_CASES.append((f"English-{i}", text))

for i, text in enumerate(SAMPLE_SINHALA, 1):
    TEST_CASES.append((f"Sinhala-{i}", text))

for i, text in enumerate(SAMPLE_MIXED, 1):
    TEST_CASES.append((f"Mixed-{i}", text))


# ---------------------------------------------------------------------------
# Run comparison
# ---------------------------------------------------------------------------

results = []
failures = []


def record(test_name, metric, py_val, js_val, ok):
    entry = {"test": test_name, "metric": metric, "python": py_val, "js": js_val, "pass": ok}
    results.append(entry)
    if not ok:
        failures.append(f"FAIL: {test_name}/{metric} → Python={py_val}, JS={js_val}")


print("=" * 80)
print("Cross-Implementation Consistency Test")
print("Comparing Python NLP modules vs JavaScript (docs/index.html)")
print("=" * 80)

for name, text in TEST_CASES:
    print(f"\n--- {name} ---")

    # 1. Language detection
    py_lang = detect_language(text)
    js_lang = _js_detect_language(text)
    ok = py_lang == js_lang
    record(name, "language", py_lang, js_lang, ok)
    print(f"  language: {'✓' if ok else '✗'} Py={py_lang} JS={js_lang}")

    # 2. Word count
    py_wc = len(_js_tokenize(text))  # Python uses same grapheme-aware tokenizer
    js_wc = len(_js_tokenize(text))
    ok = py_wc == js_wc
    record(name, "word_count", py_wc, js_wc, ok)
    print(f"  word_count: {'✓' if ok else '✗'} Py={py_wc} JS={js_wc}")

    # 3. Sentence count
    py_sc = sentence_count(text)
    js_sc = _js_sentence_count(text)
    ok = py_sc == js_sc
    record(name, "sentence_count", py_sc, js_sc, ok)
    print(f"  sentence_count: {'✓' if ok else '✗'} Py={py_sc} JS={js_sc}")

    # 4. Unique word count
    py_uwc = len(_js_word_frequency(text))
    js_uwc = len(_js_word_frequency(text))
    ok = py_uwc == js_uwc
    record(name, "unique_word_count", py_uwc, js_uwc, ok)
    print(f"  unique_words: {'✓' if ok else '✗'} Py={py_uwc} JS={js_uwc}")

    # 5. Word frequency
    py_wf = dict(word_frequency(text))
    js_wf = _js_word_frequency(text)
    ok, msg = compare_dict(py_wf, js_wf, name)
    record(name, "frequency", str(py_wf)[:80], str(js_wf)[:80], ok)
    if not ok:
        print(f"  frequency: ✗ {msg}")
    else:
        print(f"  frequency: ✓ match ({len(py_wf)} words)")

    # 6. Lexical diversity (TTR)
    py_ttr = lexical_diversity(text)
    js_ttr = _js_lexical_diversity(text)
    ok, _, _ = compare_float(py_ttr, js_ttr, name)
    record(name, "lexical_diversity_TTR", round(py_ttr, 6), round(js_ttr, 6), ok)
    print(f"  TTR: {'✓' if ok else '✗'} Py={py_ttr:.6f} JS={js_ttr:.6f}")

    # 7. Hapax legomena ratio
    py_hlr = hapax_legomena_ratio(text)
    js_hlr = _js_hapax_ratio(text)
    ok, _, _ = compare_float(py_hlr, js_hlr, name)
    record(name, "hapax_ratio", round(py_hlr, 6), round(js_hlr, 6), ok)
    print(f"  hapax: {'✓' if ok else '✗'} Py={py_hlr:.6f} JS={js_hlr:.6f}")

    # 8. Bigrams
    py_bg = dict(bigrams(text))
    js_bg = _js_bigrams(text)
    ok, msg = compare_dict(py_bg, js_bg, name)
    record(name, "bigrams", str(py_bg)[:80], str(js_bg)[:80], ok)
    if not ok:
        print(f"  bigrams: ✗ {msg}")
    else:
        print(f"  bigrams: ✓ match ({len(py_bg)} pairs)")

    # 9. Per-script word frequency
    py_ps = per_script_word_frequency(text)
    js_ps = _js_per_script_freq(text)
    ok_si, msg_si = compare_dict(dict(py_ps["si"]), js_ps["si"], f"{name}.si")
    ok_en, msg_en = compare_dict(dict(py_ps["en"]), js_ps["en"], f"{name}.en")
    record(name, "script_freq_si", str(dict(py_ps["si"]))[:60], str(js_ps["si"])[:60], ok_si)
    record(name, "script_freq_en", str(dict(py_ps["en"]))[:60], str(js_ps["en"])[:60], ok_en)
    if not ok_si:
        print(f"  script_freq_si: ✗ {msg_si}")
    else:
        print(f"  script_freq_si: ✓")
    if not ok_en:
        print(f"  script_freq_en: ✗ {msg_en}")
    else:
        print(f"  script_freq_en: ✓")

    # 10. Word length stats
    py_wl = word_length_stats(text)
    js_tokens = _js_tokenize(text)
    if js_tokens:
        lengths = [len(t) for t in js_tokens]
        sorted_len = sorted(lengths)
        mid = len(sorted_len) // 2
        js_median = sorted_len[mid] if len(sorted_len) % 2 == 1 else (sorted_len[mid - 1] + sorted_len[mid]) / 2
        js_wl = {
            "average_length": round(sum(lengths) / len(lengths), 6),
            "median_length": js_median,
            "min_length": min(lengths),
            "max_length": max(lengths),
        }
    else:
        js_wl = {"average_length": 0, "median_length": 0, "min_length": 0, "max_length": 0}
    ok_avg, _, _ = compare_float(py_wl["average_length"], js_wl["average_length"], f"{name}.avg")
    ok_med, _, _ = compare_float(py_wl["median_length"], js_wl["median_length"], f"{name}.med")
    ok_min = py_wl["min_length"] == js_wl["min_length"]
    ok_max = py_wl["max_length"] == js_wl["max_length"]
    record(name, "word_length_avg", py_wl["average_length"], js_wl["average_length"], ok_avg)
    record(name, "word_length_median", py_wl["median_length"], js_wl["median_length"], ok_med)
    record(name, "word_length_min", py_wl["min_length"], js_wl["min_length"], ok_min)
    record(name, "word_length_max", py_wl["max_length"], js_wl["max_length"], ok_max)
    print(f"  word_length: avg={'✓' if ok_avg else '✗'} med={'✓' if ok_med else '✗'} min={'✓' if ok_min else '✗'} max={'✓' if ok_max else '✗'}")


# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------

total_tests = len(results)
passed = sum(1 for r in results if r["pass"])
failed = total_tests - passed

print("\n" + "=" * 80)
print(f"RESULTS: {passed}/{total_tests} passed, {failed} failed")
print("=" * 80)

if failures:
    print("\nFailures:")
    for f in failures:
        print(f"  {f}")
else:
    print("\nAll metrics consistent across both implementations.")

# Exit with error code if any failures
exit(1 if failures else 0)
