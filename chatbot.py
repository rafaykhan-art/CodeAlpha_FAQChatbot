"""FAQ Chatbot — CodeAlpha AI Internship, Task 2.

Topic: Soft Wealth Club / investing basics (18 FAQs, in plain English,
drawn from the channel's Video 1, 2 and 3 scripts).

How it works (as the task asks): FAQs are collected in faqs.json, the
question text is preprocessed (lowercased, tokenised, stopwords removed),
and the best answer is found by TF-IDF cosine similarity between the
user's question and each FAQ question + keywords. No training data, no
GPU, no API key, no downloads — only the Python standard library.

Run the command line:
    python chatbot.py "What is an index fund?"
    python chatbot.py            # interactive mode

Run the web UI (needs streamlit):
    streamlit run app.py
"""

import json
import math
import os
import re
import sys
from collections import Counter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAQS_PATH = os.path.join(BASE_DIR, "faqs.json")

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "i", "me", "my", "we", "you", "your", "he", "she", "it", "its",
    "and", "or", "but", "if", "then", "so", "of", "to", "in", "on",
    "for", "with", "by", "at", "from", "as", "do", "does", "did",
    "can", "could", "should", "would", "will", "what", "which", "how",
    "why", "when", "where", "who", "whom", "this", "that", "these",
    "those", "there", "here", "am", "an", "please", "tell", "about",
    "explain", "mean", "means", "get", "just", "like", "much", "many",
}

# Below this similarity the question is treated as off-topic.
THRESHOLD = 0.12

FALLBACK = (
    "I don't have an answer for that yet. I can help with investing basics "
    "from Soft Wealth Club — try asking about starting with $100, index funds, "
    "individual stocks, 401(k) vs Roth IRA, contribution limits, dollar-cost "
    "averaging, compound growth, or beginner mistakes."
)


def load_faqs(path=FAQS_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _stem(token):
    """Light plural stemming so fund/funds, stock/stocks match."""
    if len(token) > 3 and token.endswith("s") and not token.endswith("ss"):
        return token[:-1]
    return token


def tokenize(text):
    """Lowercase, split on non-letters/digits, drop stopwords, stem plurals."""
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [_stem(t) for t in tokens if t not in STOPWORDS]


class FAQChatbot:
    """TF-IDF cosine-similarity matcher over the FAQ list."""

    def __init__(self, faqs):
        self.faqs = faqs
        # Each FAQ is represented by its question + keywords.
        docs = [tokenize(f["question"] + " " + f.get("keywords", "")) for f in faqs]
        n = len(docs)
        df = Counter()
        for tokens in docs:
            for token in set(tokens):
                df[token] += 1
        # Smooth IDF so common words count less, rare words count more.
        self.idf = {t: math.log((n + 1) / (c + 1)) + 1.0 for t, c in df.items()}
        self.doc_vectors = [self._vector(tokens) for tokens in docs]

    def _vector(self, tokens):
        counts = Counter(tokens)
        total = len(tokens) or 1
        vec = {}
        for token, count in counts.items():
            vec[token] = (count / total) * self.idf.get(token, 1.0)
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        return {t: v / norm for t, v in vec.items()}

    @staticmethod
    def _cosine(vec_a, vec_b):
        if len(vec_a) > len(vec_b):
            vec_a, vec_b = vec_b, vec_a
        return sum(v * vec_b.get(t, 0.0) for t, v in vec_a.items())

    def best_match(self, question):
        """Return (faq, score) for the closest FAQ, or (None, 0.0)."""
        query_vec = self._vector(tokenize(question))
        if not query_vec:
            return None, 0.0
        scored = [
            (faq, self._cosine(query_vec, doc_vec))
            for faq, doc_vec in zip(self.faqs, self.doc_vectors)
        ]
        faq, score = max(scored, key=lambda item: item[1])
        return faq, score

    def get_answer(self, question):
        """Return (answer, matched_question, score)."""
        if not question or not question.strip():
            return "Please type a question first.", None, 0.0
        faq, score = self.best_match(question)
        if faq is None or score < THRESHOLD:
            return FALLBACK, None, score
        return faq["answer"], faq["question"], score


def main(argv):
    bot = FAQChatbot(load_faqs())
    if len(argv) > 1:
        question = " ".join(argv[1:])
        answer, matched, score = bot.get_answer(question)
        print(f"Q: {question}")
        if matched:
            print(f"Matched: {matched} (score {score:.2f})")
        print(f"A: {answer}")
        return
    print("FAQ Chatbot — Soft Wealth Club / investing basics. Type 'exit' to quit.")
    print("Try: What is an index fund?  |  Roth IRA vs 401(k) — which first?")
    while True:
        try:
            question = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if question.lower() in {"exit", "quit", "bye"}:
            print("Goodbye!")
            break
        answer, matched, score = bot.get_answer(question)
        if matched:
            print(f"[matched: {matched} — {score:.2f}]")
        print(f"Bot: {answer}")


if __name__ == "__main__":
    main(sys.argv)
