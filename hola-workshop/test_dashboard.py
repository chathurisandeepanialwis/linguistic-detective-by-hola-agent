#!/usr/bin/env python3
"""Tests for dashboard.py — unit tests that exercise handler logic directly.

The dashboard is now a zero-install, client-side NLP tool. The server only
serves the embedded HTML; all analysis runs in the browser via JavaScript.
"""

import json
import unittest

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from dashboard import (
    DashboardHandler,
    DASHBOARD_HTML,
    SAMPLE_ENGLISH,
    SAMPLE_SINHALA,
    SAMPLE_MIXED,
)


# ---------------------------------------------------------------------------
# HTML content tests
# ---------------------------------------------------------------------------

class TestDashboardHTML(unittest.TestCase):
    """Test that the embedded HTML contains expected elements."""

    def test_html_has_title(self):
        self.assertIn("<title>Sinhala & English NLP Dashboard</title>", DASHBOARD_HTML)

    def test_html_has_chartjs(self):
        self.assertIn("chart.js", DASHBOARD_HTML)

    def test_html_has_textarea(self):
        self.assertIn('id="textInput"', DASHBOARD_HTML)

    def test_html_has_results_div(self):
        self.assertIn('id="results"', DASHBOARD_HTML)

    def test_html_has_stats_grid(self):
        self.assertIn("stats-grid", DASHBOARD_HTML)

    def test_html_has_charts_grid(self):
        self.assertIn("charts-grid", DASHBOARD_HTML)

    def test_html_has_mixed_alert(self):
        self.assertIn("mixed-alert", DASHBOARD_HTML)

    def test_html_has_sample_buttons(self):
        self.assertIn("loadSample", DASHBOARD_HTML)
        self.assertIn("loadSamples", DASHBOARD_HTML)

    def test_html_has_analyse_js_function(self):
        # analyseText is now synchronous (client-side)
        self.assertIn("function analyseText()", DASHBOARD_HTML)
        # Should NOT contain async fetch calls anymore
        self.assertNotIn("async function analyseText()", DASHBOARD_HTML)
        self.assertNotIn("fetch(", DASHBOARD_HTML)

    def test_html_has_zero_install_badge(self):
        self.assertIn("Zero Install", DASHBOARD_HTML)

    def test_html_has_sinhala_sample_data(self):
        self.assertIn("ශ්‍රී ලංකාව", DASHBOARD_HTML)

    def test_html_has_english_sample_data(self):
        self.assertIn("Sri Lanka is a beautiful island country", DASHBOARD_HTML)


# ---------------------------------------------------------------------------
# Sample data tests
# ---------------------------------------------------------------------------

class TestSampleData(unittest.TestCase):
    """Test that sample data arrays are populated correctly."""

    def test_english_samples_count(self):
        self.assertEqual(len(SAMPLE_ENGLISH), 8)

    def test_sinhala_samples_count(self):
        self.assertEqual(len(SAMPLE_SINHALA), 8)

    def test_mixed_samples_count(self):
        self.assertEqual(len(SAMPLE_MIXED), 8)

    def test_english_samples_non_empty(self):
        for s in SAMPLE_ENGLISH:
            self.assertTrue(len(s.strip()) > 0)

    def test_sinhala_samples_non_empty(self):
        for s in SAMPLE_SINHALA:
            self.assertTrue(len(s.strip()) > 0)

    def test_mixed_samples_contain_both_scripts(self):
        for s in SAMPLE_MIXED:
            has_si = any("\u0D80" <= c <= "\u0DFF" for c in s)
            has_en = any(c.isascii() and c.isalpha() for c in s)
            self.assertTrue(has_si and has_en, f"Expected mixed script in: {s[:50]}")


# ---------------------------------------------------------------------------
# HTTP handler tests
# ---------------------------------------------------------------------------

class TestDashboardHandler(unittest.TestCase):
    """Test that the HTTP handler serves HTML correctly."""

    def test_handler_class_exists(self):
        self.assertTrue(callable(DashboardHandler))

    def test_handler_inherits_from_simple_http(self):
        from http.server import SimpleHTTPRequestHandler
        self.assertTrue(issubclass(DashboardHandler, SimpleHTTPRequestHandler))


if __name__ == "__main__":
    unittest.main()
