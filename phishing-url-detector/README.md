# Phishing URL Detection System

A beginner-friendly Python cybersecurity project that checks a URL for common phishing warning signs and produces a risk score.

## Features

- Checks for HTTP (non-HTTPS) links.
- Detects IP-address-based hosts.
- Flags URL shorteners and punycode domains.
- Checks for suspicious words such as `login`, `verify`, and `password`.
- Looks for unusually long URLs, many subdomains, and unusual domain characters.
- Explains why a URL received its score.
- Runs locally and does not send URLs to an external service.

## Requirements

- Python 3.8 or later
- No third-party packages required

## Run the project

1. Clone or download this repository.
2. Open a terminal in this project folder.
3. Run:

```bash
python main.py
```

4. Paste a URL when prompted. Type `exit` to close the program.

## Example

```text
Enter a URL (or type 'exit'): http://example.com/login

Verdict: SUSPICIOUS
Risk score: 20/100
Reasons:
  - Uses HTTP instead of encrypted HTTPS.
  - Contains sensitive keywords: login.
```

## How it works

The program uses simple URL parsing and rule-based checks. Each warning sign adds points to a score, capped at 100.

| Score | Result |
|---|---|
| 0–19 | LOWER RISK |
| 20–39 | SUSPICIOUS |
| 40–100 | HIGH RISK |

## Important limitation

This is an educational demonstration, not a production anti-phishing tool. A low score does **not** prove that a website is safe, and a legitimate URL may trigger a warning. It does not visit websites, inspect page content, use threat-intelligence feeds, or use machine learning. Always verify the domain independently and never enter passwords on an untrusted page.

## Possible improvements

- Add a labelled dataset and train a machine-learning classifier.
- Add unit tests and a command-line batch mode.
- Integrate a trusted threat-intelligence API.
- Build a simple web interface.

## Project structure

```text
phishing-url-detector/
├── main.py
└── README.md
```

## Author

Ganesh711123
