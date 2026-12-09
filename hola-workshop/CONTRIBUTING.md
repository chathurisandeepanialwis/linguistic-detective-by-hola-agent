# Contributor Guidelines

Thank you for your interest in contributing to **Linguistic Detective**! This document provides guidelines to help you contribute effectively.

## Getting Started

### Prerequisites
- Python 3.10 or higher
- No external packages required — only the Python standard library

### Setup
```bash
# Clone the repository
git clone https://github.com/chathurisandeepanialwis/linguistic-detective-by-hola-agent.git
cd linguistic-detective-by-hola-agent

# Run the tests to verify your setup
python3 -m unittest test_nlp_analysis -v
```

## How to Contribute

### Reporting Bugs
1. Check existing issues to avoid duplicates
2. Use the [Bug Report](.github/ISSUE_TEMPLATE/bug_report.md) template
3. Include sample text that reproduces the issue
4. Specify your Python version and operating system

### Suggesting Features
1. Check existing issues to avoid duplicates
2. Use the [Feature Request](.github/ISSUE_TEMPLATE/feature_request.md) template
3. Provide example input/output
4. Explain why this feature would be useful

### Contributing Code

#### Development Workflow
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Make your changes
4. Add or update tests as needed
5. Run all tests: `python3 -m unittest test_nlp_analysis -v`
6. Commit with a clear message: `git commit -m "feat: add my feature"`
7. Push to your fork: `git push origin feature/my-feature`
8. Open a Pull Request

#### Code Style
- Follow PEP 8 conventions where applicable
- Use descriptive variable and function names
- Add docstrings to new functions
- Keep functions focused and single-purpose
- Use type hints (e.g., `def func(x: str) -> int:`)

#### Adding New Modules
If adding a new module:
1. Place it in the project root
2. Add a comprehensive docstring at the top
3. Add corresponding tests in `test_*.py`
4. Update the README.md project structure section
5. Update the `.gitignore` if needed

#### Testing Requirements
- All new functionality must have unit tests
- Tests should cover normal cases, edge cases, and error conditions
- Run the full test suite before submitting: `python3 -m unittest test_nlp_analysis -v`
- Aim for high test coverage of new code

## Project Structure

```
linguistic-detective-by-hola-agent/
├── nlp_analysis.py          # Core analysis (word count, sentence count, frequency)
├── sample_data.py           # Sample texts
├── unicode_processing.py    # Unicode normalization, tokenisation
├── language_detection.py    # Script detection, mixed-language handling
├── core_metrics.py          # Extended metrics with stop-word filtering
├── advanced_metrics.py      # TTR, hapax ratio, bigrams, trigrams
├── export.py                # CSV and JSON export helpers
├── dashboard.py             # Web dashboard
├── test_nlp_analysis.py     # Main test suite
├── screenshots/             # Application screenshots
└── README.md                # Documentation
```

## Areas Where Help Is Needed

The following areas could benefit from community contributions:

| Area | Description |
|---|---|
| **Expanded stop-word lists** | More comprehensive Sinhala and English stop words |
| **Additional language support** | Tamil, Devanagari, or other script support |
| **Better sentence splitting** | Handle abbreviations, quotes, ellipses |
| **More sample texts** | Additional bilingual examples for testing |
| **Documentation improvements** | Better explanations, tutorials, or translations |
| **Performance optimization** | Faster processing for large texts |

## Questions?

If you have questions about contributing, feel free to open an [Issue](https://github.com/chathurisandeepanialwis/linguistic-detective-by-hola-agent/issues) and ask.

## Attribution

Contributors will be acknowledged in the README.md under a new "Contributors" section. Please let us know if you'd like to be credited differently.
