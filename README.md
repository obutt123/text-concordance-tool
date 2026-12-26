# Text Concordance Tool

Generates keyword-in-context (concordance) views for Mary Shelley's *Frankenstein; Or, The Modern Prometheus* using NLTK.

## Features

- Downloads *Frankenstein* from Project Gutenberg at runtime
- Removes Project Gutenberg header and license footer
- Tokenizes and lemmatizes text
- Builds a concordance index and displays surrounding context for target words: `science`, `horror`, `monster`, `fear`

## Run

```bash
pip install -r requirements.txt
python concordance_tool.py