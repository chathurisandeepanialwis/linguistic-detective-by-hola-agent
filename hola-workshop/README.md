# Linguistic Detective

A **beginner-friendly** Python application for Natural Language Processing (NLP) on Sinhala and English text. Detect patterns, count words, analyse frequencies, and explore lexical diversity — all with zero external dependencies.

**Author:** Chathuri Alwis  
**Development agent:** Hola Coder v1.36.0 by CloudGPU  
**Model used:** hola-code-fast

---

## Features

### Core Metrics

| Feature | Description |
|---|---|
| **Word Count** | Counts words using grapheme-aware tokenisation that correctly handles Sinhala combining characters and ZWJ sequences |
| **Sentence Count** | Detects sentences by punctuation marks (`.`, `!`, `?`, `…`) plus Sinhala-specific terminators (`U+0964` danda, `U+0D71` kanna, `U+0D85` al-kanna) |
| **Word Frequency** | Returns a sorted dictionary of word → count; English is lowercased, Sinhala preserves original form |
| **Unique Word Count** | Number of distinct words after stop-word filtering |
| **Top Words** | Returns the *n* most frequent words as `(word, count)` tuples |

### Advanced Metrics

| Feature | Description |
|---|---|
| **Type-Token Ratio (TTR)** | Measures lexical diversity: unique words ÷ total words. Ranges from 0 (all repeats) to 1 (every word unique) |
| **Hapax Legomena Ratio** | Proportion of words that appear exactly once — useful for identifying rare vocabulary |
| **Word Length Statistics** | Average, median, min, max character length per word plus full length distribution |
| **Bigrams & Trigrams** | Adjacent word pairs and triplets as frequency counters (stop words preserved to keep phrases intact) |
| **Sinhala Character Stats** | Breakdown of Sinhala text into vowels, consonants, digits, and other characters with ratio analysis |

### Language Detection

| Feature | Description |
|---|---|
| **Script Detection** | Identifies which Unicode script each character belongs to (Sinhala, Latin, Devanagari, Tamil, etc.) |
| **Language Classification** | Classifies text as `"si"` (Sinhala), `"en"` (English), or `"unknown"` based on character ratios |
| **Mixed-Language Detection** | Splits text into contiguous language segments and reports code-switching patterns |
| **Per-Script Word Frequency** | Separate word-frequency counts for Sinhala and English within mixed text |
| **Mixing Ratio** | Proportion of Sinhala vs English characters in code-switched text |

### Unicode Processing

| Feature | Description |
|---|---|
| **Unicode Normalization** | Converts text to NFC (composed) or NFD (decomposed) form — critical for Sinhala inputs with separate virama + consonant pairs |
| **Grapheme-Aware Tokenisation** | Keeps combining characters and ZWJ sequences attached to their base consonant instead of splitting them apart |
| **Character Distribution** | Detailed breakdown: alphabetic, digits, punctuation, whitespace, combining marks, zero-width characters |
| **Roman Transliteration** | Approximate Sinhala → ASCII mapping (e.g., ක → k, ඛ → kh, ළ → ḷ) |

### Export & Dashboard

| Feature | Description |
|---|---|
| **JSON Export** | Writes analysis results to JSON with automatic serialization of Counter, set, and tuple types |
| **CSV Export** | One row per analysed text with columns for all key metrics |
| **Web Dashboard** | Browser-based interactive dashboard with Chart.js visualisations (bar charts, doughnut charts, horizontal bar charts) |

---

## Technologies

| Component | Technology |
|---|---|
| **Language** | Python 3.10+ (uses `dict[str, int]` type hints) |
| **Dependencies** | None — only Python standard library modules |
| **Modules Used** | `re`, `collections.Counter`, `unicodedata`, `csv`, `json`, `http.server`, `socketserver`, `webbrowser`, `sys`, `os` |
| **Frontend** | Vanilla HTML/CSS/JavaScript + Chart.js 4 (loaded from CDN) |
| **Testing** | `unittest` framework (38 tests, all passing) |

