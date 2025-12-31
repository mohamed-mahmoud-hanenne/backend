import re
import spacy

nlp = spacy.load("fr_core_news_sm")

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(
    r"(\+?\d{1,3}[\s.-]?)?(\(?\d{2,3}\)?[\s.-]?)?\d{2,3}[\s.-]?\d{2,3}[\s.-]?\d{2,3}"
)

# Liste skills (tu peux l’étendre)
SKILLS = [
    "python","java","spring","spring boot","angular","react","flask","fastapi",
    "sql","postgresql","mysql","mongodb","docker","git","linux",
    "machine learning","deep learning","nlp","computer vision",
    "power bi","tableau","excel"
]

def extract_email(text: str) -> str:
    m = EMAIL_RE.search(text)
    return m.group(0) if m else ""

def extract_phone(text: str) -> str:
    m = PHONE_RE.search(text)
    return m.group(0).strip() if m else ""

def extract_name(text: str) -> str:
    # on regarde seulement le début du CV (souvent le nom est en haut)
    doc = nlp(text[:2000])
    persons = [ent.text.strip() for ent in doc.ents if ent.label_ == "PER"]
    return persons[0] if persons else ""

def extract_location(text: str) -> str:
    doc = nlp(text[:3000])
    locs = [ent.text.strip() for ent in doc.ents if ent.label_ in ("LOC", "GPE")]
    return locs[0] if locs else ""

def extract_skills(text: str) -> list[str]:
    t = text.lower()
    found = [s for s in SKILLS if s in t]
    return sorted(set(found))

def extract_all(text: str) -> dict:
    return {
        "full_name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "location": extract_location(text),
        "skills": extract_skills(text),
    }
