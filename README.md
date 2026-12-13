# Research Paper RAG Assistant

**Status: Completed**

A local Retrieval-Augmented Generation (RAG) application that enables users to query academic research papers and receive context-grounded answers with inline source citations.

The system combines PDF text extraction, semantic search, vector similarity retrieval, and Large Language Model (LLM) generation to provide answers based on the content of the uploaded research documents.

## Project Overview

The application was developed to explore and implement the core components of a Retrieval-Augmented Generation pipeline, with a focus on academic document retrieval, grounded question answering, and source attribution.

The current dataset consists of **5 research papers on RAG architectures and evaluation**, covering a total of **166 pages**.

### Dataset Statistics

| Metric | Value |
|---|---:|
| Research papers | 5 |
| Total pages | 166 |
| Generated text chunks | 302 |
| Chunk size | 400 words |
| Chunk overlap | 80 words |

## Key Features

- **PDF Ingestion:** Extracts text from academic research papers using PyMuPDF.
- **Text Chunking:** Splits extracted text into overlapping chunks while preserving document and page-level metadata.
- **Semantic Embeddings:** Generates dense vector embeddings using Sentence Transformers.
- **Vector Search:** Uses FAISS with normalized embeddings and inner-product similarity for efficient semantic retrieval.
- **Grounded Answer Generation:** Uses Google's Gemini API to generate answers based on retrieved document excerpts.
- **Source Citations:** Provides inline citations referencing the source document and page number.
- **Retrieval Inspection:** Displays retrieved passages, similarity scores, document titles, page numbers, and chunk identifiers.
- **Interactive Interface:** Provides a Streamlit web application for submitting questions and exploring retrieved sources.
- **Secure API Configuration:** Loads the Gemini API key from a local environment file rather than hardcoding credentials.

## System Architecture

The application follows a multi-stage RAG pipeline:

1. **Document Ingestion:** Reads PDF files and extracts their text page by page.
2. **Text Chunking:** Divides extracted content into overlapping text chunks and attaches metadata.
3. **Embedding Generation:** Converts each chunk into a dense vector representation.
4. **Vector Indexing:** Stores embeddings in a FAISS index for similarity-based retrieval.
5. **Query Processing:** Converts user questions into embeddings and retrieves the most relevant chunks.
6. **Answer Generation:** Passes the retrieved excerpts to Gemini along with instructions to generate context-grounded answers.
7. **Source Attribution:** Returns answers with inline document and page citations, alongside an expandable view of retrieved passages.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector indexing and similarity search |
| NumPy | Numerical operations and vector handling |
| Google Gemini API | Context-grounded answer generation |
| google-genai | Gemini API integration |
| python-dotenv | Environment variable management |
| Streamlit | Interactive web interface |

## Project Structure

```text
Research-Paper-RAG-Assistant/
│
├── data/
│   ├── papers/          # Source research PDFs
│   ├── processed/       # Extracted and chunked documents
│   └── index/           # FAISS index and metadata
│
├── ingest.py            # PDF extraction and text chunking
├── build_index.py       # Embedding generation and FAISS indexing
├── search.py            # Semantic retrieval
├── ask.py               # LLM answer generation and citations
├── app.py               # Streamlit web application
│
├── requirements.txt     # Project dependencies
└── readme.md
└── what is the ingest file does.docx
```

*Note: The `data/` directory and its contents are excluded from version control. The source PDFs and generated index files are maintained locally.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd Research-Paper-RAG-Assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own Gemini API key.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Add research papers

Place your PDF research papers inside:

```text
data/papers/
```

### 6. Run the document ingestion pipeline

Extract text, generate chunks, and save document metadata:

```bash
python ingest.py
```

### 7. Build the vector index

Generate embeddings and construct the FAISS index:

```bash
python build_index.py
```

### 8. Launch the application

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## Application Interface

Users can:

- Submit natural-language questions about the research papers.
- Adjust the number of retrieved chunks using the Top-K slider.
- Receive LLM-generated answers grounded in retrieved document excerpts.
- Inspect retrieved sources through an expandable section.
- Review source titles, page numbers, chunk IDs, similarity scores, and retrieved text.

## Retrieval and Answer Generation

The system uses the `all-MiniLM-L6-v2` Sentence Transformer model to generate normalized embeddings.

FAISS uses an `IndexFlatIP` index to retrieve the most similar document chunks through inner-product similarity.

For answer generation, the retrieved passages are formatted with their document identifiers, titles, page numbers, and chunk IDs before being passed to the Gemini API.

The generation prompt instructs the model to:

- Use the retrieved excerpts as its source of information.
- Provide inline citations in the format `[doc_id, p.X]`.
- Avoid unsupported claims.
- Explicitly indicate when the retrieved information is insufficient to answer a question.

## Challenges and Technical Considerations

During development and testing, several implementation challenges were addressed:

- **PDF Text Extraction:** Handled text extraction across multiple academic PDFs and skipped blank pages.
- **Chunking Limitations:** Identified noisy retrieval results caused by running headers, footers, and hyphenated line breaks in academic documents.
- **Retrieval Quality:** Tested semantic retrieval and identified cases where broad introductory passages ranked above more specific technical passages.
- **API Compatibility:** Resolved a Gemini model availability issue by updating the configured model identifier.
- **Application Performance:** Used Streamlit resource caching to avoid repeatedly loading the embedding model and FAISS index during application reruns.
- **GitHub Security:** Excluded API credentials, virtual environments, generated data, and temporary files from version control.

## Current Limitations

- The initial dataset contains five research papers, so the system has not been validated against a large academic collection.
- Word-based chunking can split related information and may introduce noise from PDF formatting.
- Retrieval quality depends on the embedding model, chunking strategy, and selected Top-K value.
- Generated answers depend on the relevance and completeness of retrieved passages.
- The system uses dense vector retrieval and does not currently implement hybrid search, reranking, or GraphRAG.
- The application requires an active Gemini API connection for answer generation.

## Future Improvements

- Experiment with alternative chunking strategies and embedding models.
- Implement hybrid retrieval combining dense and keyword-based search.
- Introduce reranking to improve the relevance of retrieved passages.
- Develop a formal evaluation dataset and benchmark retrieval and answer quality using metrics such as Recall@K and faithfulness.
- Explore advanced RAG architectures, including GraphRAG and multi-agent approaches.
- Improve PDF preprocessing to reduce extraction noise.

---

*Developed as a hands-on project to explore Retrieval-Augmented Generation, semantic information retrieval, vector databases, and LLM-based question answering.*
