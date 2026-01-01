import os
import re
from collections import defaultdict

DATA_DIR = "data"

def tokenize(text):
    return re.findall(r"\b[a-zA-Z]+\b", text.lower())

def build_inverted_index():
    inverted_index = defaultdict(set)

    for filename in os.listdir(DATA_DIR):
        filepath = os.path.join(DATA_DIR, filename)

        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
            tokens = tokenize(text)

            for token in tokens:
                inverted_index[token].add(filename)

    return inverted_index

if __name__ == "__main__":
    index = build_inverted_index()

    for term, docs in index.items():
        print(f"{term} -> {list(docs)}")
