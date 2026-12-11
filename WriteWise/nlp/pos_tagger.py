try:
    import spacy
    _NLP = spacy.load("en_core_web_sm")
    SPACY_AVAILABLE = True
except Exception:
    _NLP = None
    SPACY_AVAILABLE = False

def tag_parts_of_speech(text):
    if not SPACY_AVAILABLE:
        return {"available": False, "items": [], "message": "spaCy English model is not installed."}
    doc = _NLP(text)
    return {
        "available": True,
        "items": [{"word": token.text, "tag": token.pos_, "detail": token.tag_}
                  for token in doc if not token.is_space]
    }
