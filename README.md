# FAQ Chatbot — CodeAlpha AI Internship, Task 2

**Student:** Abdul Rafay khan · **Student ID:** CA/DF1/485583
**Internship:** Artificial Intelligence, 10 December 2026 – 10 January 2027

A chatbot that answers frequently asked questions about investing basics
for beginners, using the FAQs from the Soft Wealth Club YouTube channel
(Videos 1–3: starting with $100, index funds vs individual stocks,
Roth IRA vs 401(k)).

## How it works

As the task asks: FAQs are collected in `faqs.json`, the question text is
preprocessed (lowercased, tokenised, stopwords removed), and the best
answer is found by **TF-IDF cosine similarity** between the user's
question and each FAQ question + keywords. No training data, no GPU,
no API key, no downloads — only the Python standard library.
The Streamlit web UI is the only optional dependency.

## Features

- 18 FAQs in plain English, drawn from Soft Wealth Club Videos 1–3
- TF-IDF cosine-similarity matching (implemented in `chatbot.py`)
- Off-topic questions get a helpful fallback listing what it can answer,
  instead of a forced wrong answer
- Suggested-question buttons in the web UI
- Command-line mode as well as a web UI

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt  # only needed for the web UI (streamlit)
```

The chatbot itself (`chatbot.py` + `faqs.json`) needs no installation.

## Run

Web UI:

```bash
streamlit run app.py
```

Then open the URL Streamlit prints (usually http://localhost:8501).

Command line:

```bash
python chatbot.py "What is an index fund?"
python chatbot.py            # interactive mode
```

## Test

```bash
python test_chatbot.py
```

18 test questions, one per FAQ, plus an off-topic question (must fall
back) and an empty question (must not crash).

## Files

- `faqs.json` — the 18 FAQs: question, keywords, answer
- `chatbot.py` — preprocessing + TF-IDF cosine similarity + CLI
- `app.py` — Streamlit web UI
- `requirements.txt` — streamlit only (for the web UI)
- `test_chatbot.py` — quick test (18 FAQ matches + fallback + empty)

## Submission

- GitHub repo name: `CodeAlpha_FAQChatbot`
- LinkedIn video explanation tagging @CodeAlpha
- Submit via the official form: https://forms.gle/b5CZbqTRLzC2tkZA9

Note: all answers are for education only, not financial advice — the
same disclaimer as the Soft Wealth Club videos.
