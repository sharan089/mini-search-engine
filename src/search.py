import re
import os
from collections import defaultdict
from indexer import build_inverted_index

DATA_DIR = "data"

def tokenize(text):
    return re.findall(r"\b[a-zA-Z]+\b", text.lower())

def term_frequency(term, doc):
    filepath = os.path.join(DATA_DIR, doc)
    with open(filepath, "r", encoding="utf-8") as f:
        tokens = tokenize(f.read())
    return tokens.count(term)

def search(query, inverted_index):
    tokens = tokenize(query)
    scores = defaultdict(int)

    for token in tokens:
        docs = inverted_index.get(token, set())
        for doc in docs:
            scores[doc] += term_frequency(token, doc)

    return sorted(scores.items(), key=lambda x: x[1], reverse=True)

if __name__ == "__main__":
    index = build_inverted_index()

    print("Mini Search Engine with Ranking (type 'exit' to quit)")
    while True:
        q = input("Query> ")
        if q.lower() == "exit":
            break

        results = search(q, index)
        if results:
            for doc, score in results:
                print(f"{doc} (score={score})")
        else:
            print("No documents found")
