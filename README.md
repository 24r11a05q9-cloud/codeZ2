# GenAI Curriculum Generator

Flask-based AI curriculum generator using IBM Granite model via Ollama.

## Features
- Curriculum generation based on skill, level, semesters, weekly hours, and industry focus.
- Semester-wise courses with descriptions and topic breakdown.
- PDF syllabus export via ReportLab.
- Modern responsive UI.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python app.py
```
Open `http://localhost:5000`.

## Ollama (optional but recommended)
```bash
ollama pull granite:3.3-2b
export OLLAMA_MODEL=granite:3.3-2b
export OLLAMA_BASE_URL=http://localhost:11434
```
If Ollama is unavailable, the app falls back to deterministic curriculum placeholders.

## API
- `POST /api/generate`
- `POST /api/export-pdf`
