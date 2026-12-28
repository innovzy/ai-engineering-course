"""The AI uses one tool: it asks for a ticket, our Python code gets it.
Usage: python one_tool.py "What is the status of ticket T-104?" [--no-tool]"""
import json, os, sys
from pathlib import Path
from google import genai

MODEL = os.environ.get("MODEL", "gemini-3.5-flash-lite")
client = genai.Client()


def get_ticket(number):
    tickets = json.loads(Path("tickets.json").read_text(encoding="utf-8"))
    return tickets[number]


TOOL = {
    "type": "function",
    "name": "get_ticket",
    "description": "Gets one support ticket: title, status, team, person and next step.",
    "parameters": {
        "type": "object",
        "properties": {"number": {"type": "string", "description": "The ticket number, for example T-104"}},
        "required": ["number"],
    },
}
tools = [] if "--no-tool" in sys.argv else [TOOL]
rules = "You are a helpdesk assistant. Answer in one or two short sentences."
history = [{"type": "user_input", "content": [{"type": "text", "text": sys.argv[1]}]}]

reply = client.interactions.create(model=MODEL, system_instruction=rules, input=history, tools=tools, store=False)
for step in reply.steps:
    history.append(step.model_dump())
    if step.type == "function_call":
        print("1. The AI asks for:  ", step.name, step.arguments)
        result = get_ticket(**step.arguments)  # our code does the work, not the AI
        print("2. Our code gets:    ", result)
        history.append({"type": "function_result", "name": step.name, "call_id": step.id,
                        "result": [{"type": "text", "text": json.dumps(result)}]})
        reply = client.interactions.create(model=MODEL, system_instruction=rules, input=history, tools=tools, store=False)
print("3. The AI answers:   " if tools else "The AI answers:", reply.output_text)
