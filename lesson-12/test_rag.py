"""Tests all questions.  Usage: python test_rag.py [file.csv] [--pages] [--valid] [--rerank] [--agent]"""
import csv, re, sys, time
from rag import answer, make_parts, used

options = [a for a in sys.argv[1:] if a.startswith("--")]
name = next((a for a in sys.argv[1:] if a.endswith(".csv")), "questions.csv")
parts = make_parts(options)
rows = list(csv.DictReader(open(name, encoding="utf-8")))
good = searched = 0
start = time.time()
for row in rows:
    r, found = answer(row["question"], parts, options)
    places = {f"{p['file']}:{p['page']}" for p in found}
    in_search = set(row["places"].split()) <= places
    if row["places"]:
        ok = r["found"] and bool(re.search(row["must_have"], r["answer"], re.I | re.S))
        if row["must_not"] and re.search(row["must_not"], r["answer"]):  # for example, last year's price
            ok = False
    else:  # the documents don't have this answer
        ok = not r["found"]
    good += ok
    reason = "" if ok else "  <- the right page was NOT found" if not in_search else "  <- the page was there, but the answer is wrong"
    print("PASS" if ok else "FAIL", "|", row["question"], "->", r["answer"] if r["found"] else "not in these documents", reason)
print(f"{good} of {len(rows)} | AI calls: {used['calls']} | tokens: {used['tokens']} | seconds: {time.time() - start:.0f}")
