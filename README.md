# Ganesh — Cybersecurity Projects

Welcome! This repository contains hands-on projects for learning Python and cybersecurity.

## Projects

### [Phishing URL Detection System](./phishing-url-detector/)

A Python project that demonstrates two approaches to checking suspicious URLs:

- A rule-based command-line checker in `main.py`.
- A machine-learning demo using character n-gram TF-IDF and logistic regression.
- A Streamlit web interface in `app.py`.
- A small illustrative training dataset and basic unit tests.

#### Run the machine-learning web app

```bash
cd phishing-url-detector
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python ml_detector.py
streamlit run app.py
```

Run tests from the project folder with:

```bash
python -m unittest discover -s tests
```

**Important:** The included dataset is tiny and illustrative, not a verified threat feed. This project is for learning only. It does not browse URLs or prove that a website is safe.

## Author

Ganesh711123
