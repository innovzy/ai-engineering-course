"""Reads all PDF files in the folder "documents".
Usage: python read_docs.py          simple reading, saves pages_simple.json
       python read_docs.py --ai     the AI looks at every page, saves pages_ai.json"""
import base64, json, sys
from pathlib import Path
from google import genai
from pypdf import PdfReader

FOLDER = Path("documents")
TASK = """Write down the text of every page of this document, word for word. Don't summarize.
Write a table row by row. In each row, repeat the column names, like this:
Laptop | Office staff: 900 | Field staff: 1,200
If a table field is empty, write: empty.
If you can't read a word, write [unclear]. Leave out the footer."""
SCHEMA = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {"page": {"type": "integer"}, "text": {"type": "string"}},
        "required": ["page", "text"],
    },
}


def simple(file):
    return [{"page": i, "text": p.extract_text()} for i, p in enumerate(PdfReader(file).pages, 1)]


def with_ai(file):
    client = genai.Client()
    data = base64.b64encode(file.read_bytes()).decode()
    reply = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=[
            {"type": "document", "data": data, "mime_type": "application/pdf"},
            {"type": "text", "text": TASK},
        ],
        response_format={"type": "text", "mime_type": "application/json", "schema": SCHEMA},
        store=False,
    )
    pages = json.loads(reply.output_text)
    assert [p["page"] for p in pages] == list(range(1, len(PdfReader(file).pages) + 1)), "A page is missing. Try again."
    print("  tokens:", reply.usage.total_tokens)
    return pages


ai = "--ai" in sys.argv
result = []
for file in sorted(FOLDER.glob("*.pdf")):
    print(file.name)
    pages = with_ai(file) if ai else simple(file)
    for p in pages:
        if len(p["text"]) < 20:
            print(f"  page {p['page']}: NO TEXT. Is it a scan?")
        result.append({"file": file.name, **p})
name = "pages_ai.json" if ai else "pages_simple.json"
Path(name).write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(result), "pages saved in", name)
