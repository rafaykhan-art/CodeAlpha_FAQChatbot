"""Quick tests for the FAQ Chatbot — each question must match its FAQ."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from chatbot import FALLBACK, FAQChatbot, load_faqs

bot = FAQChatbot(load_faqs())

# (user question, expected FAQ id)
CASES = [
    ("How do I start investing with $100?", 1),
    ("What is a brokerage account?", 2),
    ("Explain index funds to me", 3),
    ("What is the S&P 500?", 4),
    ("What does expense ratio mean?", 5),
    ("What is dollar cost averaging?", 6),
    ("How does compound growth work?", 7),
    ("Index funds or individual stocks — which is better?", 8),
    ("What is the 90 10 rule?", 9),
    ("What is a 401k?", 10),
    ("Tell me about Roth IRA", 11),
    ("Which first, Roth IRA or 401k?", 12),
    ("What is employer match?", 13),
    ("2026 contribution limits?", 14),
    ("What mistakes do beginners make?", 15),
    ("Do I need to be rich to invest?", 16),
    ("How much emergency fund do I need?", 17),
    ("Is this financial advice?", 18),
]

failures = 0
for question, expected_id in CASES:
    faq, score = bot.best_match(question)
    got = faq["id"] if faq else None
    status = "PASS" if got == expected_id else "FAIL"
    if got != expected_id:
        failures += 1
    print(f"{status}: {question!r} -> FAQ {got} (expected {expected_id}), score {score:.2f}")

# Off-topic question must fall back, not force a wrong answer.
answer, matched, score = bot.get_answer("What is the weather in Lahore today?")
assert matched is None and answer == FALLBACK, "off-topic question should fall back"
print(f"PASS: off-topic question falls back (score {score:.2f})")

# Empty question must not crash.
answer, _, _ = bot.get_answer("   ")
assert "type a question" in answer.lower()
print("PASS: empty question handled")

print(f"\n{len(CASES) - failures}/{len(CASES)} FAQ matches correct, {failures} failures")
sys.exit(1 if failures else 0)
