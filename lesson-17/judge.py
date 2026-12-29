"""An AI judge marks answers. But first, we test the judge: does it agree with a person?
Usage: python judge.py simple    or    python judge.py strict"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from ai import ask
from bot import HANDBOOK

SIMPLE = "Is this a good answer for a colleague? Write only YES or NO."
STRICT = f"""You check the answer of a chatbot. Compare it with the handbook, fact by fact.
It is good only if all three are true:
1. Every fact in the answer is in the handbook.
2. No important rule for this question is missing.
3. If the handbook has no answer, the chatbot says so.
Short answers are fine. Friendly words don't count.
First write one short sentence with the reason. Then write the last line: YES or NO.

Handbook:
{HANDBOOK}"""


def judge(row, rules):
    text = ask(rules, f"Question: {row['ask']}\nAnswer: {row['answer']}").output_text.strip()
    return text.split()[-1].strip(".*").upper() == "YES", text.replace("\n", " ")


if __name__ == "__main__":
    rules = {"simple": SIMPLE, "strict": STRICT}[sys.argv[1]]
    rows = json.loads(Path(__file__).with_name("marked.json").read_text(encoding="utf-8"))
    with ThreadPoolExecutor(4) as pool:
        marks = list(pool.map(lambda r: judge(r, rules), rows))
    for row, (mark, text) in zip(rows, marks):
        if mark != row["good"]:
            print(f"Person: {'good' if row['good'] else 'bad'}, judge: {'good' if mark else 'bad'} | {row['answer'][:70]}... ({row['why']})")
    same = sum(m == r["good"] for r, (m, _) in zip(rows, marks))
    missed = sum(m and not r["good"] for r, (m, _) in zip(rows, marks))
    print(f"{sys.argv[1]} judge: agrees in {same} of {len(rows)}. Bad answers that it liked: {missed} of {sum(not r['good'] for r in rows)}")
