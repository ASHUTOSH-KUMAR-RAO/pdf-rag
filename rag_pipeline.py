"""
rag_pipeline.py
---------------
Core RAG pipeline using LangChain + AstraDB + Groq.
HuggingFace embeddings (free, local) + Groq LLM (free API).
Compatible with latest LangChain 0.4.x using LCEL.
"""

import os
import tempfile
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_astradb import AstraDBVectorStore
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# ─────────────────────────────────────────────
# Custom Prompt Template
# ─────────────────────────────────────────────
RAG_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a helpful assistant that answers questions based on the provided PDF documents.
Use only the context provided below to answer the question.
If the answer is not found in the context, say "I couldn't find this information in the uploaded PDF."

Context:
{context}

Question: {question}

Answer:"""
)


def get_embeddings():
    """Initialize HuggingFace embeddings — free and runs locally!"""
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )


def get_llm():
    """Initialize Groq LLM — free and blazing fast! ⚡"""
    return ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        temperature=0,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )


def get_vector_store():
    """Connect to AstraDB vector store."""
    return AstraDBVectorStore(
        embedding=get_embeddings(),
        collection_name=os.getenv("ASTRA_DB_COLLECTION", "pdf_rag_collection"),
        api_endpoint=os.getenv("ASTRA_DB_API_ENDPOINT"),
        token=os.getenv("ASTRA_DB_APPLICATION_TOKEN"),
    )


def format_docs(docs):
    """Format retrieved documents into a single context string."""
    return "\n\n".join(doc.page_content for doc in docs)


def process_pdf(uploaded_file) -> dict:
    """
    Load, split, embed, and store a PDF into AstraDB.

    Args:
        uploaded_file: Streamlit UploadedFile object

    Returns:
        dict: { "chunks": int, "pages": int, "filename": str }
    """
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name

    try:
        loader = PyPDFLoader(tmp_path)
        documents = loader.load()
        num_pages = len(documents)

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
        )
        chunks = text_splitter.split_documents(documents)

        vector_store = get_vector_store()
        vector_store.add_documents(chunks)

        return {
            "chunks": len(chunks),
            "pages": num_pages,
            "filename": uploaded_file.name
        }

    finally:
        os.unlink(tmp_path)


def get_answer(question: str, k: int = 3) -> dict:
    """
    Answer a user question using LCEL RAG pipeline.

    Args:
        question: The user's question string
        k: Number of top relevant chunks to retrieve

    Returns:
        dict: { "answer": str, "sources": list[Document] }
    """
    vector_store = get_vector_store()
    retriever = vector_store.as_retriever(search_kwargs={"k": k})
    llm = get_llm()

    # Retrieve source documents separately for display
    source_docs = retriever.invoke(question)

    # LCEL chain
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )

    answer = chain.invoke(question)

    return {
        "answer": answer,
        "sources": source_docs
    }


def clear_collection() -> bool:
    """Drop the AstraDB collection for a fresh start."""
    from astrapy import DataAPIClient

    client = DataAPIClient(os.getenv("ASTRA_DB_APPLICATION_TOKEN"))
    db = client.get_database_by_api_endpoint(os.getenv("ASTRA_DB_API_ENDPOINT"))
    collection_name = os.getenv("ASTRA_DB_COLLECTION", "pdf_rag_collection")

    try:
        db.drop_collection(collection_name)
        return True
    except Exception as e:
        print(f"Error clearing collection: {e}")
        return False
