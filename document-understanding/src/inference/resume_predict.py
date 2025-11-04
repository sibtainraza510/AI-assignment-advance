import io
import re
import PyPDF2
import spacy
from fuzzywuzzy import fuzz

nlp = spacy.load("en_core_web_sm")

EMAIL_RE = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
PHONE_RE = re.compile(r"(\+?\d{1,3}[-.\s]?)?(\(?\d{2,4}\)?[-.\s]?)?\d{3,4}[-.\s]?\d{3,4}")
YEAR_RE = re.compile(r"\b(19|20)\d{2}\b")

SKILL_KEYWORDS = [
    "python","java","c++","c","javascript","react","node","sql",
    "html","css","ml","ai","deep learning","tensorflow","pytorch",
    "data analysis","git","docker","aws","azure","linux"
]
EDU_KEYWORDS = ["btech","b.e","mtech","bsc","msc","mba","phd","diploma","bachelor","master"]

# Extract text
def extract_text(file_bytes: bytes):
    reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
    text = ""
    for page in reader.pages:
        try:
            text += page.extract_text() + "\n"
        except Exception:
            pass
    return text.strip()

def extract_emails(text):
    return list(set(EMAIL_RE.findall(text)))

def extract_phones(text):
    raw = PHONE_RE.findall(text)
    cleaned = ["".join(r).strip() for r in raw if "".join(r).strip()]
    return list(set(cleaned))

def extract_name(text):
    head = text[:1500]
    doc = nlp(head)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return None

def extract_skills(text):
    text_lower = text.lower()
    found = [skill for skill in SKILL_KEYWORDS if skill in text_lower]
    return list(set(found))

def extract_education(text):
    text_lower = text.lower()
    found = [edu for edu in EDU_KEYWORDS if edu in text_lower]
    return list(set(found))

def estimate_experience_years(text):
    years = [int(y) for y in YEAR_RE.findall(text)]
    if len(years) >= 2:
        return max(years) - min(years)
    return None

# ---- Score Computation ----
def score_resume(info: dict):
    completeness = sum([1 if info.get(k) else 0 for k in ["name","email","phone"]]) / 3 * 25
    skills_score = min(len(info.get("skills", [])) * 5, 35)
    exp_score = min((info.get("experience_years") or 0) * 3, 25)
    edu_score = 15 if info.get("education") else 5
    total = round(completeness + skills_score + exp_score + edu_score, 2)
    return {
        "total_score": total,
        "completeness": completeness,
        "skills": skills_score,
        "experience": exp_score,
        "education": edu_score
    }

# ---- Main handler ----
def analyze_resume(file_bytes: bytes):
    text = extract_text(file_bytes)
    info = {
        "name": extract_name(text),
        "email": extract_emails(text),
        "phone": extract_phones(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience_years": estimate_experience_years(text)
    }
    scores = score_resume(info)
    info.update(scores)
    return info
