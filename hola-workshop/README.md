# Linguistic Detective

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![NLP](https://img.shields.io/badge/NLP-Python-orange?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSI+PHBhdGggZD0iTTEyIDJMMiA3bDEwIDUgMTAtNS0xMC01eiIgc3Ryb2tlPSIjZmYwMDAwIiBzdHJva2Utd2lkdGg9IjIiIGZpbGw9Im5vbmUiLz48cGF0aCBkPSJNMiAxN2wxMCA1IDEwLTVWMTBMMTIgMTUgMiAxMHoiIHN0cm9rZT0iIzMzMyIgc3Ryb2tlLXdpZHRoPSIyIiBmaWxsPSJub25lIi8+PC9zdmc+?style=for-the-badge)](nlp_analysis.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Sinhala](https://img.shields.io/badge/Sinhala-සිංහල-orange?style=for-the-badge)](nlp_analysis.py)
[![English](https://img.shields.io/badge/English-EN-blue?style=for-the-badge)](nlp_analysis.py)
[![Built with Hola Agent](https://img.shields.io/badge/Built_with-Hola_Agent-6C3CE1?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHJ4PSI0IiBmaWxsPSIjNkMzQ0UxIi8+PHBhdGggZD0iTTEyIDZMNiAxMmg0djRoNGE0IDQgMCAwMDAtOGwtMi0yeiIgZmlsbD0id2hpdGUiLz48L3N2Zz4=)](https://cloudgpu.io/agent/hola-ai-agent)

A **beginner-friendly** Python application for Natural Language Processing (NLP) on Sinhala and English text. Detect patterns, count words, analyse frequencies, and explore lexical diversity — all with zero external dependencies.

<div align="center">
  <img src="screenshots/dashboard-home.png" alt="Linguistic Detective Dashboard" width="650">
  <br><em>Sinhala & English NLP Dashboard — live analysis with Chart.js visualisations</em>
</div>

---

## Quick Start

```bash
# Run the CLI demo
python3 nlp_analysis.py

# Start the web dashboard (opens browser at localhost:8080)
python3 dashboard.py

# Run unit tests
python3 -m unittest test_nlp_analysis -v
```

**No installation required.** Uses only the Python standard library.

## Features

### Core Metrics

| Feature | Description |
|---|---|
| 📊 **Word Count** | Grapheme-aware tokenisation that correctly handles Sinhala combining characters and ZWJ sequences |
| 📝 **Sentence Count** | Detects sentences by punctuation marks (`.`, `!`, `?`, `…`) plus Sinhala-specific terminators |
| 🔢 **Word Frequency** | Sorted dictionary of word → count; English is lowercased, Sinhala preserves original form |
| ✨ **Unique Word Count** | Number of distinct words after stop-word filtering |
| 🏆 **Top Words** | Returns the *n* most frequent words as `(word, count)` tuples |

### Advanced Metrics

| Feature | Description |
|---|---|
| 📈 **Type-Token Ratio (TTR)** | Measures lexical diversity: unique words ÷ total words. Ranges from 0 (repetition) to 1 (diversity) |
| 🦄 **Hapax Legomena Ratio** | Proportion of words that appear exactly once — identifies rare vocabulary |
| 📏 **Word Length Statistics** | Average, median, min, max character length per word plus full distribution |
| 🔗 **Bigrams & Trigrams** | Adjacent word pairs and triplets as frequency counters |
| 🔤 **Sinhala Character Stats** | Breakdown into vowels, consonants, digits, and other characters |

### Language Detection

| Feature | Description |
|---|---|
| 🕵️ **Script Detection** | Identifies Unicode script per character (Sinhala, Latin, Devanagari, Tamil, etc.) |
| 🌐 **Language Classification** | Classifies text as `"si"` (Sinhala), `"en"` (English), or `"unknown"` |
| 🔄 **Mixed-Language Detection** | Splits text into contiguous language segments |
| 📊 **Per-Script Word Frequency** | Separate word-frequency counts for Sinhala and English within mixed text |

### Unicode Processing

| Feature | Description |
|---|---|
| 🔧 **Unicode Normalization** | Converts text to NFC or NFD form — critical for Sinhala inputs |
| 🧩 **Grapheme-Aware Tokenisation** | Keeps combining characters and ZWJ sequences attached to base consonant |
| 📋 **Character Distribution** | Detailed breakdown: alphabetic, digits, punctuation, whitespace, combining marks |
| 🇱🇰 **Roman Transliteration** | Approximate Sinhala → ASCII mapping (e.g., ක → k, ඛ → kh) |

---

## Screenshots

<div align="center">

| Feature | Preview |
|---|---|
| **Dashboard Home** | ![Dashboard](screenshots/dashboard-home.png) |
| **Analysis Results** | ![Results](screenshots/analysis-results.png) |
| **English Analysis** | ![English](screenshots/english-analysis.png) |
| **Mixed Language** | ![Mixed](screenshots/mixed-language.png) |
| **Sinhala Analysis** | ![Sinhala](screenshots/sinhala-analysis.png) |
| **Bigrams Chart** | ![Bigrams](screenshots/bigrams-chart.png) |

</div>

---

## Usage Examples

### Basic analysis

```python
from nlp_analysis import analyse_text

result = analyse_text("මෙය සිංහල පාඨ විශ්ලේෂණයකි.")
print(result["word_count"])       # 4
print(result["sentence_count"])   # 1
print(result["frequency"])        # {'මෙය': 1, 'සිංහල': 1, ...}
```

### Stop-word filtered frequency

```python
from core_metrics import word_frequency

text = "The cat sat on the mat"
freq = word_frequency(text, include_stop_words=False)
# {'cat': 1, 'sat': 1, 'mat': 1}  — "the", "on" removed
```

### Advanced metrics

```python
from advanced_metrics import analyse_as_dict

result = analyse_as_dict("Natural language processing helps computers understand human language.")
print(result["lexical_diversity_ttr"])    # e.g. 0.85
print(result["hapax_legomena_ratio"])     # e.g. 0.71
print(result["bigrams"].most_common(3))   # top 3 bigram pairs
```

### Mixed-language report

```python
from language_detection import mixed_language_report

text = "මම කොළඹ යනවා I am going to Colombo."
report = mixed_language_report(text)
print(report["has_mixed_language"])   # True
print(report["dominant_language"])    # "si" or "en"
```

---

## Project Structure

```
linguistic-detective-by-hola-agent/
├── nlp_analysis.py          # Lightweight core analysis (no deps)
├── sample_data.py           # Sample texts (English, Sinhala, Mixed)
├── unicode_processing.py    # Unicode normalization, tokenisation, transliteration
├── language_detection.py    # Script detection, mixed-language handling
├── core_metrics.py          # Extended metrics with stop-word filtering
├── advanced_metrics.py      # TTR, hapax ratio, bigrams, trigrams, char stats
├── export.py                # CSV and JSON export helpers
├── dashboard.py             # Web dashboard (HTTP server + embedded HTML/JS)
├── test_nlp_analysis.py     # Unit tests (38 tests)
├── test_export.py           # Export function tests
├── test_dashboard.py        # Dashboard handler tests
├── test_enhanced.py         # Enhanced metric tests
├── test_word_frequency_extended.py
├── test_unicode_processing.py
├── screenshots/             # Application screenshots
├── .github/                 # GitHub templates (CI, issues, PRs)
├── CONTRIBUTING.md          # Contribution guidelines
├── CODE_OF_CONDUCT.md       # Community standards
├── SECURITY.md              # Security reporting
└── README.md                # This file
```

---

## Linguistic Concepts

This project implements several foundational NLP concepts adapted for Sinhala:

### 1. Grapheme Clusters
A grapheme cluster is what a user perceives as a single character. In Sinhala, a consonant + virama + another consonant forms one visual unit. Standard string splitting breaks these apart; this project uses a state machine to keep them together.

### 2. Unicode Normalization
Sinhala text can arrive in composed (NFC) or decomposed (NFD) form. The tool normalises to NFC before analysis to ensure consistent results.

### 3. Type-Token Ratio (TTR)
**TTR = unique words / total words.** A TTR of 1.0 means every word is used exactly once (highly diverse). A TTR near 0 means heavy repetition. This is a standard measure of lexical richness.

### 4. Hapax Legomena
Words appearing exactly once are called *hapax legomena*. Their proportion indicates how much of the text consists of rare or one-off vocabulary — useful for stylistic analysis.

### 5. Code-Switching Detection
In bilingual communities, speakers often alternate between languages mid-sentence. The tool detects these boundaries by analysing the script of each whitespace-delimited token and grouping contiguous same-script segments.

---

## Limitations

| Limitation | Details |
|---|---|
| **Tokenisation** | Uses whitespace splitting; does not handle compound words or agglutinative morphology |
| **Language Detection** | Rule-based character counting — not ML-based. May misclassify short texts |
| **Stop-Words** | Lists are finite and manually curated; not exhaustive for either language |
| **Transliteration** | Character-by-character substitution only; does not handle conjunct logic perfectly |
| **Sentence Boundaries** | Punctuation-based heuristic; cannot detect breaks inside quotes or abbreviations |
| **Single-Threaded Server** | Dashboard HTTP server is basic; not suitable for production traffic |
| **No POS Tagging** | Part-of-speech tagging is not implemented |
| **No Lematisation** | Words are counted in their surface form; no morphological normalisation |

---

## Human–AI Collaboration

This project was built through a collaborative workflow between a human researcher and an AI coding agent.

### Chathuri Alwis (Human)

| Contribution | Details |
|---|---|
| **Domain expertise** | Defined linguistic requirements for Sinhala NLP — Unicode blocks, sentence terminators, stop-words |
| **Architecture decisions** | Chose stdlib-only approach, grapheme-aware tokenisation strategy, mixed-language detection |
| **Sample data curation** | Wrote all Sinhala and English sample texts |
| **Linguistic validation** | Verified tokenisation, normalisation, and character-level analysis for Sinhala |
| **Quality assurance** | Reviewed output, corrected misclassifications, refined stop-word lists |

### Hola Coder v1.36.0 (AI Agent)

| Contribution | Details |
|---|---|
| **Code implementation** | Wrote all Python source files and the web dashboard |
| **Test suite** | Created 38 unit tests covering edge cases and consistency checks |
| **Documentation** | Authored comprehensive README with feature tables and usage examples |
| **Bug detection & fixes** | Identified broken imports, incorrect assertions, and logic errors |
| **Repository management** | Set up `.gitignore`, clean commits, remote URLs, and GitHub templates |

---

## Acknowledgements

Developed at the **ICAC 2026 CloudGPU Workshop** as part of the HOLA (Human–AI Collaborative Agents) research initiative.

---

## License

MIT — feel free to use, modify, and share. See [LICENSE](LICENSE) for details.

---

<div align="center">

**Linguistic Detective** by [Chathuri Alwis](https://github.com/chathurisandeepanialwis) · Built with ❤️ using **Hola Coder v1.36.0** (model: `hola-code-fast`)

[Report an Issue](https://github.com/chathurisandeepanialwis/linguistic-detective-by-hola-agent/issues) · [Contribute](CONTRIBUTING.md) · [Security Policy](SECURITY.md)

</div>
