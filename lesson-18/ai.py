"""One helper for all programs of this lesson: ask the AI, and count calls and tokens.
MODEL with a colon, like qwen3.5:2b = a small free model on your laptop, with Ollama (Lesson 9)."""
import json, os, sys, threading, time, urllib.request
from types import SimpleNamespace
from google import genai
from google.genai import types

MODEL = os.environ.get("MODEL", "gemini-3.5-flash-lite")
LOCAL = ":" in MODEL
client = None  # made at the first question, so the tricked AI needs no key
used = {"calls": 0, "tokens": 0, "waited": 0}
lock = threading.Lock()


class Step(SimpleNamespace):
    def model_dump(self):
        return vars(self)


def ask_local(rules, history, tools):
    """The same question for the small model on this laptop."""
    messages = [{"role": "system", "content": rules}]
    for step in [{"type": "user_input", "content": [{"text": history}]}] if isinstance(history, str) else history:
        if step["type"] == "function_call":
            messages.append({"role": "assistant", "content": "", "tool_calls": [{"function": {"name": step["name"], "arguments": step["arguments"]}}]})
        elif step["type"] == "function_result":
            messages.append({"role": "tool", "tool_name": step["name"], "content": step["result"][0]["text"]})
        else:
            messages.append({"role": "user" if step["type"] == "user_input" else "assistant", "content": step["content"][0]["text"]})
    body = {"model": MODEL, "messages": messages, "stream": False, "think": False,
            "tools": [{"type": "function", "function": {k: t[k] for k in ("name", "description", "parameters")}} for t in tools]}
    call = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    message = json.loads(urllib.request.urlopen(call, timeout=300).read())["message"]
    steps = [Step(type="function_call", name=c["function"]["name"], arguments=c["function"]["arguments"], id=str(i)) for i, c in enumerate(message.get("tool_calls") or [])]
    if message.get("content"):
        steps.insert(0, Step(type="model_output", content=[{"type": "text", "text": message["content"]}]))
    used["calls"] += 1
    return SimpleNamespace(steps=steps, output_text=message.get("content", ""))


def ask(rules, history, tools=()):
    """history = a text, or a list with the whole conversation"""
    if LOCAL:
        return ask_local(rules, history, tools)
    global client
    with lock:
        client = client or genai.Client(http_options=types.HttpOptions(timeout=60_000, retry_options=types.HttpRetryOptions(attempts=1)))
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
