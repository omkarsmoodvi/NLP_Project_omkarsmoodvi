from spellchecker import SpellChecker
import re

_spell = SpellChecker()

def spelling_issues(text):
    """Return spelling suggestions for likely misspelled alphabetic tokens."""
    results = []
    for match in re.finditer(r"\b[A-Za-z]{2,}\b", text):
        word = match.group(0)
        lower = word.lower()

        # Avoid treating all-uppercase abbreviations as misspellings.
        if word.isupper():
            continue

        correction = _spell.correction(lower)
        if correction and correction != lower:
            # Keep the original capitalization style.
            if word[0].isupper():
                correction = correction.capitalize()
            results.append({
                "type": "Spelling",
                "original": word,
                "suggestion": correction,
                "start": match.start(),
                "end": match.end(),
                "explanation": "This word may be misspelled."
            })
    return results
