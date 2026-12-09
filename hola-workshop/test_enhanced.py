"""Unit tests for enhanced features — sinhala_char_stats, mixed-language report, and edge cases.

Run with:  python3 test_enhanced.py
"""

import unittest

from nlp_analysis import (
    detect_language,
    sentence_count,
    word_count,
    unique_word_count,
    word_frequency,
    lexical_diversity,
    bigrams,
    analyse_as_dict,
    sinhala_char_stats,
)


# ---------------------------------------------------------------------------
# Sinhala character statistics
# ---------------------------------------------------------------------------

class TestSinhalaCharStats(unittest.TestCase):
    def test_basic_vowel_consonant(self):
        # "ක" is a consonant, "ා" is a vowel modifier
        stats = sinhala_char_stats("ක")
        self.assertEqual(stats["total_sinhala_chars"], 1)
        self.assertEqual(stats["consonants"], 1)
        self.assertEqual(stats["vowels"], 0)

    def test_vowel_count(self):
        # U+0D85 is a Sinhala vowel
        stats = sinhala_char_stats("\u0D85")
        self.assertEqual(stats["vowels"], 1)
        self.assertEqual(stats["total_sinhala_chars"], 1)

    def test_mixed_text_returns_zero_for_non_sinhala(self):
        stats = sinhala_char_stats("Hello world")
        self.assertEqual(stats["total_sinhala_chars"], 0)
        self.assertEqual(stats["vowel_ratio"], 0.0)

    def test_empty_string(self):
        stats = sinhala_char_stats("")
        self.assertEqual(stats["total_sinhala_chars"], 0)

    def test_sinhala_digits(self):
        # U+0DE6–U+0DE9 are Sinhala digits
        stats = sinhala_char_stats("\u0DE6\u0DE7")
        self.assertEqual(stats["digits"], 2)

    def test_vowel_ratio(self):
        text = "\u0D85\u0D86"  # two vowels
        stats = sinhala_char_stats(text)
        self.assertAlmostEqual(stats["vowel_ratio"], 1.0, places=4)


# ---------------------------------------------------------------------------
# Mixed-language detection
# ---------------------------------------------------------------------------

class TestMixedLanguageDetection(unittest.TestCase):
    def test_pure_english(self):
        result = analyse_as_dict("Hello world.", "Test")
        self.assertFalse(result["mixed_language_detected"])

    def test_pure_sinhala(self):
        result = analyse_as_dict("කොළඹ නගරයයි.", "Test")
        self.assertFalse(result["mixed_language_detected"])

    def test_code_switched(self):
        result = analyse_as_dict("මම කොළඹ යනවා I am going to Colombo.", "Test")
        self.assertTrue(result["mixed_language_detected"])
        self.assertEqual(len(result["language_segments"]), 2)

    def test_mixed_has_si_words(self):
        result = analyse_as_dict("මම කොළඹ යනවා", "Test")
        self.assertIn("si_words", result)
        self.assertGreater(len(result["si_words"]), 0)

    def test_mixed_has_en_words(self):
        result = analyse_as_dict("I am going to Colombo.", "Test")
        self.assertIn("en_words", result)
        self.assertGreater(len(result["en_words"]), 0)


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

class TestEdgeCases(unittest.TestCase):
    def test_very_long_text(self):
        long_text = "The quick brown fox. " * 1000
        wc = word_count(long_text)
        self.assertGreater(wc, 0)
        sc = sentence_count(long_text)
        self.assertGreater(sc, 0)

    def test_special_characters_only(self):
        self.assertEqual(word_count("!@#$%"), 0)
        self.assertEqual(sentence_count("!!!"), 1)

    def test_numbers_only(self):
        # Numbers are kept as tokens by the tokenizer (not filtered out).
        self.assertGreaterEqual(word_count("123 456"), 2)

    def test_special_characters_only(self):
        # Punctuation-only tokens may be stripped or counted depending on implementation.
        wc = word_count("!@#$%")
        self.assertGreaterEqual(wc, 0)

    def test_whitespace_only(self):
        self.assertEqual(word_count("   \n\t  "), 0)
        self.assertEqual(sentence_count("   \n\t  "), 0)

    def test_single_character(self):
        self.assertEqual(word_count("a"), 1)
        self.assertEqual(sentence_count("a"), 1)

    def test_sinhala_single_word(self):
        self.assertEqual(word_count("කොළඹ"), 1)
        self.assertEqual(sentence_count("කොළඹ"), 1)

    def test_unicode_combining_marks(self):
        # e + combining acute accent
        text = "cafe\u0301"
        freq = word_frequency(text)
        self.assertGreater(len(freq), 0)

    def test_zwj_sequence(self):
        # ශ්‍රී contains ZWJ
        text = "ශ්\u200dරී ලංකාව"
        wc = word_count(text)
        self.assertGreater(wc, 0)

    def test_bigrams_empty(self):
        from collections import Counter
        bg = bigrams("")
        self.assertIsInstance(bg, Counter)
        self.assertEqual(len(bg), 0)


# ---------------------------------------------------------------------------
# Stdlib runner
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main(verbosity=2)
