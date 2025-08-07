# Candidate Recommendation Engine

This is a simple web application that helps match candidate resumes to a job description based on semantic relevance.

## 🔍 What It Does

- Takes a **job description** as input
- Accepts multiple **resumes** (TXT or PDF)
- Computes **semantic similarity** between job and each resume using OpenAI embeddings
- Ranks and displays the **top matching candidates**
- (Optional) Uses GPT to generate a short **summary explaining fit**

## 🧠 How It Works

- Embeddings: `text-embedding-3-small` model from OpenAI
- Similarity: Cosine similarity from `scikit-learn`
- Summary: Generated via `gpt-3.5-turbo` (optional)
- UI: Built with `Streamlit`

## 🛠 Tech Stack

- Python
- Streamlit
- OpenAI API
- scikit-learn
- PyPDF2

## 🚀 How to Run

1. Clone this repo
2. Install dependencies:  
   `pip install -r requirements.txt`
3. Set your OpenAI API key as an environment variable:  
   `export OPENAI_API_KEY=your_key_here`
4. Run the app:  
   `streamlit run app.py`

## 📁 File Structure

- `app.py` – Streamlit UI
- `engine.py` – Core logic (embeddings, matching, summarization)
- `tests/` – Unit tests for logic
- `requirements.txt` – Dependencies

## 📌 Notes

- Summarization is optional and can be commented out
- Embedding + similarity logic is modular for reuse
