# 📄 AI Resume Screening System

A Streamlit web app that compares a PDF resume with a job description, shows how many of the required skills the resume covers, and lists the missing ones.

![Input screen](screenshots/Screenshot%202026-12-26%20201438.png)

![Result screen](screenshots/Screenshot%202026-12-26%20201452.png)

## 🎯 Features
- Upload a resume in PDF format
- Detect skills in both the resume and the job description
- Skill match score: share of the job's skills found in the resume
- Text similarity score using TF-IDF and cosine similarity
- Missing skill list with suggestions

## 🧠 Tech Stack
Python · Streamlit · scikit-learn · pypdf

## ⚙️ How It Works
1. `resume_parser.py` extracts text from the PDF
2. `nlp_utils.py` finds skills using whole-word keyword matching
3. `matcher.py` calculates the scores and missing skills
4. `app.py` shows the results in the web app

## 🖥️ Run Locally
```bash
git clone https://github.com/MahalakshmiGowthaman/resume-screening-system.git
cd resume-screening-system
pip install -r requirements.txt
streamlit run app.py
```

## ⚠️ Limitations
- Only skills in the predefined list are detected
- Keyword matching does not understand context or skill level
- Scanned (image-only) PDFs are not supported

## 📌 Future Improvements
- Semantic matching with sentence embeddings
- Ranking multiple resumes
- Downloadable report

## 👩‍💻 Author
Mahalakshmi — B.Tech Artificial Intelligence and Data Science
