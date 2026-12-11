from nlp.pos_tagger import SPACY_AVAILABLE, _NLP

def dependency_analysis(text):
    if not SPACY_AVAILABLE:
        return {"available": False, "items": [], "message": "Install the spaCy English model to enable dependency analysis."}
    doc = _NLP(text)
    return {
        "available": True,
        "items": [{"word": token.text, "dependency": token.dep_,
                   "head": token.head.text} for token in doc if not token.is_space]
    }

def simple_cfg_demo(sentence):
    """Small teaching/demo grammar; not a general-purpose grammar checker."""
    try:
        from nltk import CFG
        from nltk.parse import ChartParser
        grammar = CFG.fromstring("""
            S -> NP VP
            NP -> Det N | Pron
            VP -> V NP | V
            Det -> 'the' | 'a'
            N -> 'student' | 'book' | 'teacher'
            Pron -> 'I' | 'you' | 'we' | 'they'
            V -> 'read' | 'write' | 'study'
        """)
        parser = ChartParser(grammar)
        tokens = [word.lower() for word in sentence.split()]
        trees = list(parser.parse(tokens))
        return {"available": True, "parsed": bool(trees),
                "tree": str(trees[0]) if trees else "No parse found for the small demo grammar."}
    except Exception:
        return {"available": False, "parsed": False, "tree": "NLTK CFG demo unavailable."}
