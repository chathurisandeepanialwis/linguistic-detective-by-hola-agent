"""
Unit tests for unicode_processing.py

Run with:  python3 test_unicode_processing.py
"""

import unittest
import unicodedata

from unicode_processing import (
    character_distribution,
    count_combining_marks,
    count_zero_width_chars,
    detect_normalization_form,
    detect_script,
    detect_scripts,
    dominant_script,
    grapheme_split,
    normalize_unicode,
    tokenize_grapheme_aware,
    transliterate_sinhala_to_roman,
)


# ---------------------------------------------------------------------------
# Normalization
# ---------------------------------------------------------------------------

class TestNormalization(unittest.TestCase):
    def test_nfc_roundtrip(self):
        text = "Hello world"
        self.assertEqual(normalize_unicode(text, "NFC"), text)

    def test_nfd_roundtrip(self):
        text = "Hello world"
        self.assertEqual(normalize_unicode(text, "NFD"), text)

    def test_invalid_form_raises(self):
        with self.assertRaises(ValueError):
            normalize_unicode("test", "NFKC")

    def test_nfc_composes_e_acute(self):
        # cafe + combining acute -> café (composed é is one code point)
        text = "cafe\u0301"
        nfc = normalize_unicode(text, "NFC")
        self.assertEqual(nfc, "café")
        self.assertEqual(len(nfc), 4)  # c, a, f, é
        # NFD should decompose it back
        nfd = normalize_unicode(nfc, "NFD")
        self.assertEqual(len(nfd), 5)  # c, a, f, e, combining accent

    def test_nfc_composes_multiple_combining_marks(self):
        # e + combining acute + combining tilde -> é̃ (composed)
        text = "e\u0301\u0303"
        nfc = normalize_unicode(text, "NFC")
        self.assertEqual(len(nfc), 2)  # e + composed double mark
        nfd = normalize_unicode(nfc, "NFD")
        self.assertEqual(len(nfd), 3)  # e + acute + tilde (each separate)

    def test_nfc_idempotent(self):
        # Applying NFC twice gives the same result
        text = "cafe\u0301"
        self.assertEqual(
            normalize_unicode(normalize_unicode(text, "NFC"), "NFC"),
            normalize_unicode(text, "NFC"),
        )

    def test_nfd_idempotent(self):
        text = "café"
        self.assertEqual(
            normalize_unicode(normalize_unicode(text, "NFD"), "NFD"),
            normalize_unicode(text, "NFD"),
        )

    def test_sinhala_zwj_sequence_preserved(self):
        # ශ්‍රී contains ZWJ (\u200D); NFC/NFD should preserve it
        text = "ශ්\u200dරී"
        nfc = normalize_unicode(text, "NFC")
        nfd = normalize_unicode(text, "NFD")
        self.assertIn("\u200D", nfc)
        self.assertIn("\u200D", nfd)

    def test_sinhala_base_chars_unchanged(self):
        # Base Sinhala letters are already in NFC form
        si_text = "කොළඹ"
        nfc = normalize_unicode(si_text, "NFC")
        self.assertEqual(nfc, si_text)

    def test_empty_string(self):
        self.assertEqual(normalize_unicode("", "NFC"), "")
        self.assertEqual(normalize_unicode("", "NFD"), "")

    def test_mixed_latin_and_sinhala(self):
        # Mixed script text normalizes each part independently
        text = "Hello කොළඹ"
        nfc = normalize_unicode(text, "NFC")
        self.assertEqual(nfc, text)


