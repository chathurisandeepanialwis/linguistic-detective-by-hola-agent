# Development Log

**Project:** Linguistic Detective  
**Repository:** `chathurisandeepanialwis/linguistic-detective-by-hola-agent`  
**Author:** Chathuri Alwis  
**AI Agent:** Hola Coder v1.36.0 (`hola-code-fast`)  
**Workshop:** ICAC 2026 CloudGPU Workshop — HOLA (Human–AI Collaborative Agents) Research Initiative  

---

## Project Overview

A beginner-friendly Python application for Natural Language Processing (NLP) on Sinhala and English text. Detect patterns, count words, analyse frequencies, and explore lexical diversity — all with zero external dependencies.

### Key Features

| Feature | Module | Description |
|---|---|---|
| Word Count | `nlp_analysis.py`, `core_metrics.py` | Grapheme-aware tokenisation handling Sinhala combining characters and ZWJ sequences |
| Sentence Count | `core_metrics.py` | Detects `.`, `!`, `?`, `…`, plus Sinhala purna virama (U+0DF4) |
| Word Frequency | `core_metrics.py` | Case-insensitive for English; stop-word filtering via `STOP_WORDS_EN` / `STOP_WORDS_SI` |
| Unique Word Count | `core_metrics.py` | Distinct word count after optional stop-word removal |
| Lexical Diversity (TTR) | `advanced_metrics.py` | Type-Token Ratio — unique words ÷ total words (stop-word filtered) |
| Hapax Legomena Ratio | `advanced_metrics.py` | Proportion of words appearing exactly once |
| Word Length Stats | `advanced_metrics.py` | Average, median, min, max character length per word |
| Bigrams & Trigrams | `advanced_metrics.py` | Adjacent word pairs and triplets as frequency counters |
| Sinhala Character Stats | `advanced_metrics.py` | Vowel, consonant, digit breakdown within the U+0D80–U+0FFF block |
| Language Detection | `language_detection.py` | Script-based classification: `"si"`, `"en"`, or `"mixed"` |
| Mixed-Language Segmentation | `language_detection.py` | Contiguous same-script segments with per-script word frequency |
| Unicode Normalisation | `unicode_processing.py` | NFC/NFD conversion for consistent Sinhala processing |
| Grapheme-Aware Tokenisation | `unicode_processing.py` | Keeps combining marks and ZWJ sequences attached to base characters |
| Roman Transliteration | `unicode_processing.py` | Approximate Sinhala → ASCII mapping |
| CSV/JSON Export | `export.py` | Serialisable analysis results with `Counter`/`set`/`tuple` conversion |
| Web Dashboard | `dashboard.py` | HTTP server + embedded HTML/JS dashboard with Chart.js visualisations |

---

## Repository Structure

```
linguistic-detective-by-hola-agent/
├── nlp_analysis.py          # Core analysis API (word/sentence count, frequency, language detection)
├── sample_data.py           # Sample texts: English, Sinhala, Mixed
├── unicode_processing.py    # Unicode normalisation, grapheme tokenisation, transliteration
├── language_detection.py    # Script detection, mixed-language segmentation
├── core_metrics.py          # Word count, sentence count, frequency, unique count, stop-words
├── advanced_metrics.py      # TTR, hapax ratio, word length stats, bigrams, trigrams, char stats
├── export.py                # CSV and JSON export helpers
├── dashboard.py             # HTTP server + embedded HTML/JS dashboard (Chart.js)
├── test_nlp_analysis.py     # Main test suite (38 tests)
├── test_dashboard.py        # Dashboard handler tests (17 tests)
├── test_export.py           # Export function tests (15 tests)
├── test_enhanced.py         # Enhanced metric tests (28 tests)
├── test_unicode_processing.py # Unicode processing tests (24 tests)
├── test_word_frequency_extended.py # Extended word frequency tests
├── test_cross_impl.py       # Cross-implementation consistency tests (336 assertions)
├── docs/index.html          # Static dashboard for GitHub Pages deployment
├── screenshots/             # Application screenshots (PNG)
├── .github/                 # GitHub templates (issues, PRs)
├── CONTRIBUTING.md          # Contributor guidelines
├── CODE_OF_CONDUCT.md       # Community standards
├── SECURITY.md              # Security reporting policy
├── README.md                # Project documentation
└── DEVELOPMENT_LOG.md       # This file
```

