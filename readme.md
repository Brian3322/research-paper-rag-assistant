\# Research Paper RAG Assistant



A Retrieval-Augmented Generation (RAG) assistant for querying academic research PDFs with inline source citations and a lightweight Streamlit interface.



\## What It Does

\- \*\*Ingestion \& Chunking (`ingest.py`):\*\* Extracts page text from PDFs in `data/papers` using PyMuPDF, splits text into overlapping word chunks with document and page metadata, and saves them to `data/processed/chunks.json`.

\- \*\*Embeddings \& Vector Index (`build\_index.py`):\*\* Encodes chunks using `sentence-transformers` (`all-MiniLM-L6-v2`) with normalized embeddings and builds a FAISS index (`IndexFlatIP`) stored in `data/index`.

\- \*\*Retrieval \& Grounded Generation (`search.py`, `ask.py`):\*\* Retrieves top-`k` relevant chunks for a user query and uses the Gemini API (`gemini-3.5-flash-lite`) to answer strictly from retrieved context with `\[doc\_id, p.X]` citations, explicitly stating when information is missing.

\- \*\*Interactive UI (`app.py`):\*\* Provides a Streamlit web interface to adjust `top\_k`, ask questions, view grounded answers, and inspect retrieved source chunks and similarity scores.



\## Setup

1\. Create and activate a virtual environment, then install dependencies:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```

2\. Create a `.env` file in the project root and add your Gemini API key:

&#x20;  ```env

&#x20;  GEMINI\_API\_KEY=your\_api\_key\_here

&#x20;  ```

3\. Place your PDF files inside `data/papers/`.



\## Usage

1\. Extract and chunk PDFs:

&#x20;  ```bash

&#x20;  python ingest.py

&#x20;  ```

2\. Build the FAISS index:

&#x20;  ```bash

&#x20;  python build\_index.py

&#x20;  ```

3\. Launch the Streamlit app:

&#x20;  ```bash

&#x20;  streamlit run app.py

&#x20;  ```



\## Current Limitations \& Next Improvements

\- Basic word-window chunking can leave hyphenated line breaks or headers/footers inside chunks; adding text cleaning or layout-aware chunking is a natural next step.

\- Retrieval currently relies on a single dense embedding model (`all-MiniLM-L6-v2`) without reranking or automated RAG evaluation metrics.

