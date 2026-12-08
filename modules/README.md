# AI Resume Analyzer

## 1. Project Overview
Email:adnanbhai09990@gmail.com
password:adnan2578

The **AI Resume Analyzer** is a Python-based application developed using Streamlit and Natural Language Processing (NLP) techniques. It analyzes a candidate's resume against a specific job description to evaluate how closely the candidate's qualifications match the job requirements.

The system extracts information from PDF and DOCX resumes, identifies skills, detects missing skills, calculates similarity scores, and provides recommendations to improve the resume.

It also includes user authentication, role-based access control, company management, and PDF report generation.

## 2. Problem Statement

Job seekers often struggle to understand whether their resumes meet the requirements of a particular job. Manually comparing resumes with job descriptions is time-consuming and may not clearly identify missing skills or areas for improvement.

Recruiters also spend considerable time reviewing resumes individually.

Our project addresses these problems by automating resume analysis using NLP and AI techniques.

## 3. Project Objectives

- Automate resume analysis.
- Extract text from PDF and DOCX files.
- Identify technical and professional skills.
- Compare resume skills with job requirements.
- Calculate resume and job description similarity.
- Identify matched and missing skills.
- Generate personalized improvement suggestions.
- Generate downloadable PDF analysis reports.
- Implement secure user authentication and authorization.
- Manage users and companies through an admin interface.

## 4. Key Features

### Resume Analysis
- Upload resumes in PDF and DOCX formats.
- Extract resume text automatically.
- Analyze resume content against a job description.

### Skill Extraction
- Identify skills from resumes.
- Identify required skills from job descriptions.
- Compare the two sets of skills.

### Job Matching
- Calculate skill match percentage.
- Display matched skills.
- Display missing skills.

### NLP and AI Similarity Analysis
- TF-IDF text similarity.
- Cosine similarity.
- AI-based semantic similarity using Sentence Transformers.

### Resume Recommendations
- Identify missing skills.
- Provide suggestions to improve resume content.
- Help candidates understand areas requiring improvement.

### PDF Report Generation
- Generate downloadable PDF reports.
- Include match percentage and similarity scores.
- Include matched skills, missing skills, and recommendations.

### Authentication and Authorization
- User registration and login.
- Password hashing.
- Admin and User roles.
- Role-based permissions.
- User management.
- Company management.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| SQLite | Database |
| Pandas | Data handling |
| NumPy | Numerical operations |
| PyPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| Scikit-learn | TF-IDF and cosine similarity |
| Sentence Transformers | Semantic similarity |
| ReportLab | PDF report generation |
| HTML/CSS | Interface styling |

## 6. How the System Works

1. The user logs into the application.
2. The user uploads a resume in PDF or DOCX format.
3. The user enters a job description.
4. The system extracts text from the resume.
5. The system extracts skills from the resume and job description.
6. The system compares the extracted skills.
7. TF-IDF and cosine similarity calculate textual similarity.
8. Sentence Transformers calculate semantic similarity.
9. The system identifies matched and missing skills.
10. The recommendation module generates improvement suggestions.
11. The user can download the analysis report as a PDF.

## 7. Understanding TF-IDF

TF-IDF stands for **Term Frequency–Inverse Document Frequency**.

It is an NLP technique used to measure the importance of words in documents.

It consists of two components:

- **Term Frequency (TF):** Measures how frequently a word appears in a document.
- **Inverse Document Frequency (IDF):** Measures how important or uncommon a word is across a collection of documents.

Formula:

TF-IDF = TF × IDF

In our project, TF-IDF converts resume and job description text into numerical vectors. Cosine similarity then compares these vectors to calculate textual similarity.

## 8. AI Semantic Similarity

Our project also uses Sentence Transformers to calculate semantic similarity.

Unlike TF-IDF, which mainly focuses on word frequency and textual patterns, semantic similarity uses sentence embeddings to capture the meaning of text.

This helps identify related content even when the exact words are different.

For example:

- Resume: "Developed predictive models using Python."
- Job description: "Experience in machine learning and predictive analytics."

