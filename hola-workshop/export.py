"""CSV and JSON export helpers for NLP analysis results.

No external packages required.  Uses only the Python standard library.
"""

import csv
import json
import os
from collections import Counter


def _make_serializable(obj):
    """Recursively convert non-JSON-serialisable types to JSON-safe equivalents."""
    if isinstance(obj, dict):
        return {k: _make_serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_make_serializable(item) for item in obj]
    if isinstance(obj, Counter):
        return dict(obj)
    if isinstance(obj, set):
        return list(obj)
    return obj


def export_json(results, filepath="nlp_results.json"):
    """Export analysis results to a JSON file.

    Parameters
    ----------
    results : list of dict
        List of dicts returned by ``analyse_as_dict`` (or any compatible dict).
    filepath : str
        Output file path.  Defaults to ``nlp_results.json``.

    Returns
    -------
    str
        The absolute path of the written file.
    """
    clean = _make_serializable(results)
    with open(filepath, "w", encoding="utf-8") as fh:
        json.dump(clean, fh, indent=2, ensure_ascii=False)
    return os.path.abspath(filepath)


def export_csv(results, filepath="nlp_results.csv"):
    """Export analysis results to a CSV file.

    Writes one row per analysed text with these columns:
      label, language, word_count, sentence_count, unique_word_count,
      lexical_diversity_ttr, hapax_legomena_ratio, word_length_avg,
      word_length_median, top_words, bigrams
    """
    fieldnames = [
        "label", "language", "word_count", "sentence_count",
        "unique_word_count", "lexical_diversity_ttr",
        "hapax_legomena_ratio", "word_length_avg", "word_length_median",
        "top_words", "bigrams",
    ]
    with open(filepath, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for r in results:
            row = {}
            for f in fieldnames:
                val = r.get(f, "")
                if isinstance(val, (list, tuple)):
                    val = "; ".join(str(x) for x in val)
                elif isinstance(val, dict):
                    val = "; ".join(f"{k}: {v}" for k, v in val.items())
                row[f] = val
            writer.writerow(row)
    return os.path.abspath(filepath)
