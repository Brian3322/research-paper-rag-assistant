import os
from dotenv import load_dotenv
from google import genai
from search import search

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
  raise ValueError("GEMINI_API_KEY is missing. Add it to your .env file.")

client = genai.Client(api_key=api_key)


def answer_question(question: str, top_k: int = 5) -> str:
  hits = search(question, top_k=top_k)

  context_parts = []
  for h in hits:
    context_parts.append(
        f"[{h['doc_id']} ({h['doc_title']}), Page {h['page_number']},"
        f" {h['chunk_id']}]\n{h['text']}"
    )
  context_text = "\n\n---\n\n".join(context_parts)

  prompt = f"""You are a careful research assistant answering questions strictly from the provided research paper excerpts.
Rules:
1. Rely ONLY on the provided context. Do not use outside knowledge or guess.
2. Cite the source inline for every claim using the format [doc_id, p.X] (for example: [paper_02, p.12]).
3. If the provided context does not contain enough information to answer accurately, say clearly that the information is not found in the retrieved excerpts.
4. Keep the answer clear, structured, and concise.

Context:
{context_text}

Question:
{question}
"""

  response = client.models.generate_content(
      model="gemini-3.5-flash-lite",
      contents=prompt,
  )
  return response.text


if __name__ == "__main__":
  q = "How is RAG evaluated and what metrics measure faithfulness?"
  print("Question:", q)
  print("\nAnswer:\n")
  print(answer_question(q, top_k=5))