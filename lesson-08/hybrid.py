"""Words + meaning together, tested with new difficult questions.  Usage: python hybrid.py"""
import csv
from search import by_meaning, by_words, load_notes


def both(question, notes, vectors, top=3):
    """Every search gives points for its best places: 1/(60 + place). Then we add the points."""
    points = {}
    for results in (by_words(question, notes, 10), by_meaning(question, notes, vectors, 10)):
        for place, (_, note) in enumerate(results, 1):
            points[note["id"]] = points.get(note["id"], 0) + 1 / (60 + place)
    names = {n["id"]: n for n in notes}
    return sorted(((p, names[i]) for i, p in points.items()), key=lambda s: -s[0])[:top]


if __name__ == "__main__":
    notes, vectors = load_notes()
    questions = list(csv.DictReader(open("questions-new.csv", encoding="utf-8")))
    good = {"words": 0, "meaning": 0, "both": 0}
    for q in questions:
        row = {"words": by_words(q["question"], notes, 1), "meaning": by_meaning(q["question"], notes, vectors, 1), "both": both(q["question"], notes, vectors, 1)}
        ids = {k: v[0][1]["id"] if v else "-" for k, v in row.items()}
        for k in good: good[k] += ids[k] == q["right_note"]
        print(q["right_note"], ids, f"{row['meaning'][0][0]:.2f}", q["question"])
    print("First result is right:", {k: f"{v} of {len(questions)}" for k, v in good.items()})
