# DocIntel – Autonomous Document Intelligence System

## Problem Statement (PS-4)

Organizations often deal with **multiple documents** such as policies, reports, guidelines, or academic material that may **overlap, differ, or contradict** one another.
Manually analyzing these documents to extract insights, detect discrepancies, and measure alignment is **time-consuming, inconsistent, and error-prone**.

**DocIntel** is an autonomous, AI-powered system designed to **analyze multiple documents simultaneously** and provide:

* Clear, structured summaries
* Cross-document comparison
* Contradiction & discrepancy detection
* A quantitative **alignment score (0–100)** with reasoning

---

## Solution Overview

DocIntel uses an **agentic reasoning approach** powered by **Google Gemini (REST API)** to perform intelligent document analysis with **minimal API usage**.

The system:

1. Accepts **2–6 documents** (text or files)
2. Summarizes each document independently
3. Compares all documents for overlap, differences, and contradictions
4. Calculates an **alignment score**
5. Provides an explanation for transparency and trust

Designed for **low-quota usage** using a **single AI call** per analysis
Includes a **graceful fallback** when API limits are exceeded

---

## Agentic Architecture

### Agent 1 – Summarization Agent

* Processes each document independently
* Produces **3–4 concise bullet points**
* Uses only provided document content (no hallucination)

### Agent 2 – Comparison & Discrepancy Agent

* Analyzes all document summaries together
* Identifies:

  * Common points
  * Differences
  * Contradictions or inconsistencies

### Agent 3 – Alignment Scoring Agent

* Converts analysis into a **numeric score (0–100)**
* Provides a short explanation justifying the score

---

## Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **AI Model:** Google Gemini (Flash / REST API)
* **PDF Processing:** PyPDF2
* **Environment Management:** python-dotenv
* **Version Control:** Git & GitHub

---

## Project Structure

```
DocIntel/
│── app.py
│── README.md
│── .gitignore
│── .env        (ignored)
│── venv/       (ignored)
```

---

## Setup Instructions

### 1️. Clone the Repository

```bash
git clone https://github.com/Suhani2375/HackHive_Autonomous.git
cd HackHive_Autonomous
```

### 2️. Create & Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️. Install Dependencies

```bash
pip install streamlit requests python-dotenv PyPDF2
```

### 4. Create `.env` File

Create a `.env` file in the root directory of the project and insert your own Gemini credentials:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_gemini_model_here

```

**Create a `.env` file in the root directory and insert your own Gemini credentials**

### 5️. Run the Application

```bash
streamlit run app.py
```

---

## How to Use

1. Select number of documents (**2–6**)
2. Choose input method:

   * **Paste Text**
   * **Upload PDF / TXT files**
3. Click **Analyze Documents**
4. View:

   * Document summaries
   * Comparison & discrepancies
   * Alignment score with explanation

---

## Example Output

**Document Summaries**

* Bullet-point highlights per document

**Comparison & Discrepancies**

* Common policies
* Conflicting rules
* Missing or inconsistent clauses

**Alignment Score**

```
Alignment Score: 32/100
Explanation: Major contradictions found across policy enforcement sections.
```

---

## Security & Reliability

* API keys handled via environment variables
* `.env` and `venv/` excluded using `.gitignore`
* Request timeout protection
* **Quota-safe fallback mode**
* Minimal API usage (single call per run)

---

## Future Enhancements

* DOCX support
* Semantic similarity scoring
* Visual contradiction highlighting
* Multilingual document analysis
* Persistent document comparison history
* Exportable reports (PDF)

---

## Innovation & Impact


* Demonstrates **agentic reasoning**
* Focuses on **explainable AI**
* Real-world document intelligence use-case
* Modular, scalable architecture
* Quota-aware engineering design

---

## Team Roles & Responsibilities

- **Suhani-**  *Team Lead, System Architecture & Project Coordination*

- **Parth-**  *AI Engineering, Agent Design & Prompt Optimization*

- **Drashvi-**  *Frontend Development & UI/UX Design*

- **Kathan-**  *Backend Development, API Integration & Deployment Support*


---

## Final Note

DocIntel is designed as a **modular autonomous system**, where each reasoning agent can be independently improved or extended — making it suitable for **enterprise document intelligence, academic analysis, and policy auditing systems**.

---
