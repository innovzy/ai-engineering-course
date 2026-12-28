"""Tests the 16 questions.  Usage: python test_docs.py   or   python test_docs.py --simple"""
import csv, re, sys
from ask_docs import answer, find, load

pages, numbers = load("pages_simple.json" if "--simple" in sys.argv else "pages_ai.json")
rows = list(csv.DictReader(open("questions.csv", encoding="utf-8")))
good = 0
for row in rows:
    r = answer(row["question"], find(row["question"], pages, numbers))
    if not row["file"]:  # this answer is in no document
        ok = not r["found"]
    else:
        ok = r["found"] and bool(re.search(row["must_have"], r["answer"], re.I)) and r["page"]["file"] == row["file"] and r["page"]["page"] == int(row["page"])
    good += ok
    where = f"{r['page']['file']} p.{r['page']['page']}, quote {'OK' if r['check'] else 'NOT FOUND'}" if r["found"] else "not in these documents"
    print("PASS" if ok else "FAIL", "|", row["question"], "->", r["answer"] if r["found"] else "-", f"({where})")
print(good, "of", len(rows), "passed")