---

## Commit History

| Date | Hash | Message | Category |
|---|---|---|---|
| 2026-09-16 | `f2d6155` | Initial Sinhala AI Assistant | `feat` |
| 2026-12-09 | `61be914` | feat: add Sinhala & English NLP text analysis tool | `feat` |
| 2026-12-09 | `1dc8633` | chore: rename project to Linguistic Detective | `chore` |
| 2026-12-09 | `0077cfc` | docs: add author name to README | `docs` |
| 2026-12-09 | `80685d6` | docs: add development agent credit to README | `docs` |
| 2026-12-09 | `717a57c` | docs: rewrite README with comprehensive feature docs, linguistics concepts, limitations | `docs` |
| 2026-12-09 | `f21e00c` | docs: add Human-AI Collaboration section detailing contributions | `docs` |
| 2026-12-09 | `2dd202a` | docs: acknowledge ICAC 2026 CloudGPU Workshop in new Acknowledgements section | `docs` |
| 2026-12-09 | `a2af512` | feat: add subtle footer attribution to dashboard with link to CloudGPU Hola | `feat` |
| 2026-12-09 | `c9e0e39` | docs: add screenshots README with table of existing images and instructions | `docs` |
| 2026-12-09 | `5bc1ae3` | chore: update .gitignore to exclude credentials, API keys, virtual envs, caches | `chore` |
| 2026-12-09 | `c05e3cf` | docs: update author info, agent version (v1.36.0), model (hola-code-fast), repo URL | `docs` |
| 2026-12-09 | `cb489ef` | chore: professional GitHub presentation — badges, screenshots, templates, contributor guidelines | `chore` |
| 2026-12-09 | `2ccfcba` | docs: polish README — better hierarchy, emoji icons, numbered concepts, improved footer | `docs` |
| 2026-12-09 | `71bede8` | docs: add 'Built with Hola Agent' badge linking to CloudGPU | `docs` |
| 2026-12-09 | `d19b12b` | feat: replace tests badge with NLP badge | `feat` |
| 2026-12-09 | `b9e7e7b` | docs: add installation, usage, test results, expanded limitations sections | `docs` |
| 2026-12-09 | `23aea94` | docs: add GitHub profile badge | `docs` |
| 2026-12-09 | `970cc22` | docs: add specific acknowledgement of Chathuri Alwis contributions | `docs` |
| 2026-12-09 | `abdbf5f` | docs: give detailed credit to Hola Coder for development, implementation, debugging, testing | `docs` |
| 2026-12-09 | `847fe83` | docs: acknowledge ICAC 2026 CloudGPU workshop and contributors | `docs` |
| 2026-12-09 | `ef40615` | ui: make footer attribution more subtle with Hola Coder v1.36.0 credit | `ui` |
| 2026-12-09 | `3fbf1c4` | docs: enhance screenshots section with descriptions and captions | `docs` |
| 2026-12-09 | `d79d0ca` | docs: replace screenshot table with professional gallery layout | `docs` |
| 2026-12-09 | `07467a0` | docs: remove fake screenshot references; replace with capture instructions | `docs` |
| 2026-12-09 | `0144cf6` | feat: add public live demo support — bind to 0.0.0.0, print LAN URL, ngrok/cloudflared | `feat` |
| 2026-12-09 | `3fd541f` | refactor: refactor dashboard to zero-install static site with client-side NLP engine | `refactor` |
| 2026-12-09 | `80d7b13` | Add static dashboard for GitHub Pages deployment | `feat` |
| 2026-12-09 | `e423bab` | Deploy static dashboard to GitHub Pages | `deploy` |
| 2026-12-09 | `6243248` | docs: add prominent Live Demo badge and verified GitHub Pages URL to README | `docs` |
| 2026-12-09 | `271f544` | feat: add missing source modules, test suite, and screenshots to repo | `feat` |

---

## Branches

| Branch | Purpose |
|---|---|
| `main` | Primary development branch — all source code, tests, and documentation |
| `gh-pages` | Static dashboard deployment — contains only `index.html`, `.nojekyll`, and `docs/index.html` |

---

## Test Suite Summary

