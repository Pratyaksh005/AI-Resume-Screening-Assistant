# ===========================================
# Checking if ollama is installed or not...
# ===========================================
import subprocess
import sys

def check_ollama():
    try:
        subprocess.run(
            ["ollama", "list"],
            check=True,
            capture_output=True
        )
    except Exception:
        print("❌ Ollama is not installed or not running.")
        print("➡️ Please install Ollama and run: ollama pull mistral")
        sys.exit(1)

check_ollama()

# ============================
# app.py
# ============================
import streamlit as st
from rag import screen_resumes

st.set_page_config(page_title="Resume Screening Assistant", layout="wide")

st.title("📄 AI Resume Screening Assistant (RAG)")
st.caption("Source-grounded resume screening with hallucination control")

job_desc = st.text_area("Paste Job Description", height=220)

uploaded_files = st.file_uploader(
    "Upload Resume PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("🔍 Screen Resumes"):
    if not job_desc.strip() or not uploaded_files:
        st.warning("Please provide a job description and at least one resume.")
    else:
        with st.spinner("Analyzing resumes..."):
            results = screen_resumes(uploaded_files, job_desc)

        st.divider()
        for res in results:
            st.subheader(res["candidate"])
            st.metric("Match Score", f"{res['match_score']} / 100")
            st.write("**Matched Skills:**", ", ".join(res["matched_skills"]))
            st.write("**Missing Skills:**", ", ".join(res["missing_skills"]))
            st.write("**Decision:**", res["decision"])
            st.write("**Justification:**")
            st.info(res["justification"])
