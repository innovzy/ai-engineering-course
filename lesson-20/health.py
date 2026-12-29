"""Is the assistant healthy? Two questions with known answers. Usage: python health.py"""
import os, sys, time
from assistant import call_ai

CHECKS = [("How often do I get a new laptop?", "4 years"), ("Can I bring my dog to the office?", "ask hr")]
if "GEMINI_API_KEY" not in os.environ:
    sys.exit("BAD: the key is missing")
good = True
for question, must in CHECKS:
    start = time.time()
    try:
        text = call_ai(question)[0]
        state = "BAD " if must not in text.lower() else "SLOW" if time.time() - start > 10 else "OK  "
    except Exception as error:
        text, state = type(error).__name__, "BAD "
    good &= state == "OK  "
    print(state, f"{time.time() - start:.1f} s", question, "->", text[:80])
print("HEALTHY" if good else "PROBLEM: look at the log, and tell the team")
sys.exit(0 if good else 1)
