"""Compares the AI result with my own answers.  Usage: python score.py my_answers.csv"""
import csv
import sys

read = lambda name: {r["ticket_id"]: r["category"] for r in csv.DictReader(open(name, encoding="utf-8"))}
mine, ai = read(sys.argv[1] if len(sys.argv) > 1 else "my_answers.csv"), read("sorted.csv")

same = [t for t in mine if ai.get(t) == mine[t]]
print(f"Same answer: {len(same)} of {len(mine)}")
for t in mine:
    if t not in same:
        print(f"{t}: I said {mine[t]}, AI said {ai.get(t)}")
