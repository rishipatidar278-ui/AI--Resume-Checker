import streamlit as st
import PyPDF2
import docx
import spacy
from sklearn.feature_extraction.text import CountVectorizer

nlp = spacy.load("en_core_web_sm")

st.set_page_config(page_title="AI Resume Checker", layout="centered")
st.title("📄 AI Resume Checker Bot")

# Load skills
with open("skills.txt", "r") as f:
    SKILLS = f.read().split(",")

def extract_text(file):
    if file.type == "application/pdf":
        reader = PyPDF2.PdfReader(file)
        return " ".join([page.extract_text() for page in reader.pages])
    elif file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = docx.Document(file)
        return " ".join([para.text for para in doc.paragraphs])

def analyze_resume(text):
    doc = nlp(text.lower())
    found_skills = [skill for skill in SKILLS if skill.lower() in text.lower()]
    score = min(100, len(found_skills) * 5)

    suggestions = []
    if score < 60:
        suggestions.append("Add more relevant skills.")
    if "experience" not in text.lower():
        suggestions.append("Include work experience section.")
    if "education" not in text.lower():
        suggestions.append("Add education details.")

    return score, found_skills, suggestions

uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])

if uploaded_file:
    resume_text = extract_text(uploaded_file)
    score, skills, suggestions = analyze_resume(resume_text)

    st.subheader("📊 Resume Score")
    st.progress(score)
    st.write(f"**Score:** {score}/100")

    st.subheader("✅ Skills Found")
    st.write(", ".join(skills) if skills else "No relevant skills detected.")

    st.subheader("🛠 Suggestions")
    for s in suggestions:
        st.write("•", s)
