
"""
app.py
------
Main Streamlit web application for PDF Query RAG.
Powered by LangChain + AstraDB + Groq + OpenAI Embeddings.
"""

import streamlit as st
from rag_pipeline import process_pdf, get_answer, clear_collection

# ─────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="PDF Query RAG",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# Custom CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E3A5F;
    }
    .subtitle {
        font-size: 1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .source-box {
        background-color: #f8f9fa;
        border-left: 3px solid #1E3A5F;
        padding: 10px;
        margin: 5px 0;
        border-radius: 3px;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Session State Initialization
# ─────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pdf_processed" not in st.session_state:
    st.session_state.pdf_processed = False
if "processed_files" not in st.session_state:
    st.session_state.processed_files = []

# ─────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/color/96/pdf.png", width=60)
    st.title("📂 PDF Manager")
    st.markdown("---")

    # PDF Upload Section
    st.subheader("Upload PDF")
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type="pdf",
        help="Upload one PDF at a time"
    )

    if uploaded_file:
        if uploaded_file.name not in st.session_state.processed_files:
            if st.button("🚀 Process & Store in AstraDB", type="primary", use_container_width=True):
                with st.spinner("Reading and indexing your PDF..."):
                    try:
                        result = process_pdf(uploaded_file)
                        st.session_state.pdf_processed = True
                        st.session_state.processed_files.append(result["filename"])
                        st.success(f"""
                        ✅ **{result['filename']}** processed!
                        - 📄 Pages: {result['pages']}
                        - 🧩 Chunks stored: {result['chunks']}
                        - 🗄️ Saved to AstraDB!
                        """)
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
        else:
            st.info(f"✅ `{uploaded_file.name}` is already processed!")

    st.markdown("---")

    # Processed Files List
    if st.session_state.processed_files:
        st.subheader("📚 Processed PDFs")
        for f in st.session_state.processed_files:
            st.markdown(f"✅ `{f}`")

    st.markdown("---")

    # Settings
    st.subheader("⚙️ Settings")
    top_k = st.slider(
        "Top-K Chunks",
        min_value=1,
        max_value=10,
        value=3,
        help="Number of relevant chunks to retrieve for each answer"
    )

    st.markdown("---")

    # Danger Zone
    with st.expander("🗑️ Danger Zone"):
        if st.button("Clear AstraDB Collection", type="secondary", use_container_width=True):
            if clear_collection():
                st.session_state.pdf_processed = False
                st.session_state.processed_files = []
                st.session_state.messages = []
                st.success("✅ Collection cleared!")
            else:
                st.error("❌ Failed to clear collection.")

    st.markdown("---")
    st.markdown("""
    <small>
    Built with ❤️ using<br>
    🦜 LangChain | 🗄️ AstraDB | ⚡ Groq
    </small>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Main Area
# ─────────────────────────────────────────────
st.markdown('<p class="main-title">📄 PDF Query RAG</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Upload your PDF and ask anything — powered by LangChain + AstraDB + Groq</p>', unsafe_allow_html=True)

# Status Banner
if not st.session_state.pdf_processed:
    st.info("👈 Upload and process a PDF from the sidebar to get started!")
else:
    st.success(f"✅ {len(st.session_state.processed_files)} PDF(s) ready. Ask anything below!")

st.markdown("---")

# ─────────────────────────────────────────────
# Chat Interface
# ─────────────────────────────────────────────
st.subheader("💬 Ask Your PDF")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg["role"] == "assistant" and "sources" in msg:
            with st.expander("📚 View Source Chunks"):
                for i, src in enumerate(msg["sources"]):
                    page = src.metadata.get("page", "N/A")
                    source = src.metadata.get("source", "PDF")
                    st.markdown(f"""
                    <div class="source-box">
                    <b>Source {i+1}</b> | Page: {page} | File: {source}<br><br>
                    {src.page_content[:300]}...
                    </div>
                    """, unsafe_allow_html=True)

# User input
if question := st.chat_input(
    "Ask something about your PDF... (e.g. 'Summarize this document')",
    disabled=not st.session_state.pdf_processed
):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    # Generate and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = get_answer(question, k=top_k)
                answer = result["answer"]
                sources = result["sources"]

                st.write(answer)

                with st.expander("📚 View Source Chunks"):
                    for i, src in enumerate(sources):
                        page = src.metadata.get("page", "N/A")
                        source_file = src.metadata.get("source", "PDF")
                        st.markdown(f"""
                        <div class="source-box">
                        <b>Source {i+1}</b> | Page: {page} | File: {source_file}<br><br>
                        {src.page_content[:300]}...
                        </div>
                        """, unsafe_allow_html=True)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:
                error_msg = f"❌ Error: {str(e)}\n\nPlease check your `.env` file and ensure AstraDB is connected."
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg
                })

# Clear chat button
if st.session_state.messages:
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()
