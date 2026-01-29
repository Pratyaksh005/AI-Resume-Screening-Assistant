# AI Resume Screening Assistant (RAG + Local LLM)

## 📌 Project Overview
This project is a **Resume Screening Assistant** built as part of an **AI Prototyping Practical Project**.  
It uses **Retrieval-Augmented Generation (RAG)** with a **free, local open-source LLM** to screen resumes against a given job description.

The system analyzes resumes, compares them with job requirements, and produces:
- Match score (0–100)
- Matched skills
- Missing skills
- Shortlisting decision
- Evidence-based justification

The entire system runs **locally** and requires **no paid APIs**.

---

## 🚀 Key Features
- 📄 Upload and analyze **multiple PDF resumes**
- 🧠 **RAG-based architecture** (embeddings + retrieval + LLM reasoning)
- 🔍 Semantic similarity using sentence embeddings
- 🛡️ **Hallucination control** using strict prompting and retrieval filtering
- 💻 **Local LLM using Ollama** (no API key, no cost)
- 🎯 Clean, structured, recruiter-friendly output
- 🖥️ Interactive **Streamlit UI**

---

## 🏗️ System Architecture

```
User (Streamlit UI)
        ↓
Resume & Job Description Input
        ↓
PDF Text Extraction (pdfplumber)
        ↓
Chunking (Overlapping chunks)
        ↓
Embeddings (MiniLM)
        ↓
Similarity Search (Top-K Chunks)
        ↓
Local LLM (Ollama - Mistral/LLaMA3)
        ↓
Structured Resume Evaluation Output
```

---

## 🧠 Technologies Used

### Frontend / UI
- **Streamlit** – Interactive web interface

### Backend / AI
- **SentenceTransformers (MiniLM)** – Embeddings
- **Ollama** – Local LLM runtime
- **Mistral 7B / LLaMA 3** – Open-source LLMs

### Utilities
- **pdfplumber** – PDF text extraction
- **NumPy** – Vector similarity calculations
- **Requests** – HTTP calls to Ollama

---

## 📂 Project Structure

```
resume-screening-ai/
│
├── app.py          # Streamlit UI
├── ingest.py       # PDF parsing & chunking
├── rag.py          # RAG pipeline + LLM logic
├── requirements.txt
└── README.md
```

---

## ⚙️ How the System Works

### 1️⃣ Resume Ingestion
- PDF resumes are uploaded via Streamlit
- Text is extracted using `pdfplumber`

### 2️⃣ Chunking Strategy
- Resume text is split into **overlapping chunks**
- Chunk size: **400 words**
- Overlap: **50 words**

This improves semantic retrieval and reduces information loss.

### 3️⃣ Embedding & Retrieval
- Job description and resume chunks are converted into embeddings
- Cosine similarity is used to find the **top-K most relevant chunks**
- Low-similarity chunks are discarded

### 4️⃣ RAG + LLM Reasoning
- Only retrieved chunks are passed to the LLM
- The LLM is instructed to:
  - Use resume context only
  - Avoid assumptions
  - Clearly state missing information

### 5️⃣ Structured Output Parsing
- LLM output follows a strict format
- Results are parsed into structured fields

---

## 🛡️ Hallucination & Quality Control

### Why hallucinations can happen
- LLMs may generate confident but incorrect answers
- Missing resume information
- Overly broad prompts

### Guardrails Implemented

1. **Source-grounded RAG**  
   The LLM only sees retrieved resume chunks, not the full resume.

2. **Similarity Threshold Filtering**  
   Chunks below a similarity score threshold are ignored.

3. **Strict Prompt Constraints**  
   The LLM is instructed not to assume skills.

4. **Deterministic Generation**  
   No randomness in outputs.

---

## 🚀 Advanced Capability Implemented

### ✔ Multi-resume Screening
- Multiple resumes can be uploaded at once
- Each resume is independently evaluated

### Why this was chosen
- Matches real-world hiring scenarios
- Demonstrates scalable RAG design

### Trade-offs
- More resumes → more embedding computation

### Limitations
- Quality depends on resume formatting
- Image-based PDFs require OCR (not included)

---

## ▶️ How to Run the Project

### Step 1: Install Ollama
Download and install Ollama from:
```
https://ollama.com
```
Verify installation:
```bash
ollama --version
```

### Step 2: Download a Free LLM Model
```bash
ollama pull mistral
```
(Alternative: `ollama pull llama3`)

### Step 3: Start Ollama
```bash
ollama run mistral
```
Exit with:
```
/bye
```

### Step 4: Python Environment Setup
```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

### Step 5: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 6: Run the Application
```bash
streamlit run app.py
```
Open in browser:
```
http://localhost:8501
```

---

## 🧪 Example Output

- **Match Score:** 78 / 100
- **Matched Skills:** Java, React, MongoDB
- **Missing Skills:** AWS, System Design
- **Decision:** Shortlist
- **Justification:** Candidate demonstrates relevant experience in MERN stack projects.


## 🔮 Future Improvements
- Resume ranking & candidate comparison table
- OCR for scanned resumes
- Feedback loop for recruiter corrections
- ATS integration
- Skill synonym expansion

---

## ✅ Conclusion
This project demonstrates a **production-style AI system** using:
- RAG
- Local LLMs
- Hallucination control
- Clean system design

It is **cost-free**, **scalable**, and ideal for academic demonstrations.

---

**Author:** Pratyaksh Bhandari  
**Project Type:** AI Prototyping Project
