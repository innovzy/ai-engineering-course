"""Asks one PDF, and checks the answer.  Usage: python ask_pdf.py "your question" """
import json, re, sys
from google import genai
from google.genai import types
from pypdf import PdfReader

FILE = "documents/travel-policy-2026.pdf"
RULES = """Answer the question in one or two short sentences. Use only the pages below.
Give the page number, and copy one exact sentence or table row from this page as the quote.
If the pages don't answer the question, set found to false."""
SCHEMA = {
    "type": "object",
    "properties": {
        "found": {"type": "boolean"},
        "answer": {"type": "string"},
        "page": {"type": "integer"},
        "quote": {"type": "string"},
    },
    "required": ["found", "answer", "page", "quote"],
}
client = genai.Client()


def embed(texts):
    contents = [types.Content(parts=[types.Part(text=t)]) for t in texts]
    result = client.models.embed_content(model="gemini-embedding-2", contents=contents)
    return [e.values for e in result.embeddings]


def plain(text):
    """Only letters and numbers, so that spaces and line ends don't matter."""
    return re.sub(r"\W+", "", text.lower())


question = sys.argv[1]
# 1. Read: one text for each page
pages = [page.extract_text() for page in PdfReader(FILE).pages]
# 2. Find: the two pages with the closest meaning
vectors = embed([f"title: none | text: {p}" for p in pages])
q = embed([f"task: question answering | query: {question}"])[0]
scores = [sum(a * b for a, b in zip(q, v)) for v in vectors]
best = sorted(range(len(pages)), key=lambda i: -scores[i])[:2]
print("Best pages:", ", ".join(f"{i + 1} ({scores[i]:.2f})" for i in best))
# 3. Answer: the AI gets only these two pages
text = "\n\n".join(f"[Page {i + 1}]\n{pages[i]}" for i in best)
reply = client.interactions.create(
    model="gemini-3.5-flash-lite",
    system_instruction=RULES,
    input=f"{text}\n\nQuestion: {question}",
    response_format={"type": "text", "mime_type": "application/json", "schema": SCHEMA},
    store=False,
)
r = json.loads(reply.output_text)
# 4. Check: is the quote really on this page?
if not r["found"]:
    print("Not in this document. Please ask the Finance team.")
else:
    ok = plain(r["quote"]) and r["page"] - 1 in best and plain(r["quote"]) in plain(pages[r["page"] - 1])
    print("Answer:", r["answer"])
    print("Page:", r["page"])
    print("Quote:", r["quote"])
    print("Check:", "OK, the quote is on this page" if ok else "STOP, the quote is not on this page")
