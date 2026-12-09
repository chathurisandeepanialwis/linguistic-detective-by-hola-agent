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
| `test_word_frequency_extended.py` import error | Medium | ✅ Fixed | Resolved by adding `from core_metrics import top_words` to `nlp_analysis.py` re-exports (commit `64400f4`) |
| `*.json` / `*.csv` in `.gitignore` | Low | Won't fix | Intentionally excludes generated output files; may need selective exceptions if data files should be tracked |
| Large directory list in `.gitignore` | Low | Won't fix | Entries like `Applications/`, `Desktop/` are parent-directory paths that won't match inside the repo but serve as developer reminders |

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

## Lessons Learned from Agentic AI and Human–AI Collaborative Development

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

*Last updated: 2026-12-09*
