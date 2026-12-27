"""The brain of the chatbot: role + company facts + memory."""
from pathlib import Path
from google import genai

MODEL = "gemini-3.5-flash-lite"
FACTS = Path("company_facts.txt").read_text(encoding="utf-8")
ROLE = f"""You are a friendly IT helpdesk assistant for a small company.
Answer only questions about computers, accounts, printers, Wi-Fi and office software.
For any other topic, say in one sentence that you can only help with IT.
Answer in at most three short sentences. Never ask for a password.
You can only chat. You cannot send links, open tickets or change accounts, so never offer it.
For company information, use only the facts below.
If company information is not in the facts, say you don't know and give the helpdesk phone.
Always remember and use what the user told you in this chat, like a name or a laptop.
Facts:
{FACTS}"""

client = genai.Client()


def ask(history, message):
    """Adds the message to the history, asks the AI, and returns the answer."""
    history.append({"type": "user_input", "content": [{"type": "text", "text": message}]})
    try:
        reply = client.interactions.create(model=MODEL, system_instruction=ROLE, input=history, store=False)
    except Exception:
        history.pop()  # don't keep a question that got no answer
        return "Sorry, I cannot connect to the AI right now. Please try again in a minute."
    for step in reply.steps:
        history.append(step.model_dump())
    return reply.output_text