These sentences may have related meanings despite using different words.

## 9. Database Design

The project uses SQLite and contains three main tables.

### Company Table

Stores company information.

| Column | Description |
|---|---|
| company_id | Primary key |
| company_name | Company name |
| email | Company email |
| address | Company address |
| created_at | Creation date |

### User Role Table

Stores user roles and permissions.

| Column | Description |
|---|---|
| role_id | Primary key |
| role_name | Admin or User |
| permissions | User permissions |

### User Table

Stores registered user information.

| Column | Description |
|---|---|
| user_id | Primary key |
| full_name | User's name |
| email | User email |
| password_hash | Hashed password |
| company_id | Foreign key |
| role_id | Foreign key |

### Database Relationships

- One company can be associated with multiple users.
- One role can be assigned to multiple users.
- Each user is assigned a role.
- Foreign keys maintain relationships between the tables.

## 10. Authentication and Authorization

The application implements authentication and role-based authorization.

**Authentication:** Verifies the identity of a user through email and password.

**Authorization:** Determines which features a user is allowed to access.

### Admin Permissions
- Manage users.
- Manage companies.
- Analyze resumes.
- View reports.

### User Permissions
- Analyze resumes.
- View reports.

Passwords are stored using PBKDF2-HMAC-SHA256 hashing with individual random salts.

## 11. Project Folder Structure

```text
AI Resume Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── authentication.py
│   ├── database.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── job_matcher.py
│   ├── recommendations.py
│   └── pdf_report.py
│
├── data/
│   └── resume_analyzer.db
│
├── assets/
│
└── .venv/
```

## 12. Installation and Setup

### Step 1: Install Python

Install Python on your computer.

### Step 2: Open the Project

Open the project folder in Visual Studio Code.

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

Make sure `reportlab` is included in requirements.txt for PDF report generation.

### Step 6: Initialize the Database

```bash
python -m modules.database
```

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 13. Requirements.txt

The project dependencies should include:

```text
streamlit
pypdf
python-docx
scikit-learn
pandas
numpy
sentence-transformers
reportlab
```

## 14. Development Status

| Feature | Status |
|---|---|
| Streamlit interface | Implemented |
| PDF resume upload | Implemented |
| DOCX resume upload | Implemented |
| Resume text extraction | Implemented |
| Skill extraction | Implemented |
| Skill matching | Implemented |
| TF-IDF similarity | Implemented |
| AI semantic similarity | Implemented |
| Missing skill detection | Implemented |
| Resume recommendations | Implemented |
| PDF report generation | Tested successfully |
| SQLite database structure | Implemented |
| User registration | Tested successfully |
| User login | Tested successfully |
| Password hashing | Implemented |
| Admin and User roles | Implemented |
| User management | Implemented in code |
| Company management | Implemented in code |
| Role-based access testing | Pending |
| Final system testing | Pending |

## 15. Limitations

- Analysis accuracy depends on the quality of the uploaded resume and job description.
- Skill extraction may not recognize every technical or professional skill.
- Similarity scores do not guarantee that a candidate will be selected for a job.
- Semantic similarity depends on the underlying language model.
- The system does not replace professional recruitment decisions.
- Authorization and direct-access protection require final testing.

## 16. Expected Outcome

The expected outcome is an AI-powered resume analysis application that helps job seekers understand their compatibility with job requirements.

It provides a structured analysis of skills, textual similarity, semantic similarity, missing skills, and recommendations, while giving administrators tools to manage users and companies.

## 17. Conclusion

The AI Resume Analyzer demonstrates how Python, NLP, machine learning, and AI-based semantic analysis can be combined to solve a practical problem in recruitment and career development.

The project reduces manual resume comparison effort and provides candidates with useful information to improve their job readiness.

## 18. Academic Information

**Project Name:** AI Resume Analyzer  
**Department:** Computer Science and Engineering (CSE)  
**University:** International Islamic University Chittagong  
**Development Environment:** Visual Studio Code  
**Programming Language:** Python  
**Framework:** Streamlit  
**Database:** SQLite

---

**End of README**