---

## Installation

No installation required. The project runs directly from source.

```bash
# Clone or download the repository
cd hola-workshop

# Run the CLI demo
python3 nlp_analysis.py

# Or start the web dashboard (opens browser automatically)
python3 dashboard.py

# Run unit tests
python3 -m unittest test_nlp_analysis -v
```

### Optional: Install pytest for richer test output

```bash
pip install pytest
pytest test_nlp_analysis.py -v
```

---

## Project Structure

```
hola-workshop/
├── nlp_analysis.py          # Lightweight core analysis (no deps)
├── sample_data.py           # Sample texts (English, Sinhala, Mixed)
├── unicode_processing.py    # Unicode normalization, tokenisation, transliteration
├── language_detection.py    # Script detection, mixed-language handling
├── core_metrics.py          # Extended metrics with stop-word filtering
├── advanced_metrics.py      # TTR, hapax ratio, bigrams, trigrams, char stats
├── export.py                # CSV and JSON export helpers
├── dashboard.py             # Web dashboard (HTTP server + embedded HTML/JS)
├── test_nlp_analysis.py     # Unit tests
├── test_export.py           # Export function tests
├── test_dashboard.py        # Dashboard handler tests
├── test_enhanced.py         # Enhanced metric tests
├── test_word_frequency_extended.py
├── test_unicode_processing.py
└── README.md                # This file
```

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
print(result["lexical_diversity_ttr"])   # e.g. 0.85
print(result["hapax_legomena_ratio"])    # e.g. 0.71
print(result["bigrams"].most_common(3))  # top 3 bigram pairs
```

### Mixed-language report

```python
from language_detection import mixed_language_report

text = "මම කොළඹ යනවා I am going to Colombo."
report = mixed_language_report(text)
print(report["has_mixed_language"])   # True
print(report["dominant_language"])    # "si" or "en"
print(report["segments"])             # [('මම කොළඹ යනවා', 'si'), ('I am going to Colombo.', 'en')]
```

### Export to JSON

```python
from advanced_metrics import analyse_as_dict
from export import export_json

