# src/preprocessing/text_cleaner.py
import re
import spacy
nlp = spacy.load('en_core_web_sm')


def normalize_text(text: str) -> str:
text = text.replace('\n', ' ').strip()
text = re.sub(r'\s+', ' ', text)
return text


def extract_entities_spacy(text: str):
doc = nlp(text)
return [(ent.text, ent.label_) for ent in doc.ents]