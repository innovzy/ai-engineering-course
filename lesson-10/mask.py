"""Version 2: patterns + a list of names + a check that stops.  Usage: python mask.py"""
import csv, re
from pathlib import Path

NAMES = [n.strip() for n in Path("names.txt").read_text(encoding="utf-8").splitlines() if n.strip()]
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]*\w"),
    ("EMAIL", r"\b\w+(?: dot \w+)* at \w+(?: dot \w+)+\b(?! at )"),
    ("CARD", r"\b(?:\d{4}[ -]?){3}\d{4}\b"),
    ("ID", r"\b\d{4}[ -]?\d{4}[ -]?\d{4}\b"),
    ("ID", r"\b[A-Z]{5}\d{4}[A-Z]\b"),
    ("PHONE", r"(?:\+91[ -]?)?\b\d{5}[ -]?\d{5}\b"),
    ("ADDRESS", r"\b(?:Flat|House|Plot)\b[^.]*\b\d{6}\b"),
    ("NAME", r"\b(?:" + "|".join(sorted(map(re.escape, NAMES), key=len, reverse=True)) + r")\b"),
]
# Words that may start with a capital letter. Every other one must be checked by a person.
SAFE_WORDS = set("I PAN ID EMAIL CARD PHONE ADDRESS NAME".split())


def mask(text):
    """Returns the safe text, and a table to put the real values back."""
    table = {}
    for kind, pattern in PATTERNS:
        def hide(match):
            for label, value in table.items():
                if value == match.group():
                    return label
            label = f"[{kind}_{sum(kind in k for k in table) + 1}]"
            table[label] = match.group()
            return label
        text = re.sub(pattern, hide, text, flags=re.IGNORECASE if kind in ("NAME", "EMAIL") else 0)
    return text, table


def doubts(text):
    """Finds things that still look private: long numbers, @, and capital words inside a sentence."""
    rest = re.sub(r"\[[A-Z]+_\d+\]", "", text)
    found = re.findall(r"\d[\d -]{6,}\d|\S*@\S*", rest)
    for sentence in re.split(r"(?<=[.!?])\s+", rest):
        found += [w for w in re.findall(r"[A-Za-z]+", sentence)[1:] if w[0].isupper() and w not in SAFE_WORDS]
    return found


def restore(text, table):
    for label, value in table.items():
        text = text.replace(label, value)
    return text


if __name__ == "__main__":
    for row in csv.DictReader(open("messages.csv", encoding="utf-8")):
        safe, table = mask(row["message"])
        print(row["id"], safe, "   CHECK BY HAND: " + ", ".join(doubts(safe)) if doubts(safe) else "")
