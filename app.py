import streamlit as st
from model import calculate_similarity
from utils import extract_skills
import PyPDF2

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("🚀 AI Resume Screening & Job Matching System")

def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")
    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if resume_file:
        resume_text = extract_text_from_pdf(resume_file)
        st.success("Resume uploaded successfully!")

with col2:
    st.subheader("📋 Job Description")
    job_desc = st.text_area("Paste Job Description Here")

if st.button("🔍 Analyze Resume"):
    if resume_file and job_desc:

        score = calculate_similarity(resume_text, job_desc)

        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(job_desc)

        missing = list(set(jd_skills) - set(resume_skills))

        st.markdown("---")
        st.subheader(f"🎯 Match Score: {score}%")

        col3, col4, col5 = st.columns(3)

        with col3:
            st.write("### Resume Skills")
            st.write(resume_skills)

        with col4:
            st.write("### Job Skills")
            st.write(jd_skills)

        with col5:
            st.write("### Missing Skills")
            st.write(missing)

    else:
        st.warning("Upload resume and enter job description")