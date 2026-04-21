# 📄 PDF Query RAG — LangChain + AstraDB + Groq

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.1.16-green?logo=chainlink)
![AstraDB](https://img.shields.io/badge/AstraDB-Vector%20Store-purple?logo=datastax)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32-red?logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-LLaMA3-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

**Upload your PDF and ask anything — AI-powered intelligent document querying!**

</div>

---

## 🎯 Project Overview

A **Retrieval-Augmented Generation (RAG)** web application that lets you:
- 📤 Upload any PDF document
- 🗄️ Store document embeddings in AstraDB vector database
- 💬 Query the document using natural language
- ⚡ Get fast, accurate answers powered by Groq + LLaMA 3

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    USER (Browser)                        │
│                  Streamlit Web UI                        │
└────────────────────────┬────────────────────────────────┘
                         │
            ┌────────────▼────────────┐
            │        app.py           │
            │   (Streamlit Frontend)  │
            └────────────┬────────────┘
                         │
            ┌────────────▼────────────┐
            │    rag_pipeline.py      │
            │   (LangChain Backend)   │
            └──────┬──────────┬───────┘
                   │          │
      ┌────────────▼──┐  ┌───▼──────────────┐
      │  OpenAI API   │  │    AstraDB        │
      │  (Embeddings) │  │  (Vector Store)   │
      └───────┬───────┘  └──────────────────┘
              │
      ┌───────▼───────┐
      │   Groq API    │
      │  (LLaMA 3 ⚡) │
      └───────────────┘

PDF Upload Flow:
PDF → PyPDFLoader → TextSplitter → OpenAI Embeddings → AstraDB

Query Flow:
Question → Embeddings → AstraDB Similarity Search → Top Chunks → Groq Answer
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| 🐍 Python 3.10 | Core language |
| 🦜 LangChain | RAG pipeline orchestration |
| 🗄️ AstraDB | Cloud vector database |
| ⚡ Groq + LLaMA 3 | Fast LLM inference |
| 🤖 OpenAI | Text embeddings only |
| 🎨 Streamlit | Web UI framework |
| 📄 PyPDF | PDF text extraction |
| 🐍 Conda | Environment management |

---

## ⚙️ Prerequisites

You'll need accounts for the following services:

1. **Groq** → [console.groq.com](https://console.groq.com) — Free & super fast!
2. **OpenAI** → [platform.openai.com](https://platform.openai.com) — For embeddings only (minimal cost)
3. **DataStax AstraDB** → [astra.datastax.com](https://astra.datastax.com) — Free tier available!
4. **Conda** → [docs.conda.io](https://docs.conda.io/en/latest/miniconda.html)

---

## 🚀 Setup & Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/pdf-rag-astradb.git
cd pdf-rag-astradb
```

### Step 2: Create & Activate Conda Environment

```bash
# Create environment from file
conda env create -f environment.yml

# Activate it
conda activate pdf-rag-env

# Verify Python version
python --version  # Should show Python 3.10.x
```

### Step 3: Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit with your actual keys
nano .env
```

Your `.env` file should look like this:

```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxx
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
GROQ_MODEL=llama3-8b-8192
ASTRA_DB_API_ENDPOINT=https://xxxx-xxxx.apps.astra.datastax.com
ASTRA_DB_APPLICATION_TOKEN=AstraCS:xxxxxxxxxxxxxxxxxxxxxxxx
ASTRA_DB_COLLECTION=pdf_rag_collection
```

### Step 4: Run the App

```bash
streamlit run app.py
```

App will open in your browser at: **http://localhost:8501** 🚀

> AstraDB collection is created automatically on the first PDF upload — no manual setup needed!

---

## 📖 Usage Guide

1. **Upload a PDF** → Click "Browse files" in the sidebar
2. **Process it** → Click "Process & Store in AstraDB"
3. **Wait** → PDF is split into chunks and stored as vectors in AstraDB
4. **Ask questions** → Type your question in the chat box
5. **Get answers** → Groq returns answers with source chunk references!

---

## 📁 Project Structure

```
pdf-rag-astradb/
│
├── app.py                 # 🎨 Streamlit web application (UI layer)
├── rag_pipeline.py        # 🧠 LangChain + AstraDB + Groq RAG logic
│
├── environment.yml        # 🐍 Conda environment specification
├── requirements.txt       # 📦 pip requirements (alternative to conda)
├── .env.example           # 🔑 Environment variable template
├── .env                   # 🔒 Your actual API keys (gitignored!)
├── .gitignore             # 🙈 Git ignore rules
└── README.md              # 📖 This file
```

---

## 🔧 Configuration

### Adjust Chunk Size (`rag_pipeline.py`)

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,    # Characters per chunk (increase for more context)
    chunk_overlap=200,  # Overlap between chunks (for continuity)
)
```

### Switch Groq Models (`.env`)

```env
# Fast and free (default)
GROQ_MODEL=llama3-8b-8192

# More powerful
GROQ_MODEL=llama3-70b-8192

# Longer context window
GROQ_MODEL=mixtral-8x7b-32768
```

### Adjust Top-K

Use the slider in the Streamlit sidebar (1–10) to control how many chunks are retrieved per query.

---

## ❗ Troubleshooting

| Problem | Solution |
|---------|----------|
| `OPENAI_API_KEY not found` | Check your `.env` file — key copied correctly? |
| `GROQ_API_KEY not found` | Get a free key at [console.groq.com](https://console.groq.com) |
| `AstraDB connection error` | Re-copy token and endpoint from AstraDB dashboard |
| `PDF not loading` | Is the PDF corrupted? Try a different file |
| `Empty or wrong answers` | PDF might be a scanned image — text-based PDFs only |
| `ModuleNotFoundError` | Did you run `conda activate pdf-rag-env`? |

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

MIT License — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [LangChain](https://langchain.com) — RAG framework
- [DataStax AstraDB](https://astra.datastax.com) — Free vector database
- [Groq](https://groq.com) — Blazing fast LLM inference
- [OpenAI](https://openai.com) — Text embeddings
- [Streamlit](https://streamlit.io) — Python web UI

---

<div align="center">
Made with Ashutosh❤️ | Happy Querying! 🚀
</div>
