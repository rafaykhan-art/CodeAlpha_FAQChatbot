"""Streamlit web UI for CodeAlpha Task 2 — FAQ Chatbot (Soft Wealth Club).

Run with:  streamlit run app.py
Then open the local URL Streamlit prints (usually http://localhost:8501).
"""

import streamlit as st

from chatbot import FALLBACK, FAQChatbot, load_faqs

st.set_page_config(page_title="FAQ Chatbot — Soft Wealth Club", page_icon="💬")
st.title("💬 FAQ Chatbot")
st.write("CodeAlpha AI Internship — Task 2 · Abdul Rafay khan (CA/DF1/485583)")
st.write(
    "Ask about investing basics from Soft Wealth Club: starting with $100, "
    "index funds, individual stocks, 401(k) vs Roth IRA, and more."
)

bot = FAQChatbot(load_faqs())

if "chat" not in st.session_state:
    st.session_state["chat"] = []

# Suggested questions
suggestions = [
    "How can I start investing with just $100?",
    "What is an index fund?",
    "Should I buy index funds or individual stocks?",
    "Roth IRA vs 401(k) — which one should I open first?",
    "What is dollar-cost averaging?",
]
cols = st.columns(len(suggestions))
for col, suggestion in zip(cols, suggestions):
    if col.button(suggestion, key=suggestion):
        st.session_state["pending"] = suggestion

question = st.text_input(
    "Your question",
    value=st.session_state.pop("pending", ""),
    placeholder="e.g. What is an expense ratio?",
)
if st.button("Ask", type="primary") and question.strip():
    answer, matched, score = bot.get_answer(question)
    st.session_state["chat"].append((question, answer, matched, score))

for q, a, matched, score in reversed(st.session_state["chat"]):
    st.markdown(f"**You:** {q}")
    if matched:
        st.caption(f"Matched: {matched} (score {score:.2f})")
    st.success(a)

st.divider()
st.caption(
    "18 FAQs from Soft Wealth Club Videos 1–3. Education only — not financial "
    "advice. Matching: TF-IDF cosine similarity (standard library only). "
    "Source: Artificial Intelligence Tasks & Instructions — CodeAlpha M1.pdf"
)
