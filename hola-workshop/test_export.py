#!/usr/bin/env python3
"""Tests for CSV and JSON export in nlp_analysis.py."""

import csv
import json
import os
import tempfile
import unittest

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from nlp_analysis import (
    analyse_as_dict,
    analyse_dashboard_samples,
    export_json,
    export_csv,
    _make_serializable,
)


class TestMakeSerializable(unittest.TestCase):
    """Test the recursive JSON-serialisation helper."""

    def test_plain_dict(self):
        result = _make_serializable({"a": 1, "b": "two"})
        self.assertEqual(result, {"a": 1, "b": "two"})

    def test_nested_dict(self):
        input_data = {"outer": {"inner": [1, 2]}}
        result = _make_serializable(input_data)
        self.assertEqual(result, {"outer": {"inner": [1, 2]}})

    def test_list_conversion(self):
        result = _make_serializable([1, "a", True])
        self.assertEqual(result, [1, "a", True])

    def test_tuple_to_list(self):
        result = _make_serializable(("x", "y"))
        self.assertEqual(result, ["x", "y"])

    def test_set_to_list(self):
        result = _make_serializable({3, 1, 2})
        self.assertIsInstance(result, list)
        self.assertEqual(sorted(result), [1, 2, 3])

    def test_counter_to_dict(self):
        from collections import Counter
        c = Counter({"a": 3, "b": 1})
        result = _make_serializable(c)
        self.assertIsInstance(result, dict)
        self.assertEqual(result["a"], 3)

    def test_deeply_nested(self):
        from collections import Counter
        data = {
            "results": [
                {"words": Counter({"hello": 2})},
                {"words": Counter({"world": 1})},
            ]
        }
        result = _make_serializable(data)
        self.assertIsInstance(result["results"][0]["words"], dict)
        self.assertEqual(result["results"][0]["words"]["hello"], 2)


class TestExportJSON(unittest.TestCase):
    """Test JSON export functionality."""

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.sample_result = analyse_as_dict("Hello world.", "Test")

    def tearDown(self):
        # Clean up temp files
        for f in os.listdir(self.tmpdir):
            os.remove(os.path.join(self.tmpdir, f))
        os.rmdir(self.tmpdir)

    def test_export_creates_file(self):
        filepath = os.path.join(self.tmpdir, "test.json")
        path = export_json([self.sample_result], filepath)
        self.assertTrue(os.path.exists(path))

    def test_export_valid_json(self):
        filepath = os.path.join(self.tmpdir, "test.json")
        export_json([self.sample_result], filepath)
        with open(filepath, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)

    def test_export_contains_expected_keys(self):
        filepath = os.path.join(self.tmpdir, "test.json")
        export_json([self.sample_result], filepath)
        with open(filepath, encoding="utf-8") as fh:
            data = json.load(fh)
        keys = set(data[0].keys())
        self.assertIn("word_count", keys)
        self.assertIn("sentence_count", keys)
        self.assertIn("unique_word_count", keys)
        self.assertIn("top_words", keys)
        self.assertIn("bigrams", keys)

    def test_export_all_samples(self):
        filepath = os.path.join(self.tmpdir, "all.json")
        results = analyse_dashboard_samples()
        path = export_json(results, filepath)
        with open(filepath, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(len(data), 24)  # 8 + 8 + 8 samples

    def test_export_returns_absolute_path(self):
        filepath = os.path.join(self.tmpdir, "path_test.json")
        path = export_json([self.sample_result], filepath)
        self.assertTrue(os.path.isabs(path))

    def test_export_no_counters_in_output(self):
        """Ensure no Counter objects leak into JSON output."""
        filepath = os.path.join(self.tmpdir, "no_counters.json")
        export_json(analyse_dashboard_samples(), filepath)
        with open(filepath, encoding="utf-8") as fh:
            raw = fh.read()
        self.assertNotIn("Counter(", raw)


class TestExportCSV(unittest.TestCase):
    """Test CSV export functionality."""

    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.sample_result = analyse_as_dict("Hello world.", "Test")

    def tearDown(self):
        for f in os.listdir(self.tmpdir):
            os.remove(os.path.join(self.tmpdir, f))
        os.rmdir(self.tmpdir)

    def test_export_creates_file(self):
        filepath = os.path.join(self.tmpdir, "test.csv")
        path = export_csv([self.sample_result], filepath)
        self.assertTrue(os.path.exists(path))

    def test_export_valid_csv(self):
        filepath = os.path.join(self.tmpdir, "test.csv")
        export_csv([self.sample_result], filepath)
        with open(filepath, encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
        self.assertEqual(len(rows), 1)

    def test_export_has_correct_columns(self):
        filepath = os.path.join(self.tmpdir, "test.csv")
        export_csv([self.sample_result], filepath)
        with open(filepath, encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            columns = reader.fieldnames
        expected = [
            "label", "language", "word_count", "sentence_count",
            "unique_word_count", "lexical_diversity_ttr",
            "hapax_legomena_ratio", "word_length_avg",
            "word_length_median", "top_words", "bigrams",
        ]
        self.assertEqual(columns, expected)

    def test_export_all_samples(self):
        filepath = os.path.join(self.tmpdir, "all.csv")
        results = analyse_dashboard_samples()
        export_csv(results, filepath)
        with open(filepath, encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
        self.assertEqual(len(rows), 24)

    def test_export_returns_absolute_path(self):
        filepath = os.path.join(self.tmpdir, "path_test.csv")
        path = export_csv([self.sample_result], filepath)
        self.assertTrue(os.path.isabs(path))

    def test_export_preserves_sinhala(self):
        """Ensure Sinhala characters survive round-trip through CSV."""
        si_text = "මම කොළඹ යනවා"
        result = analyse_as_dict(si_text, "Sinhala Test")
        filepath = os.path.join(self.tmpdir, "sinhala.csv")
        export_csv([result], filepath)
        with open(filepath, encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            row = next(reader)
        self.assertEqual(row["label"], "Sinhala Test")
        self.assertEqual(row["language"], "Sinhala")

    def test_empty_results(self):
        """Exporting an empty list should produce a header-only CSV."""
        filepath = os.path.join(self.tmpdir, "empty.csv")
        export_csv([], filepath)
        with open(filepath, encoding="utf-8", newline="") as fh:
            content = fh.read().strip()
        self.assertEqual(content, "label,language,word_count,sentence_count,unique_word_count,lexical_diversity_ttr,hapax_legomena_ratio,word_length_avg,word_length_median,top_words,bigrams")


if __name__ == "__main__":
    unittest.main()
