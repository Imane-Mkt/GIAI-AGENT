
import os, sys, argparse, json, csv, pandas as pd
from typing import List, Dict
from dotenv import load_dotenv
from .agent import answer_question

def _read_rows(path: str) -> List[Dict]:
    if path.endswith(".jsonl"):
        rows = []
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                rows.append(json.loads(line))
        return rows
    elif path.endswith(".csv"):
        df = pd.read_csv(path)
        return df.to_dict(orient="records")
    else:
        raise ValueError("Input must be .jsonl or .csv")

def _get_col(r: Dict, keys: List[str], default=None):
    for k in keys:
        if k in r and r[k] is not None:
            return r[k]
    return default

def main():
    load_dotenv()

    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=str, help="Path to JSONL or CSV with task_id and question")
    ap.add_argument("--q", type=str, help="Single question string")
    ap.add_argument("--out", type=str, default="answers.csv", help="Output CSV path")
    ap.add_argument("--max_docs", type=int, default=int(os.getenv("MAX_DOCS", 4)))
    ap.add_argument("--timeout", type=int, default=int(os.getenv("REQUEST_TIMEOUT", 20)))
    ap.add_argument("--model", type=str, default=os.getenv("MODEL"))
    args = ap.parse_args()

    rows = []
    if args.q:
        rows = [{"task_id": "q1", "question": args.q}]
    elif args.input:
        rows = _read_rows(args.input)
    else:
        print("Provide --q or --input")
        sys.exit(1)

    out_rows = []
    for r in rows:
        task_id = _get_col(r, ["task_id", "id", "question_id"], default=str(len(out_rows) + 1))
        q = _get_col(r, ["question", "query", "prompt"])
        if not q:
            print(f"Skipping row with missing question: {r}")
            continue
        res = answer_question(q, max_docs=args.max_docs, timeout=args.timeout, model=args.model)
        out_rows.append({"task_id": task_id, "answer": res["answer"]})

    # Write output
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["task_id", "answer"])
        w.writeheader()
        for r in out_rows:
            w.writerow(r)

    print(f"Wrote {len(out_rows)} answers -> {args.out}")

if __name__ == "__main__":
    main()
