
# GAIA Q&A Agent — Starter

A minimal, testable Q&A agent you can run on GAIA-style questions (with web browsing, PDF parsing, and OCR).

## 0) Clone & bootstrap
```bash
git init gaia-agent
cd gaia-agent
# (If you downloaded this zip, unzip here first)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 1) Configure API keys
Copy env template and set your model:
```bash
cp .env.example .env
# edit .env to set OPENAI_API_KEY and MODEL (e.g., gpt-4o-mini)
```

## 2) Try a single question
```bash
python -m gaia_agent.run --q "What is the capital of Finland?" --out answers.csv
```

## 3) Run on a file
Prepare a JSONL (or CSV) with columns:
- `task_id`
- `question`

Example:
```
{"task_id": "ex1", "question": "When did the Eiffel Tower open?"}
{"task_id": "ex2", "question": "Distance between Paris and Lyon in km (driving)?"}
```
Run:
```bash
python -m gaia_agent.run --input data/sample_questions.jsonl --out answers.csv
```

## 4) Layout
```
.
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── pyproject.toml
├── src/gaia_agent
│   ├── __init__.py
│   ├── agent.py
│   ├── llm.py
│   ├── run.py
│   └── tools
│       ├── web.py
│       ├── pdf.py
│       ├── ocr.py
│       └── utils.py
├── data
│   └── sample_questions.jsonl
└── tests
    └── test_normalize.py
```

## 5) Notes
- The agent keeps answers short (single line). Adjust `normalize_answer` if GAIA requires stricter formatting.
- OCR requires Tesseract to be installed on your system (`tesseract` binary). Without it, the agent skips OCR gracefully.
- Replace the LLM in `llm.py` if you prefer another provider or a local model.

## 6) Make commands (optional)
```bash
make install
make run-sample
```
