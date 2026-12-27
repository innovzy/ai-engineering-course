"""Search 100 notes by meaning.  Usage: python search.py "your question" """
import csv, json, re, sys, time
from pathlib import Path
from google import genai
from google.genai import errors, types

MODEL = "gemini-embedding-2"
SIZE = 768
MINIMUM = 0.65  # below this score, we say: no good note found
client = genai.Client()


def embed(texts):
    """Turns each text into a list of numbers (length 1, so we can compare them)."""
    contents = [types.Content(parts=[types.Part(text=t)]) for t in texts]  # one list of numbers for each text
    config = types.EmbedContentConfig(output_dimensionality=SIZE)
    try:
        result = client.models.embed_content(model=MODEL, contents=contents, config=config)
    except errors.ClientError as error:
        if error.code != 429:
            raise
        print("Free limit reached. Waiting one minute...")
        time.sleep(61)
        result = client.models.embed_content(model=MODEL, contents=contents, config=config)
    vectors = [e.values for e in result.embeddings]
    return [[x / sum(y * y for y in v) ** 0.5 for x in v] for v in vectors]


def load_notes():
    """Reads the notes. Makes the numbers only for new or changed notes, and saves them in index.json."""
    notes = list(csv.DictReader(open("notes.csv", encoding="utf-8")))
    texts = [f"title: {n['title']} | text: {n['text']}" for n in notes]
    index = Path("index.json")
    saved = json.loads(index.read_text(encoding="utf-8")) if index.exists() else {}
    new = [t for t in texts if t not in saved]
    if new:
        print("Making numbers for", len(new), "notes...")
        saved.update(zip(new, embed(new)))
        index.write_text(json.dumps(saved), encoding="utf-8")
    return notes, [saved[t] for t in texts]


def by_meaning(question, notes, vectors, top=3):
    q = embed([f"task: search result | query: {question}"])[0]
    scores = [(sum(a * b for a, b in zip(q, v)), n) for n, v in zip(notes, vectors)]
    return sorted(scores, key=lambda s: -s[0])[:top]


def by_words(question, notes, top=3):
    """The old way: count the question words that are in the note."""
    small = {"i", "my", "the", "a", "is", "in", "on", "it", "to", "and", "do", "how", "for", "with", "of", "me", "that", "am", "be"}
    words = set(re.findall(r"\w+", question.lower())) - small
    scores = [(len(words & set(re.findall(r"\w+", (n["title"] + " " + n["text"]).lower()))), n) for n in notes]
    return [s for s in sorted(scores, key=lambda s: -s[0])[:top] if s[0] > 0]


if __name__ == "__main__":
    question = sys.argv[1]
    notes, vectors = load_notes()
    print("BY WORDS")
    for score, note in by_words(question, notes) or [(0, {"id": "-", "title": "nothing found"})]:
        print(f"  {score}     {note['id']}  {note['title']}")
    print("BY MEANING")
    good = [r for r in by_meaning(question, notes, vectors) if r[0] >= MINIMUM]
    if not good:
        print("  No good note found. Please call the helpdesk.")
    for score, note in good:
        print(f"  {score:.2f}  {note['id']}  {note['title']}")
