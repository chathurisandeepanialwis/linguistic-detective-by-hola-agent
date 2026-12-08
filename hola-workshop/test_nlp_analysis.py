"""
Unit tests for nlp_analysis.py
================================
Run with:  python -m pytest test_nlp_analysis.py -v

All functions are tested with English, Sinhala, and mixed inputs.
No external packages are required — only the standard library ``unittest`` module.
"""

from __future__ import annotations

import unittest
from nlp_analysis import (
    analyse_text,
    count_sentences,
    count_words,
    unique_word_count,
    word_frequency,
)
from sample_data import SAMPLES


# ---------------------------------------------------------------------------
# Word count tests
# ---------------------------------------------------------------------------

class TestWordCount(unittest.TestCase):
    """Tests for count_words()."""

    def test_english_simple(self):
        self.assertEqual(count_words("Hello world"), 2)

    def test_english_single(self):
        self.assertEqual(count_words("Python"), 1)

    def test_english_multiple(self):
        self.assertEqual(count_words(SAMPLES["english_paragraph"]), 30)

    def test_sinhala_simple(self):
        # "මෙය සිංහල පාඨ විශ්ලේෂණයකි. මෙය ඉතා පහසුයි." = 7 whitespace-separated tokens
        self.assertEqual(count_words(SAMPLES["sinhala_simple"]), 7)

    def test_sinhala_short(self):
        # "සිංහල භාෂාව ලස්සනයි." = 3 whitespace-separated tokens
        self.assertEqual(count_words(SAMPLES["sinhala_short"]), 3)

    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)

    def test_whitespace_only(self):
        self.assertEqual(count_words("   \n\t  "), 0)

    def test_mixed(self):
        # "මෙය Hello world! සිංහල සහ English mix එකක්." = 8 whitespace-separated tokens
        result = count_words(SAMPLES["mixed_simple"])
        self.assertEqual(result, 8)


# ---------------------------------------------------------------------------
# Sentence count tests
# ---------------------------------------------------------------------------

class TestSentenceCount(unittest.TestCase):
    """Tests for count_sentences()."""

    def test_english_one_sentence(self):
        self.assertEqual(count_sentences("Hello world."), 1)

    def test_english_two_sentences(self):
        self.assertEqual(count_sentences("Hello. World."), 2)

    def test_english_questions(self):
        self.assertEqual(count_sentences("How? Why? What."), 3)

    def test_english_exclamation(self):
        self.assertEqual(count_sentences("Wow! Amazing! Great!"), 3)

    def test_sinhala_simple(self):
        # Two sentences separated by period
        self.assertEqual(count_sentences(SAMPLES["sinhala_simple"]), 2)

    def test_sinhala_question(self):
        self.assertEqual(count_sentences(SAMPLES["sinhala_question"]), 1)

    def test_empty_string(self):
        self.assertEqual(count_sentences(""), 0)

    def test_whitespace_only(self):
        self.assertEqual(count_sentences("   "), 0)

    def test_no_punctuation(self):
        # Text without sentence terminators still counts as 1 sentence
        self.assertEqual(count_sentences("Hello world"), 1)


# ---------------------------------------------------------------------------
# Word frequency tests
# ---------------------------------------------------------------------------

class TestWordFrequency(unittest.TestCase):
    """Tests for word_frequency()."""

    def test_english_basic(self):
        freq = word_frequency("cat dog cat bird")
        self.assertEqual(freq, {"cat": 2, "dog": 1, "bird": 1})

    def test_english_case_insensitive(self):
        freq = word_frequency("Cat CAT cat")
        self.assertEqual(freq, {"cat": 3})

    def test_english_sorted(self):
        freq = word_frequency("a b a c b a")
        keys = list(freq.keys())
        # "a" should come first (highest freq), then alphabetical tie-break
        self.assertEqual(keys[0], "a")

    def test_sinhala_basic(self):
        freq = word_frequency(SAMPLES["sinhala_simple"])
        # Verify it returns a dict with some entries
        self.assertIsInstance(freq, dict)
        self.assertGreater(len(freq), 0)

    def test_empty_string(self):
        self.assertEqual(word_frequency(""), {})

    def test_mixed(self):
        freq = word_frequency(SAMPLES["mixed_simple"])
        self.assertIsInstance(freq, dict)
        self.assertGreater(len(freq), 0)


# ---------------------------------------------------------------------------
# Unique word count tests
# ---------------------------------------------------------------------------

class TestUniqueWordCount(unittest.TestCase):
    """Tests for unique_word_count()."""

    def test_all_unique(self):
        self.assertEqual(unique_word_count("a b c d"), 4)

    def test_some_duplicates(self):
        self.assertEqual(unique_word_count("a b a c"), 3)

    def test_all_same(self):
        self.assertEqual(unique_word_count("hello hello hello"), 1)

    def test_english_sample(self):
        self.assertEqual(unique_word_count(SAMPLES["english_short"]), 3)

    def test_sinhala_sample(self):
        self.assertEqual(unique_word_count(SAMPLES["sinhala_short"]), 3)

    def test_empty_string(self):
        self.assertEqual(unique_word_count(""), 0)


# ---------------------------------------------------------------------------
# Full analysis (analyse_text) tests
# ---------------------------------------------------------------------------

class TestAnalyseText(unittest.TestCase):
    """Tests for the main analyse_text() wrapper."""

    def test_english_returns_keys(self):
        result = analyse_text("Hello world.")
        expected_keys = {"word_count", "sentence_count", "unique_words",
                         "frequency", "language"}
        self.assertEqual(set(result.keys()), expected_keys)

    def test_english_language(self):
        result = analyse_text(SAMPLES["english_simple"])
        self.assertEqual(result["language"], "english")

    def test_sinhala_language(self):
        result = analyse_text(SAMPLES["sinhala_simple"])
        self.assertEqual(result["language"], "sinhala")

    def test_mixed_language(self):
        result = analyse_text(SAMPLES["mixed_simple"])
        self.assertEqual(result["language"], "mixed")

    def test_empty_input(self):
        result = analyse_text("")
        self.assertEqual(result["word_count"], 0)
        self.assertEqual(result["language"], "empty")

    def test_consistency(self):
        """Ensure word_count == sum of frequencies."""
        text = SAMPLES["english_paragraph"]
        result = analyse_text(text)
        total_freq = sum(result["frequency"].values())
        self.assertEqual(result["word_count"], total_freq)


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

class TestEdgeCases(unittest.TestCase):
    """Boundary and edge-case tests."""

    def test_unicode_preservation(self):
        """Sinhala characters should be preserved in frequency output."""
        freq = word_frequency(SAMPLES["sinhala_short"])
        # All keys should contain at least one Sinhala character
        from nlp_analysis import _is_sinhala_char
        for key in freq:
            self.assertTrue(any(_is_sinhala_char(c) for c in key))

    def test_long_text(self):
        """A longer paragraph should not cause errors."""
        long_text = SAMPLES["english_paragraph"] * 5
        result = analyse_text(long_text)
        self.assertGreater(result["word_count"], 0)
        self.assertGreater(result["sentence_count"], 0)

    def test_special_characters(self):
        """Text with special punctuation should still work."""
        result = analyse_text("!@#$%^&*()")
        self.assertIsInstance(result, dict)


if __name__ == "__main__":
    unittest.main()
