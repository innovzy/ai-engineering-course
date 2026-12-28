"""Tests all questions: the right tools and the right answer.  Usage: python test_tools.py [--weak]"""
import csv, re, sys
import tools
from helpdesk import answer, used

options = [a for a in sys.argv[1:] if a.startswith("--")]
name = next((a for a in sys.argv[1:] if a.endswith(".csv")), "questions.csv")
rows = list(csv.DictReader(open(name, encoding="utf-8")))
good = 0
for row in rows:
    tools.new_tickets.clear()
    text, calls = answer(row["question"], options)
    tools_ok = {c[0] for c in calls} == set(row["tools"].split())
    text_ok = bool(re.search(row["must_have"], text, re.I | re.S)) and not (row["must_not"] and re.search(row["must_not"], text, re.I))
    ok = tools_ok and text_ok
    good += ok
    print("PASS" if ok else "FAIL", "|", row["question"], "->", [f"{c[0]}{list(c[1].values())}" for c in calls], "->", text.strip(), "" if ok else "  <- wrong tool" if not tools_ok else "  <- wrong answer")
print(f"{good} of {len(rows)} | AI calls: {used['calls']} | tokens: {used['tokens']}")
