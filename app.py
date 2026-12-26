import streamlit as st

from matcher import calculate_skill_score, calculate_text_similarity, get_missing_skills
from nlp_utils import extract_skills
from resume_parser import extract_text_from_pdf

st.set_page_config(page_title="Resume Screening System", layout="centered")

st.title("📄 AI Resume Screening System")
st.write("Upload your resume and paste a job description to see how well they match.")

# ---------------------------- SIDEBAR ----------------------------
st.sidebar.title("📄 Resume Screening System")
st.sidebar.info("Compare a resume with a job description")
st.sidebar.markdown("### 🚀 Features")
for feature in ["Skill Extraction", "Skill Match Score", "Missing Skills Detection", "Suggestions"]:
    st.sidebar.write(f"✔ {feature}")

# ---------------------------- INPUTS ----------------------------
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description", height=200)

# ---------------------------- ANALYSIS ----------------------------
if st.button("Analyze Resume"):
    if uploaded_file is None or not job_description.strip():
        st.warning("⚠️ Please upload a resume and enter a job description")
        st.stop()

    resume_text = extract_text_from_pdf(uploaded_file)
    if not resume_text.strip():
        st.error("No text found in this PDF. Scanned or image-only resumes are not supported.")
        st.stop()

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)
    missing_skills = get_missing_skills(resume_skills, job_skills)
    score = calculate_skill_score(resume_skills, job_skills)
    similarity = calculate_text_similarity(resume_text, job_description)

    st.markdown("## 📊 Resume Report")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🎯 Match Score")
        if job_skills:
            st.metric("Skill Match", f"{score}%")
            st.progress(int(score))
            if score >= 70:
                st.success("✅ Strong Match")
            else:
                st.error("❌ Weak Match")
        else:
            st.warning("No known skills found in the job description.")
        st.metric("Text Similarity (TF-IDF)", f"{similarity}%")

    with col2:
        st.markdown("### 🧩 Skills in Resume")
        st.write(", ".join(resume_skills) or "None found")

    if job_skills:
        st.markdown("---")
        st.markdown("### 💡 Missing Skills")
        if not missing_skills:
            st.success("Your resume mentions all the skills detected in this job 🎉")
        else:
            for skill in missing_skills:
                st.info(f"🔹 Add to your resume if you know it, or learn it: {skill}")