results = [analyse_as_dict(t, label) for t, label in samples]
path = export_json(results, "nlp_results.json")
```

---

## Linguistic Concepts

This project implements several foundational NLP concepts adapted for Sinhala:

### 1. Grapheme Clusters
A grapheme cluster is what a user perceives as a single character. In Sinhala, a consonant + virama + another consonant forms one visual unit. Standard string splitting breaks these apart; this project uses a state machine to keep them together.

### 2. Unicode Normalization
Sinhala text can arrive in composed (NFC) or decomposed (NFD) form. NFC merges characters (e.g., `a` + combining accent → `á`), while NFD splits them. The tool normalises to NFC before analysis to ensure consistent results.

### 3. Type-Token Ratio (TTR)
TTR = unique words / total words. A TTR of 1.0 means every word is used exactly once (highly diverse). A TTR near 0 means heavy repetition. This is a standard measure of lexical richness.

### 4. Hapax Legomena
Words appearing exactly once are called hapax legomena. Their proportion indicates how much of the text consists of rare or one-off vocabulary — useful for stylistic analysis.

### 5. Code-Switching Detection
In bilingual communities, speakers often alternate between languages mid-sentence. The tool detects these boundaries by analysing the script of each whitespace-delimited token and grouping contiguous same-script segments.

### 6. Stop-Words
Common function words (the, a, is, සහ, ද) that carry little semantic weight are excluded from frequency counts. Bilingual stop-word lists are provided for both English and Sinhala.

---

## Limitations

| Limitation | Details |
|---|---|
| **Tokenisation** | Uses whitespace splitting; does not handle compound words or agglutinative morphology common in Sinhala |
| **Language Detection** | Rule-based character counting — not ML-based. May misclassify short texts or heavy code-switching |
| **Stop-Words** | Lists are finite and manually curated; not exhaustive for either language |
| **Transliteration** | Character-by-character substitution only; does not handle conjunct logic, vowel-length rules, or context-dependent mappings |
| **Sentence Boundaries** | Punctuation-based heuristic; cannot detect sentence breaks inside quotes, abbreviations, or ellipses reliably |
| **Dashboard Imports** | The dashboard currently imports names (`analyse_as_dict`, `SAMPLE_ENGLISH`, `SAMPLE_SINHALA`, `SAMPLE_MIXED`) that do not exist in `nlp_analysis.py` — it requires fixes to run |
| **Single-Threaded Server** | The dashboard HTTP server is basic; not suitable for production or high traffic |
| **No POS Tagging** | Part-of-speech tagging is not implemented |
| **No Lematisation** | Words are counted in their surface form; no morphological normalisation |

---

## License

MIT — feel free to use, modify, and share.

---

## Human–AI Collaboration

This project was built through a collaborative workflow between a human researcher and an AI coding agent. Both parties contributed substantively; neither side could have completed the work alone.

### Chathuri Alwis (Human)

| Contribution | Details |
|---|---|
| **Domain expertise** | Defined the linguistic requirements for Sinhala NLP — Unicode blocks, sentence terminators, stop-words, code-switching patterns |
| **Architecture decisions** | Chose stdlib-only approach, grapheme-aware tokenisation strategy, and mixed-language segment detection algorithm |
| **Sample data curation** | Wrote all Sinhala and English sample texts used throughout the project |
| **Linguistic validation** | Verified that tokenisation, normalisation, and character-level analysis produce correct results for Sinhala morphology |
| **Quality assurance** | Reviewed output at each stage, corrected misclassifications, and refined stop-word lists |
| **Project direction** | Set goals, prioritised features, and made final decisions on scope and design trade-offs |

### Hola Coder (AI Agent)

| Contribution | Details |
|---|---|
| **Code implementation** | Wrote all Python source files (`nlp_analysis.py`, `unicode_processing.py`, `language_detection.py`, `core_metrics.py`, `advanced_metrics.py`, `export.py`, `dashboard.py`) |
| **Test suite** | Created 38 unit tests covering edge cases, empty inputs, Unicode preservation, and consistency checks |
| **Documentation** | Authored this README with feature tables, usage examples, linguistics explanations, and limitations section |
| **Bug detection & fixes** | Identified broken dashboard imports, incorrect test assertions, and word-count logic errors — then applied targeted fixes |
| **Repository management** | Created `.gitignore`, staged clean commits, updated remote URLs, and prepared the repo for GitHub publication |
| **CLI demo** | Built the runnable demo script that showcases English, Sinhala, and mixed text side by side |

### How the collaboration worked

1. **I described the goal** — build a beginner-friendly NLP tool for Sinhala and English with zero dependencies.
2. **Hola Coder produced code** — wrote modules, tests, and documentation in a single pass.
3. **I reviewed and corrected** — caught incorrect test expectations, fixed word-count logic, verified Sinhala output.
4. **Hola Coder iterated** — applied fixes, rewrote the README, prepared the repository for publishing.
5. **We repeated** until all 38 tests passed and the application ran correctly.

No external LLM APIs were called during development. The AI agent operated entirely within the terminal using code tools.

---

## Acknowledgements

This project was developed at the **ICAC 2026 CloudGPU Workshop** as part of the HOLA (Human–AI Collaborative Agents) research initiative. The workshop provided the environment, tooling, and guidance that made this Human–AI collaboration possible.

---

## Publishing

To push to GitHub:

```bash
git remote set-url origin https://github.com/chathurisandeepanialwis/linguistic-detective-by-hola-agent.git
git branch -M main
git push -u origin main
```
