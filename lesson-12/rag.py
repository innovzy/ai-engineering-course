"""Questions about our documents, with four improvements that you can switch on.
Usage: python rag.py "your question" [--pages] [--valid] [--rerank] [--agent]
--pages   whole pages with their title, not small blind pieces
--valid   only documents that are valid today (documents.csv)
--rerank  the AI looks at the best 10 and chooses 3
--agent   the AI may search again, at most 3 searches"""
import csv, json, os, sys, time
from pathlib import Path
from google import genai
from google.genai import types

MODEL = os.environ.get("MODEL", "gemini-3.5-flash-lite")
client = genai.Client(http_options=types.HttpOptions(timeout=30_000))  # wait at most 30 seconds
used = {"tokens": 0, "calls": 0}
RULES = """Answer the question in one or two short sentences. Use only the sources below.
Give the numbers of all sources that you used. If the sources don't answer the full question, set found to false."""
ANSWER = {
    "type": "object",
    "properties": {
        "found": {"type": "boolean"},
        "answer": {"type": "string"},
        "sources": {"type": "array", "items": {"type": "integer"}},
    },
    "required": ["found", "answer", "sources"],
}
AGENT_RULES = """You answer questions about company documents. You get sources from a search.
First write in known what the sources already tell you, for example a name, a role or a team.
If the sources answer the full question, set found to true, and answer in one or two short sentences. Use only the sources, and give the numbers of all sources that you used.
If something is missing, set found to false, and write the next search in next_search. Use what you know now: search for the exact name, role or team. Never repeat a search."""
AGENT_ANSWER = {
    "type": "object",
    "properties": {"known": {"type": "string"}, **ANSWER["properties"], "next_search": {"type": "string"}},
    "required": ["known", "found", "answer", "sources", "next_search"],
}
CHOICE = {"type": "array", "items": {"type": "integer"}}


def patient(call):
    """If the service is busy or the free limit is reached, waits and tries again."""
    for wait in (5, 20, 40, 60):
        try:
            return call()
        except Exception as error:
            if getattr(error, "code", None) in (400, 401, 403, 404):
                raise
            time.sleep(wait)
    return call()


def ask_ai(rules, text, schema):
    reply = patient(lambda: client.interactions.create(
        model=MODEL, system_instruction=rules, input=text, store=False,
        response_format={"type": "text", "mime_type": "application/json", "schema": schema}))
    used["tokens"] += reply.usage.total_tokens
    used["calls"] += 1
    return json.loads(reply.output_text)


def embed(texts):
    contents = [types.Content(parts=[types.Part(text=t)]) for t in texts]
    result = patient(lambda: client.models.embed_content(model="gemini-embedding-2", contents=contents))
    return [e.values for e in result.embeddings]


def make_parts(options):
    """Cuts the documents into parts, and makes the numbers for each part once."""
    info = {d["file"]: d for d in csv.DictReader(open("documents.csv", encoding="utf-8"))}
    parts = []
    for p in json.loads(Path("pages_ai.json").read_text(encoding="utf-8")):
        if "--pages" in options:
            parts.append({**p, "text": f"{info[p['file']]['title']}, page {p['page']}\n{p['text']}"})
        else:  # blind pieces of 200 characters
            parts += [{**p, "text": p["text"][i:i + 200]} for i in range(0, len(p["text"]), 200)]
    saved = Path("numbers_pages.json" if "--pages" in options else "numbers_small.json")
    if not saved.exists():
        numbers = []
        for i in range(0, len(parts), 90):  # the free limit is 100 texts per minute
            if i:
                time.sleep(61)
            numbers += embed([p["text"] for p in parts[i:i + 90]])
        saved.write_text(json.dumps(numbers))
    for p, n in zip(parts, json.loads(saved.read_text())):
        p["numbers"] = n
    return [p for p in parts if "--valid" not in options or info[p["file"]]["valid"] == "yes"]


def search(question, parts, options, top=3):
    q = embed([f"task: question answering | query: {question}"])[0]
    best = sorted(parts, key=lambda p: -sum(a * b for a, b in zip(q, p["numbers"])))
    if "--rerank" not in options:
        return best[:top]
    text = "\n\n".join(f"[{i}] {p['text']}" for i, p in enumerate(best[:10], 1))
    order = ask_ai(f"Which sources help to answer the question? Give the numbers of the best {top}, best first.", f"{text}\n\nQuestion: {question}", CHOICE)
    return [best[i - 1] for i in order if 1 <= i <= 10][:top] or best[:top]


def write(parts):
    return "\n\n".join(f"[Source {i}: {p['file']}, page {p['page']}]\n{p['text']}" for i, p in enumerate(parts, 1))


def answer(question, parts, options, show=False):
    found = search(question, parts, options)
    if "--agent" not in options:
        return ask_ai(RULES, f"{write(found)}\n\nQuestion: {question}", ANSWER), found
    searches = [question]
    while True:
        r = ask_ai(AGENT_RULES, f"{write(found)}\n\nSearches so far: {searches}\nQuestion: {question}", AGENT_ANSWER)
        if r["found"] or len(searches) == 3:
            return r, found
        if show:
            print("Search again:", r["next_search"])
        searches.append(r["next_search"] or question)
        found += [p for p in search(searches[-1], parts, options) if p not in found]


if __name__ == "__main__":
    options = [a for a in sys.argv[2:] if a.startswith("--")]
    r, found = answer(sys.argv[1], make_parts(options), options, show=True)
    print("Found:", ", ".join(f"{p['file']} p.{p['page']}" for p in found))
    print("Answer:", r["answer"] if r["found"] else "Not in these documents.")
