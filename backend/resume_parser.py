import pdfplumber
import re

SKILLS = [
    "HTML", "CSS", "JavaScript", "React", "Python", "Flask",
    "SQL", "Git", "API", "Pandas", "NumPy", "Excel",
    "Data Visualization", "Statistics", "Responsive Design", "DSA"
]

SKILL_ALIASES = {
    "DSA": ["DSA", "Basic DSA", "Data Structures"],
    "API": ["API", "REST API", "REST"],
}


def extract_skills_from_resume(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    found_skills = []
    for skill in SKILLS:
        if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
            found_skills.append(skill)

    return list(set(found_skills))

