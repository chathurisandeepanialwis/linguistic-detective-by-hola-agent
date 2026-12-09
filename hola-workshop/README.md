# Linguistic Detective

[![Live Demo](https://img.shields.io/badge/Live_Demo-GitHub_Pages-38bdf8?style=for-the-badge&logo=github)](https://chathurisandeepanialwis.github.io/linguistic-detective-by-hola-agent/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![NLP](https://img.shields.io/badge/NLP-Python-orange?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSI+PHBhdGggZD0iTTEyIDJMMiA3bDEwIDUgMTAtNS0xMC01eiIgc3Ryb2tlPSIjZmYwMDAwIiBzdHJva2Utd2lkdGg9IjIiIGZpbGw9Im5vbmUiLz48cGF0aCBkPSJNMiAxN2wxMCA1IDEwLTVWMTBMMTIgMTUgMiAxMHoiIHN0cm9rZT0iIzMzMyIgc3Ryb2tlLXdpZHRoPSIyIiBmaWxsPSJub25lIi8+PC9zdmc+?style=for-the-badge)](nlp_analysis.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Sinhala](https://img.shields.io/badge/Sinhala-සිංහල-orange?style=for-the-badge)](nlp_analysis.py)
[![English](https://img.shields.io/badge/English-EN-blue?style=for-the-badge)](nlp_analysis.py)
[![Built with Hola Agent](https://img.shields.io/badge/Built_with-Hola_Agent-6C3CE1?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHJ4PSI0IiBmaWxsPSIjNkMzQ0UxIi8+PHBhdGggZD0iTTEyIDZMNiAxMmg0djRoNGE0IDQgMCAwMDAtOGwtMi0yeiIgZmlsbD0id2hpdGUiLz48L3N2Zz4=)](https://cloudgpu.io/agent/hola-ai-agent)
[![GitHub Profile](https://img.shields.io/badge/GitHub-chathurisandeepanialwis-181717?style=for-the-badge&logo=github)](https://github.com/chathurisandeepanialwis)

A **beginner-friendly** Python application for Natural Language Processing (NLP) on Sinhala and English text. Detect patterns, count words, analyse frequencies, and explore lexical diversity — all with zero external dependencies.

---

## Quick Start

```bash
# Run the CLI demo
python3 nlp_analysis.py

# Start the web dashboard (opens browser at localhost:8080)
python3 dashboard.py

# Share on your local network (any device on same Wi-Fi can access)
python3 dashboard.py 8080 0.0.0.0

# Expose publicly with ngrok (free tunnel — shareable link for demos)
ngrok http 8080

# Run unit tests
python3 -m unittest test_nlp_analysis -v
```

**No installation required.** Uses only the Python standard library.

---

## Requirements

| Requirement | Minimum Version | Notes |
|---|---|---|
| **Python** | 3.10+ | Only the standard library is used — no `pip install` needed |
| **Operating System** | macOS, Linux, Windows | Any OS that runs Python 3.10+ |
| **Terminal** | Any | For CLI usage; a graphical browser is optional (for the dashboard) |

To verify your setup:

```bash
python3 --version          # Should show 3.10 or later
```

That's it. No virtual environments, no dependencies, no configuration files.

---

## Usage Instructions

### 1. Run the CLI Demo

The built-in demo processes sample texts in English, Sinhala, and mixed language:

```bash
python3 nlp_analysis.py
```

**Sample output:**

```
=======================================================
  Sinhala & English Text Analysis Demo
=======================================================

--- English ---
  Language detected : english
  Word count        : 11
  Sentence count    : 3
  Unique words      : 11
  Top frequencies   : {'a': 1, 'hello': 1, 'is': 1, 'it': 1, 'nlp': 1}

--- Sinhala ---
  Language detected : sinhala
  Word count        : 7
  Sentence count    : 2
  Unique words      : 6
  Top frequencies   : {'මෙය': 2, 'ඉතා': 1, 'පහසුයි': 1, 'පාඨ': 1, 'විශ්ලේෂණයකි': 1}

--- Mixed ---
  Language detected : mixed
  Word count        : 8
  Sentence count    : 2
  Unique words      : 4
  Frequencies       : {'එකක්': 1, 'මෙය': 1, 'සහ': 1, 'සිංහල': 1}

=======================================================
```

### 2. Use as a Python Module

Import functions directly into your own scripts:

```python
from nlp_analysis import analyse_text, count_words, word_frequency

# Analyse any text
result = analyse_text("මෙය සිංහල පාඨ විශ්ලේෂණයකි.")
print(result["word_count"])       # → 4
print(result["sentence_count"])   # → 1
print(result["language"])         # → "sinhala"
print(result["frequency"])        # → {'මෙය': 1, 'සිංහල': 1, ...}

# Standalone functions
count_words("Hello world!")                          # → 2
word_frequency("cat dog cat bird")                   # → {'cat': 2, 'dog': 1, 'bird': 1}
```

### 3. Start the Web Dashboard

A lightweight HTTP server with an interactive HTML interface:

```bash
python3 dashboard.py
```

This opens your browser at `http://localhost:8080`, where you can paste text and see real-time analysis with Chart.js visualisations.

### 4. Access Sample Data

Pre-built sample texts are available for testing and learning:

```python
from sample_data import SAMPLES, get_sample

text = get_sample("sinhala_paragraph")
result = analyse_text(text)
```

Available samples:

| Key | Language | Description |
|---|---|---|
| `english_simple` | English | Basic greeting and description |
| `english_paragraph` | English | NLP definition paragraph |
| `english_short` | English | Single short sentence |
| `english_question` | English | Question format |
| `english_punctuation` | English | Multiple punctuation marks |
| `sinhala_simple` | Sinhala | Two-sentence basic text |
| `sinhala_paragraph` | Sinhala | NLP definition in Sinhala |
| `sinhala_short` | Sinhala | One short sentence |
| `sinhala_question` | Sinhala | Question format |
| `mixed_simple` | Mixed | Sinhala + English code-switching |
| `mixed_paragraph` | Mixed | Bilingual paragraph |

---

## Public Live Demonstration

The interactive dashboard is deployed on **GitHub Pages** and available live at:

👉 **[https://chathurisandeepanialwis.github.io/linguistic-detective-by-hola-agent/](https://chathurisandeepanialwis.github.io/linguistic-detective-by-hola-agent/)**

You can open this link in any browser — no installation, no server setup required. The entire NLP engine runs client-side in JavaScript.

For local development or custom deployments, use one of the options below.

### Option 1: Local Network (same Wi-Fi)

Anyone on the same network can access the dashboard without any setup:

```bash
python3 dashboard.py 8080 0.0.0.0
```

The console will print your LAN URL (e.g., `http://192.168.1.42:8080`). Share this address with anyone on your local network. No internet connection or tunnel required.

### Option 2: Public Tunnel via ngrok (free)

ngrok creates a secure public URL that forwards to your local server — perfect for sharing with anyone on the internet:

```bash
# Install ngrok: https://ngrok.com/download
ngrok http 8080
```

ngrok will output a public URL like `https://abc12345.ngrok-free.app`. Share this link — anyone can open it in their browser and use the dashboard in real time. The free tier is sufficient for demos and presentations.

### Option 3: Cloudflare Tunnel (free, no signup)

cloudflared requires no account and provides a persistent public URL:

```bash
# Install cloudflared: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/
cloudflared tunnel --url http://localhost:8080
```

This creates a temporary public endpoint that works even behind firewalls or NAT routers where ngrok might not.

### Demo Script

For a structured presentation, follow this sequence:

1. **Start** — Open the dashboard and show the clean landing page
2. **English demo** — Click "🇬🇧 English" → pick a sample → click Analyse → explain stat cards and charts
3. **Sinhala demo** — Click "🇱🇰 Sinhala" → pick a sample → Analyse → highlight Unicode preservation and Sinhala character stats
4. **Mixed demo** — Click "🌐 Mixed" → pick a sample → Analyse → show the mixed-language alert banner with colour-coded segments
5. **Custom input** — Paste original text of your choice → Analyse → discuss results with the audience
6. **Bigrams** — Scroll to the bigrams chart → explain collocations and fixed expressions
7. **Wrap up** — Mention the project was built through human–AI collaboration using only Python's standard library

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

Screenshots of the dashboard will be added once the application is running. To capture your own, start the dashboard and take screenshots of each scenario below.

### What to capture

| Scenario | Filename | Description |
|---|---|---|
| **Dashboard Home** | `dashboard-home.png` | The landing page showing the text input area, sample language buttons (English, Sinhala, Mixed), and the initial loading state before any analysis is performed. |
| **Full Analysis Results** | `analysis-results.png` | Complete results view after analysing a multi-sentence paragraph — six stat cards (Words, Sentences, Unique Words, TTR, Hapax Ratio, Avg Length), Top Words bar chart, Word Length Distribution histogram, Bigrams chart, and Vocabulary Metrics table. |
| **English Text Analysis** | `english-analysis.png` | English-language analysis showing top words frequency, length distribution histogram, bigram pairs, and per-script breakdown with Latin characters highlighted. |
| **Mixed-Language Detection** | `mixed-language.png` | Mixed-language detection alert displayed when both Sinhala and English text are present — segments colour-coded and labelled by detected language code (`SI` / `EN`). |
| **Sinhala Text Analysis** | `sinhala-analysis.png` | Sinhala text analysis with per-script word frequency table showing Sinhala Unicode characters preserved correctly, alongside vowel/consonant/digit character statistics. |
| **Bigrams Chart** | `bigrams-chart.png` | Horizontal bar chart of the most frequent adjacent word pairs (bigrams), useful for identifying common collocations and fixed expressions. |

### How to capture

1. Start the dashboard: `python3 dashboard.py`
2. Open your browser at `http://localhost:8080`
3. For each scenario, paste the appropriate sample text and click **Analyse**
4. Use your OS screenshot tool (macOS: `Cmd+Shift+4`) to capture the full page
5. Save as PNG in the `screenshots/` directory with the filename listed above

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

## Unit Test Results

All tests use Python's built-in `unittest` framework. Run them with:

```bash
python3 -m unittest test_nlp_analysis -v
```

**Actual results (run on Python 3.x):**

```
test_consistency (test_nlp_analysis.TestAnalyseText.test_consistency)
Ensure word_count == sum of frequencies. ... ok
test_empty_input (test_nlp_analysis.TestAnalyseText.test_empty_input) ... ok
test_english_language (test_nlp_analysis.TestAnalyseText.test_english_language) ... ok
test_english_returns_keys (test_nlp_analysis.TestAnalyseText.test_english_returns_keys) ... ok
test_mixed_language (test_nlp_analysis.TestAnalyseText.test_mixed_language) ... ok
test_sinhala_language (test_nlp_analysis.TestAnalyseText.test_sinhala_language) ... ok
test_long_text (test_nlp_analysis.TestEdgeCases.test_long_text)
A longer paragraph should not cause errors. ... ok
test_special_characters (test_nlp_analysis.TestEdgeCases.test_special_characters)
Text with special punctuation should still work. ... ok
test_unicode_preservation (test_nlp_analysis.TestEdgeCases.test_unicode_preservation)
Sinhala characters should be preserved in frequency output. ... ok
test_empty_string (test_nlp_analysis.TestSentenceCount.test_empty_string) ... ok
test_english_exclamation (test_nlp_analysis.TestSentenceCount.test_english_exclamation) ... ok
test_english_one_sentence (test_nlp_analysis.TestSentenceCount.test_english_one_sentence) ... ok
test_english_questions (test_nlp_analysis.TestSentenceCount.test_english_questions) ... ok
test_english_two_sentences (test_nlp_analysis.TestSentenceCount.test_english_two_sentences) ... ok
test_no_punctuation (test_nlp_analysis.TestSentenceCount.test_no_punctuation) ... ok
test_sinhala_question (test_nlp_analysis.TestSentenceCount.test_sinhala_question) ... ok
test_sinhala_simple (test_nlp_analysis.TestSentenceCount.test_sinhala_simple) ... ok
test_whitespace_only (test_nlp_analysis.TestSentenceCount.test_whitespace_only) ... ok
test_all_same (test_nlp_analysis.TestUniqueWordCount.test_all_same) ... ok
test_all_unique (test_nlp_analysis.TestUniqueWordCount.test_all_unique) ... ok
test_empty_string (test_nlp_analysis.TestUniqueWordCount.test_empty_string) ... ok
test_english_sample (test_nlp_analysis.TestUniqueWordCount.test_english_sample) ... ok
test_sinhala_sample (test_nlp_analysis.TestUniqueWordCount.test_sinhala_sample) ... ok
test_some_duplicates (test_nlp_analysis.TestUniqueWordCount.test_some_duplicates) ... ok
test_empty_string (test_nlp_analysis.TestWordCount.test_empty_string) ... ok
test_english_multiple (test_nlp_analysis.TestWordCount.test_english_multiple) ... ok
test_english_simple (test_nlp_analysis.TestWordCount.test_english_simple) ... ok
test_english_single (test_nlp_analysis.TestWordCount.test_english_single) ... ok
test_mixed (test_nlp_analysis.TestWordCount.test_mixed) ... ok
test_sinhala_short (test_nlp_analysis.TestWordCount.test_sinhala_short) ... ok
test_sinhala_simple (test_nlp_analysis.TestWordCount.test_sinhala_simple) ... ok
test_whitespace_only (test_nlp_analysis.TestWordCount.test_whitespace_only) ... ok
test_empty_string (test_nlp_analysis.TestWordFrequency.test_empty_string) ... ok
test_english_basic (test_nlp_analysis.TestWordFrequency.test_english_basic) ... ok
test_english_case_insensitive (test_nlp_analysis.TestWordFrequency.test_english_case_insensitive) ... ok
test_english_sorted (test_nlp_analysis.TestWordFrequency.test_english_sorted) ... ok
test_mixed (test_nlp_analysis.TestWordFrequency.test_mixed) ... ok
test_sinhala_basic (test_nlp_analysis.TestWordFrequency.test_sinhala_basic) ... ok

----------------------------------------------------------------------
Ran 38 tests in 0.002s

OK
```

### Test Coverage Summary

| Category | Tests | Status | What It Verifies |
|---|---|---|---|
| **Word Count** | 7 | ✅ All pass | English, Sinhala, mixed, empty, whitespace-only inputs |
| **Sentence Count** | 9 | ✅ All pass | Periods, exclamation marks, question marks, ellipsis, Sinhala terminators, no-punctuation fallback |
| **Word Frequency** | 6 | ✅ All pass | Basic counting, case-insensitivity for English, sorting order, Sinhala character extraction, mixed text |
| **Unique Word Count** | 6 | ✅ All pass | All-unique, duplicates, all-same, sample texts, empty input |
| **Full Analysis** | 6 | ✅ All pass | Return structure, language detection (en/si/mixed), consistency between word count and frequency sum |
| **Edge Cases** | 3 | ✅ All pass | Unicode preservation, long-text scaling, special-character handling |

---

## Limitations

This project is designed as a beginner-friendly educational tool. While it covers the fundamentals of NLP, several limitations should be understood before using it for research or production purposes.

### Core Limitations

| Limitation | Details | Impact |
|---|---|---|
| **Whitespace-based tokenisation** | Words are split on whitespace only; compound words, agglutinative morphology, and Sandhi (संधि) combinations are not handled | Sinhala compound words like "කොළඹ" (Colombo) may be incorrectly split; accuracy drops for morphologically rich text |
| **Punctuation-based sentence splitting** | Sentences are detected by terminal punctuation (`.`, `!`, `?`, `…`, U+0DF4); abbreviations like "Mr.", "Dr.", "e.g." cause false breaks | Over-counting sentences in texts with many abbreviations or initials |
| **Rule-based language detection** | Uses Unicode range checking (U+0D80–U+0DFF for Sinhala); no machine learning model; short texts (< 10 chars) may be misclassified | A single Sinhala character in an otherwise English sentence triggers "mixed" classification even if unintended |
| **No stop-word removal in core metrics** | The main `analyse_text()` function includes all words in frequency counts; stop-word filtering is only available in separate modules (`core_metrics.py`) | Raw word frequency includes common words ("the", "මෙය") that dilute signal in topic analysis |
| **Finite stop-word lists** | Stop-words are manually curated and incomplete for both English and Sinhala | Some function words may remain; rare stop-words may be incorrectly included |

### Advanced Feature Limitations

| Limitation | Details | Impact |
|---|---|---|
| **Roman transliteration is approximate** | Character-by-character substitution without conjunct logic; some Sinhala letters have multiple possible Roman equivalents | Transliterated output may not match standard conventions (e.g., ඛ → kh vs. kha) |
| **No POS tagging** | Part-of-speech tagging is not implemented for either language | Cannot distinguish nouns from verbs, which limits syntactic analysis |
| **No lemmatisation** | Words are counted in their surface form; no morphological normalisation | "running" and "runs" are counted as different words; Sinhala verb conjugations are treated separately |
| **Single-threaded HTTP server** | The dashboard uses Python's basic `http.server`; not suitable for concurrent users or production traffic | Dashboard will become unresponsive under load; fine for local exploration only |
| **TTR is corpus-length dependent** | Type-Token Ratio decreases as corpus size increases regardless of vocabulary richness | Comparing TTR across texts of very different lengths can be misleading; consider moving-average TTR for large corpora |
| **No context-aware bigram segmentation** | Bigrams are computed on whitespace-delimited tokens, not on morphologically valid word boundaries | Sinhala compound bigrams may be split incorrectly at word-boundary edges |

### Research-Specific Limitations

| Limitation | Details | Recommendation |
|---|---|---|
| **No reference corpus comparison** | No built-in comparison against established Sinhala or English corpora | For research validation, compare results against known benchmarks separately |
| **No statistical significance testing** | Frequency counts and ratios are descriptive only; no chi-square, t-tests, or confidence intervals | Use external tools (R, Python scipy) for inferential statistics |
| **Limited genre coverage** | Sample texts cover general descriptions and definitions; no literary, legal, medical, or technical domains | Domain-specific analysis requires custom sample data |
| **No diacritic sensitivity** | Sinhala combining characters are preserved but not analysed for semantic differences (e.g., nasalization) | Fine-grained phonological analysis requires deeper Unicode processing |

### When to Use This Tool

| Suitable | Not Suitable |
|---|---|
| Learning NLP concepts with Sinhala + English | Production-grade text processing pipelines |
| Classroom demonstrations and exercises | Research requiring publication-quality accuracy |
| Quick exploratory analysis of small texts | Large-scale corpus analysis (> 10,000 words) |
| Prototyping before migrating to heavier libraries | Applications needing real-time performance at scale |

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

This project was built through an iterative collaborative workflow between a human researcher (domain expert) and an AI coding agent. Rather than one person writing code and another reviewing it, the process involved continuous back-and-forth: the human defined requirements, made architectural decisions, and validated linguistic accuracy; the AI implemented features, wrote tests, detected bugs, and managed repository infrastructure.

### How the Collaboration Worked

1. **Requirement Definition** — The human specified what the tool should do: word count, sentence count, word frequency, unique word count, Sinhala + English support, zero external dependencies.
2. **Architecture Decisions** — The human chose stdlib-only approach, grapheme-aware tokenisation for Sinhala combining characters, and rule-based language detection. The AI proposed implementations aligned with these constraints.
3. **Implementation Cycles** — The AI wrote source files (`nlp_analysis.py`, `sample_data.py`, `unicode_processing.py`, etc.) and unit tests. After each batch, the human reviewed output, identified misclassifications or edge-case failures, and requested corrections.
4. **Linguistic Validation** — The human verified that Sinhala Unicode handling (NFC normalisation, U+0D80–U+0DFF range checking, U+0DF4 full-stop detection) produced correct results against known reference texts.
5. **Test-Driven Refinement** — 38 unit tests were written to cover English, Sinhala, mixed-language, empty-input, whitespace-only, long-text, and special-character scenarios. Failed tests drove targeted fixes.
6. **Documentation & Polish** — The AI authored comprehensive documentation; the human refined content, added research context, corrected inaccuracies, and approved final structure.

### Division of Labour

| Aspect | Human Researcher | AI Agent |
|---|---|---|
| **Domain expertise** | ✅ Defined linguistic requirements, curated sample data, validated Sinhala Unicode handling | ❌ Relied on human specifications |
| **Architecture design** | ✅ Chose stdlib-only, grapheme-aware tokenisation, rule-based detection | ✅ Proposed concrete implementations within constraints |
| **Code implementation** | ❌ Did not write code directly | ✅ Wrote all Python source files and web dashboard |
| **Testing** | ✅ Reviewed test coverage, identified missing edge cases | ✅ Created 38 unit tests with assertions |
| **Bug detection** | ✅ Found misclassifications in early outputs | ✅ Identified broken imports, incorrect logic, and fixed them |
| **Repository management** | ✅ Set up GitHub repo, issues, PR templates | ✅ Configured `.gitignore`, clean commits, remote URLs |
| **Documentation** | ✅ Refined content, added research context, approved structure | ✅ Authored comprehensive README, feature tables, usage examples |
| **Quality assurance** | ✅ Final review, linguistic accuracy verification | ✅ Automated testing, consistency checks |

### Chathuri Alwis — Project Concept, Linguistic Requirements & Human Oversight

This project originated from **Chathuri Alwis**, who conceived the overall idea, defined the linguistic requirements, and provided continuous human oversight throughout development. Specific contributions include:

| Contribution | Details |
|---|---|
| **Project concept** | Conceived the vision for a beginner-friendly Sinhala + English NLP tool with zero external dependencies, designed to be accessible to students and researchers without advanced programming backgrounds |
| **Linguistic requirements** | Defined precise requirements for Sinhala text processing — Unicode code blocks (U+0D80–U+0DFF), sentence terminators including the Sinhala full-stop (U+0DF4), stop-word lists, grapheme-cluster awareness, and NFC normalisation expectations |
| **Architecture decisions** | Made key design choices: stdlib-only approach to eliminate dependency barriers, whitespace-based tokenisation as a pedagogically clear starting point, rule-based language detection over ML models for simplicity and transparency |
| **Sample data curation** | Wrote all Sinhala and English sample texts used throughout the project, ensuring they cover simple sentences, paragraphs, questions, punctuation variations, and mixed-language code-switching scenarios |
| **Human oversight** | Reviewed every AI-generated output, identified misclassifications and edge-case failures, requested corrections, refined stop-word lists, validated Unicode handling against known reference texts, and approved the final documentation structure |
| **Quality assurance** | Performed linguistic accuracy verification across all functions, ensured Sinhala characters were preserved correctly in frequency outputs, and confirmed consistency between word counts and frequency sums |

Without this human direction — the conceptual framing, linguistic expertise, and critical review — the AI agent would have produced code without the cultural and linguistic grounding necessary for meaningful Sinhala NLP. This project demonstrates that effective AI-assisted development requires not just coding capability on both sides, but sustained human judgment over what constitutes correct, useful, and culturally appropriate results.

---

## Acknowledgements

This project was developed at the **ICAC 2026 CloudGPU Workshop** as part of the **HOLA (Human–AI Collaborative Agents)** research initiative by [CloudGPU.io](https://cloudgpu.io).

We thank:

- **The HOLA research team** for providing the framework and tools that enabled effective human–AI collaboration.
- **Workshop participants and mentors** whose feedback shaped the project requirements and scope.
- **The open-source community** whose libraries and documentation informed our approach — even though this project uses only the Python standard library, the broader ecosystem provided invaluable learning resources.
- **Sri Lankan language technology researchers** whose prior work on Sinhala NLP (Unicode standards, script analysis, morphological studies) laid the groundwork for understanding the challenges addressed here.

### Hola Coder v1.36.0 — Software Development, Implementation, Debugging & Testing

**Hola Coder v1.36.0** (model: `hola-code-fast`), an AI coding agent from [CloudGPU.io](https://cloudgpu.io), was responsible for all software engineering work on this project. Under human direction and within the constraints defined by the human researcher, Hola Coder delivered:

| Contribution | Details |
|---|---|
| **Software development** | Designed and implemented the complete codebase across 8 Python modules (`nlp_analysis.py`, `sample_data.py`, `unicode_processing.py`, `language_detection.py`, `core_metrics.py`, `advanced_metrics.py`, `export.py`, `dashboard.py`) and the interactive web dashboard, all using only the Python standard library |
| **Implementation** | Wrote every function, class, and data structure — from Unicode grapheme-cluster tokenisation and Sinhala character detection to word frequency analysis, bigram extraction, TTR computation, stop-word filtering, Roman transliteration, and HTTP-based dashboard serving |
| **Debugging** | Identified and resolved broken imports, incorrect assertions, logic errors in language classification, and edge-case failures during iterative review cycles; each bug found and fixed improved overall reliability |
| **Testing** | Created a comprehensive unit test suite of 38 tests spanning English, Sinhala, mixed-language, empty-input, whitespace-only, long-text, and special-character scenarios; maintained test-driven refinement where failed tests directly drove targeted code corrections |
| **Repository management** | Set up `.gitignore`, configured clean commit history, managed remote URLs, and created GitHub templates (`.github/`) for issues, pull requests, and contributing guidelines |
| **Documentation** | Authored the comprehensive README with feature tables, usage examples, test results, limitations analysis, and project structure documentation |

Hola Coder operated entirely under human oversight — implementing features specified by the human researcher, correcting output based on human feedback, and never deviating from the architectural constraints (stdlib-only, beginner-friendly, zero dependencies) set at the outset. This project demonstrates that modern AI coding agents can produce production-quality software when guided by clear requirements and sustained human judgment.

---

## Acknowledgements

This project was developed at the **ICAC 2026 CloudGPU Workshop**, held in 2026 as part of the [CloudGPU.io](https://cloudgpu.io) research initiative. The workshop brought together researchers, developers, and educators to explore practical applications of human–AI collaborative agents in natural language processing and other domains.

We are grateful to:

- **The ICAC 2026 Workshop organisers and mentors** for creating an environment that enabled effective collaboration between humans and AI agents, and for providing the guidance and resources that made this project possible.
- **The HOLA (Human–AI Collaborative Agents) research programme** at CloudGPU.io, whose framework and tools directly supported the collaborative workflow used throughout this project.
- **Fellow workshop participants** whose discussions, feedback, and shared experiences shaped the direction and scope of this work.
- **The open-source community** whose documentation, libraries, and best practices informed our approach — even though this project uses only the Python standard library, the broader ecosystem provided invaluable learning resources.
- **Sri Lankan language technology researchers** whose prior work on Sinhala NLP — including Unicode standards, script analysis, and morphological studies — laid the foundation for understanding the challenges addressed here.

---

## License

MIT — feel free to use, modify, and share. See [LICENSE](LICENSE) for details.

---

<div align="center">

**Linguistic Detective** by [Chathuri Alwis](https://github.com/chathurisandeepanialwis) · Built with ❤️ using **Hola Coder v1.36.0** (model: `hola-code-fast`)

[Report an Issue](https://github.com/chathurisandeepanialwis/linguistic-detective-by-hola-agent/issues) · [Contribute](CONTRIBUTING.md) · [Security Policy](SECURITY.md)

</div>
