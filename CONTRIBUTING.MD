# Contributing to PDF Query RAG

Thank you for your interest in contributing! 🎉
All contributions — bug fixes, new features, documentation improvements — are welcome.

---

## Table of Contents

- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Commit Message Guidelines](#commit-message-guidelines)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Features](#suggesting-features)
- [Code Style](#code-style)

---

## Getting Started

1. **Fork** this repository on GitHub
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/pdf-rag-astradb.git
   cd pdf-rag-astradb
   ```
3. **Set up** the development environment (see below)
4. **Create a branch**, make your changes, and open a Pull Request

---

## Project Structure

```
pdf-rag-astradb/
│
├── app.py              # Streamlit UI layer
├── rag_pipeline.py     # Core RAG logic (LangChain + AstraDB + Groq)
│
├── requirements.txt    # pip dependencies
├── environment.yml     # Conda environment
├── .env.example        # Environment variable template
├── .gitignore
├── LICENSE
├── README.md
├── CHANGELOG.md
└── CONTRIBUTING.md     # This file
```

---

## Development Setup

### Using venv (pip)

```bash
# Create virtual environment
python -m venv venv

# Activate
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Using Conda

```bash
conda env create -f environment.yml
conda activate pdf-rag-env
```

### Configure environment variables

```bash
cp .env.example .env
# Fill in your GROQ_API_KEY and AstraDB credentials
```

### Run the app

```bash
streamlit run app.py
```

---

## Making Changes

### Branching Strategy

Always create a new branch from `main` for your changes:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Branch naming conventions:

| Type | Format | Example |
|------|--------|---------|
| New feature | `feature/short-description` | `feature/multi-file-upload` |
| Bug fix | `fix/short-description` | `fix/pdf-loading-error` |
| Documentation | `docs/short-description` | `docs/update-readme` |
| Refactor | `refactor/short-description` | `refactor/pipeline-cleanup` |

---

## Commit Message Guidelines

We follow the [Conventional Commits](https://www.conventionalcommits.org/) standard:

```
<type>: <short description>
```

### Types

| Type | When to use |
|------|-------------|
| `feat` | Adding a new feature |
| `fix` | Fixing a bug |
| `docs` | Documentation changes only |
| `refactor` | Code restructuring (no feature/fix) |
| `style` | Formatting, whitespace (no logic change) |
| `chore` | Dependency updates, config changes |

### Examples

```bash
git commit -m "feat: add support for DOCX file upload"
git commit -m "fix: handle empty PDF pages gracefully"
git commit -m "docs: add Docker deployment guide to README"
git commit -m "refactor: extract embedding logic into separate module"
git commit -m "chore: upgrade sentence-transformers to 2.8.0"
```

---

## Pull Request Process

1. Make sure your branch is up to date with `main`:
   ```bash
   git fetch origin
   git rebase origin/main
   ```

2. Test your changes locally:
   ```bash
   streamlit run app.py
   ```

3. Push your branch:
   ```bash
   git push origin feature/your-feature-name
   ```

4. Open a Pull Request on GitHub with:
   - A clear **title** following commit conventions
   - A **description** of what was changed and why
   - Screenshots if there are UI changes
   - Reference to any related issue (e.g. `Closes #12`)

5. Wait for review — we'll get back to you as soon as possible!

---

## Reporting Bugs

Found a bug? Please open an [Issue](https://github.com/YOUR_USERNAME/pdf-rag-astradb/issues) with:

- **Title**: Short, clear description of the bug
- **Steps to reproduce**: Exact steps to trigger the bug
- **Expected behavior**: What should have happened
- **Actual behavior**: What actually happened
- **Screenshots**: If applicable
- **Environment**:
  - OS (Windows / Mac / Linux)
  - Python version (`python --version`)
  - Package versions (`pip list`)

---

## Suggesting Features

Have an idea? Open an [Issue](https://github.com/YOUR_USERNAME/pdf-rag-astradb/issues) with the label `enhancement` and describe:

- **What** the feature does
- **Why** it would be useful
- **How** you imagine it working (optional)

---

## Code Style

- Follow **PEP 8** for Python code
- Use **docstrings** for all functions
- Keep functions small and focused (single responsibility)
- Use meaningful variable names — avoid single letters except loop counters
- Add comments for non-obvious logic

### Quick check before committing

```bash
# Check for obvious style issues
python -m py_compile app.py
python -m py_compile rag_pipeline.py
```

---

Thank you for contributing! Every bit helps. 🙌
