import streamlit as st
from utils.pdf_loader import load_and_split_pdf
from utils.vectorstore import create_vector_store, retrieve_documents
from utils.qa_chain import get_qa_chain

import tempfile

st.title("📘 PDF Q&A with LangChain + HuggingFace")

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    st.success("PDF uploaded successfully. Processing...")

    try:
        splits = load_and_split_pdf(tmp_path)
        st.write(f"✅ Split into {len(splits)} chunks.")

        vectorstore = create_vector_store(splits)
        retriever = retrieve_documents(vectorstore)
        qa_chain = get_qa_chain(retriever)

        query = st.text_input("Ask a question:")

        if query:
            with st.spinner("Thinking..."):
                answer = qa_chain.invoke(query)
                st.markdown("### ✅ Answer")
                st.write(answer["result"])

    except Exception as e:
        st.error(f"An error occurred: {e}")
