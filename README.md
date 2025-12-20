

# 📄 HackHive – Autonomous Document Analysis System

## 🧠 Problem Statement (PS-4)

Organizations often deal with multiple documents (policies, reports, guidelines) that may overlap, differ, or even contradict each other. Manually analyzing these documents to find similarities, discrepancies, and overall alignment is time-consuming and error-prone.

**HackHive** is an autonomous, AI-powered system that analyzes multiple documents and provides:

* Clear summaries
* Cross-document comparison
* Discrepancy detection
* A quantitative alignment score with explanation

---

## 🚀 Solution Overview

HackHive uses an **agentic multi-step reasoning pipeline** powered by Google Gemini to autonomously analyze documents.

The system:

1. Accepts **3 to 5 documents** as input
2. Summarizes each document independently
3. Compares all summaries to detect similarities and differences
4. Identifies contradictions or inconsistencies
5. Outputs an **alignment score (0–100)** with reasoning

This approach ensures **explainability, modularity, and clarity**.

---

## 🧩 Agentic Architecture

### 🧠 Agent 1 – Summarizer Agent

* Processes each document independently
* Produces 3–4 concise, factual bullet points
* Avoids assumptions or external knowledge

### 🔍 Agent 2 – Comparison & Discrepancy Agent

* Analyzes all summaries together
* Identifies:

  * Common points
  * Differences
  * Contradictions / inconsistencies

### 📊 Agent 3 – Alignment Score Agent

* Converts analysis into a numeric alignment score (0–100)
* Provides a short explanation justifying the score

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **AI Model:** Google Gemini (Gemini Flash – REST API)
* **Environment Management:** python-dotenv
* **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
HackHive_Autonomous/
│── app.py
│── README.md
│── .gitignore
│── .env        (ignored)
│── venv/       (ignored)
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Suhani2375/HackHive_Autonomous.git
cd HackHive_Autonomous
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install streamlit requests python-dotenv
```

### 4️⃣ Create a `.env` file

```env
GEMINI_API_KEY=your_api_key_here
```

⚠️ **Do not commit the `.env` file**

### 5️⃣ Run the application

```bash
streamlit run app.py
```

---

## 🧪 How to Use

1. Enter **3–5 text documents**
2. Click **Analyze Documents**
3. View:

   * Document summaries
   * Comparison & discrepancy analysis
   * Alignment score with explanation

---

## 📊 Example Output

* **Summaries:** Bullet-point highlights per document
* **Discrepancies:** Conflicting rules, mismatched policies, inconsistencies
* **Alignment Score:** e.g., `25/100 – Poorly aligned due to major contradictions`

---

## 🔐 Security & Best Practices

* API keys managed using environment variables
* `.env` and `venv/` excluded via `.gitignore`
* Rate-limit handling implemented with retry & backoff
* Designed to minimize unnecessary API calls

---

## 🚧 Future Enhancements

* Support for PDF and DOCX uploads
* Semantic similarity scoring
* Multilingual document analysis
* Visual discrepancy highlighting
* Persistent document comparison history

---

## 🏆 Hackathon Value

* Demonstrates **agentic reasoning**
* Emphasizes **explainable AI**
* Solves a real-world document analysis problem
* Scalable and extensible design

---

## 👩‍💻 Team

* **Suhani** – Core development & AI integration

---

## 📌 Final Note

HackHive is designed as a **modular autonomous system**, where each agent can be independently improved or extended, making it suitable for real-world document intelligence applications.

---

