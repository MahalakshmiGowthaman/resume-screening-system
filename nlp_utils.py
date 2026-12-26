import re

# Skill name -> the different ways it can be written
SKILLS_DB = {
    "python": ["python"],
    "java": ["java"],
    "c": ["c"],
    "c++": ["c++"],
    "sql": ["sql", "mysql", "postgresql"],
    "excel": ["excel"],
    "power bi": ["power bi", "powerbi"],
    "tableau": ["tableau"],
    "machine learning": ["machine learning"],
    "deep learning": ["deep learning"],
    "nlp": ["nlp", "natural language processing"],
    "data analysis": ["data analysis", "data analytics"],
    "data science": ["data science"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "matplotlib": ["matplotlib"],
    "streamlit": ["streamlit"],
    "scikit-learn": ["scikit-learn", "scikit learn", "sklearn"],
    "aws": ["aws", "amazon web services"],
    "cloud computing": ["cloud computing"],
    "github": ["github"],
    "statistics": ["statistics"],
}


def clean_text(text):
    """Lowercase the text and remove extra spaces and line breaks."""
    return re.sub(r"\s+", " ", text.lower())


def contains_word(text, word):
    """True only if the word appears on its own, not inside another word."""
    pattern = r"(?<![a-z0-9+#.\-])" + re.escape(word) + r"(?![a-z0-9+#\-]|\.[a-z0-9])"
    return re.search(pattern, text) is not None


def extract_skills(text):
    text = clean_text(text)
    return [
        skill
        for skill, variants in SKILLS_DB.items()
        if any(contains_word(text, v) for v in variants)
    ]
