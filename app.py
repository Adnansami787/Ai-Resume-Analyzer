
import streamlit as st
import pandas as pd

from modules.authentication import login_user

from modules.database import (
    get_all_users,
    get_all_companies,
    add_company,
    delete_company
)

from modules.resume_parser import extract_text
from modules.skill_extractor import extract_skills

from modules.job_matcher import (
    compare_skills,
    calculate_text_similarity,
    calculate_semantic_similarity
)

from modules.recommendations import generate_recommendations
from modules.pdf_report import generate_pdf_report


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# =====================================
# CUSTOM CSS STYLING
# =====================================

st.markdown("""
<style>

.stApp {
    background: #f0f4fa !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1100px;
}

h1 {
    color: #12345a !important;
    font-size: 42px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #1e4b7a !important;
    font-weight: 700 !important;
}

.stButton > button {
    background-color: #2563eb !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    padding: 12px 25px !important;
    font-weight: 700 !important;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #1d4ed8 !important;
    color: white !important;
    border: none !important;
}

[data-testid="stFileUploader"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #dbe4f0;
}

.stTextArea textarea {
    border-radius: 10px !important;
    border: 1px solid #cbd5e1 !important;
}

[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #dbe4f0;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# USER AUTHENTICATION
# =====================================

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


# =====================================
# LOGIN SCREEN
# =====================================

if not st.session_state.authenticated:

    st.title("AI Resume Analyzer")
    st.subheader("User Login")

    with st.form("login_form"):

        email = st.text_input("Email Address")

        password = st.text_input(
            "Password",
            type="password"
        )

        login_button = st.form_submit_button("Login")

    if login_button:

        success, result = login_user(email, password)

        if success:

            st.session_state.authenticated = True
            st.session_state.user = result

            st.rerun()

        else:
            st.error(result)

    st.stop()


# =====================================
# AUTHENTICATED USER
# =====================================

user = st.session_state.user

st.sidebar.write(f"Welcome, {user['full_name']}")
st.sidebar.write(f"Role: {user['role']}")


# =====================================
# LOGOUT BUTTON
# =====================================

if st.sidebar.button("Logout"):

    st.session_state.authenticated = False
    st.session_state.pop("user", None)

    st.rerun()


# =====================================
# ADMIN DASHBOARD NAVIGATION
# =====================================

st.sidebar.divider()

if user["role"] == "Admin":

    page = st.sidebar.radio(
        "Dashboard Navigation",
        [
            "Resume Analyzer",
            "User Management",
            "Company Management"
        ]
    )

else:

    page = "Resume Analyzer"


# =====================================
# USER MANAGEMENT
# =====================================

if page == "User Management":

    if "manage_users" not in user["permissions"]:

        st.error(
            "You do not have permission to access this page."
        )

        st.stop()

    st.title("User Management")

    st.write("View all registered users.")

    users = get_all_users()

    if users:

        users_df = pd.DataFrame(
            users,
            columns=[
                "User ID",
                "Name",
                "Email ID",
                "Role",
                "Registration Date"
            ]
        )

        users_df.insert(
            0,
            "Serial No.",
            range(1, len(users_df) + 1)
        )

        st.dataframe(
            users_df,
            use_container_width=True,
            hide_index=True
        )

        st.success(
            f"Total registered users: {len(users_df)}"
        )

    else:

        st.info("No registered users found.")

    st.stop()


# =====================================
# COMPANY MANAGEMENT
# =====================================

if page == "Company Management":

    if "manage_companies" not in user["permissions"]:

        st.error(
            "You do not have permission to access this page."
        )

        st.stop()

    st.title("Company Management")

    # ADD COMPANY

    st.subheader("Add New Company")

    with st.form("add_company_form"):

        company_name = st.text_input("Company Name")

        company_email = st.text_input("Company Email")

        company_address = st.text_area("Company Address")

        submit_company = st.form_submit_button(
            "Add Company"
        )

        if submit_company:

            success, message = add_company(
                company_name,
                company_email,
                company_address
            )

            if success:

                st.success(message)
                st.rerun()

            else:

                st.error(message)

    st.divider()

    # REGISTERED COMPANIES

    st.subheader("Registered Companies")

    companies = get_all_companies()

    if companies:

        companies_df = pd.DataFrame(
            companies,
            columns=[
                "Company ID",
                "Company Name",
                "Email",
                "Address",
                "Registration Date"
            ]
        )

        companies_df.insert(
            0,
            "Serial No.",
            range(1, len(companies_df) + 1)
        )

        st.dataframe(
            companies_df,
            use_container_width=True,
            hide_index=True
        )

        st.success(
            f"Total companies: {len(companies_df)}"
        )

    else:

        st.info("No companies registered yet.")

    st.divider()

    # DELETE COMPANY

    st.subheader("Delete Company")

    companies = get_all_companies()

    if companies:

        company_options = {
            f"{company[1]} (ID: {company[0]})": company[0]
            for company in companies
        }

        selected_company = st.selectbox(
            "Select company to delete",
            list(company_options.keys())
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this company."
        )

        if st.button("Delete Selected Company"):

            if confirm_delete:

                company_id = company_options[selected_company]

                success, message = delete_company(company_id)

                if success:

                    st.success(message)
                    st.rerun()

                else:

                    st.error(message)

            else:

                st.warning(
                    "Please confirm before deleting."
                )

    else:

        st.info("No companies available to delete.")

    st.stop()


# =====================================
# RESUME ANALYZER ACCESS
# =====================================

if page == "Resume Analyzer":

    if "analyze_resume" not in user["permissions"]:

        st.error(
            "You do not have permission to analyze resumes."
        )

        st.stop()


# =====================================
# AI RESUME ANALYZER
# =====================================

st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume and compare it with a job description "
    "using skill matching, NLP and AI semantic similarity."
)


# =====================================
# RESUME UPLOAD
# =====================================

st.subheader("Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf", "docx"]
)


# =====================================
# JOB DESCRIPTION
# =====================================

st.subheader("Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200
)


# =====================================
# ANALYZE RESUME
# =====================================

if st.button("Analyze Resume"):

    if uploaded_file is None:

        st.warning("Please upload a resume.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            # EXTRACT RESUME TEXT

            resume_text = extract_text(uploaded_file)

            if not resume_text.strip():

                st.warning(
                    "No readable text found in this resume."
                )

                st.stop()

            st.success(
                "Resume text extracted successfully!"
            )

            # DISPLAY RESUME TEXT

            st.subheader("Extracted Resume Text")

            st.text_area(
                "Your resume content:",
                value=resume_text,
                height=250
            )

            st.write(
                "Total words:",
                len(resume_text.split())
            )

            # EXTRACT RESUME SKILLS

            resume_skills = extract_skills(resume_text)

            st.subheader("Skills Found in Your Resume")

            if resume_skills:

                st.success(
                    f"Found {len(resume_skills)} skills!"
                )

                st.write(", ".join(resume_skills))

            else:

                st.warning(
                    "No matching skills found in resume."
                )

            # EXTRACT JOB SKILLS

            job_skills = extract_skills(job_description)

            st.subheader("Skills Required by the Job")

            if not job_skills:

                st.warning(
                    "No recognized skills found in the job description."
                )

                st.stop()

            st.write(", ".join(job_skills))

            # =================================
            # SKILL COMPARISON
            # =================================

            matched_skills, missing_skills, percentage = (
                compare_skills(
                    resume_skills,
                    job_skills
                )
            )

            # =================================
            # TF-IDF SIMILARITY
            # =================================

            nlp_percentage = calculate_text_similarity(
                resume_text,
                job_description
            )

            # =================================
            # AI SEMANTIC SIMILARITY
            # =================================

            with st.spinner(
                "AI is analyzing the meaning of your resume and job description..."
            ):

                ai_percentage = calculate_semantic_similarity(
                    resume_text,
                    job_description
                )

            # =================================
            # MATCH DASHBOARD
            # =================================

            st.divider()

            st.subheader("Resume Match Results")

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.metric(
                    "Job Match Percentage",
                    f"{percentage}%"
                )

            with col2:

                st.metric(
                    "Matched Skills",
                    len(matched_skills)
                )

            with col3:

                st.metric(
                    "Missing Skills",
                    len(missing_skills)
                )

            with col4:

                st.metric(
                    "TF-IDF Similarity",
                    f"{nlp_percentage}%"
                )

            # =================================
            # AI SEMANTIC SCORE
            # =================================

            st.subheader("🤖 AI Semantic Analysis")

            st.metric(
                "AI Semantic Similarity",
                f"{ai_percentage}%"
            )

            st.progress(
                ai_percentage / 100
            )

            st.caption(
                "AI Semantic Similarity uses a pretrained "
                "Sentence Transformer model to compare the "
                "meaning of resume content and job requirements."
            )

            # =================================
            # SKILL MATCH PROGRESS
            # =================================

            st.subheader("Skill Match Progress")

            st.progress(
                percentage / 100
            )

            st.caption(
                "Job Match Percentage measures detected skill overlap. "
                "TF-IDF measures word-based text similarity. "
                "AI Semantic Similarity measures semantic similarity. "
                "None of these scores represents a hiring probability."
            )

            # =================================
            # SKILL COMPARISON
            # =================================

            st.subheader("Skill Comparison")

            matched_col, missing_col = st.columns(2)

            with matched_col:

                st.markdown("#### ✅ Matched Skills")

                if matched_skills:

                    for skill in matched_skills:

                        st.write("✅", skill)

                else:

                    st.write("No matching skills found.")

            with missing_col:

                st.markdown("#### ❌ Missing Skills")

                if missing_skills:

                    for skill in missing_skills:

                        st.write("❌", skill)

                else:

                    st.success(
                        "All detected job skills are present!"
                    )

            # =================================
            # RECOMMENDATIONS
            # =================================

            st.subheader(
                "Resume Improvement Suggestions"
            )

            suggestions = generate_recommendations(
                resume_text,
                missing_skills
            )

            if suggestions:

                for suggestion in suggestions:

                    st.info("💡 " + suggestion)

            else:

                st.info("No recommendations available.")

            # =================================
            # PDF REPORT
            # =================================

            st.subheader("Download Your Report")

            pdf_file = generate_pdf_report(
                percentage,
                nlp_percentage,
                ai_percentage,
                matched_skills,
                missing_skills,
                suggestions
            )

            st.download_button(
                label="📥 Download Analysis Report",
                data=pdf_file,
                file_name="AI_Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )

            st.caption(
                "Your PDF report includes Job Match Percentage, "
                "TF-IDF Text Similarity, AI Semantic Similarity, "
                "Matched Skills, Missing Skills and Recommendations."
            )

        except Exception as e:

            st.error(
                f"Resume analysis failed: {e}"
            )

            st.exception(e)
