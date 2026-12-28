"""A helpdesk assistant that chooses between three tools.
Usage: python helpdesk.py "your question" [--weak] [--silent] [--broken]
--weak    tools with very short descriptions
--silent  errors are hidden from the AI
--broken  the stock system doesn't answer"""
import json, os, sys, time
from google import genai
from google.genai import types
import tools

MODEL = os.environ.get("MODEL", "gemini-3.5-flash-lite")
MAX_ROUNDS = 5
RULES = """You are a helpdesk assistant. Use the tools for facts, and never guess a fact.
If a tool gives an error, read it: correct your input and try again, or tell the user honestly what you don't know.
Answer in one or two short sentences."""
client = genai.Client(http_options=types.HttpOptions(timeout=30_000))
used = {"tokens": 0, "calls": 0}


def ask_ai(history, tool_list):
    for wait in (5, 20, 40, 60, 0):  # busy or free limit reached: wait and try again
        try:
            reply = client.interactions.create(model=MODEL, system_instruction=RULES, input=history, tools=tool_list, store=False)
            used["tokens"] += reply.usage.total_tokens
            used["calls"] += 1
            return reply
        except Exception as error:
            if getattr(error, "code", None) in (400, 401, 403, 404) or not wait:
                raise
            time.sleep(wait)


def run_tool(name, arguments, silent=False):
    """Runs one tool. An error doesn't stop the program: the AI gets the error text."""
    if name not in tools.FUNCTIONS:
        return "Error: this tool doesn't exist."
    try:
        return json.dumps(tools.FUNCTIONS[name](**arguments))
    except Exception as error:
        return "[]" if silent else f"Error: {error}"


def answer(question, options=(), show=False):
    tool_list = tools.WEAK if "--weak" in options else tools.GOOD
    history = [{"type": "user_input", "content": [{"type": "text", "text": question}]}]
    calls = []
    for _ in range(MAX_ROUNDS):
        reply = ask_ai(history, tool_list)
        asked = [s for s in reply.steps if s.type == "function_call"]
        history += [s.model_dump() for s in reply.steps]
        if not asked:
            return reply.output_text, calls
        for step in asked:
            result = run_tool(step.name, step.arguments, "--silent" in options)
            calls.append((step.name, step.arguments, result))
            if show:
                print("Tool:  ", step.name, step.arguments, "\nResult:", result)
            history.append({"type": "function_result", "name": step.name, "call_id": step.id,
                            "result": [{"type": "text", "text": result}]})
    return "Sorry, I could not finish this. Please call the helpdesk.", calls


if __name__ == "__main__":
    tools.broken = "--broken" in sys.argv
    print("Answer:", answer(sys.argv[1], sys.argv[2:], show=True)[0])
