# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| Latest release | :white_check_mark: |
| Older versions | :x: |

## Reporting a Vulnerability

We take the security of Linguistic Detective seriously. If you believe you've found a security vulnerability, please report it responsibly.

### How to Report

1. **Do NOT** create a public GitHub issue for security vulnerabilities
2. Email the author directly at: chathurialwis@gmail.com
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

### What to Expect

- We will acknowledge receipt within 48 hours
- We will provide a detailed response within 7 days
- We will keep you informed of progress
- We will credit reporters (unless anonymity is requested)

### Scope

This policy covers:
- Code in this repository
- The web dashboard (`dashboard.py`)
- Data handling and processing

### Out of Scope

- Issues in dependencies not controlled by this project
- Social engineering attacks
- Denial of service attacks

## Current Security Measures

- No external package dependencies (stdlib only)
- No network calls from Python code
- Dashboard serves only localhost
- No authentication or user data collection
- `.gitignore` excludes credentials and sensitive files

## Best Practices for Users

- Run the tool locally; do not deploy the dashboard publicly without additional security hardening
- Review the source code before use in production environments
- Keep your Python installation up to date
