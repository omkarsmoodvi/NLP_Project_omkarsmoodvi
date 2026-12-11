# WriteWise – AI Grammar and Spelling Correction Assistant

A local Flask web application demonstrating NLP techniques for spelling checks, selected rule-based grammar checks, POS tagging, dependency analysis, tokenization, and text statistics.

## Requirements

- macOS, Windows, or Linux
- Python 3.9
- Internet access for the initial package/model installation

## Setup on macOS

Open Terminal in the `WriteWise` folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

If spaCy model download fails, retry:

```bash
python -m spacy download en_core_web_sm
```

## Run

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

Stop the server with Ctrl+C.

## Example test

Paste:

```text
She go to school everyday. I has a apple
```

The current rule-based checks should suggest corrections for patterns such as `She go`, `I has`, and `a apple`, plus missing final punctuation. The spelling dictionary may also suggest a correction for `everyday` depending on its context; grammar and spelling suggestions are not guaranteed to be contextually perfect.

## NLP modules

- `nlp/preprocessing.py`: whitespace handling, tokenization and text statistics
- `nlp/spelling.py`: dictionary-based spelling suggestions using pyspellchecker
- `nlp/grammar.py`: explainable regular-expression grammar rules
- `nlp/pos_tagger.py`: spaCy part-of-speech tagging
- `nlp/parser.py`: spaCy dependency analysis and a small NLTK CFG demonstration
- `nlp/correction_engine.py`: combines findings and applies non-overlapping suggestions

## Important limitations

This is an educational prototype, not a replacement for a professional grammar checker. The grammar rules cover selected patterns only. A rule-based correction can be wrong when context is ambiguous. Review suggestions before using corrected text.

The spaCy POS and dependency panels require the `en_core_web_sm` model. If it is not installed, the spelling and selected grammar checks can still run.
