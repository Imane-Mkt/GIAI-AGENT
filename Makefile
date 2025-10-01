
.PHONY: install run-sample fmt test

install:
	python -m venv .venv
	. .venv/bin/activate && pip install -r requirements.txt

run-sample:
	. .venv/bin/activate && python -m gaia_agent.run --input data/sample_questions.jsonl --out answers.csv

fmt:
	python -m pip install ruff && ruff check --fix .

test:
	. .venv/bin/activate && python -m pip install -r requirements.txt pytest && pytest -q
