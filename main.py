
import streamlit as st

from helpers import generate_pdf_report
from resume_parser import extract_text
from skill_extractor import extract_skills
from portfolio_scorer import calculate_portfolio_score
from project_analyzer import analyze_projects
from job_recommender import recommend_jobs
from ai_evaluator import evaluate_candidate


st.set_page_config(
    page_title="AI Portfolio Evaluator",
    page_icon="🤖",
    layout="wide"
)


st.title("🤖 AI Portfolio Evaluator")
st.subheader("Smart Portfolio Analysis Using AI")


# Navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["Home", "Portfolio Evaluation", "About"]
)


# HOME PAGE
if page == "Home":

    st.header("Welcome!")

    st.write(
        "Upload your resume to analyze your technical "
        "skills, projects and experience."
    )

    st.info("AI-powered portfolio evaluation system")


# PORTFOLIO EVALUATION PAGE
elif page == "Portfolio Evaluation":

    st.header("📄 Portfolio Evaluation")

    name = st.text_input("Enter Candidate Name")

    uploaded_file = st.file_uploader(
        "Upload Your Resume (PDF, DOCX, TXT)",
        type=["pdf", "docx", "txt"]
    )

    if st.button("Analyze Portfolio"):

        if not name.strip() or not uploaded_file:

            st.warning(
                "Please enter your name and upload a resume."
            )

        else:

            try:

                # Resume Text Extraction
                extracted_text = extract_text(uploaded_file)

                if not extracted_text.strip():

                    st.warning(
                        "No readable text found in resume."
                    )

                else:

                    st.success(
                        "Resume analyzed successfully!"
                    )

                    # Candidate Details
                    st.subheader("👤 Candidate Details")

                    st.write("Name:", name)
                    st.write("File:", uploaded_file.name)

                    st.divider()

                    # Resume Content
                    st.subheader("📄 Resume Content")

                    st.text_area(
                        "Extracted Text",
                        extracted_text,
                        height=200
                    )

                    # Technical Skills
                    st.subheader("💻 Technical Skills")

                    skills = extract_skills(extracted_text)

                    if skills:

                        total_skills = sum(
                            len(items)
                            for items in skills.values()
                        )

                        st.metric(
                            "Total Skills Detected",
                            total_skills
                        )

                        for category, items in skills.items():

                            with st.expander(
                                category,
                                expanded=True
                            ):

                                st.write(", ".join(items))

                    else:

                        st.warning(
                            "No matching technical skills found."
                        )

                    # Project Analysis
                    st.divider()

                    st.subheader("📂 Project Analysis")

                    project_result = analyze_projects(
                        extracted_text
                    )

                    st.write(
                        "**Project Level:**",
                        project_result["Project Level"]
                    )

                    st.write(
                        "**Project Keywords Found:**",
                        ", ".join(
                            project_result["Project Keywords"]
                        )
                        if project_result["Project Keywords"]
                        else "None"
                    )

                    # Portfolio Score
                    st.divider()

                    st.subheader("🏆 Portfolio Score")

                    scores = calculate_portfolio_score(
                        extracted_text,
                        skills
                    )

                    st.metric(
                        "Overall Portfolio Score",
                        f"{scores['Total Score']} / 100"
                    )

                    max_scores = {
                        "Technical Skills": 30,
                        "Projects": 25,
                        "Education": 15,
                        "Experience": 20,
                        "Certifications": 10
                    }

                    for category, maximum in max_scores.items():

                        score = scores[category]

                        st.write(
                            f"**{category}:** {score}/{maximum}"
                        )

                        st.progress(score / maximum)

                    # Job Recommendations
                    st.divider()

                    st.subheader("💼 Job Recommendations")

                    job_results = recommend_jobs(skills)

                    if job_results:

                        for job in job_results:

                            st.write(
                                f"### {job['Job Role']}"
                            )

                            st.write(
                                "**Matched Skills:**",
                                ", ".join(job["Matched Skills"])
                            )

                            st.progress(
                                job["Match Percentage"] / 100
                            )

                            st.write(
                                f"Match: {job['Match Percentage']}%"
                            )

                    else:

                        st.warning(
                            "No suitable job recommendations found."
                        )

                    # AI Evaluation
                    st.divider()

                    st.subheader("🤖 AI Evaluation")

                    evaluation = evaluate_candidate(
                        skills,
                        project_result,
                        scores
                    )

                    st.write("### 💪 Strengths")

                    for item in evaluation["Strengths"]:

                        st.success(item)

                    st.write("### ⚠️ Weaknesses")

                    for item in evaluation["Weaknesses"]:

                        st.warning(item)

                    st.write("### 📈 Improvement Suggestions")

                    for item in evaluation["Suggestions"]:

                        st.info(item)

                    # PDF Report Download
                    st.divider()

                    st.subheader(
                        "📄 Download Evaluation Report"
                    )

                    pdf_report = generate_pdf_report(
                        name,
                        uploaded_file.name,
                        skills,
                        project_result,
                        scores,
                        job_results,
                        evaluation
                    )

                    st.download_button(
                        label="Download PDF Report",
                        data=pdf_report,
                        file_name=f"{name}_Portfolio_Report.pdf",
                        mime="application/pdf"
                    )

            except Exception as e:

                st.error(f"Error: {e}")


# ABOUT PAGE
elif page == "About":

    st.header("About This Project")

    st.write("""
    AI Portfolio Evaluator is a Python-based application
    using Streamlit, Machine Learning and NLP.

    Features:

    - Resume Upload
    - Text Extraction
    - Technical Skill Detection
    - Project Analysis
    - Portfolio Scoring
    - Job Recommendations
    - AI Evaluation
    - PDF Evaluation Report
    """)
