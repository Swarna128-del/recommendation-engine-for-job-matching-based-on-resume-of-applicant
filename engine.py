import openai
import os
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import PyPDF2

openai.api_key = os.getenv("OPENAI_API_KEY")

def read_file(file):
    if file.name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(file)
        return " ".join([page.extract_text() for page in reader.pages])
    else:
        return file.read().decode('utf-8')

def generate_embedding(text):
    response = openai.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

def generate_summary(job_desc, resume_text):
    prompt = f"Job: {job_desc}\nResume: {resume_text}\nWhy is this candidate a good fit?"
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=100
    )
    return response.choices[0].message.content.strip()

def process_resumes(job_desc, files):
    job_emb = np.array(generate_embedding(job_desc))
    candidates = []

    for file in files:
        resume_text = read_file(file)
        resume_emb = np.array(generate_embedding(resume_text))
        score = cosine_similarity([job_emb], [resume_emb])[0][0]
        summary = generate_summary(job_desc, resume_text)

        candidates.append({
            "name": file.name,
            "score": score,
            "summary": summary
        })

    sorted_candidates = sorted(candidates, key=lambda x: x["score"], reverse=True)
    return sorted_candidates[:5]
