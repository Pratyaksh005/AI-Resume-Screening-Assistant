from ingest import extract_text_from_pdf, chunk_text
from sentence_transformers import SentenceTransformer
from typing import List, Dict
import numpy as np
import requests

# Embeddings (free & local)
embedder = SentenceTransformer("all-MiniLM-L6-v2")

SIMILARITY_THRESHOLD = 0.35
TOP_K = 5

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def retrieve_relevant_chunks(
    chunks: List[str],
    jd_embedding: np.ndarray
) -> List[str]:

    embeddings = embedder.encode(chunks)
    scored_chunks = []

    for chunk, emb in zip(chunks, embeddings):
        score = cosine_similarity(jd_embedding, emb)
        if score >= SIMILARITY_THRESHOLD:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(reverse=True, key=lambda x: x[0])
    return [c for _, c in scored_chunks[:TOP_K]]


def call_llm(prompt: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    return response.json()["response"].strip()


def parse_llm_response(response: str) -> Dict:
    parsed = {
        "match_score": 0,
        "matched_skills": [],
        "missing_skills": [],
        "decision": "Reject",
        "justification": response
    }

    lines = response.split("\n")

    for line in lines:
        line = line.strip()

        if line.lower().startswith("match score"):
            digits = "".join(filter(str.isdigit, line))
            parsed["match_score"] = int(digits) if digits else 0

        elif line.lower().startswith("matched skills"):
            skills = line.split(":", 1)[1]
            parsed["matched_skills"] = [
                s.strip() for s in skills.split(",") if s.strip()
            ]

        elif line.lower().startswith("missing skills"):
            skills = line.split(":", 1)[1]
            parsed["missing_skills"] = [
                s.strip() for s in skills.split(",") if s.strip()
            ]

        elif line.lower().startswith("decision"):
            parsed["decision"] = line.split(":", 1)[1].strip()

        elif line.lower().startswith("justification"):
            parsed["justification"] = line.split(":", 1)[1].strip()

    return parsed


def screen_resumes(files, job_desc: str) -> List[Dict]:
    jd_embedding = embedder.encode(job_desc)
    results = []

    for file in files:
        resume_text = extract_text_from_pdf(file)
        chunks = chunk_text(resume_text)
        relevant_chunks = retrieve_relevant_chunks(chunks, jd_embedding)

        if not relevant_chunks:
            results.append({
                "candidate": file.name,
                "match_score": 0,
                "matched_skills": [],
                "missing_skills": [],
                "decision": "Reject",
                "justification": "Insufficient resume information for this role."
            })
            continue

        context = "\n".join(relevant_chunks)

        prompt = f"""
You are an enterprise resume screening assistant.

RULES:
- Use ONLY the resume context
- Do NOT assume skills
- Say 'Not found in resume' if missing
- If Match Score is below 50. Decision should be Rejected and justification should be "Candidate rejected due to low match score (matchscore/100)"

Job Description:
{job_desc}

Resume Context:
{context}

Return STRICTLY in this format:

Match Score: <number>
Matched Skills: skill1, skill2
Missing Skills: skill1, skill2
Decision: Shortlist or Reject
Justification: <2-3 lines>
"""

        raw_answer = call_llm(prompt)
        parsed = parse_llm_response(raw_answer)

        results.append({
            "candidate": file.name,
            "match_score": parsed["match_score"],
            "matched_skills": parsed["matched_skills"],
            "missing_skills": parsed["missing_skills"],
            "decision": parsed["decision"],
            "justification": parsed["justification"]
        })

    return results
