"""Writer and reviewer: does a second AI make the text better?
Usage: python review.py [payment|login|mail]           shows one run
       python review.py test alone|self|reviewer|code  21 runs"""
import json, re, sys
from pathlib import Path
from ai import ask, used

CASES = json.loads(Path(__file__).with_name("notes.json").read_text(encoding="utf-8"))
RULES = """- 35 words or less
- no sentence with more than 8 words
- say when it started, when it really ended, and what the customer has to know
- no names of people or servers
- don't use the words "sorry", "apologize" or "unfortunately\""""
WRITER = "You write short messages for customers about a problem that is over. Write only the message, without a title. Rules:\n" + RULES
REVIEWER = "You check a message for customers. You didn't write it. Compare it with the notes and with every rule. Count the words. " \
           "If all is fine, answer only: OK. If not, list only the problems, in short words. Rules:\n" + RULES


def problems(case, text):
    """The exact check: normal code, no AI."""
    found, low = [], text.lower()
    if len(text.split()) > 35:
        found.append(f"{len(text.split())} words, but only 35 are allowed")
    for s in re.split(r"(?<=[.!?])\s+", text.strip()):
        if len(s.split()) > 8:
            found.append(f"this sentence has {len(s.split())} words, but only 8 are allowed: {s}")
    found += [f"missing: {w}" for w in case["must"] if not re.search(w, low)]
    found += [f"must not be there: {w}" for w in case["never"] + ["sorry", "apologize", "unfortunately"] if w.lower() in low]
    return found


def write(name, mode, show=False):
    case, say = CASES[name], print if show else (lambda *a: None)
    talk = "Notes: " + case["notes"]
    text = ask(WRITER, talk).output_text.strip()
    say("\nWriter:", text)
    for _ in range(2):  # at most two reviews
        if mode == "alone":
            break
        if mode == "self":
            answer = ask(WRITER, f"{talk}\n\nYour message: {text}\n\nCheck your message against every rule. If all is fine, answer only: OK. If not, list the problems.").output_text
        elif mode == "reviewer":
            answer = ask(REVIEWER, f"{talk}\n\nMessage: {text}").output_text
        else:
            answer = "\n".join(problems(case, text)) or "OK"
        say("\nReview:", answer)
        if answer.strip().upper().startswith("OK"):
            break
        text = ask(WRITER, f"{talk}\n\nYour message: {text}\n\nProblems:\n{answer}\n\nWrite the message again without these problems.").output_text.strip()
        say("\nWriter:", text)
    return text


if __name__ == "__main__":
    if sys.argv[1:2] == ["test"]:
        good, names = 0, list(CASES)
        for run in range(21):
            name = names[run % 3]
            text = write(name, sys.argv[2])
            left = problems(CASES[name], text)
            good += not left
            print(run + 1, name, "OK" if not left else left, flush=True)
        print(f"{sys.argv[2]}: {good} of 21 without a problem, {used['calls']} calls, {used['tokens'] // 21} tokens per message")
    else:
        name = sys.argv[1] if len(sys.argv) > 1 else "payment"
        mode = sys.argv[2] if len(sys.argv) > 2 else "reviewer"
        text = write(name, mode, show=True)
        print("\nExact check:", problems(CASES[name], text) or "OK")
