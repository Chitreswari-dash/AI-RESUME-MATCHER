
# AI Resume Matcher

An intelligent resume screening tool that analyses a resume against a job description using **TF-IDF vectorisation** and **cosine similarity** to produce a match score, skill gap report, and ATS recommendations.

Built with Python · Flask · Scikit-Learn · NLTK · pdfplumber

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [How It Works — The NLP Pipeline](#2-how-it-works)
3. [Tech Stack](#3-tech-stack)
4. [Project Structure](#4-project-structure)
5. [Setup & Installation](#5-setup--installation)
6. [Running the App](#6-running-the-app)
7. [Running the Tests](#7-running-the-tests)
8. [Uploading to GitHub](#8-uploading-to-github)
9. [Features](#9-features)
10. [Troubleshooting](#10-troubleshooting)
11. [Interview Cheat Sheet](#11-interview-cheat-sheet)

---

## 1. Project Overview

This project mimics the core of what enterprise talent platforms like Eightfold AI do at scale: take a candidate's resume and a job description, measure how well they align using NLP, and surface insights.

**What the app does:**
- Accepts a resume as a PDF upload
- Accepts a job description pasted into a text area
- Extracts text from the PDF using `pdfplumber`
- Cleans and preprocesses both texts using `nltk`
- Converts both into TF-IDF vectors using `scikit-learn`
- Calculates a cosine similarity score (0–100%)
- Extracts matching skills, missing skills, and extra skills
- Displays ATS-targeted recommendations in a clean web UI

---

## 2. How It Works

```
Resume PDF ──► Text Extraction (pdfplumber)
                      │
                      ▼
Job Description ──► Text Preprocessing (NLTK)
                    ├── Lowercase
                    ├── Remove URLs, emails, punctuation
                    ├── Tokenise (split into words)
                    ├── Remove stop words ("the", "and", "is")
                    └── Lemmatise ("running" → "run")
                              │
                              ▼
                    TF-IDF Vectorisation (Scikit-Learn)
                    Each document → numerical vector
                              │
                              ▼
                    Cosine Similarity → Match Score (0–100%)
                              │
                              ▼
                    Skill Extraction (regex matching)
                    ├── Matching skills (in both)
                    ├── Missing skills (in JD, not in resume)
                    └── Extra skills (in resume, not in JD)
                              │
                              ▼
                    Flask Web UI → Results Page
```

**Key concepts:**

- **TF-IDF** (Term Frequency – Inverse Document Frequency): Scores words by how important they are to *this* document relative to all documents. Words like "python" or "flask" score high; words like "team player" score low because they appear everywhere.

- **Cosine Similarity**: Treats each document as a vector (arrow) in multi-dimensional space. Two vectors pointing in the same direction = high similarity. The angle between them, not their length, determines the score — so a short resume and long resume can score equally well.

- **Lemmatisation**: Reduces words to their root form. "developing", "developed", "developer" all become "develop", preventing the same concept from being counted as different words.

---

## 3. Tech Stack

| Library | Purpose |
|---|---|
| Flask | Web framework — routes, templates, form handling |
| pdfplumber | PDF text extraction |
| scikit-learn | TfidfVectorizer, cosine_similarity |
| nltk | Tokenisation, stop words, lemmatisation |
| pandas | (Available for advanced ranking features) |
| numpy | Numerical operations (used by scikit-learn internally) |
| Werkzeug | Secure file upload handling |
| python-dotenv | Load environment variables from .env |

---

## 4. Project Structure

```
ai-resume-matcher/
├── app/
│   ├── __init__.py          # Flask app factory (create_app function)
│   ├── routes.py            # URL endpoints: / and /analyze
│   ├── extractor.py         # PDF → raw text (pdfplumber)
│   ├── preprocessor.py      # Raw text → cleaned tokens (NLTK)
│   ├── vectorizer.py        # Cleaned text → TF-IDF vectors (sklearn)
│   ├── matcher.py           # Orchestrates the full pipeline
│   ├── skill_extractor.py   # Keyword/skill matching against skills list
│   └── utils.py             # File handling helpers
├── templates/
│   ├── base.html            # Shared HTML layout (navbar, footer)
│   ├── index.html           # Upload form
│   └── result.html          # Match results display
├── static/
│   ├── css/style.css        # All app styling
│   └── js/script.js         # File drop zone, counters, loading state
├── uploads/                 # Temporary PDF storage (gitignored)
├── data/
│   └── skills_list.txt      # Master list of skills for keyword extraction
├── tests/
│   └── test_matcher.py      # Unit tests for core logic
├── run.py                   # Entry point: python run.py
├── config.py                # Centralised configuration
├── requirements.txt         # Python dependencies
├── .gitignore               # Files excluded from Git
└── README.md                # This file
```

---

## 5. Setup & Installation

### Prerequisites

- Python 3.9 or higher
- pip (comes with Python)
- Git (for version control)

Check your versions:
```bash
python --version
pip --version
git --version
```

### Step 1 — Clone or download the project

If you already have the ZIP, extract it. Then open a terminal and navigate into the project folder:

```bash
cd ai-resume-matcher
```

### Step 2 — Create a virtual environment

A virtual environment isolates this project's dependencies from your system Python. This prevents version conflicts with other projects.

**Mac / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (Command Prompt):**
```bash
python -m venv venv
venv\Scripts\activate
```

**Windows (PowerShell):**
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

You will see `(venv)` appear at the start of your terminal prompt. This means the virtual environment is active.

> ⚠️ You must activate the virtual environment every time you open a new terminal for this project.

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

This installs Flask, pdfplumber, scikit-learn, nltk, and all other required libraries. It may take 2–3 minutes the first time.

### Step 4 — Download NLTK data

NLTK requires language data files that are downloaded separately. The app downloads them automatically on first run, but you can also do it manually:

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

---

## 6. Running the App

Make sure your virtual environment is active (you see `(venv)` in your terminal), then:

```bash
python run.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

Open your browser and go to: **http://127.0.0.1:5000**

**To stop the server:** Press `Ctrl + C` in your terminal.

### Using the app

1. On the home page, click the file drop zone and select your resume PDF (or drag and drop it).
2. Paste the job description text into the text area.
3. Click **Analyze Match**.
4. The results page shows your match percentage, matching skills, missing skills, and ATS recommendations.

---

## 7. Running the Tests

With the virtual environment active:

```bash
python -m pytest tests/ -v
```

If pytest is not installed:
```bash
pip install pytest
python -m pytest tests/ -v
```

Or run without pytest:
```bash
python -m unittest tests/test_matcher.py -v
```

You should see 10 tests pass. The tests cover:
- Text preprocessing (lowercase, stop word removal)
- Skill extraction (finding keywords in text)
- Matcher output (score range, required keys, edge cases)

---

## 8. Uploading to GitHub

### Step 1 — Create a GitHub repository

1. Go to [github.com](https://github.com) and sign in.
2. Click the **+** button (top right) → **New repository**.
3. Repository name: `ai-resume-matcher`
4. Description: `AI-powered resume screening using TF-IDF and cosine similarity`
5. Set to **Public**.
6. **Do NOT** check "Add a README file" (we already have one).
7. Click **Create repository**.

GitHub will show you a page with setup commands. Use the commands below.

### Step 2 — Initialise Git in your project folder

In your terminal (inside the `ai-resume-matcher` folder):

```bash
git init
git add .
git commit -m "Initial commit: AI Resume Matcher MVP"
```

### Step 3 — Connect to GitHub and push

Copy the remote URL from the GitHub page (it looks like `https://github.com/YOUR_USERNAME/ai-resume-matcher.git`), then:

```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-resume-matcher.git
git branch -M main
git push -u origin main
```

Enter your GitHub username and password (or Personal Access Token if prompted).

### Step 4 — Verify

Go to `https://github.com/YOUR_USERNAME/ai-resume-matcher` in your browser. You should see all your files.

### Making future changes

Whenever you change any file and want to update GitHub:

```bash
git add .
git commit -m "Describe what you changed"
git push
```

---

## 9. Features

### Current (MVP)
- PDF resume upload with drag-and-drop
- TF-IDF + cosine similarity match score
- Matching / missing / extra skill detection
- ATS-targeted recommendations
- Responsive web UI

### Ideas for Advanced Features

**Skill extraction improvement:** Use spaCy's Named Entity Recognition instead of regex matching for more accurate skill detection.

**Resume ranking:** Accept multiple PDF uploads and rank them against one job description — the core feature Eightfold AI uses at scale.

**Semantic matching:** Replace TF-IDF with sentence-transformers (BERT embeddings) for context-aware matching. "I built APIs" and "REST API experience" would then match even without shared keywords.

**Score breakdown:** Show which sections of the resume (Skills, Experience, Education) contribute most to the score.

**Streamlit UI:** Swap Flask for Streamlit for a data-science-friendly single-file interface.

---

## 10. Troubleshooting

**`ModuleNotFoundError: No module named 'flask'`**
You are not inside the virtual environment. Run `source venv/bin/activate` (Mac/Linux) or `venv\Scripts\activate` (Windows) first.

**`No text could be extracted from the PDF`**
The PDF is likely a scanned image (not a text-based PDF). Use a resume saved directly from Word, Google Docs, or a PDF editor. Scanned PDFs require OCR (not in scope for this project).

**`NLTK LookupError`**
Run the NLTK download command from Step 4 of the setup manually.

**Port 5000 already in use**
Another process is using port 5000. Either stop that process, or change the port in `run.py`:
```python
app.run(debug=True, port=5001)
```

**Empty match score (0%)**
Ensure both the resume and job description have substantial text. Very short inputs produce unreliable TF-IDF scores.

---

## 11. Interview Cheat Sheet

If asked to explain this project in an interview, use these answers:

**"What does TF-IDF do?"**
> TF-IDF stands for Term Frequency–Inverse Document Frequency. It scores each word by how often it appears in this document (TF) multiplied by how rare it is across all documents (IDF). This means domain-specific words like 'Kubernetes' or 'TensorFlow' score higher than common words like 'team' or 'experience'. I used Scikit-Learn's TfidfVectorizer with bigrams enabled so that two-word phrases like 'machine learning' are treated as a single feature.

**"Why cosine similarity and not Euclidean distance?"**
> Cosine similarity measures the angle between two vectors, not their length. This means a short resume and a long resume can both score equally well if they cover the same topics. Euclidean distance would unfairly penalise shorter documents just because they have fewer words.

**"How did you structure the Flask project?"**
> I used the App Factory pattern with Blueprints. The `create_app()` function in `__init__.py` initialises Flask and registers the Blueprint from `routes.py`. This separation means I can pass a TestConfig during testing without touching production settings. Each concern — extraction, preprocessing, vectorisation, matching — lives in its own module, following the Single Responsibility Principle.

**"What preprocessing steps did you apply?"**
> I lowercased the text, removed URLs and email addresses with regex, stripped non-alphabetic characters, tokenised using NLTK's `word_tokenize`, removed English stop words, and lemmatised using `WordNetLemmatizer`. Lemmatisation ensures 'developing', 'developed', and 'developer' all map to the same root, preventing the same concept from splitting across multiple features.

**"What would you improve if given more time?"**
> I would replace TF-IDF with BERT sentence embeddings using the sentence-transformers library. This would enable semantic matching — 'built REST APIs' and 'API development experience' would match even without identical keywords. I'd also add multi-resume ranking so a recruiter can upload 10 resumes and get them ranked against one JD, which is closer to how enterprise talent platforms actually work.
