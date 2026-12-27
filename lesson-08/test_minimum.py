"""New questions: four have a note, four don't.  Usage: python test_minimum.py"""
from search import MINIMUM, by_meaning, load_notes

HAS_NOTE = {
    "My phone was stolen in the train": "N026",
    "The paper is jammed": "N042",
    "I can't remember my mail password": "N001",
    "ghar se office ka network kaise use karu": "N034",
}
NO_NOTE = ["What is on the lunch menu today?", "Who won the cricket match?", "How do I bake a cake?", "When do I get my salary?"]

notes, vectors = load_notes()
good = 0
for question, right in {**HAS_NOTE, **{q: None for q in NO_NOTE}}.items():
    score, note = by_meaning(question, notes, vectors, 1)[0]
    found = note["id"] if score >= MINIMUM else None
    good += found == right
    print("PASS" if found == right else "FAIL", f"{score:.2f}", question, "->", note["title"] if found else "no good note")
print(good, "of 8 passed")