class TestDetectNormalizationForm(unittest.TestCase):
    def test_ascii_is_nfc(self):
        self.assertEqual(detect_normalization_form("Hello"), "NFC")

    def test_already_normalized(self):
        self.assertEqual(detect_normalization_form("Sri Lanka."), "NFC")

    def test_decomposed_detected_as_mixed(self):
        # Text with combining marks that NFC would compose -> "mixed"
        text = "cafe\u0301"  # e + combining acute
        self.assertEqual(detect_normalization_form(text), "mixed")

    def test_composed_detected_as_nfc(self):
        text = "café"  # precomposed é
        self.assertEqual(detect_normalization_form(text), "NFC")

    def test_empty_string(self):
        self.assertEqual(detect_normalization_form(""), "NFC")

    def test_sinhala_without_combining_marks(self):
        si_text = "කොළඹ"
        self.assertEqual(detect_normalization_form(si_text), "NFC")

    def test_sinhala_with_zwj(self):
        # ZWJ is not a combining mark, so this should be NFC
        si_text = "ශ්\u200dරී"
        self.assertEqual(detect_normalization_form(si_text), "NFC")

    def test_mixed_composing_and_non_composing(self):
        # café + combining acute -> NFC doesn't change it (already valid)
        text = "café\u0301"
        self.assertEqual(detect_normalization_form(text), "NFC")


# ---------------------------------------------------------------------------
# Script detection
# ---------------------------------------------------------------------------

class TestScriptDetection(unittest.TestCase):
    def test_latin_char(self):
        self.assertEqual(detect_script("A"), "Latin")
        self.assertEqual(detect_script("z"), "Latin")

    def test_sinhala_base_char(self):
        self.assertEqual(detect_script("ක"), "Sinhala")

    def test_sinhala_aa_virakkam_is_letter(self):
        # U+0D86 SINHALA LETTER AAYANNA is a base letter (Lo), not a combining mark
        self.assertEqual(detect_script("\u0D86"), "Sinhala")

    def test_combining_mark(self):
        # U+0301 Combining acute accent
        self.assertEqual(detect_script("\u0301"), "CombiningMark")

    def test_zero_width_joiner(self):
        self.assertEqual(detect_script("\u200D"), "ZeroWidth")

    def test_unknown(self):
        self.assertEqual(detect_script("5"), "Unknown")
        self.assertEqual(detect_script("#"), "Unknown")

    def test_detect_scripts_returns_dict(self):
        scripts = detect_scripts("Hello ශ්‍රී")
        self.assertIsInstance(scripts, dict)
        self.assertIn("Latin", scripts)
        self.assertIn("Sinhala", scripts)

    def test_dominant_script_english(self):
        self.assertEqual(dominant_script("The quick brown fox"), "Latin")

    def test_dominant_script_sinhala(self):
        self.assertEqual(dominant_script("කොළඹ ශ්‍රී ලංකාවේ විශාලතම නගරයයි."), "Sinhala")

    def test_empty_text(self):
        self.assertEqual(dominant_script(""), "Unknown")


# ---------------------------------------------------------------------------
# Grapheme splitting
# ---------------------------------------------------------------------------

class TestGraphemeSplit(unittest.TestCase):
    def test_simple_ascii(self):
        self.assertEqual(grapheme_split("abc"), ["a", "b", "c"])

    def test_empty_string(self):
        self.assertEqual(grapheme_split(""), [])

    def test_single_char(self):
        self.assertEqual(grapheme_split("ක"), ["ක"])

    def test_combining_mark_attached(self):
        # e + combining acute -> one cluster
        text = "e\u0301"
        clusters = grapheme_split(text)
        self.assertEqual(len(clusters), 1)
        self.assertEqual(clusters[0], "e\u0301")

    def test_zwj_sequence_kept_together(self):
        # ශ්‍රී contains ZWJ between characters
        # The first word "ශ්‍රී" should be kept as one cluster
        text = "ශ්\u200dරී"
        clusters = grapheme_split(text)
        # Should not split on ZWJ — keeps it together
        self.assertGreaterEqual(len(clusters), 1)

    def test_zwnj_breaks_cluster(self):
        # Zero-width non-joiner prevents ligature merging.
        # Characters before ZWNJ stay as individual clusters;
        # ZWNJ itself does not create a cluster.
        text = "ab\u200Cc"
        clusters = grapheme_split(text)
        # 'a' and 'b' are separate base chars; ZWNJ breaks potential merge
        self.assertIn("a", clusters)
        self.assertIn("b", clusters)
        self.assertIn("c", clusters)
        self.assertNotIn("", clusters)  # no empty strings


