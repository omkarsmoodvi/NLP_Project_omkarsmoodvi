import re

def clean_text(text):
    """Normalize whitespace while preserving punctuation and original wording."""
    return re.sub(r"\s+", " ", text).strip()

def tokenize(text):
    """A lightweight tokenizer that does not require downloaded NLTK data."""
    return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?|[0-9]+|[^\w\s]", text)

def word_count(text):
    return len(re.findall(r"\b[\w']+\b", text))

def sentence_count(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return len([part for part in parts if part]) if text.strip() else 0
