"""Version 1: hides everything that has a clear pattern.  Usage: python mask_patterns.py"""
import csv, re

PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]*\w"),
    ("CARD", r"\b(?:\d{4}[ -]?){3}\d{4}\b"),
    ("PHONE", r"(?:\+91[ -]?)?\b\d{5}[ -]?\d{5}\b"),
]


def mask(text):
    """Returns the safe text, and a table to put the real values back."""
    table = {}
    for kind, pattern in PATTERNS:
        def hide(match):
            label = f"[{kind}_{sum(kind in k for k in table) + 1}]"
            table[label] = match.group()
            return label
        text = re.sub(pattern, hide, text)
    return text, table


if __name__ == "__main__":
    for row in csv.DictReader(open("messages.csv", encoding="utf-8")):
        print(row["id"], mask(row["message"])[0])