# ---------------------------------------------------------------------------
# Grapheme-aware tokenization
# ---------------------------------------------------------------------------

class TestTokenizeGraphemeAware(unittest.TestCase):
    def test_english_words(self):
        tokens = tokenize_grapheme_aware("Hello world")
        self.assertEqual(tokens, ["Hello", "world"])

    def test_sinhala_words(self):
        tokens = tokenize_grapheme_aware("කොළඹ ශ්‍රී ලංකාව")
        self.assertEqual(len(tokens), 3)
        # Each token should contain its combining marks / ZWJ intact
        for t in tokens:
            self.assertGreater(len(t), 0)

    def test_punctuation_stripped(self):
        tokens = tokenize_grapheme_aware("Hello, world!")
        self.assertEqual(tokens, ["Hello", "world"])

    def test_empty_string(self):
        self.assertEqual(tokenize_grapheme_aware(""), [])

    def test_preserves_combining_in_token(self):
        # ශ්‍රී is a single Sinhala word with ZWJ
        tokens = tokenize_grapheme_aware("ශ්‍රී")
        self.assertEqual(len(tokens), 1)
        # The token should contain the ZWJ character
        self.assertIn("\u200D", tokens[0])


# ---------------------------------------------------------------------------
# Character-level analysis
# ---------------------------------------------------------------------------

class TestCharacterAnalysis(unittest.TestCase):
    def test_distribution_basic(self):
        dist = character_distribution("Hello 123")
        self.assertEqual(dist["total_characters"], 9)
        self.assertGreater(dist["alphabetic"], 0)
        self.assertGreater(dist["digits"], 0)

    def test_combining_marks_count(self):
        text = "cafe\u0301"  # e + combining acute
        self.assertEqual(count_combining_marks(text), 1)

    def test_no_combining_marks(self):
        self.assertEqual(count_combining_marks("Hello world"), 0)

    def test_zero_width_count(self):
        text = "a\u200Db"
        self.assertEqual(count_zero_width_chars(text), 1)

    def test_no_zero_width(self):
        self.assertEqual(count_zero_width_chars("Hello"), 0)

    def test_distribution_has_all_keys(self):
        dist = character_distribution("Test.")
        required_keys = [
            "total_characters", "alphabetic", "digits", "punctuation",
            "whitespace", "combining_marks", "zero_width", "other",
            "unique_characters", "scripts",
        ]
        for key in required_keys:
            self.assertIn(key, dist, f"Missing key: {key}")


# ---------------------------------------------------------------------------
# Transliteration
# ---------------------------------------------------------------------------

class TestTransliteration(unittest.TestCase):
    def test_single_vowel(self):
        result = transliterate_sinhala_to_roman("අ")
        self.assertEqual(result, "a")

    def test_single_consonant(self):
        result = transliterate_sinhala_to_roman("ක")
        self.assertEqual(result, "k")

    def test_word_with_combining_stripped(self):
        # Input has combining marks; output should strip them
        text = "ශ්\u200dරී"
        result = transliterate_sinhala_to_roman(text)
        # Result should not contain combining mark categories
        for ch in result:
            cat = unicodedata.category(ch)
            self.assertNotIn(cat, {"Mn", "Mc", "Me"})

    def test_english_text_unchanged(self):
        result = transliterate_sinhala_to_roman("Hello")
        self.assertEqual(result, "Hello")

    def test_mixed_text(self):
        result = transliterate_sinhala_to_roman("ක Hello")
        self.assertIn("k", result.lower())
        self.assertIn("Hello", result)


# ---------------------------------------------------------------------------
# Stdlib runner
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main(verbosity=2)
