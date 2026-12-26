from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_skill_score(resume_skills, job_skills):
    """Percentage of the job's skills that are found in the resume."""
    if not job_skills:
        return 0.0
    matched = [s for s in job_skills if s in resume_skills]
    return round(len(matched) / len(job_skills) * 100, 2)


def calculate_text_similarity(resume_text, job_description):
    """TF-IDF + cosine similarity between the two full texts."""
    vectorizer = TfidfVectorizer(stop_words="english")
    try:
        tfidf_matrix = vectorizer.fit_transform([resume_text, job_description])
    except ValueError:  # no usable words in either text
        return 0.0
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return round(float(similarity[0][0]) * 100, 2)


def get_missing_skills(resume_skills, job_skills):
    return [s for s in job_skills if s not in resume_skills]