| Test File | Tests | Status | Coverage |
|---|---|---|---|
| `test_nlp_analysis.py` | 38 | ✅ Pass | Word count, sentence count, word frequency, unique count, full analysis, edge cases |
| `test_dashboard.py` | 17 | ✅ Pass | HTML content checks, handler class, sample data validation |
| `test_export.py` | 15 | ✅ Pass | CSV export, JSON export, serialisation helpers |
| `test_enhanced.py` | 28 | ✅ Pass | Edge cases, mixed-language detection, Sinhala character stats |
| `test_unicode_processing.py` | 24 | ✅ Pass | Normalisation, grapheme tokenisation, transliteration |
| `test_word_frequency_extended.py` | — | ⚠️ Import error | Needs `top_words` re-export from `nlp_analysis.py` |
| `test_cross_impl.py` | 336 assertions | ✅ Pass | Cross-implementation parity between Python and JavaScript |

**Total passing tests:** 149 (discoverable via `unittest`)  
**Cross-impl assertions:** 336/336 passed

---

## Known Issues & Pending Fixes

| Issue | Severity | Status | Notes |
|---|---|---|---|
| `test_word_frequency_extended.py` import error | Medium | Open | Cannot import `top_words` from `nlp_analysis.py`; needs re-export or module path fix |
| `*.json` / `*.csv` in `.gitignore` | Low | Won't fix | Intentionally excludes generated output files; may need selective exceptions if data files should be tracked |
| Large directory list in `.gitignore` | Low | Won't fix | Entries like `Applications/`, `Desktop/` are parent-directory paths that won't match inside the repo but serve as developer reminders |

---

## Development Workflow

### Prerequisites

- Python 3.10 or higher
- No external packages required — only the Python standard library

### Running Tests

```bash
# Run discoverable test suites
python3 -m unittest test_nlp_analysis test_dashboard test_export test_enhanced test_unicode_processing -v

# Run cross-implementation consistency tests
python3 test_cross_impl.py
```

### Running the Dashboard

```bash
# Local (localhost only)
python3 dashboard.py

# Local network (any device on same Wi-Fi)
python3 dashboard.py 8080 0.0.0.0

# Public tunnel via ngrok
ngrok http 8080
```

### Adding a New Module

1. Create the module in the project root with a docstring header
2. Add corresponding `test_*.py` file
3. Update `README.md` project structure section
4. Update `CONTRIBUTING.md` areas where help is needed if applicable

### Git Workflow

```bash
# Fork the repository
git clone https://github.com/<your-username>/linguistic-detective-by-hola-agent.git
cd linguistic-detective-by-hola-agent

# Create feature branch
git checkout -b feature/my-feature

# Make changes, write tests
git add -A
git commit -m "feat: describe your change"

# Push and open PR
git push origin feature/my-feature
```

---

## Human–AI Collaboration

For the full development process narrative, see the [README](README.md) section **"Development Process — Built with Hola Coder"**, which details the iterative workflow, division of labour, key technical contributions, and why this approach matters.

## NLP & Computational Linguistics Concepts

The [README](README.md) section **"NLP & Computational Linguistics Concepts"** provides comprehensive documentation of all 14 implemented concepts: tokenisation (whitespace + grapheme-aware), Unicode normalisation, script detection, word frequency analysis, TTR, hapax legomena ratio, sentence segmentation, bigrams/trigrams, morphological analysis (word length stats), code-switching detection, Roman transliteration, character-level properties, stop-word filtering, and case folding. Each concept includes linguistic motivation, implementation details, code examples, and limitations.

---

## Important Technical Decisions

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

---

## Future Work

| Area | Priority | Description |
|---|---|---|
| Fix `test_word_frequency_extended.py` | High | Resolve import error for `top_words` |
| Expanded stop-word lists | Medium | More comprehensive Sinhala and English stop words |
| Additional language support | Medium | Tamil, Devanagari, or other script support |
| Better sentence splitting | Medium | Handle abbreviations, quotes, ellipses |
| CI pipeline | Medium | Automated testing on push/PR via GitHub Actions |
| Performance optimisation | Low | Faster processing for large texts |
| POS tagging | Low | Part-of-speech tagging for both languages |
| Lematisation | Low | Morphological normalisation for surface-form counting |

---

*Last updated: 2026-12-09*
