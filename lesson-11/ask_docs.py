"""Asks many documents. The answer has a file name and a page number.
Usage: python ask_docs.py "your question"             uses pages_ai.json
       python ask_docs.py "your question" --simple    uses pages_simple.json"""
import json, re, sys, time
from pathlib import Path
from google import genai
from google.genai import errors, types

RULES = """Answer the question in one or two short sentences. Use only the pages below.
Give the number of the source, and copy one exact sentence or table row from it as the quote.
If the pages don't answer the question, set found to false."""
SCHEMA = {
    "type": "object",
    "properties": {
        "found": {"type": "boolean"},
        "answer": {"type": "string"},
        "source": {"type": "integer"},
        "quote": {"type": "string"},
    },
    "required": ["found", "answer", "source", "quote"],
}
client = genai.Client()


def patient(call):
    """If the free limit is reached, waits one minute and tries again."""
    for _ in range(3):
        try:
            return call()
        except errors.APIError as error:
            if error.code not in (429, 503):
                raise
            print("Busy or free limit reached. Waiting one minute...")
            time.sleep(61)
    return call()


def embed(texts):
    contents = [types.Content(parts=[types.Part(text=t)]) for t in texts]
    result = patient(lambda: client.models.embed_content(model="gemini-embedding-2", contents=contents))
    return [e.values for e in result.embeddings]


def load(name):
    """Loads the pages. Makes the numbers for the pages only once."""
    pages = [p for p in json.loads(Path(name).read_text(encoding="utf-8")) if len(p["text"]) >= 20]
    saved = Path(name.replace("pages", "numbers"))
    if saved.exists() and saved.stat().st_mtime > Path(name).stat().st_mtime:
        return pages, json.loads(saved.read_text())
    numbers = embed([f"title: {p['file']} | text: {p['text']}" for p in pages])
    saved.write_text(json.dumps(numbers))
    return pages, numbers


def find(question, pages, numbers, top=3):
    q = embed([f"task: question answering | query: {question}"])[0]
    scores = [(sum(a * b for a, b in zip(q, n)), i) for i, n in enumerate(numbers)]
    return [pages[i] for _, i in sorted(scores, reverse=True)[:top]]


def plain(text):
    return re.sub(r"\W+", "", text.lower())


def answer(question, best):
    text = "\n\n".join(f"[Source {i}: {p['file']}, page {p['page']}]\n{p['text']}" for i, p in enumerate(best, 1))
    reply = patient(lambda: client.interactions.create(
        model="gemini-3.5-flash-lite",
        system_instruction=RULES,
        input=f"{text}\n\nQuestion: {question}",
        response_format={"type": "text", "mime_type": "application/json", "schema": SCHEMA},
        store=False,
    ))
    r = json.loads(reply.output_text)
    if r["found"]:
        ok = 1 <= r["source"] <= len(best) and plain(r["quote"]) and plain(r["quote"]) in plain(best[r["source"] - 1]["text"])
        r["check"] = bool(ok)
        r["page"] = best[r["source"] - 1] if 1 <= r["source"] <= len(best) else None
    return r


if __name__ == "__main__":
    name = "pages_simple.json" if "--simple" in sys.argv else "pages_ai.json"
    r = answer(sys.argv[1], find(sys.argv[1], *load(name)))
    if not r["found"]:
        print("Not in these documents.")
    else:
        print("Answer:", r["answer"])
        print("Source:", r["page"]["file"], "page", r["page"]["page"])
        print("Quote:", r["quote"])
        print("Check:", "OK, the quote is on this page" if r["check"] else "STOP, please look at the page")
