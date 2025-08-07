import streamlit as st
from engine import process_resumes

st.title("🔍 Candidate Recommendation Engine")

job_desc = st.text_area("Enter Job Description")

uploaded_files = st.file_uploader("Upload Resumes (TXT or PDF)", accept_multiple_files=True)

if st.button("Match Candidates"):
    if job_desc and uploaded_files:
        results = process_resumes(job_desc, uploaded_files)
        st.subheader("Top Matches:")
        for res in results:
            st.write(f"**{res['name']}** - Score: {res['score']:.2f}")
            st.write(res['summary'])
    else:
        st.warning("Please provide a job description and upload resumes.")
