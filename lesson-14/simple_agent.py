"""A simple agent: a goal, tools, and a loop with a step limit. It can only read.
Usage: python simple_agent.py [slow_shop|no_mails|full_disk] [--steps 8]"""
import json, os, sys, time
from google import genai
from google.genai import types
from company import READ, Company

MODEL = os.environ.get("MODEL", "gemini-3.5-flash-lite")
RULES = """You are an agent for IT problems. Work step by step with the tools until you know the cause.
Follow the problem from service to service, and compare it with the changes. Never guess.
You can only read, so don't try to fix it, and don't talk about a fix.
At the end, write one or two short sentences without formatting: the cause, and the proof."""
client = genai.Client(http_options=types.HttpOptions(timeout=30_000))


def ask_ai(history):
    for wait in (5, 20, 40, 60, 0):  # busy or free limit reached: wait and try again
        try:
            return client.interactions.create(model=MODEL, system_instruction=RULES, input=history, tools=READ, store=False)
        except Exception as error:
            if getattr(error, "code", None) in (400, 401, 403, 404) or not wait:
                raise
            time.sleep(wait)


names = [a for a in sys.argv[1:] if not a.startswith("--") and not a.isdigit()]
company = Company(names[0] if names else "slow_shop")
max_steps = int(sys.argv[sys.argv.index("--steps") + 1]) if "--steps" in sys.argv else 8

print("Goal:", company.goal)
history = [{"type": "user_input", "content": [{"type": "text", "text": company.goal}]}]
for step_number in range(1, max_steps + 1):
    reply = ask_ai(history)
    history += [s.model_dump() for s in reply.steps]
    asked = [s for s in reply.steps if s.type == "function_call"]
    if not asked:
        print("Done:", reply.output_text)
        break
    for s in asked:
        try:
            result = json.dumps(getattr(company, s.name)(**s.arguments))
        except Exception as error:
            result = f"Error: {error}"
        print(f"Step {step_number}: {s.name}", *s.arguments.values())
        history.append({"type": "function_result", "name": s.name, "call_id": s.id, "result": [{"type": "text", "text": result}]})
else:
    print(f"Stopped after {max_steps} steps. A person must continue.")
