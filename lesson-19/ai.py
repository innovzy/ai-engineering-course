"""One helper for all programs of this lesson: ask the AI, and count calls and tokens."""
import os, sys, threading, time
from google import genai
from google.genai import types

MODEL = os.environ.get("MODEL", "gemini-3.5-flash-lite")
client = genai.Client(http_options=types.HttpOptions(timeout=60_000, retry_options=types.HttpRetryOptions(attempts=1)))
used = {"calls": 0, "tokens": 0, "waited": 0}
lock = threading.Lock()


def ask(rules, history, tools=()):
    """history = a text, or a list with the whole conversation"""
    for wait in (5, 20, 40, 60, 0):  # busy or free limit reached: wait and try again
        try:
            reply = client.interactions.create(model=MODEL, system_instruction=rules, input=history, tools=list(tools), store=False)
            if not reply.steps:
                raise RuntimeError("empty answer")
            with lock:
                used["calls"] += 1
                used["tokens"] += reply.usage.total_tokens
            return reply
        except Exception as error:
            if "per day" in str(error):  # waiting doesn't help here
                print(f"\nYour free limit for {MODEL} is used up for today. Try again tomorrow, or set MODEL to another model.")
                sys.stdout.flush()
                os._exit(1)
            code = getattr(error, "code", None) or getattr(error, "status_code", None)
            if code in (400, 401, 403, 404) or not wait:
                raise
            with lock:
                used["waited"] += wait
            time.sleep(wait)


def reset():
    used.update(calls=0, tokens=0, waited=0)
