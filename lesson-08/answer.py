"""Finds the best notes, then the AI writes a short answer from them.  Usage: python answer.py "your question" """
import sys
from search import MINIMUM, by_meaning, client, load_notes

RULES = """You are a helpdesk assistant. Answer the question in at most two short sentences.
Use only the notes. Write the number of the note that you used, like [N012].
If the notes don't answer the question, say: I don't know. Please call the helpdesk.
Answer in the language of the question."""

question = sys.argv[1]
notes, vectors = load_notes()
found = [note for score, note in by_meaning(question, notes, vectors) if score >= MINIMUM]
if not found:
    print("No good note found. Please call the helpdesk.")
else:
    text = "\n".join(f"[{n['id']}] {n['title']}. {n['text']}" for n in found)
    reply = client.interactions.create(
        model="gemini-3.5-flash-lite",
        system_instruction=RULES,
        input=f"Notes:\n{text}\n\nQuestion: {question}",
        store=False,
    )
    print(reply.output_text)
