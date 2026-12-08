
from functools import lru_cache

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from sentence_transformers import SentenceTransformer


# ==========================================
# LOAD PRETRAINED AI MODEL
# ==========================================

@lru_cache(maxsize=1)
def load_ai_model():

    model = SentenceTransformer("all-MiniLM-L6-v2")

    return model


# ==========================================
# COMPARE RESUME SKILLS WITH JOB SKILLS
# ==========================================

def compare_skills(resume_skills, job_skills):

    resume_set = {
        skill.lower() for skill in resume_skills
    }

    job_set = {
        skill.lower() for skill in job_skills
    }

    matched_skills = [
        skill for skill in job_skills
        if skill.lower() in resume_set
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill.lower() not in resume_set
    ]

    if len(job_skills) > 0:

        percentage = (
            len(matched_skills) / len(job_skills)
        ) * 100

    else:
        percentage = 0

    return (
        matched_skills,
        missing_skills,
        round(percentage, 2)
    )


# ==========================================
# EXISTING TF-IDF TEXT SIMILARITY
# ==========================================

def calculate_text_similarity(resume_text, job_description):

    try:

        documents = [
            resume_text,
            job_description
        ]

        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        tfidf_matrix = vectorizer.fit_transform(
            documents
        )

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )

        return round(
            float(similarity[0][0]) * 100,
            2
        )

    except ValueError:

        return 0


# ==========================================
# NEW AI SEMANTIC SIMILARITY
# ==========================================

def calculate_semantic_similarity(
    resume_text,
    job_description
):

    if not resume_text.strip() or not job_description.strip():
        return 0

    model = load_ai_model()

    embeddings = model.encode(
        [
            resume_text,
            job_description
        ],
        normalize_embeddings=True
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    similarity_percentage = max(
        0,
        min(100, float(similarity) * 100)
    )

    return round(similarity_percentage, 2)
