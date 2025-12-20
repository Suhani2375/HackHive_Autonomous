import streamlit as st
import requests
import os
import time
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Read API key from environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("Gemini API key not found. Please check your .env file.")
    st.stop()



# ------------------ GEMINI CALL (WITH RETRY + BACKOFF) ------------------
def call_gemini(prompt, retries=3, delay=2):
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        "gemini-flash-latest:generateContent"
        f"?key={GEMINI_API_KEY}"
    )

    payload = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ]
    }

    headers = {"Content-Type": "application/json"}

    for attempt in range(retries):
        response = requests.post(url, headers=headers, json=payload)

        # Handle rate limiting (HTTP 429)
        if response.status_code == 429:
            if attempt < retries - 1:
                time.sleep(delay)
                delay *= 2  # exponential backoff
                continue
            else:
                st.error("Rate limit exceeded. Please wait a moment and try again.")
                st.stop()

        response.raise_for_status()
        return response.json()["candidates"][0]["content"]["parts"][0]["text"]

# ------------------ SUMMARIZER AGENT ------------------
def summarize_document(document_text, doc_number):
    prompt = f"""
You are a document summarization agent.

Task:
- Read the document carefully
- Summarize it in 3–4 concise bullet points
- Keep the summary factual and neutral
- Do NOT add assumptions or external information

Document {doc_number}:
{document_text}
"""
    return call_gemini(prompt)


# ------------------ COMPARISON & DISCREPANCY AGENT ------------------
def compare_summaries(summaries):
    summaries_text = ""
    for i, summary in enumerate(summaries):
        summaries_text += f"Document {i+1} Summary:\n{summary}\n\n"

    prompt = f"""
You are a document comparison and discrepancy detection agent.

Given the summaries of multiple documents, perform the following:
1. Identify common points shared across most documents
2. Identify differences or unique points
3. Detect any contradictions or inconsistencies

Provide the output in clearly separated sections:
- Common Points
- Differences
- Detected Discrepancies

Summaries:
{summaries_text}
"""
    return call_gemini(prompt)


# ------------------ ALIGNMENT SCORE AGENT ------------------
def calculate_alignment_score(comparison_text):
    prompt = f"""
You are an alignment scoring agent.

Based on the analysis below, assign an alignment score between 0 and 100.

Scoring guide:
- 80–100: Highly aligned, mostly consistent
- 50–79: Moderately aligned, some differences
- 0–49: Poorly aligned, major contradictions

Return the result in the following format ONLY:
Alignment Score: <number>/100
Explanation: <short explanation>

Analysis:
{comparison_text}
"""
    return call_gemini(prompt)


# ------------------ STREAMLIT UI ------------------
st.title("📄 Document Classifier & Discrepancy Detector")

st.write("Enter between **3 and 5 documents** for analysis.")

documents = []

for i in range(5):
    text = st.text_area(f"Document {i+1}", height=120)
    if text.strip():
        documents.append(text)

analyze = st.button("Analyze Documents")

if analyze:
    if len(documents) < 3:
        st.warning("Please enter at least 3 documents.")
    elif len(documents) > 5:
        st.warning("You can enter at most 5 documents.")
    else:
        st.success(f"{len(documents)} documents received. Generating summaries...")

        # -------- Summaries --------
        st.subheader("📌 Document Summaries")
        summaries = []

        for idx, doc in enumerate(documents):
            with st.spinner(f"Summarizing Document {idx + 1}..."):
                summary = summarize_document(doc, idx + 1)
                summaries.append(summary)

                st.markdown(f"**Document {idx + 1} Summary:**")
                st.write(summary)

        # -------- Comparison Agent --------
        st.subheader("🔍 Comparison & Discrepancy Analysis")

        with st.spinner("Comparing documents and detecting discrepancies..."):
            comparison_result = compare_summaries(summaries)

        st.write(comparison_result)

        # -------- Alignment Score Agent --------
        st.subheader("📊 Alignment Score")

        with st.spinner("Calculating alignment score..."):
            alignment_result = calculate_alignment_score(comparison_result)

        st.write(alignment_result)
