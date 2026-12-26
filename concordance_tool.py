"""Concordance tool for Mary Shelley's Frankenstein."""

import os
import re

import nltk
import requests
from nltk.stem import WordNetLemmatizer
from nltk.text import ConcordanceIndex
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("wordnet", quiet=True)

BOOK_URL = "https://www.gutenberg.org/files/84/84-0.txt"
TARGET_WORDS = ["science", "horror", "monster", "fear"]


def download_frankenstein(out_dir="ebooks"):
    os.makedirs(out_dir, exist_ok=True)
    r = requests.get(BOOK_URL, timeout=20)
    r.raise_for_status()
    path = os.path.join(out_dir, "frankenstein.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(r.text)
    return path


def clean_gutenberg_text(text):
    start_marker = "*** START OF THIS PROJECT GUTENBERG EBOOK"
    end_marker = "*** END OF THIS PROJECT GUTENBERG EBOOK"
    i = text.find(start_marker)
    i = text.find("\n", i) if i != -1 else 0
    j = text.find(end_marker)
    j = j if j != -1 else len(text)
    return text[i:j]


def tokenize_lemmatize(book_text):
    tokens = word_tokenize(book_text.lower())
    lemmatizer = WordNetLemmatizer()
    return [lemmatizer.lemmatize(tok) for tok in tokens if tok.isalpha()]


def show_concordance(ci, tokens, word, width=60, lines=25):
    half_width = width // 2
    contexts = []
    for i in ci.offsets(word):
        left = " ".join(tokens[max(0, i - half_width):i])
        right = " ".join(tokens[i + 1:i + half_width])
        contexts.append(f"{left} >>>{word.upper()}<<< {right}")
    for c in contexts[:lines]:
        print(c)
    print(f"\nTotal occurrences of '{word}': {len(contexts)}\n")


if __name__ == "__main__":
    path = download_frankenstein()
    with open(path, "r", encoding="utf-8") as f:
        raw_text = f.read()

    book_text = clean_gutenberg_text(raw_text)
    lemmatized = tokenize_lemmatize(book_text)
    print("Sample tokens:", lemmatized[:50])

    ci = ConcordanceIndex(lemmatized)
    for w in TARGET_WORDS:
        print("=" * 80)
        print(f"Concordance for '{w}':")
        show_concordance(ci, lemmatized, w)