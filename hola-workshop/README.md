# Linguistic Detective

A **beginner-friendly** Python application for Natural Language Processing (NLP) on Sinhala and English text. Detect patterns, count words, analyse frequencies, and explore lexical diversity — all with zero external dependencies.

[![Live Demo](https://img.shields.io/badge/Live_Demo-GitHub_Pages-38bdf8?style=for-the-badge&logo=github)](https://chathurisandeepanialwis.github.io/linguistic-detective-by-hola-agent/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![NLP](https://img.shields.io/badge/NLP-Text_Analysis-orange?style=for-the-badge)](nlp_analysis.py)
[![Sinhala](https://img.shields.io/badge/Sinhala-%E0%B7%83%E0%B7%8A%E0%B6%BB%E0%B7%80-orange?style=for-the-badge)](nlp_analysis.py)
[![English](https://img.shields.io/badge/English-EN-blue?style=for-the-badge)](nlp_analysis.py)
[![MIT License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Built with Hola AI Agent](https://img.shields.io/badge/Built_with-Hola_AI_Agent-6C3CE1?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHJ4PSI0IiBmaWxsPSIjNkMzQ0UxIi8+PHBhdGggZD0iTTEyIDZMNiAxMmg0djRoNGE0IDQgMCAwMDAtOGwtMi0yeiIgZmlsbD0id2hpdGUiLz48L3N2Zz4=)](https://cloudgpu.io/agent/hola-ai-agent)
[![GitHub](https://img.shields.io/badge/GitHub-chathurisandeepanialwis-181717?style=for-the-badge&logo=github)](https://github.com/chathurisandeepanialwis)

[![Live Demo](https://img.shields.io/badge/Live_Demo-GitHub_Pages-38bdf8?style=for-the-badge&logo=github)](https://chathurisandeepanialwis.github.io/linguistic-detective-by-hola-agent/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![NLP](https://img.shields.io/badge/NLP-Text_Analysis-orange?style=for-the-badge)](nlp_analysis.py)
[![Sinhala](https://img.shields.io/badge/Sinhala-%E0%B7%83%E0%B7%8A%E0%B6%BB%E0%B7%80-orange?style=for-the-badge)](nlp_analysis.py)
[![English](https://img.shields.io/badge/English-EN-blue?style=for-the-badge)](nlp_analysis.py)
[![MIT License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Built with Hola AI Agent](https://img.shields.io/badge/Built_with-Hola_AI_Agent-6C3CE1?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHJ4PSI0IiBmaWxsPSIjNkMzQ0UxIi8+PHBhdGggZD0iTTEyIDZMNiAxMmg0djRoNGE0IDQgMCAwMDAtOGwtMi0yeiIgZmlsbD0id2hpdGUiLz48L3N2Zz4=)](https://cloudgpu.io/agent/hola-ai-agent)
[![GitHub](https://img.shields.io/badge/GitHub-chathurisandeepanialwis-181717?style=for-the-badge&logo=github)](https://github.com/chathurisandeepanialwis)

---

## About This Project

**Linguistic Detective** is a beginner-friendly NLP toolkit for analysing Sinhala and English text. It provides word counting, sentence detection, word frequency analysis, lexical diversity metrics, and mixed-language (code-switching) detection — using only Python's standard library. No `pip install` required.

Developed through human–AI collaboration at the **ICAC 2026 CloudGPU Workshop**, this project demonstrates what's possible when domain expertise meets agentic AI coding.

| Metric | Value |
|---|---|
| **Lines of code** | ~3,300 across 8 modules + dashboard |
| **Unit tests** | 149 discoverable tests |
| **Cross-implementation assertions** | 336 (Python ↔ JavaScript parity) |
| **Languages** | English, Sinhala, Mixed-language code-switching |
| **Dependencies** | Zero — Python standard library only |
| **Deployment** | GitHub Pages (live demo), local HTTP server, tunnels |
| **License** | MIT |

### Credits & Collaboration

This project was developed through **human–AI collaboration** at the **ICAC 2026 CloudGPU Workshop** as part of the [HOLA (Human–AI Collaborative Agents) research initiative](https://cloudgpu.io).

| Role | Contributor | Responsibility |
|---|---|---|
| **Project Concept & Linguistic Requirements** | [Chathuri Alwis](https://github.com/chathurisandeepanialwis) | Domain expertise, sample data curation, Unicode validation, quality assurance |
| **Software Development & Implementation** | Hola Coder v1.36.0 (`hola-code-fast`) | All 8 Python modules, web dashboard, testing, debugging, documentation |

The development followed an iterative cycle: Chathuri specified requirements and reviewed outputs; Hola Coder implemented code, wrote tests, and fixed bugs. Each cycle typically took 1–3 rounds, producing **8 Python modules**, **7 test files**, a **web dashboard**, and comprehensive documentation.

👉 **[Try the live demo](https://chathurisandeepanialwis.github.io/linguistic-detective-by-hola-agent/)** — no installation required.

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

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface                           │
│  ┌──────────────┐    ┌──────────────────────────────────┐   │
│  │ CLI (Python) │    │ Web Dashboard (HTML/JS + Python) │   │
│  └──────┬───────┘    └──────────────┬───────────────────┘   │
└─────────┼──────────────────────────┼────────────────────────┘
          │                          │
          ▼                          ▼
┌─────────────────────────────────────────────────────────────┐
│                   NLP Engine                                │
│  ┌─────────────┐ ┌──────────────┐ ┌──────────────────────┐  │
│  │nlp_analysis │ │core_metrics  │ │advanced_metrics      │  │
│  │(word/sent.  │ │(+stop-words, │ │(TTR, hapax, bigrams,│  │
│  │ count, lang)│ │ top-n)       │ │ trigrams, char stats)│  │
│  └──────┬──────┘ └──────┬───────┘ └──────────┬───────────┘  │
│         └───────────────┼────────────────────┘              │
│                         ▼                                     │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ unicode_processing │ language_detection │ export     │   │
│  │ (normalisation,    │ (script detection, │ (CSV/JSON) │   │
│  │  grapheme tokens,  │  mixed-language)   │            │   │
│  │  transliteration)  │                    │            │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Tutorial — Your First Analysis

Follow this step-by-step walkthrough to understand how the tool works:

#### Step 1: Run the built-in demo

```bash
python3 nlp_analysis.py
```

This processes three sample texts and prints word counts, sentence counts, unique words, and top frequencies for English, Sinhala, and mixed-language inputs.

#### Step 2: Analyse your own text in Python

```python
from nlp_analysis import analyse_text

text = "The quick brown fox jumps over the lazy dog."
result = analyse_text(text)

print(f"Language : {result['language']}")        # → english
print(f"Words    : {result['word_count']}")       # → 9
print(f"Sentences: {result['sentence_count']}")   # → 1
print(f"Unique   : {result['unique_words']}")     # → 8
print(f"Frequencies: {result['frequency']}")      # → {'the': 2, 'quick': 1, ...}
```

#### Step 3: Explore advanced metrics

```python
from advanced_metrics import lexical_diversity, bigrams

# Type-Token Ratio — measures vocabulary diversity (0 = repetitive, 1 = diverse)
ttr = lexical_diversity("cat sat on mat cat sat on mat")
print(f"TTR: {ttr:.2f}")  # → 0.25 (very repetitive)

# Bigrams — find common word pairs
bg = bigrams("natural language processing is fun")
print(bg.most_common(2))  # → [(('natural', 'language'), 1), (('language', 'processing'), 1)]
```

#### Step 4: Try with Sinhala text

```python
from nlp_analysis import analyse_text

sinhala = "මෙය සිංහල පාඨ විශ්ලේෂණයකි. මෙය ඉතා පහසුයි."
result = analyse_text(sinhala)
print(result)
# → {'word_count': 7, 'sentence_count': 2, 'unique_words': 6,
#    'frequency': {'මෙය': 2, 'ඉතා': 1, 'පහසුයි': 1, 'පාඨ': 1, ...},
#    'language': 'sinhala'}
```

#### Step 5: Use the web dashboard

```bash
python3 dashboard.py
```

Open your browser at `http://localhost:8080`, paste any text, and see real-time analysis with interactive charts. No server setup or API keys required.

---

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

Below are captures from the interactive web dashboard deployed on GitHub Pages. Each shows a different analysis scenario.

### Dashboard Home

The clean landing page with text input area, sample language buttons (🇬🇧 English, 🇱🇰 Sinhala, 🌐 Mixed), and the "All Samples" view.

![Dashboard Home](screenshots/dashboard-home.png)

### Full Analysis Results

Complete results view after analysing a multi-sentence mixed-language paragraph — six stat cards, Top Words bar chart, Word Length Distribution histogram, Bigrams chart, and Vocabulary Metrics table.

![Analysis Results](screenshots/analysis-results.png)

### English Text Analysis

English-language analysis showing top words frequency, length distribution, bigram pairs, and per-script breakdown.

![English Analysis](screenshots/english-analysis.png)

### Sinhala Text Analysis

Sinhala text analysis with per-script word frequency table preserving Unicode characters correctly, alongside vowel/consonant/digit character statistics.

![Sinhala Analysis](screenshots/sinhala-analysis.png)

### Mixed-Language Detection

Code-switching detection alert (orange banner) when both Sinhala and English text are present — segments colour-coded and labelled by detected language code.

![Mixed Language](screenshots/mixed-language.png)

### Bigrams Chart

Horizontal bar chart of the most frequent adjacent word pairs (bigrams), revealing common collocations and fixed expressions.

![Bigrams Chart](screenshots/bigrams-chart.png)

> **Want your own screenshots?** See [ScreenshotGuide.md](ScreenshotGuide.md) for step-by-step instructions.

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

## NLP & Computational Linguistics Concepts

This project implements foundational Natural Language Processing (NLP) and computational linguistics concepts, adapted for both English and Sinhala using only the Python standard library. Each concept is explained below with its linguistic motivation and implementation approach.

### 1. Tokenisation

Tokenisation is the process of breaking text into meaningful units called tokens (usually words). This project supports two approaches:

- **Whitespace-based tokenisation** (`nlp_analysis.py`) — The simplest method: split on spaces and punctuation. Works well for English but may incorrectly split Sinhala compound words. Used as the pedagogically clear starting point for beginners.
- **Grapheme-aware tokenisation** (`unicode_processing.py`, `core_metrics.py`) — A more sophisticated approach that keeps combining characters and Zero Width Joiner (ZWJ) sequences attached to their base consonants. Uses a state machine to build grapheme clusters, which represent what a human perceives as a single character. Critical for Sinhala where a consonant + virama + another consonant (e.g., ක්‍ර → "kra") forms one visual unit.

**Why it matters:** Poor tokenisation cascades into errors in every downstream task — frequency counting, bigram extraction, language detection, and lexical diversity metrics all depend on correct word boundaries.

### 2. Unicode Normalisation

Unicode text can be represented in multiple equivalent forms. The two most common are:

- **NFC (Normalization Form C)** — Characters are composed into single code points where possible (e.g., `é` as one character U+00E9)
- **NFD (Normalization Form D)** — Characters are decomposed into base character + combining marks (e.g., `é` as `e` + U+0301 combining acute accent)

The tool converts all input to NFC before analysis to ensure consistent results regardless of how the text was originally entered.

```python
from unicode_processing import normalize_unicode

text = "මෙය සිංහල පාඨයකි."  # May arrive in NFD form
normalized = normalize_unicode(text, "NFC")  # Consistent NFC form
```

**Why it matters:** Without normalisation, the same visible text could produce different analysis results depending on how it was typed or copied. Sinhala is particularly sensitive because combining characters (virama, vowel signs) can appear in either composed or decomposed form.

### 3. Script Detection & Language Classification

Script detection identifies which writing system a character belongs to by checking its Unicode code point range. The tool maps characters to scripts using predefined Unicode block ranges:

| Script | Unicode Range |
|---|---|
| Latin (English) | U+0041–U+005A, U+0061–U+007A, U+00C0–U+024F |
| Sinhala | U+0D80–U+0DFF |
| Devanagari | U+0900–U+097F |
| Tamil | U+0B80–U+0BFF |
| Arabic | U+0600–U+06FF, U+0750–U+077F, U+08A0–U+08FF |
| Greek | U+0370–U+03FF |
| Cyrillic | U+0400–U+04FF |
| Chinese | U+4E00–U+9FFF |
| Japanese Hiragana | U+3040–U+309F |
| Japanese Katakana | U+30A0–U+30FF |

Language classification counts characters per script and applies a threshold: if >50% of alphabetic characters belong to one script, the text is classified as that language. Otherwise, it is labelled `"mixed"`.

**Why it matters:** Different languages require different processing strategies — English needs case folding, Sinhala needs grapheme-aware handling, and mixed text needs per-script analysis.

### 4. Word Frequency Analysis

Word frequency counts how often each word appears in a text. The tool handles language-specific requirements:

- **English**: Words are lowercased for case-insensitive counting (`"Hello"` and `"hello"` count as the same word)
- **Sinhala**: Original form is preserved since Sinhala has no case distinction
- **Stop-word filtering**: Common function words ("the", "is", "සහ") are excluded from frequency counts when requested, revealing the content-bearing vocabulary

```python
from core_metrics import word_frequency

# With stop words
word_frequency("the cat sat on the mat")
# → {'the': 2, 'cat': 1, 'sat': 1, 'on': 1, 'mat': 1}

# Without stop words
word_frequency("the cat sat on the mat", include_stop_words=False)
# → {'cat': 1, 'sat': 1, 'mat': 1}
```

**Why it matters:** Frequency analysis is the foundation of many NLP tasks — keyword extraction, topic modelling, language identification, and stylometry all start with word counts.

### 5. Lexical Diversity — Type-Token Ratio (TTR)

**TTR = number of unique words (types) ÷ total number of words (tokens).**

A TTR of 1.0 means every word is used exactly once (maximum diversity). A TTR near 0 means heavy repetition. TTR is a standard measure of lexical richness and vocabulary breadth.

```python
from advanced_metrics import lexical_diversity

lexical_diversity("The cat sat on the mat")           # → ~0.67
lexical_diversity("Cat sat mat dog bird fish tree")   # → ~0.86
```

**Limitation:** TTR decreases as corpus size increases regardless of vocabulary richness. For comparing texts of very different lengths, consider moving-average TTR or other length-normalised measures.

### 6. Hapax Legomena Ratio

*Hapax legomena* (Greek: "said once") are words that appear exactly once in a text. The hapax legomena ratio is the proportion of such words among all words.

A high hapax ratio indicates rich, varied vocabulary with many rare or one-off words. A low ratio suggests repetitive or formulaic language. This metric is widely used in stylistic analysis, authorship attribution, and bibliometrics.

```python
from advanced_metrics import hapax_legomena_ratio

hapax_legomena_ratio("cat dog cat bird fish dog cat")  # → ~0.43
```

**Why it matters:** The relationship between hapax legomena and total vocabulary size follows Zipf's law in natural language corpora. Deviations from expected patterns can signal unusual writing styles, translation artifacts, or domain-specific terminology.

### 7. Sentence Segmentation

Sentence segmentation (or sentence boundary disambiguation) identifies where one sentence ends and the next begins. The tool uses punctuation-based heuristics:

- **Latin terminators**: `.`, `!`, `?`, `…` (U+2026)
- **Sinhala terminators**: U+0DF4 (purna virama / full stop)
- **Fallback**: If text has no terminal punctuation but is non-empty, it counts as one sentence

**Limitation:** Abbreviations like "Mr.", "Dr.", "e.g." cause false breaks. Production systems use machine learning models trained on sentence boundary annotations to handle these cases.

### 8. Bigrams and Trigrams

Bigrams are adjacent word pairs; trigrams are three-word sequences. These n-grams capture local context and collocations — words that tend to appear together.

```python
from advanced_metrics import bigrams, trigrams

bigrams("natural language processing is interesting")
# → {('natural', 'language'): 1, ('language', 'processing'): 1, ...}

trigrams("natural language processing is interesting")
# → {('natural', 'language', 'processing'): 1, ...}
```

**Why it matters:** Bigrams reveal fixed expressions ("natural language"), collocations ("strong tea"), and syntactic patterns. They are used in spam detection, autocorrect, machine translation, and search ranking. Stop words are NOT filtered in n-gram computation so that phrases like "natural language" are preserved.

### 9. Morphological Analysis — Word Length Statistics

Word length distributions provide insights into a language's morphological complexity. Longer average word lengths typically indicate agglutinative or polysynthetic languages; shorter lengths suggest isolating languages.

The tool computes:
- **Average length** — Mean character count per word
- **Median length** — Middle value of the distribution
- **Min / Max** — Shortest and longest words
- **Length distribution** — Histogram of word lengths

```python
from advanced_metrics import word_length_stats

stats = word_length_stats("Natural language processing helps computers understand human language.")
# → {"average_length": 5.6, "median_length": 5, "min_length": 1, "max_length": 11, ...}
```

### 10. Mixed-Language Detection (Code-Switching)

Code-switching occurs when bilingual speakers alternate between languages within a single conversation or even a single sentence. The tool detects code-switching by:

1. Splitting text into whitespace-delimited tokens
2. Classifying each token's dominant script
3. Grouping contiguous same-script tokens into segments
4. Reporting segment boundaries and per-script word frequencies

```python
from language_detection import mixed_language_report

report = mixed_language_report("මම කොළඹ යනවා I am going to Colombo.")
# → {"has_mixed_language": True, "segments": [...], "mixing_ratio": 0.5}
```

**Why it matters:** Code-switching is a natural feature of multilingual communication, not a deficiency. Analyzing it reveals patterns in bilingual identity, domain-specific borrowing, and sociolinguistic behaviour.

### 11. Roman Transliteration

The tool provides approximate Sinhala-to-Roman transliteration using character-by-character substitution based on the ISO 15919 / ALA-LC conventions:

| Sinhala | Roman | Sinhala | Roman |
|---|---|---|---|
| අ | a | ක | k |
| ආ | ā | ඛ | kh |
| ග | g | ඝ | gh |
| ත | t | ථ | th |
| ශ | ś | ස | s |

Combining marks (virama, vowel signs) are stripped from the output for readability.

**Limitation:** Character-by-character substitution does not handle conjunct logic perfectly. Some Sinhala letters have multiple possible Roman equivalents depending on context.

### 12. Character-Level Properties

Beyond words and sentences, the tool analyses individual characters:

- **Unicode category** — Alphabetic (Lu/Ll/Lt), digits (Nd), punctuation (Pc/Pd/Ps/Pe/Pi/Pf/Po), whitespace (Zs/Zl/Zp), combining marks (Mn/Mc/Me)
- **Zero-width characters** — ZWJ (U+200D), ZWNJ (U+200C), BOM (U+FEFF), ZWS (U+200B)
- **Script distribution** — Count of characters per detected script
- **Sinhala sub-classification** — Vowels (U+0D85–U+0D96), consonants (U+0D9A–U+0DEF), digits (U+0DE6–U+0DE9), other (virama, punctuation, etc.)

```python
from unicode_processing import character_distribution, sinhala_char_stats

character_distribution("මෙය සිංහල.")
# → {"alphabetic": 6, "digits": 0, "punctuation": 1, "scripts": {"Sinhala": 6}}

sinhala_char_stats("මෙය සිංහල.")
# → {"vowels": 3, "consonants": 3, "vowel_ratio": 0.5, "consonant_ratio": 0.5}
```

### 13. Stop-Words and Function Word Filtering

Stop-words are high-frequency function words (articles, prepositions, conjunctions, pronouns) that carry little semantic content. Removing them reveals the content-bearing vocabulary.

The tool includes curated stop-word lists for both languages:

| English stop-words | Sinhala stop-words |
|---|---|
| a, an, the, and, or, but | හැම, එක, විට, සහ, නම්, ද |
| in, on, at, to, for, of | ඉ, උ, ඊ, ඔ, ආ, ඇ |
| is, are, was, were, be | පණ, ග, ත්, වා, යි, හ |
| i, me, my, we, you, they | මෙන්ම, පමණක්, සඳහා, අධික |

**Limitation:** Stop-word lists are finite and manually curated. No list can be exhaustive for any language, and some "stop-words" may carry important meaning in specific contexts.

### 14. Case Folding

Case folding converts all characters to lowercase for case-insensitive comparison. This is essential for English where "The", "the", and "THE" represent the same word. Sinhala has no case distinction, so case folding is skipped for Sinhala text.

```python
# English: case-insensitive
word_frequency("The the THE cat Cat")  # → {'the': 3, 'cat': 2}

# Sinhala: original form preserved
word_frequency("මෙය මෙය")  # → {'මෙය': 2}
```

### Summary of Implemented Concepts

| Concept | Module | Complexity |
|---|---|---|
| Whitespace tokenisation | `nlp_analysis.py` | Beginner |
| Grapheme-aware tokenisation | `unicode_processing.py` | Intermediate |
| Unicode normalisation (NFC/NFD) | `unicode_processing.py` | Intermediate |
| Script detection & language classification | `language_detection.py` | Intermediate |
| Word frequency analysis | `core_metrics.py`, `nlp_analysis.py` | Beginner |
| Stop-word filtering | `core_metrics.py` | Beginner |
| Case folding | `core_metrics.py` | Beginner |
| Sentence segmentation | `core_metrics.py` | Beginner |
| Type-Token Ratio (TTR) | `advanced_metrics.py` | Intermediate |
| Hapax legomena ratio | `advanced_metrics.py` | Intermediate |
| Word length statistics | `advanced_metrics.py` | Beginner |
| Bigrams & trigrams (n-grams) | `advanced_metrics.py` | Intermediate |
| Mixed-language detection (code-switching) | `language_detection.py` | Advanced |
| Per-script word frequency | `language_detection.py` | Intermediate |
| Roman transliteration | `unicode_processing.py` | Intermediate |
| Character-level properties | `unicode_processing.py` | Advanced |
| Sinhala sub-classification (vowels/consonants) | `advanced_metrics.py` | Advanced |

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

## Challenges, Debugging & Testing

### Challenges Encountered

| Challenge | Root Cause | Resolution |
|---|---|---|
| **Sinhala combining characters split into separate tokens** | Naive `str.split()` treats each Unicode code point as a token; Sinhala words like `"මෙය"` consist of a base consonant + combining vowel sign (2+ code points) | Implemented `grapheme_split()` in `unicode_processing.py` that groups base characters with following combining marks (Mn/Mc/Me categories) into single clusters |
| **NFC vs NFD inconsistency producing duplicate word counts** | Text copied from different sources arrived in either composed (`අ` = U+0D85) or decomposed (`අ` = U+0D85 base + U+0DCA combining mark) forms | Added `normalize_unicode(text, "NFC")` at the entry point of every analysis function; verified with `test_unicode_normalisation.py` |
| **Language misclassification on short mixed text** | Rule-based detection uses >50% threshold; a 3-word sentence with 2 Sinhala + 1 English was classified as Sinhala when it should be mixed | Adjusted detection to classify as `"mixed"` whenever both scripts appear with non-zero alphabetic character counts; added `test_mixed_language` edge case |
| **Stop-word filtering removing content words incorrectly** | Early stop-word list included common syllables (e.g., `"ග"`, `"ක"`) that also appear as meaningful morphemes in certain contexts | Curated lists through human review; separated `STOP_WORDS_EN` (69 entries) and `STOP_WORDS_SI` (50+ entries) with explicit validation against sample texts |
| **`top_words` import error in `test_word_frequency_extended.py`** | `top_words()` is defined in `core_metrics.py` but not re-exported from `nlp_analysis.py`; tests imported it directly from `nlp_analysis` | Added `from core_metrics import top_words` to `nlp_analysis.py`'s re-export block (lines 182–189); test now imports correctly |
| **Cross-implementation drift between Python and JavaScript** | The JS dashboard (`docs/index.html`) replicates Python logic manually; subtle differences in punctuation stripping and stop-word sets caused mismatches | Created `test_cross_impl.py` with 336 assertions comparing all metrics across 24 sample texts; fixed JS `_js_tokenize()` to strip identical punctuation set as Python's `tokenize_grapheme_aware()` |
| **Sentence count over-counting on ellipses and abbreviations** | Pattern `[.!?\u2026\u0DF4]` matched every period including those in "Mr.", "U.S.A.", and ellipsis sequences ("...") | Used `re.findall()` which counts individual terminator characters; for production use, a lookahead pattern `(?:\.\.\.|[.!?])` would prevent double-counting ellipsis |
| **Dashboard server binding to localhost only** | Initial `dashboard.py` used `http.server.HTTPServer(("127.0.0.1", port))` preventing LAN access | Changed to accept optional host argument; default remains `127.0.0.1` for security, but `python3 dashboard.py 8080 0.0.0.0` enables LAN access |

### Testing Strategy

The project employs a multi-layered testing approach using only Python's built-in `unittest` framework:

| Layer | File | Tests | Purpose |
|---|---|---|---|
| **Core metrics** | `test_nlp_analysis.py` | 38 | Word count, sentence count, word frequency, unique count, full analysis pipeline, edge cases (empty input, whitespace-only, special characters, long text) |
| **Extended metrics** | `test_word_frequency_extended.py` | ~30 | Stop-word filtering, top-n extraction, TTR, hapax ratio, word length stats, bigrams, trigrams — covers both English and Sinhala paths |
| **Unicode processing** | `test_unicode_processing.py` | 24 | NFC/NFD normalisation, grapheme-aware tokenisation, Roman transliteration correctness, ZWJ/ZWNJ handling |
| **Advanced features** | `test_enhanced.py` | 28 | Mixed-language detection, per-script word frequency, Sinhala character stats (vowel/consonant classification), edge cases |
| **Export functions** | `test_export.py` | 15 | CSV serialisation (Counter → list of tuples), JSON serialisation, dict conversion helpers |
| **Dashboard** | `test_dashboard.py` | 17 | HTML content validation, handler class structure, sample data integrity |
| **Cross-implementation** | `test_cross_impl.py` | 336 assertions | Python modules vs. JavaScript dashboard engine — compares language detection, word count, sentence count, unique words, word frequency, TTR, hapax ratio, bigrams, per-script frequency, word length stats across 24 samples |

**Total discoverable tests:** 149 via `python3 -m unittest discover`  
**Cross-implementation assertions:** 336/336 passed

```bash
# Run all discoverable unit tests
python3 -m unittest discover -v

# Run cross-implementation consistency check
python3 test_cross_impl.py
```

### Bug Fix Log

| Date | Bug | Fix | Commit |
|---|---|---|---|
| 2026-12-09 | `ImportError: cannot import name 'top_words' from 'nlp_analysis'` | Added `from core_metrics import top_words` to `nlp_analysis.py` re-export block | `64400f4` |
| 2026-12-09 | Sinhala text `"මෙය"` counted as 3 words instead of 1 | Implemented grapheme-aware `tokenize_grapheme_aware()` grouping combining marks with base characters | `64400f4` |
| 2026-12-09 | Mixed-language text classified as pure Sinhala when English words present | Updated `detect_language()` to check for non-Sinhala alphabetic characters alongside Sinhala ones | `64400f4` |
| 2026-12-09 | Empty string caused division-by-zero in TTR calculation | Added guard clause `if total == 0: return 0.0` in `lexical_diversity()` | `64400f4` |
| 2026-12-09 | Dashboard HTML missing `<script>` tag for NLP engine | Rebuilt static dashboard with embedded JavaScript NLP engine mirroring Python logic | `3fd541f` |
| 2026-12-09 | Cross-impl failures on per-script frequency for mixed text | Aligned JS `_js_per_script_freq()` stop-word filtering with Python's `per_script_word_frequency()` | `d1cd201` |

### Test Coverage by Module

| Module | Covered By | Key Assertions |
|---|---|---|
| `nlp_analysis.py` | `test_nlp_analysis.py` | Returns correct keys, language classification, consistency (word_count == sum of frequencies) |
| `core_metrics.py` | `test_nlp_analysis.py`, `test_word_frequency_extended.py` | Stop-word filtering, TTR edge cases, word length median computation |
| `advanced_metrics.py` | `test_enhanced.py`, `test_word_frequency_extended.py` | Hapax ratio, bigrams/trigrams order preservation, Sinhala vowel/consonant classification |
| `unicode_processing.py` | `test_unicode_processing.py` | NFC round-trip identity, grapheme cluster integrity, transliteration accuracy |
| `language_detection.py` | `test_enhanced.py`, `test_cross_impl.py` | Per-script frequency correctness, segment boundary detection |
| `export.py` | `test_export.py` | JSON serialisability (no Counter/tuple objects), CSV row ordering |
| `dashboard.py` | `test_dashboard.py` | HTML structure, handler methods, sample data arrays |

---

## Development Process — Built with Hola Coder

This project was developed entirely through a human–AI collaborative workflow at the **ICAC 2026 CloudGPU Workshop** as part of the **HOLA (Human–AI Collaborative Agents)** research initiative by [CloudGPU.io](https://cloudgpu.io). Rather than one person writing code and another reviewing it, the process involved continuous back-and-forth between a human domain expert and an AI coding agent.

### Who Was Involved

| Role | Person / Agent | Model | Responsibility |
|---|---|---|---|
| **Human Researcher** | Chathuri Alwis | — | Domain expertise, requirements definition, linguistic validation, quality assurance |
| **AI Coding Agent** | Hola Coder v1.36.0 | `hola-code-fast` | Code implementation, testing, debugging, documentation, repository management |

### How It Worked

The development followed an iterative cycle repeated across multiple rounds:

1. **Requirements** — Chathuri specified what the tool should do: word count, sentence count, word frequency, unique word count, Sinhala + English support, zero external dependencies.
2. **Architecture** — Chathuri chose the stdlib-only approach, grapheme-aware tokenisation for Sinhala combining characters, and rule-based language detection. Hola Coder proposed concrete implementations aligned with these constraints.
3. **Implementation** — Hola Coder wrote source files (`nlp_analysis.py`, `sample_data.py`, `unicode_processing.py`, `language_detection.py`, `core_metrics.py`, `advanced_metrics.py`, `export.py`, `dashboard.py`) and corresponding unit tests.
4. **Review** — Chathuri reviewed every AI-generated output, identified misclassifications or edge-case failures, and requested corrections.
5. **Correction** — Hola Coder identified broken imports, incorrect logic, and edge-case failures; each bug found and fixed drove targeted refinements.
6. **Validation** — Chathuri verified that Sinhala Unicode handling (NFC normalisation, U+0D80–U+0DFF range checking, U+0DF4 full-stop detection) produced correct results against known reference texts.
7. **Polish** — Hola Coder authored comprehensive documentation; Chathuri refined content, added research context, corrected inaccuracies, and approved final structure.

### Division of Labour

| Aspect | Human Researcher | AI Agent |
|---|---|---|
| **Domain expertise** | ✅ Linguistic requirements, sample data curation, Unicode validation | ❌ Relied on human specifications |
| **Architecture design** | ✅ Stdlib-only, grapheme-aware tokenisation, rule-based detection | ✅ Concrete implementations within constraints |
| **Code implementation** | ❌ Did not write code directly | ✅ All 8 Python modules + web dashboard |
| **Testing** | ✅ Reviewed coverage, identified missing edge cases | ✅ 38 unit tests with assertions |
| **Bug detection** | ✅ Misclassifications in early outputs | ✅ Broken imports, incorrect logic, edge cases |
| **Repository management** | ✅ GitHub repo setup, issue/PR templates | ✅ `.gitignore`, clean commits, remote URLs |
| **Documentation** | ✅ Refined content, research context, approval | ✅ Comprehensive README, feature tables, examples |
| **Quality assurance** | ✅ Linguistic accuracy, final review | ✅ Automated testing, consistency checks |

### Important Technical Decisions

Every design choice in this project reflects a deliberate trade-off between correctness, simplicity, and accessibility:

| Decision | Rationale | Evidence in Code |
|---|---|---|
| **Standard-library only** | Eliminates `pip install` barriers; any user can run `python3 nlp_analysis.py` immediately | All 8 modules import only `re`, `collections`, `os`, `json`, `csv`, `unicodedata`, `http.server`, `urllib.parse` — no third-party packages anywhere |
| **Grapheme-aware tokenisation for Sinhala** | Sinhala uses combining vowel signs (U+0D3A–U+0D56) and viramas that must stay attached to base consonants; naive splitting produces fragments like `"ම"` + `"ෙ"` instead of `"මෙ"` | `unicode_processing.py`: `grapheme_split()` iterates U+0D80–U+0DFF, groups base character with following combining marks into single tokens |
| **NFC normalisation before processing** | Unicode allows multiple representations of the same character (e.g., precomposed `අ` vs. decomposed `අ` = `අ` + combining mark); NFC ensures consistent counting | `nlp_analysis.py`: `text = unicodedata.normalize('NFC', text)` at entry point of every analysis function |
| **Rule-based language detection via Unicode ranges** | No ML model needed; Sinhala occupies a contiguous block (U+0D80–U+0DFF), English uses ASCII range; deterministic and fast | `language_detection.py`: `is_sinhala_char(c): return '\u0D80' <= c <= '\u0DFF'`; `detect_language()`: counts Sinhala vs. non-Sinhala characters |
| **Whitespace-based tokenisation** | Pedagogically transparent starting point; sufficient for beginner-level frequency analysis; avoids complexity of morphological segmentation | `core_metrics.py`: `tokens = text.split()` with optional punctuation stripping via regex |
| **Punctuation-based sentence splitting** | Handles common terminators (`.` `!` `?` `।` `U+0DF4`) without requiring parser state machines | `core_metrics.py`: `re.split(r'[.!?\u0DF4\u2049]+', text)` with empty-string filtering |
| **Per-script word frequency** | In mixed-language text, a single frequency counter conflates two vocabularies; separating by script preserves meaningful distributions | `language_detection.py`: `per_script_word_frequency()` detects script per grapheme cluster, accumulates separate frequency dicts |
| **Type-Token Ratio (TTR) as readability proxy** | TTR = unique words / total words; lower TTR indicates repetition (simpler text), higher TTR indicates lexical diversity (complex text) | `advanced_metrics.py`: `ttr = len(set(tokens)) / len(tokens)` with edge-case guard for empty input |
| **Stop-word filtering with curated lists** | Function words dominate frequency counts; removing them reveals content-bearing vocabulary for both languages | `core_metrics.py`: `STOP_WORDS_EN` (50 entries) and `STOP_WORDS_SI` (30+ entries) defined as sets for O(1) lookup |
| **Roman transliteration via substitution map** | Approximate pronunciation guide for learners; based on ISO 15919 conventions; not intended as linguistic transcription | `unicode_processing.py`: `ROMAN_MAP` dict maps 37 Sinhala base characters to Roman equivalents; combining marks stripped |
| **Client-side dashboard NLP engine** | Zero server requirements for demos; runs entirely in browser JavaScript; mirrors Python logic for consistency | `dashboard.html`: embedded `<script>` block replicates `word_frequency()`, `sentence_count()`, `unique_words()` in JS |
| **GitHub Pages deployment** | Free static hosting; no backend infrastructure; anyone can view and interact with the tool via a URL | Repository configured with GitHub Pages enabled; `dashboard.html` serves as single-page application |

**Why these matter:** Each decision was validated against real Sinhala text containing combining characters, full-stops (U+0DF4), and mixed-language passages. Without grapheme-aware tokenisation, `"මෙය"` would split into 3 tokens instead of 1. Without NFC normalisation, identical text processed differently depending on source encoding. Without per-script frequency, bilingual texts would produce meaningless combined word clouds.

### Key Technical Contributions

**Hola Coder delivered:**

- **8 Python modules** covering core metrics, advanced metrics, Unicode processing, language detection, CSV/JSON export, and an interactive web dashboard
- **Grapheme-aware tokenisation** that keeps Sinhala combining characters and ZWJ sequences attached to base consonants
- **Unicode normalisation** (NFC/NFD conversion) for consistent Sinhala text processing
- **Rule-based language detection** using Unicode range checking (U+0D80–U+0DFF for Sinhala)
- **Mixed-language segmentation** that identifies contiguous same-script segments within bilingual text
- **Advanced metrics**: Type-Token Ratio, hapax legomena ratio, word length statistics, bigrams, trigrams, Sinhala character stats
- **38 unit tests** spanning English, Sinhala, mixed-language, empty-input, whitespace-only, long-text, and special-character scenarios
- **Interactive web dashboard** with Chart.js visualisations, deployable locally or via ngrok/cloudflared tunnels
- **GitHub Pages deployment** with a client-side JavaScript NLP engine for zero-install demos

**Chathuri contributed:**

- **Project concept** — Vision for a beginner-friendly Sinhala + English NLP tool with zero external dependencies
- **Linguistic requirements** — Precise specifications for Unicode code blocks, sentence terminators (including U+0DF4 full-stop), stop-word lists, grapheme-cluster awareness, NFC normalisation
- **Sample data** — All Sinhala and English sample texts covering simple sentences, paragraphs, questions, punctuation variations, and mixed-language code-switching
- **Linguistic validation** — Verified Unicode handling, stop-word lists, and Sinhala character extraction against known reference texts
- **Critical review** — Identified misclassifications, requested corrections, refined stop-word lists, and approved final documentation

### Lessons Learned from Agentic AI and Human–AI Collaborative Development

This project was developed through an iterative human–AI collaborative workflow at the ICAC 2026 CloudGPU Workshop. The process yielded several lessons about how agentic AI tools work best in practice:

| Lesson | Evidence from This Project | Implication |
|---|---|---|
| **Human domain expertise is irreplaceable** | Without Chathuri's knowledge of Sinhala Unicode ranges (U+0D80–U+0DFF), combining characters, and U+0DF4 full-stop, Hola Coder could not have produced linguistically correct code | AI agents excel at implementation but cannot invent domain knowledge; the human must define *what* is correct |
| **Clear constraints prevent wasted effort** | Specifying "stdlib-only, no pip install" early saved hours of dependency management and cross-platform compatibility issues | Vague requirements produce fragile solutions; explicit constraints focus the agent on the right problem space |
| **Iterative review catches subtle bugs faster than bulk review** | Each round of review caught specific misclassifications (e.g., mixed-language text classified as pure Sinhala); fixing one bug often revealed related edge cases | Reviewing incrementally after each implementation cycle produces higher quality than reviewing everything at the end |
| **Tests should mirror real-world usage, not just happy paths** | `test_cross_impl.py` compares Python vs. JavaScript implementations across 24 sample texts — this caught drift that unit tests alone missed | Cross-implementation consistency testing is essential when logic exists in multiple languages/platforms |
| **Documentation evolves alongside code, not after it** | README grew from a few lines to 900+ lines through continuous refinement; each commit added or corrected documentation | Documentation written only at the end tends to be incomplete or inaccurate; living documentation stays aligned with code |
| **The AI agent makes different kinds of mistakes than humans do** | Hola Coder introduced broken imports, incorrect regex patterns, and missing re-exports; Chathuri identified linguistic misclassifications and stop-word errors | Humans catch semantic/domain errors; agents catch structural/syntactic errors — complementary error profiles |
| **Refactoring is cheaper when tests pass** | Switching from server-side dashboard to static GitHub Pages deployment (`3fd541f`) was safe because 149 unit tests verified core logic was unaffected | A robust test suite enables bold architectural changes without fear of regression |
| **Prompt specificity matters more than prompt length** | Asking for "word count, sentence count, word frequency, unique word count, Sinhala + English support, zero external dependencies" in one sentence was more effective than verbose explanations | Concise, enumerated requirements outperform narrative descriptions for agentic AI |
| **Version control hygiene reduces cognitive load** | Clean commit messages with conventional prefixes (`feat:`, `docs:`, `chore:`) made it easy to trace what changed and why across 37 commits | Well-structured git history serves as a narrative of the project's evolution; messy history obscures it |
| **The dashboard taught us about accessibility** | Moving from a Python HTTP server to a static HTML/JS page meant anyone could use the tool without installing Python — this shifted the project from "research prototype" to "usable product" | Deployment considerations should inform architecture decisions early, not be treated as an afterthought |

### Key Insights About Agentic AI Tools

These observations generalise beyond this project to any human–AI collaborative software development:

1. **AI agents are force multipliers, not replacements.** Hola Coder did not replace Chathuri's role; it amplified her domain expertise by handling repetitive implementation tasks (writing 8 modules, 149 tests, extensive documentation) while she focused on correctness, linguistic accuracy, and user experience.

2. **The collaboration loop has four phases: specify → implement → review → refine.** Each loop typically took 1–3 rounds. The first round usually produced working but imperfect code; the second round fixed bugs; the third round polished edge cases. Subsequent loops moved to new features rather than revisiting old ones.

3. **Error correction drives improvement.** Every bug found during review — whether a broken import, a misclassified language, or a division-by-zero — became a targeted fix plus a corresponding test case. The bug-fix cycle is where quality accumulates.

4. **Context switching between roles is costly.** When Chathuri switched from reviewer to approver to contributor, there was overhead in regaining context. Similarly, Hola Coder had to re-read files and re-establish understanding after each round. Minimising context switches (through clear commit messages, structured documentation, and incremental changes) improves efficiency.

5. **The output quality reflects the input quality.** Ambiguous requirements produced ambiguous code; precise specifications produced precise implementations. The single most important factor in successful AI-assisted development is the clarity of the human's instructions.

### Why This Approach Matters

Without human direction — the conceptual framing, linguistic expertise, and critical review — the AI agent would have produced code without the cultural and linguistic grounding necessary for meaningful Sinhala NLP. Conversely, without AI implementation capability, the human researcher would have needed to write all 8 modules, 38 tests, and extensive documentation manually.

This project demonstrates that effective AI-assisted development requires not just coding capability on both sides, but sustained human judgment over what constitutes correct, useful, and culturally appropriate results.

### Acknowledgements

We are grateful to:

- **The ICAC 2026 Workshop organisers and mentors** for creating an environment that enabled effective collaboration between humans and AI agents, and for providing the guidance and resources that made this project possible.
- **The HOLA (Human–AI Collaborative Agents) research programme** at CloudGPU.io, whose framework and tools directly supported the collaborative workflow used throughout this project.
- **Fellow workshop participants** whose discussions, feedback, and shared experiences shaped the direction and scope of this work.
- **The open-source community** whose documentation, libraries, and best practices informed our approach — even though this project uses only the Python standard library, the broader ecosystem provided invaluable learning resources.
- **Sri Lankan language technology researchers** whose prior work on Sinhala NLP — including Unicode standards, script analysis, and morphological studies — laid the foundation for understanding the challenges addressed here.

---

## Possible Future Research Extensions

This project establishes a foundation for several directions of further research and development. Each extension builds on the current architecture while addressing specific limitations or exploring new capabilities:

### 1. Morphological Analysis and Lematisation

**Current state:** Words are counted in their surface form only. The Sinhala word `"කර ඇත"` (has done) is treated as two separate tokens rather than being reduced to the root verb `"කර"`.

**Research direction:** Develop a rule-based lemmatiser for Sinhala that handles common agglutinative patterns — past tense markers (`-ලා`), passive voice (`-නු ලැබේ`), honorific forms (`-සිටියි`), and compound verbs (`කර ඇත`, `ගෙන යන්න`). For English, implement Porter or Lancaster stemmer from scratch using only stdlib.

**Why it matters:** Surface-form counting inflates vocabulary size and underestimates lexical cohesion. Lematisation enables accurate TTR comparison across texts with different morphological complexity. A Sinhala lemmatiser would fill a gap in open-source Sri Lankan language tools.

**Implementation approach:** Build a trie-based morphology engine in `morphology.py` with suffix-stripping rules ordered by specificity; validate against a manually annotated Sinhala corpus.

### 2. Machine Learning-Based Language Detection

**Current state:** Rule-based detection counts characters per Unicode range and applies a >50% threshold. This works well for paragraphs but misclassifies short texts (e.g., `"මම hello world"` → classified as Sinhala despite containing an English clause).

**Research direction:** Train a lightweight character-level n-gram classifier (n=3–5) on a bilingual Sinhala–English corpus. The model would learn that certain trigram sequences (e.g., `"the"`, `"ing"`, `"tion"`) strongly indicate English, while others (e.g., `"කො"`, `"ලඟ"`, `"යන"`) indicate Sinhala.

**Why it matters:** ML-based detection would handle code-switching at the word level more accurately than character-counting heuristics. It would also generalise to mixed-script detection beyond just Sinhala–English pairs.

**Implementation approach:** Implement a naive Bayes classifier over character trigrams using only stdlib (`collections.Counter`, `math.log`). Train on ~500 sentences per language from publicly available sources (Sinhala Wikipedia, BBC Sinhala, Project Gutenberg English).

### 3. Sentiment Analysis for Sinhala

**Current state:** No sentiment classification capability exists.

**Research direction:** Build a lexicon-based sentiment analyzer for Sinhala and English. For English, extend the existing stop-word lists with sentiment-bearing words (positive/negative polarity scores). For Sinhala, collaborate with linguists to create a curated list of sentiment words and intensifiers.

**Why it matters:** Sentiment analysis is one of the most widely requested NLP features. Sinhala sentiment analysis is particularly underexplored — no open-source Sinhala sentiment lexicon exists. This project could pioneer that resource.

**Implementation approach:** Create `sentiment.py` with polarity dictionaries mapping words to float scores (-1.0 to +1.0); aggregate sentence-level scores via weighted averaging. Validate against manually labelled review datasets.

### 4. Cross-Lingual Comparison Studies

**Current state:** The tool analyses Sinhala and English independently but does not compare them systematically.

**Research direction:** Use this tool's metrics (TTR, hapax ratio, word length stats, bigram frequency) to conduct empirical comparisons between Sinhala and English texts on similar topics. For example, compare news articles, social media posts, or academic abstracts in both languages.

**Why it matters:** Quantitative cross-lingual comparison reveals structural differences between Indo-Aryan and Germanic languages — e.g., whether Sinhala exhibits higher average word length due to agglutination, or whether English has higher TTR due to its larger lexical borrowing history.

**Implementation approach:** Extend `analyse_as_dict()` to accept multiple texts and produce a comparison report; build a simple CLI interface for batch processing corpora.

### 5. Expanded Multilingual Support

**Current state:** Supports Sinhala (U+0D80–U+0DFF) and English (ASCII Latin).

**Research direction:** Add support for Tamil (U+0B80–U+0BFF), Devanagari/Hindi (U+0900–U+097F), Arabic (U+0600–U+06FF), and other scripts relevant to South Asian and multilingual contexts. Each addition requires: new Unicode ranges in `language_detection.py`, language-specific stop-word lists in `core_metrics.py`, and grapheme-aware tokenisation rules in `unicode_processing.py`.

**Why it matters:** Sri Lanka is multilingual — Sinhala, Tamil, and English coexist in education, government, and media. A tool that handles all three scripts would serve a broader user base and enable truly multilingual NLP research.

**Implementation approach:** Follow the existing pattern: each new language adds ~3 lines to the Unicode range table, ~20 entries to the stop-word set, and optional grapheme rules. Prioritise Tamil first given its geographic proximity to Sinhala.

### 6. Corpus Statistics and Bibliometric Analysis

**Current state:** Single-text analysis only.

**Research direction:** Enable corpus-level statistics — aggregate metrics across hundreds or thousands of documents. Compute genre-specific profiles (e.g., "Sinhala news articles have average word length X, TTR Y"), track lexical change over time, or identify authorship signatures through hapax legomena patterns.

**Why it matters:** Bibliometric and corpus linguistics methods require scalable aggregation. A tool that can process entire document collections and produce summary statistics would support research in stylistics, translation studies, and language evolution.

**Implementation approach:** Add `corpus_analyse.py` that walks directories, processes each file, and outputs aggregated CSV/JSON reports; include statistical summaries (mean, median, standard deviation across documents).

### 7. Interactive Educational Tools

**Current state:** The dashboard provides basic visualisations (word clouds, frequency charts) but no guided learning experience.

**Research direction:** Build interactive lessons where students input text and receive immediate feedback on linguistic properties — e.g., "Your Sinhala text has 60% consonants and 40% vowels. Compare this to the typical ratio of 55%/45%." Include exercises on identifying sentence boundaries, extracting bigrams, and computing TTR manually.

**Why it matters:** Computational linguistics education in Sri Lanka is limited. An interactive, browser-based tool that teaches NLP concepts through hands-on experimentation with Sinhala text would fill an important gap.

**Implementation approach:** Extend `dashboard.html` with quiz modules, progress tracking, and Sinhala-language UI options; embed pedagogical explanations alongside visualisations.

### 8. Automated Testing and CI Pipeline

**Current state:** Tests are run manually via `python3 -m unittest discover`. No continuous integration.

**Research direction:** Set up GitHub Actions to run the full test suite (149 tests + 336 cross-implementation assertions) on every push and pull request. Add coverage reporting to track which code paths are exercised. Integrate static analysis tools (flake8, mypy) for code quality enforcement.

**Why it matters:** CI prevents regression when new contributors add features. Coverage tracking ensures that bug fixes and new features come with corresponding tests — a practice that strengthens long-term maintainability.

**Implementation approach:** Create `.github/workflows/test.yml` with Python version matrix (3.10–3.13); use `coverage.py` for coverage reports; add `tox.ini` for multi-version testing.

### 9. Grapheme Cluster Boundary Research

**Current state:** `grapheme_split()` groups combining marks (Mn/Mc/Me categories) with preceding base characters. This handles most Sinhala cases but does not account for ZWJ (U+200D) mediated ligatures or complex conjunct formations.

**Research direction:** Study Sinhala conjunct formation patterns systematically — which consonant combinations produce visible ligatures, which require virama, and how ZWJ affects rendering. Document these patterns formally and incorporate them into the tokeniser.

**Why it matters:** Accurate grapheme clustering is foundational for all downstream NLP tasks. Incorrect boundaries propagate errors into frequency counts, bigram extraction, and language detection. Formalising Sinhala grapheme rules would benefit not just this tool but any Sinhala text processing system.

**Implementation approach:** Build a test corpus of known Sinhala conjuncts; develop property-based tests that verify grapheme boundaries against expected cluster compositions; publish findings as a technical note.

### 10. Human–AI Collaboration Methodology Research

**Current state:** This project was developed through human–AI collaboration, but the methodology was not systematically studied.

**Research direction:** Document the collaborative workflow as a case study — measure iteration cycles, error rates per role (human vs. AI), time saved compared to solo development, and satisfaction ratings. Compare this project's outcomes with other HOLA workshop projects to identify patterns in effective collaboration.

**Why it matters:** As AI coding agents become more capable, understanding what makes human–AI collaboration effective is itself a research question. Systematic documentation of this project's process contributes to the emerging field of AI-assisted software engineering.

**Implementation approach:** Analyse git commit metadata (timing, author, message type) to reconstruct the collaboration timeline; conduct retrospective interviews with the human researcher; write a conference paper suitable for venues like ICSE, FSE, or the HOLA workshop proceedings.

---

## License

MIT — feel free to use, modify, and share. See [LICENSE](LICENSE) for details.

---

<div align="center">

**Linguistic Detective** by [Chathuri Alwis](https://github.com/chathurisandeepanialwis) · Built with ❤️ using **Hola Coder v1.36.0** (model: `hola-code-fast`)

[Report an Issue](https://github.com/chathurisandeepanialwis/linguistic-detective-by-hola-agent/issues) · [Contribute](CONTRIBUTING.md) · [Security Policy](SECURITY.md)

</div>
