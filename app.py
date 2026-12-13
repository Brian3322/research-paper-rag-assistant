import streamlit as st
from ask import answer_question
from search import search

st.set_page_config(page_title="RAG Research Assistant", page_icon="📄", layout="centered")

st.title("📄 Research Paper RAG Assistant")
st.caption("Ask questions grounded in your ingested PDFs with source citations.")

top_k = st.slider("Number of retrieved chunks (top_k)", min_value=3, max_value=10, value=5)
question = st.text_input("Ask a question about the papers:", placeholder="e.g., How is RAG evaluated?")

if st.button("Ask", type="primary") or question:
    if question.strip():
        with st.spinner("Searching chunks and generating answer..."):
            answer = answer_question(question.strip(), top_k=top_k)
            hits = search(question.strip(), top_k=top_k)

        st.markdown("### Answer")
        st.write(answer)

        with st.expander("Retrieved Sources"):
            for i, h in enumerate(hits, start=1):
                st.markdown(
                    f"**{i}. {h['doc_id']} ({h['doc_title']}) — Page {h['page_number']}** "
                    f"| `{h['chunk_id']}` | score: `{h['score']:.3f}`"
                )
                st.write(h["text"])
                st.divider()
    else:
        st.warning("Please type a question first.")