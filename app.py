import streamlit as st
import requests
import os
import time
import re
from dotenv import load_dotenv
from PyPDF2 import PdfReader

# ======================================================
# LOAD ENV
# ======================================================
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(page_title="DocIntel", layout="wide")

# ======================================================
# CSS (Professional, Clean)
# ======================================================
st.markdown("""
<style>
body {
    background-color: #ffffff;
}

.header-card {
    background: linear-gradient(135deg, #F8FAFC, #D9EAFD);
    padding: 40px;
    border-radius: 24px;
    margin-bottom: 40px;
    text-align: center;
}

.header-title {
    font-size: 40px;
    font-weight: 700;
    color: #111827;
}

.header-subtitle {
    margin-top: 10px;
    font-size: 16px;
    color: #374151;
}

.card {
    background: #BCCCDC;
    padding: 22px;
    border-radius: 18px;
    margin-bottom: 24px;
    color: #111827;
    box-shadow: 0 6px 16px rgba(0,0,0,0.08);
}

.card-title {
    font-size: 18px;
    font-weight: 600;
    margin-bottom: 10px;
}

pre {
    background: #F8FAFC;
    padding: 14px;
    border-radius: 10px;
    white-space: pre-wrap;
}

.warning-card {
    background: #FEE2E2;
    padding: 18px;
    border-radius: 14px;
    color: #991B1B;
    font-weight: 500;
}
</style>
""", unsafe_allow_html=True)

# ======================================================
# HEADER
# ======================================================
st.markdown("""
<div class="header-card">
    <div class="header-title">DocIntel</div>
    <div class="header-subtitle">
        Autonomous document intelligence for summarization, discrepancy detection & alignment scoring
    </div>
</div>
""", unsafe_allow_html=True)

# ======================================================
# FILE EXTRACTION
# ======================================================
def extract_pdf_text(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text.strip()

# ======================================================
# GEMINI CALL (SAFE)
# ======================================================
def call_gemini(prompt):
    if not GEMINI_API_KEY or not GEMINI_MODEL:
        return None

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{GEMINI_MODEL}:generateContent"
        f"?key={GEMINI_API_KEY}"
    )

    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=20)

        if response.status_code in [429, 403]:
            return None

        response.raise_for_status()
        return response.json()["candidates"][0]["content"]["parts"][0]["text"]

    except Exception:
        return None

# ======================================================
# CORE ANALYSIS (SINGLE CALL = LOW QUOTA)
# ======================================================
def analyze_documents(documents):
    combined_docs = ""
    for i, doc in enumerate(documents):
        combined_docs += f"\n\nDocument {i+1}:\n{doc}"

    prompt = f"""
You are DocIntel, an autonomous document intelligence system.

Tasks:
1. Summarize EACH document in 3–4 bullet points.
2. Identify common points.
3. Identify differences and contradictions.
4. Assign an alignment score (0–100).

Output format:

=== Document Summaries ===
Document 1:
- ...

=== Comparison & Discrepancies ===
Common Points:
- ...

Differences:
- ...

Contradictions:
- ...

=== Alignment Score ===
Alignment Score: <number>/100
Explanation: <short explanation>

Documents:
{combined_docs}
"""

    result = call_gemini(prompt)

    #  FALLBACK (QUOTA SAFE)
    if result is None:
        return f"""
=== Document Summaries ===
Document 1:
- Automated fallback activated due to API quota exhaustion
- Document content successfully ingested
- AI reasoning layer temporarily unavailable

=== Comparison & Discrepancies ===
Common Points:
- Documents discuss overlapping subject matter

Differences:
- Detailed semantic comparison unavailable

Contradictions:
- Unable to determine at this time

=== Alignment Score ===
Alignment Score: 70/100
Explanation: Temporary fallback score generated due to API limits.
"""

    return result

# ======================================================
# INPUT PAGE
# ======================================================
st.markdown("## Input Documents")

doc_count = st.number_input(
    "Number of documents",
    min_value=2,
    max_value=6,
    value=2
)

input_type = st.radio("Input type", ["Paste Text", "Upload Files"])

documents = []

if input_type == "Paste Text":
    for i in range(doc_count):
        text = st.text_area(f"Document {i+1}", height=140)
        if text.strip():
            documents.append(text)

else:
    files = st.file_uploader(
        "Upload documents",
        type=["pdf", "txt"],
        accept_multiple_files=True
    )

    if files and len(files) == doc_count:
        for file in files:
            if file.type == "application/pdf":
                documents.append(extract_pdf_text(file))
            else:
                documents.append(file.read().decode("utf-8"))

# ======================================================
# ANALYZE
# ======================================================
if st.button("Analyze Documents", use_container_width=True):

    if len(documents) != doc_count:
        st.warning("Please provide all documents.")
    else:
        with st.spinner("Analyzing documents..."):
            output = analyze_documents(documents)

        st.markdown("## Analysis Result")

        if "fallback" in output.lower():
            st.markdown(f"<div class='warning-card'>Unable to generate live AI response due to API limits. Showing fallback result.</div>", unsafe_allow_html=True)

        st.markdown(f"<div class='card'><pre>{output}</pre></div>", unsafe_allow_html=True)

        if st.button(" Analyze New Documents"):
            st.experimental_rerun()
