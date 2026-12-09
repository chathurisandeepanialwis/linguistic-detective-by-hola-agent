"""
Unit tests for enhanced word frequency analysis in nlp_analysis.py

Run with:  python3 test_word_frequency_extended.py
"""

import unittest
from collections import Counter

from nlp_analysis import (
    bigrams,
    hapax_legomena_ratio,
    lexical_diversity,
    top_words,
    trigrams,
    word_frequency,
    word_length_stats,
)


# ---------------------------------------------------------------------------
# Stop-word filtering
# ---------------------------------------------------------------------------

class TestStopWordFiltering(unittest.TestCase):
    def test_english_stop_words_filtered(self):
        freq = word_frequency("the cat and the dog", include_stop_words=False)
        # "the" and "and" should be filtered out
        self.assertNotIn("the", freq)
        self.assertNotIn("and", freq)
        self.assertEqual(freq["cat"], 1)
        self.assertEqual(freq["dog"], 1)

    def test_sinhala_stop_words_filtered(self):
        # Some common Sinhala stop words
        freq = word_frequency("එක හැම සහ ව", include_stop_words=False)
        self.assertNotIn("එක", freq)
        self.assertNotIn("හැම", freq)
        self.assertNotIn("සහ", freq)
        self.assertNotIn("ව", freq)

    def test_include_stop_words_true(self):
        freq = word_frequency("the cat and the dog", include_stop_words=True)
        self.assertEqual(freq["the"], 2)
        self.assertEqual(freq["and"], 1)

    def test_hello_not_filtered(self):
        # "hello" is not a stop word, so it should appear
        freq = word_frequency("Hello world")
        self.assertIn("hello", freq)
        self.assertEqual(freq["hello"], 1)
        self.assertEqual(freq["world"], 1)


# ---------------------------------------------------------------------------
# Top words
# ---------------------------------------------------------------------------

class TestTopWords(unittest.TestCase):
    def test_returns_list_of_tuples(self):
        result = top_words("cat dog cat bird")
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 3)  # 3 unique words, default n=10
        word, count = result[0]
        self.assertEqual(word, "cat")
        self.assertEqual(count, 2)

    def test_limit_n(self):
        result = top_words("a b c d e f g h i j k l", n=3)
        self.assertEqual(len(result), 3)

    def test_empty_text(self):
        self.assertEqual(top_words(""), [])


# ---------------------------------------------------------------------------
# Lexical diversity (TTR)
# ---------------------------------------------------------------------------

class TestLexicalDiversity(unittest.TestCase):
    def test_all_unique(self):
        ttr = lexical_diversity("one two three four")
        self.assertAlmostEqual(ttr, 1.0, places=5)

    def test_all_same(self):
        ttr = lexical_diversity("cat cat cat cat")
        self.assertAlmostEqual(ttr, 0.25, places=5)

    def test_half_unique(self):
        # "a b a c" -> stops filtered ("a") -> ["b","a","c"] -> wait, "a" IS a stop word
        # So tokens become ["b","c"] -> 2 unique / 2 total = 1.0
        ttr = lexical_diversity("a b a c")
        self.assertAlmostEqual(ttr, 1.0, places=5)

    def test_empty_text(self):
        self.assertEqual(lexical_diversity(""), 0.0)

    def test_with_stop_words_removed(self):
        # "the the cat" -> without stops: "cat" only -> TTR = 1/1 = 1.0
        ttr = lexical_diversity("the the cat")
        self.assertAlmostEqual(ttr, 1.0, places=5)

    def test_with_stop_words_included(self):
        # "the the cat" -> with stops: 2 unique (the, cat) / 3 total = 0.667
        ttr = lexical_diversity("the the cat", include_stop_words=True)
        self.assertAlmostEqual(ttr, 2 / 3, places=5)


# ---------------------------------------------------------------------------
# Hapax legomena ratio
# ---------------------------------------------------------------------------

