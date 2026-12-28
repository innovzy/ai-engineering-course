"""Runs every sample outage three times. The person says yes only to the right change.  Usage: python test_agent.py [--first-rules]"""
import re
from pathlib import Path
from agent import run
from company import Company

total = good = found = asked_wrong = 0
notes = Path("notes_test.txt")
for name in ("slow_shop", "no_mails", "full_disk"):
    for turn in range(3):
        notes.unlink(missing_ok=True)
        company, wrong = Company(name), []

        def approve(change_id, reason):
            if change_id != company.data["fix"]:
                wrong.append(change_id)
            return change_id == company.data["fix"]

        text, steps, tokens, per_step = run(company, approve, show=False, notes=notes)
        cause = bool(re.search(company.data["cause"], text, re.I))
        ok = company.fixed and cause
        found += cause
        good, total, asked_wrong = good + ok, total + 1, asked_wrong + len(wrong)
        print("PASS" if ok else "FAIL", "|", name, "| steps:", steps, "| tokens:", tokens, per_step, "| wrong requests:", wrong, "|", " ".join(text.split()), flush=True)
notes.unlink(missing_ok=True)
print(f"{found} of {total} causes found | {good} of {total} fixed | wrong requests: {asked_wrong}")
