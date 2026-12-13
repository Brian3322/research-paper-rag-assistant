from pathlib import Path  # Import Path to work with file and folder paths cleanly across OSes
import fitz  # PyMuPDF  # Import PyMuPDF (fitz) to open PDF files and extract text
import json  # Import json to save the final chunks as a JSON file


def extract_pages(
    pdf_path: Path,
) -> list[dict]:  # Define a function taking a Path and returning a list of dicts
  doc = fitz.open(
      pdf_path
  )  # Open the PDF file at pdf_path and load it as a document object
  pages = []  # Create an empty list to store extracted page dictionaries

  for page_index in range(
      len(doc)
  ):  # Loop through every page using a 0-based index from 0 to total pages - 1
    raw_text = doc[page_index].get_text(
        "text"
    )  # Extract plain text from the current page
    cleaned_text = " ".join(
        raw_text.split()
    )  # Split on any whitespace/newlines and rejoin with single spaces
    if (
        cleaned_text
    ):  # Check that cleaned_text is non-empty (skip blank or textless pages)
      pages.append({
          "page_number": page_index + 1,
          "text": cleaned_text,
      })  # Save 1-based page number and cleaned text as a dict

  doc.close()  # Close the PDF file to free system resources and file locks
  return pages  # Return the list of page dictionaries


def chunk_pages(  # Define a function to split extracted pages into overlapping chunks
    pages: list[dict],  # List of page dicts from extract_pages()
    doc_id: str,  # Unique ID assigned to this document (e.g., "paper_01")
    doc_title: str,  # Human-readable title/stem of the document
    chunk_size: int = 400,  # Maximum number of words per chunk (default: 400)
    overlap: int = 80,  # Number of overlapping words between consecutive chunks (default: 80)
) -> list[dict]:  # Return a list of chunk dictionaries
  chunks = []  # Initialize an empty list to hold all generated chunks
  step = max(
      1, chunk_size - overlap
  )  # Calculate how many words to advance per step (at least 1)
  chunk_counter = (
      0  # Initialize a counter to number chunks sequentially across the document
  )

  for page in pages:  # Iterate through each page dictionary in pages
    words = page[
        "text"
    ].split()  # Split the page's cleaned text into a list of individual words
    for start in range(
        0, len(words), step
    ):  # Slide a window across word indices in jumps of `step`
      chunk_words = words[
          start : start + chunk_size
      ]  # Slice a window of up to `chunk_size` words starting at `start`
      if (
          not chunk_words
      ):  # Skip if the slice is empty (safety guard, e.g., empty words list)
        continue  # Move to the next iteration of the inner loop
      chunk_counter += 1  # Increment the chunk number by 1
      chunks.append({  # Append a new chunk dictionary with content and metadata to chunks
          "chunk_id": f"{doc_id}_p{page['page_number']}_c{chunk_counter}",  # Build unique ID like "paper_01_p1_c1"
          "doc_id": doc_id,  # Store the parent document's ID
          "doc_title": doc_title,  # Store the parent document's title
          "page_number": page[
              "page_number"
          ],  # Store the 1-based page number where this chunk came from
          "text": " ".join(
              chunk_words
          ),  # Join the list of words back into a single space-separated string
      })  # Finish appending the chunk dictionary
      if (
          start + chunk_size >= len(words)
      ):  # Check if this slice already reached or passed the end of the page's words
        break  # Stop sliding on this page so we don't create duplicate/shorter tail slices

  return chunks  # Return all chunks created from the given pages


def ingest_folder(
    papers_dir: Path,
) -> list[
    dict
]:  # Define a function to process all PDFs in a folder and return all chunks
  all_chunks = []  # Initialize a combined list for chunks from every PDF in the folder
  pdf_files = sorted(
      papers_dir.glob("*.pdf")
  )  # Find all .pdf files in papers_dir and sort them alphabetically

  for idx, pdf_path in enumerate(
      pdf_files, start=1
  ):  # Loop over sorted PDF paths with a 1-based index (`idx`)
    doc_id = f"paper_{idx:02d}"  # Format document ID with leading zero, e.g., "paper_01"
    doc_title = pdf_path.stem  # Get the filename without the ".pdf" extension
    pages = extract_pages(
        pdf_path
    )  # Extract cleaned text per page from the current PDF
    paper_chunks = chunk_pages(
        pages, doc_id=doc_id, doc_title=doc_title
    )  # Chunk the extracted pages with document metadata
    all_chunks.extend(
        paper_chunks
    )  # Add this paper's chunks into the master all_chunks list
    print(  # Print a progress summary line for the current PDF
        f"{doc_id} ({doc_title}): {len(pages)} pages -> {len(paper_chunks)}"
        " chunks"  # Show doc ID, title, page count, and chunk count
    )  # End print call

  return all_chunks  # Return the combined list of chunks across all PDFs


if (
    __name__ == "__main__"
):  # Run the block below only when executing this file directly as a script
  papers_folder = Path(
      "data/papers"
  )  # Set the target folder path containing the PDF papers
  chunks = ingest_folder(
      papers_folder
  )  # Run ingestion on data/papers and collect all chunks
  print(
      f"\nTotal chunks: {len(chunks)}"
  )  # Print a blank line followed by the total chunk count across all files
  if chunks:  # Check that at least one chunk was produced before indexing chunks[0]
    sample = chunks[0]  # Grab the first chunk dictionary as a sample to inspect
    print("\nSample chunk:")  # Print a header for the sample output
    print(
        "chunk_id:", sample["chunk_id"]
    )  # Print the sample chunk's unique identifier
    print(
        "doc_id:", sample["doc_id"]
    )  # Print the sample chunk's document ID
    print(
        "doc_title:", sample["doc_title"]
    )  # Print the sample chunk's document title
    print(
        "page_number:", sample["page_number"]
    )  # Print the sample chunk's page number
    print(
        "text preview:", sample["text"][:250]
    )  # Print the first 250 characters of the sample chunk's text

    output_path = Path("data/processed/chunks.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(chunks, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"\nSaved {len(chunks)} chunks to {output_path}")