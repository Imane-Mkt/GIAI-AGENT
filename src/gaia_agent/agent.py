
import os
from typing import Dict, List, Tuple
from .llm import complete
from .tools.web import search_web, fetch_url
from .tools.utils import normalize_answer

SYS = (
    "You are a strict GAIA-style answering assistant. "
    "Given a user question and a set of web snippets, produce a SINGLE short answer string only. "
    "Do NOT include explanations, just the answer. If a number, output digits (not words). "
    "If a date, output it in the same format used in the source context when clear; otherwise use 'YYYY-MM-DD'. "
)

def _build_context(docs: List[Tuple[str, str]]) -> str:
    # docs: list of (url, text)
    chunks = []
    for i, (u, t) in enumerate(docs, 1):
        if not t:
            continue
        t = t.replace("\n", " ").strip()
        if len(t) > 1200:
            t = t[:1200] + "..."
        chunks.append(f"[{i}] {u}\n{t}")
    return "\n\n".join(chunks[-5:])  # keep last few for brevity

def answer_question(question: str, max_docs: int = 4, timeout: int = 20, model: str | None = None) -> Dict:
    query = question.strip()
    results = search_web(query, max_results=max_docs)
    docs = []
    for r in results:
        txt, kind, final = fetch_url(r["url"], timeout=timeout)
        docs.append((final, txt))

    ctx = _build_context(docs)
    prompt = (
        f"Question: {question}\n"
        f"Context (web snippets and extracts):\n{ctx}\n"
        "Answer with a single line only."
    )
    raw = complete(prompt, system=SYS, model=model, temperature=0)
    ans = normalize_answer(raw)
    used = [d[0] for d in docs if d[1]]
    return {"answer": ans, "sources": used}
