
import re

def normalize_answer(s: str) -> str:
    if s is None:
        return ""
    s = s.strip()
    # Remove surrounding quotes
    if len(s) >= 2 and ((s[0] == '"' and s[-1] == '"') or (s[0] == "'" and s[-1] == "'")):
        s = s[1:-1].strip()
    # Collapse whitespace
    s = re.sub(r"\s+", " ", s)
    # Avoid trailing sentence punctuation if likely a single fact
    if len(s) > 3 and s[-1] in ".!?;:":
        s = s[:-1]
    return s.strip()
