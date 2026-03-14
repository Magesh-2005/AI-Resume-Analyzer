import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.resume_parser import extract_text_from_pdf
from utils.text_preprocessing import preprocess_text
from utils.similarity import calculate_similarity
from utils.skills_extractor import extract_skills

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("🤖 AI Resume Analyzer")

st.write("Upload your resume and compare it with a job description")

resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

job_description = st.text_area("Paste Job Description")

if st.button("Analyze Resume"):

    if resume_file and job_description:

        resume_text = extract_text_from_pdf(resume_file)

        resume_clean = preprocess_text(resume_text)
        job_clean = preprocess_text(job_description)

        score = calculate_similarity(resume_clean, job_clean)

        resume_skills = extract_skills(resume_text)
        job_skills = extract_skills(job_description)

        missing_skills = list(set(job_skills) - set(resume_skills))

        # Match score
        st.subheader("📊 Resume Match Score")
        st.progress(int(score))
        st.success(f"{score}% Match")

        col1, col2 = st.columns(2)

        # Resume skills
        with col1:
            st.subheader("✅ Skills Found in Resume")

            if resume_skills:
                for skill in resume_skills:
                    st.success(skill)
            else:
                st.info("No skills detected")

        # Missing skills
        with col2:
            st.subheader("⚠ Missing Skills")

            if missing_skills:
                for skill in missing_skills:
                    st.warning(skill)
            else:
                st.success("No missing skills")

        # Chart
        st.subheader("📈 Skills Comparison Chart")

        data = {
            "Category": ["Skills Found", "Missing Skills"],
            "Count": [len(resume_skills), len(missing_skills)]
        }

        df = pd.DataFrame(data)

        fig, ax = plt.subplots()

        ax.bar(df["Category"], df["Count"])

        ax.set_title("Resume Skills vs Missing Skills")

        st.pyplot(fig)

        # AI suggestions
        st.subheader("🧠 AI Resume Suggestions")

        if score > 80:
            st.success("Excellent! Your resume matches the job description very well.")
        elif score > 60:
            st.warning("Good match but your resume can be improved.")
        else:
            st.error("Your resume needs improvement for this role.")

        suggestions = []

        if "machine learning" in missing_skills:
            suggestions.append("Add Machine Learning projects to your resume")

        if "aws" in missing_skills:
            suggestions.append("Include AWS or cloud computing experience")

        if "tableau" in missing_skills:
            suggestions.append("Add Tableau or data visualization tools")

        if "scikit-learn" in missing_skills:
            suggestions.append("Mention experience with Scikit-learn library")

        if suggestions:
            for s in suggestions:
                st.write("✔", s)
        else:
            st.write("Your resume already contains most required skills.")

    else:
        st.warning("Please upload resume and enter job description")