from nlp.spelling import spelling_issues
from nlp.grammar import grammar_issues
from nlp.preprocessing import word_count, sentence_count
from nlp.pos_tagger import tag_parts_of_speech
from nlp.parser import dependency_analysis

def apply_corrections(text, issues):
    """Apply non-overlapping replacements from right to left to preserve offsets."""
    corrected = text
    accepted = []
    for issue in sorted(issues, key=lambda item: (item["start"], item["end"]), reverse=True):
        start, end = issue["start"], issue["end"]
        if start < 0 or end < start or end > len(text):
            continue
        # Skip overlapping suggestions.
        if any(not (end <= a or start >= b) for a, b in accepted):
            continue
        corrected = corrected[:start] + issue["suggestion"] + corrected[end:]
        accepted.append((start, end))
    return corrected

def analyze_text(text):
    grammar = grammar_issues(text)
    spelling = spelling_issues(text)
    issues = grammar + spelling
    issues.sort(key=lambda item: item["start"])
    corrected = apply_corrections(text, issues)

    return {
        "original_text": text,
        "corrected_text": corrected,
        "issues": issues,
        "issue_count": len(issues),
        "stats": {
            "words": word_count(text),
            "sentences": sentence_count(text),
            "characters": len(text)
        },
        "pos": tag_parts_of_speech(text),
        "dependencies": dependency_analysis(text)
    }
