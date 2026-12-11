import re

# Simple, explainable rule-based checks for common learner errors.
RULES = [
    (re.compile(r"\b(I|you|we|they)\s+is\b", re.I), "are",
     "Use 'are' with I/you/we/they in this sentence pattern."),
    (re.compile(r"\b(he|she|it)\s+are\b", re.I), "is",
     "Use 'is' with he/she/it."),
    (re.compile(r"\b(he|she|it)\s+go\b", re.I), "goes",
     "In the simple present tense, add -s/-es to the verb with he/she/it."),
    (re.compile(r"\b(he|she|it)\s+have\b", re.I), "has",
     "Use 'has' with he/she/it."),
    (re.compile(r"\b(I|you|we|they)\s+has\b", re.I), "have",
     "Use 'have' with I/you/we/they."),
    (re.compile(r"\b(a)\s+([aeiouAEIOU]\w*)\b", re.I), "an",
     "Use 'an' before a word that begins with a vowel sound."),
    (re.compile(r"\b(an)\s+([^aeiouAEIOU\s]\w*)\b", re.I), "a",
     "Use 'a' before a word that begins with a consonant sound."),
    (re.compile(r"\b(he|she|it)\s+don't\b", re.I), "doesn't",
     "Use 'doesn't' with he/she/it."),
    (re.compile(r"\b(I|you|we|they)\s+doesn't\b", re.I), "don't",
     "Use 'don't' with I/you/we/they.")
]

def grammar_issues(text):
    found = []
    for pattern, replacement, explanation in RULES:
        for match in pattern.finditer(text):
            # For article rules, only replace the article, not the following noun.
            original = match.group(0)
            if pattern.pattern.startswith(r"\b(a)"):
                start, end = match.start(1), match.end(1)
                original = match.group(1)
            elif pattern.pattern.startswith(r"\b(an)"):
                start, end = match.start(1), match.end(1)
                original = match.group(1)
            else:
                # Replace only the incorrect verb/word at the end of the match.
                start, end = match.start(0), match.end(0)
                pieces = original.split()
                if len(pieces) == 2:
                    original = match.group(0)
                    replacement = pieces[0] + " " + replacement
            found.append({
                "type": "Grammar",
                "original": original,
                "suggestion": replacement,
                "start": start,
                "end": end,
                "explanation": explanation
            })

    # Duplicate / repeated adjacent words.
    repeated = re.compile(r"\b([A-Za-z]+)\s+\1\b", re.I)
    for match in repeated.finditer(text):
        first_end = match.start(1) + len(match.group(1))
        found.append({
            "type": "Grammar",
            "original": match.group(0),
            "suggestion": match.group(1),
            "start": match.start(),
            "end": match.end(),
            "explanation": "This word appears twice in a row. Remove the repetition."
        })

    # Missing terminal punctuation.
    stripped = text.rstrip()
    if stripped and stripped[-1] not in ".!?":
        found.append({
            "type": "Punctuation",
            "original": "",
            "suggestion": ".",
            "start": len(stripped),
            "end": len(stripped),
            "explanation": "A sentence usually ends with a period, question mark, or exclamation mark."
        })
    return found
