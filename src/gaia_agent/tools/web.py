
import httpx
import re
from typing import List, Dict, Tuple
from duckduckgo_search import DDGS
import trafilatura
from .pdf import extract_pdf_text
from .ocr import ocr_image

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome Safari"
}

def search_web(query: str, max_results: int = 5) -> List[Dict]:
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=max_results, safesearch="off", backend="api"))
    # Each result has keys: title, href, body
    return [{"title": r.get("title"), "url": r.get("href"), "snippet": r.get("body")} for r in results if r.get("href")]

def fetch_url(url: str, timeout: int = 20) -> Tuple[str, str, str]:
    """Return (text, kind, final_url). kind in {'html','pdf','image','other'}"""
    try:
        with httpx.Client(follow_redirects=True, headers=HEADERS, timeout=timeout) as client:
            r = client.get(url)
            ct = r.headers.get("content-type","").lower()
            data = r.content
            final_url = str(r.url)

            if "pdf" in ct or final_url.endswith(".pdf"):
                text, kind = extract_pdf_text(data)
                return (text, kind, final_url)

            if any(x in ct for x in ["image/", "application/octet-stream"]) or re.search(r"\.(png|jpg|jpeg|tif|tiff)$", final_url, re.I):
                text, kind = ocr_image(data)
                return (text, kind, final_url)

            # HTML or text
            extracted = trafilatura.extract(data, favor_recall=True, include_links=False) or ""
            kind = "html"
            if not extracted:
                extracted = r.text
            return (extracted, kind, final_url)
    except Exception as e:
        return ("", "other", url)
