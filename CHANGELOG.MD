# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-04-21

### Added
- Initial release of PDF Query RAG application
- PDF upload and processing via `PyPDFLoader`
- Recursive text splitting with configurable chunk size and overlap
- Free local embeddings using `sentence-transformers/all-MiniLM-L6-v2` (HuggingFace)
- Vector storage and similarity search using AstraDB
- Fast LLM inference using Groq (LLaMA 3)
- Streamlit web UI with chat interface
- Sidebar PDF manager with upload, process, and clear options
- Top-K chunk retrieval slider in settings
- Source chunk viewer with page references
- Chat history within session
- Custom RAG prompt template
- AstraDB collection clear (Danger Zone) feature
- `environment.yml` for Conda setup
- `requirements.txt` for pip/venv setup
- `.env.example` for environment variable reference
- `.gitignore` with venv, secrets, and PDF exclusions
- MIT License
- Full project README with architecture diagram, setup guide, and troubleshooting

---

## [Unreleased]

### Planned
- Support for multiple file formats (DOCX, TXT, CSV)
- Chat history persistence across sessions using AstraDB
- User authentication
- Deployment guide for Streamlit Cloud / Docker
- Option to switch between different Groq models from the UI
- Dark mode support