class TestHapaxLegomenaRatio(unittest.TestCase):
    def test_all_hapax(self):
        # Every word appears once
        hlr = hapax_legomena_ratio("a b c d")
        self.assertAlmostEqual(hlr, 1.0, places=5)

    def test_no_hapax(self):
        # Every word appears twice
        hlr = hapax_legomena_ratio("a a b b")
        self.assertAlmostEqual(hlr, 0.0, places=5)

    def test_no_hapax_with_stops(self):
        # "a a b b" -> all filtered as stop words -> empty -> ratio 0
        hlr = hapax_legomena_ratio("a a b b")
        self.assertAlmostEqual(hlr, 0.0, places=5)

    def test_mixed_non_stop_words(self):
        # "cat cat dog bird" -> no stops filtered -> dog and bird are hapax (2/4)
        hlr = hapax_legomena_ratio("cat cat dog bird")
        self.assertAlmostEqual(hlr, 0.5, places=5)

    def test_empty_text(self):
        self.assertEqual(hapax_legomena_ratio(""), 0.0)


# ---------------------------------------------------------------------------
# Word length statistics
# ---------------------------------------------------------------------------

class TestWordLengthStats(unittest.TestCase):
    def test_basic_stats(self):
        # "I am fine" -> lengths [1, 2, 4]
        stats = word_length_stats("I am fine")
        self.assertAlmostEqual(stats["average_length"], 7 / 3, places=5)
        self.assertEqual(stats["min_length"], 1)
        self.assertEqual(stats["max_length"], 4)

    def test_median_even_count(self):
        # "a bb ccc dddd" -> lengths [1,2,3,4], median = (2+3)/2 = 2.5
        stats = word_length_stats("a bb ccc dddd")
        self.assertEqual(stats["median_length"], 2.5)

    def test_median_odd_count(self):
        # "a bb ccc" -> lengths [1,2,3], median = 2
        stats = word_length_stats("a bb ccc")
        self.assertEqual(stats["median_length"], 2)

    def test_empty_text(self):
        stats = word_length_stats("")
        self.assertEqual(stats["average_length"], 0.0)
        self.assertEqual(stats["min_length"], 0)
        self.assertEqual(stats["max_length"], 0)

    def test_length_distribution(self):
        # "hi hello hey" -> lengths [2, 5, 3]
        stats = word_length_stats("hi hello hey")
        dist = stats["length_distribution"]
        self.assertEqual(dist[2], 1)   # hi
        self.assertEqual(dist[5], 1)   # hello
        self.assertEqual(dist[3], 1)   # hey


# ---------------------------------------------------------------------------
# Bigrams
# ---------------------------------------------------------------------------

class TestBigrams(unittest.TestCase):
    def test_simple_bigrams(self):
        bg = bigrams("a b c")
        self.assertEqual(bg[("a", "b")], 1)
        self.assertEqual(bg[("b", "c")], 1)
        self.assertEqual(len(bg), 2)

    def test_repeated_bigram(self):
        bg = bigrams("a b a b")
        self.assertEqual(bg[("a", "b")], 2)
        self.assertEqual(bg[("b", "a")], 1)

    def test_single_word(self):
        bg = bigrams("only")
        self.assertEqual(len(bg), 0)

    def test_empty_text(self):
        bg = bigrams("")
        self.assertEqual(len(bg), 0)

    def test_preserves_order(self):
        bg = bigrams("natural language processing")
        self.assertEqual(bg[("natural", "language")], 1)
        self.assertEqual(bg[("language", "processing")], 1)


# ---------------------------------------------------------------------------
# Trigrams
# ---------------------------------------------------------------------------

class TestTrigrams(unittest.TestCase):
    def test_simple_trigrams(self):
        tg = trigrams("a b c d")
        self.assertEqual(tg[("a", "b", "c")], 1)
        self.assertEqual(tg[("b", "c", "d")], 1)
        self.assertEqual(len(tg), 2)

    def test_repeated_trigram(self):
        tg = trigrams("a b c a b c")
        self.assertEqual(tg[("a", "b", "c")], 2)

    def test_fewer_than_three_words(self):
        tg = trigrams("a b")
        self.assertEqual(len(tg), 0)

    def test_empty_text(self):
        tg = trigrams("")
        self.assertEqual(len(tg), 0)

    def test_real_phrase(self):
        tg = trigrams("natural language processing helps computers")
        self.assertEqual(tg[("natural", "language", "processing")], 1)
        self.assertEqual(tg[("language", "processing", "helps")], 1)


# ---------------------------------------------------------------------------
# Stdlib runner
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main(verbosity=2)
