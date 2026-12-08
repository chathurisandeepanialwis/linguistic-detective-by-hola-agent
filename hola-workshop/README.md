# Linguistic Detective

A **beginner-friendly** Python application for basic Natural Language Processing (NLP) on Sinhala and English text. Detect patterns, count words, analyse frequencies — all with zero external dependencies.

**Author:** Chathuri Alwis

**Development agent:** Hola Coder by CloudGPU

## What it does

| Feature          | Description                                                  |
|------------------|--------------------------------------------------------------|
| **Word count**   | Counts words in a text string                                |
| **Sentence count** | Detects sentences by punctuation marks (. ! ? …)           |
| **Word frequency** | Shows how often each word appears, sorted by frequency     |
| **Unique words** | Counts the number of distinct words                          |

All analysis works with **Sinhala**, **English**, or **mixed** text — no external packages required.

---

## Prerequisites

- **Python 3.10+** (uses `dict[str, int]` type hints)
- No third-party libraries needed — only the standard library (`re`, `collections.Counter`)

---

## Project structure

```
hola-workshop/
├── nlp_analysis.py       # Core analysis functions
├── sample_data.py        # Sample texts in Sinhala, English, and mixed
├── test_nlp_analysis.py  # Unit tests (run with: python -m pytest)
└── README.md             # This file
```

---

## Quick start

### 1. Run the demo

```bash
python nlp_analysis.py
```

This prints a side-by-side comparison of English, Sinhala, and mixed text analysis.

### 2. Use in your own code

```python
from nlp_analysis import analyse_text

text = "Hello world! This is a test."
result = analyse_text(text)

print(f"Words:      {result['word_count']}")
print(f"Sentence:   {result['sentence_count']}")
print(f"Unique:     {result['unique_words']}")
print(f"Frequencies: {result['frequency']}")
```

### 3. Run the tests

```bash
python -m pytest test_nlp_analysis.py -v
```

---

## How it works (step by step)

### Step 1 — Detecting language

The function `_contains_sinhala()` checks whether any character falls within the
Sinhala Unicode block (**U+0D80 – U+0DFF**). If both Sinhala and non-Sinhala
alphabetic characters are present, the text is labelled `"mixed"`.

### Step 2 — Counting words

- **English**: split on whitespace and count tokens.
- **Sinhala**: split on whitespace first, then count individual Sinhala characters
  per token (Sinhala writes words without spaces between them).

### Step 3 — Counting sentences

The module scans for sentence-ending punctuation: `.`, `!`, `?`, `…` (ellipsis),
and the Sinhala full-stop `` (U+0DF4). The total match count equals the
sentence count.

### Step 4 — Word frequency

- **English**: extract alphanumeric sequences with regex, lowercase them, strip
  surrounding punctuation, then use `collections.Counter` to tally occurrences.
- **Sinhala**: extract Sinhala characters from each whitespace-delimited token.

Results are sorted by frequency (descending), then alphabetically.

### Step 5 — Unique word count

Simply the number of keys in the frequency dictionary.

---

## API reference

| Function            | Input  | Output                        |
|---------------------|--------|-------------------------------|
| `count_words(t)`    | str    | int                           |
| `count_sentences(t)`| str    | int                           |
| `word_frequency(t)` | str    | dict[word, count] (sorted)    |
| `unique_word_count(t)`| str  | int                           |
| `analyse_text(t)`   | str    | dict with all metrics         |

---

## License

MIT — feel free to use, modify, and share.

---

## Publish this project

```bash
# Create a new empty repo on GitHub at:
#   github.com/chathurisandeepanialwis/hola-linguistic-detective

cd hola-workshop
git remote set-url origin https://github.com/chathurisandeepanialwis/hola-linguistic-detective.git
git branch -M main
git push -u origin main
```
