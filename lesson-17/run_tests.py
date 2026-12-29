"""Runs all 20 test questions against one version of the prompt.
Usage: python run_tests.py v1        or with a limit:  python run_tests.py v2 --min 19"""
import json, re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from bot import answer


def right(test, text):
    """Normal code, no AI: every pattern must be in the answer."""
    return all(re.search(p, text.lower()) for p in test["must"])


version = sys.argv[1] if len(sys.argv) > 1 else "v1"
tests = json.loads(Path(__file__).with_name("questions.json").read_text(encoding="utf-8"))
with ThreadPoolExecutor(4) as pool:
    texts = []
    for text in pool.map(lambda t: answer(t["ask"], version), tests):
        texts.append(text)
        print(f"\rQuestion {len(texts)} of {len(tests)}", end="", flush=True)
print()

good = Counter()
for test, text in zip(tests, texts):
    ok = right(test, text)
    good[test["kind"]] += ok
    if not ok or "--all" in sys.argv:
        print("OK   " if ok else "WRONG", test["ask"], "->", text.replace("\n", " ")[:150])
total = sum(good.values())
print(f"{version}: {total} of {len(tests)}  |", "  ".join(f"{k}: {good[k]} of {n}" for k, n in Counter(t["kind"] for t in tests).items()))

if "--min" in sys.argv:  # the gate: stop if the new version is worse
    need = int(sys.argv[sys.argv.index("--min") + 1])
    print("PASSED" if total >= need else f"STOP: at least {need} must be right. Don't publish this version.")
    sys.exit(0 if total >= need else 1)
