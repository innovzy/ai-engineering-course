"""Compares the two searches with our 12 questions.  Usage: python test_search.py"""
import csv
from search import by_meaning, by_words, load_notes

notes, vectors = load_notes()
questions = list(csv.DictReader(open("questions.csv", encoding="utf-8")))
points = {"words": 0, "meaning": 0}
for q in questions:
    words = by_words(q["question"], notes, 1)
    score, best = by_meaning(q["question"], notes, vectors, 1)[0]
    w_ok = bool(words) and words[0][1]["id"] == q["right_note"]
    m_ok = best["id"] == q["right_note"]
    points["words"] += w_ok
    points["meaning"] += m_ok
    print(f"words {'YES' if w_ok else 'no ':3} | meaning {'YES' if m_ok else 'no ':3} {score:.2f} | {q['question']} -> {best['title']}")
print(f"First result is right: words {points['words']} of {len(questions)}, meaning {points['meaning']} of {len(questions)}")
