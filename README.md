# Mini Search Engine (Inverted Index Based)

A lightweight, text-based search engine that demonstrates core information
retrieval and system design concepts such as inverted indexing, query processing,
and result ranking.

This project focuses on **how search engines work internally**, without using
machine learning or external libraries.

---

## Features
- Document ingestion from plain text files
- Inverted index construction for fast lookup
- Keyword-based query processing
- Term Frequency (TF)–based ranking
- Interactive command-line search interface

---

## System Design Overview

### Indexing Phase
- Documents are tokenized and normalized.
- An **inverted index** is built mapping terms → document IDs.
- Enables efficient query-time lookup.

### Query Phase
- User queries are tokenized.
- Matching documents are retrieved using the inverted index.
- Results are ranked using term frequency scoring.

---

## Tech Stack
- Python
- File-based storage
- Inverted Index
- Term Frequency ranking

---

## Project Structure
mini-search-engine/
├── src/
│ ├── indexer.py
│ └── search.py
├── data/
│ ├── doc1.txt
│ ├── doc2.txt
│ └── doc3.txt
└── README.md

yaml
Copy code

---

## How to Run

Build the index and start searching:

```bash
python src/search.py
Type queries and view ranked results.
Type exit to quit.

Example Query
scss
Copy code
Query> inverted index
doc2.txt (score=2)
doc1.txt (score=1)
Design Notes
Uses a Boolean + ranked retrieval model.

Separation of indexing and querying mimics real search engines — data plane vs query plane.

Can be extended with TF-IDF, caching, or distributed indexing.

Author
Sarvesh Shiva Sharan