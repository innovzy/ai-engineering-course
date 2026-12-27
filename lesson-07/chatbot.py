"""A chatbot with a role and a memory.  Usage: python chatbot.py   (type quit to stop)"""
from google import genai

MODEL = "gemini-3.5-flash-lite"
ROLE = """You are a friendly IT helpdesk assistant for a small company.
Answer only questions about computers, accounts, printers, Wi-Fi and office software.
For any other topic, say in one sentence that you can only help with IT.
Answer in at most three short sentences. Ask one question if something is unclear.
Never ask for a password."""

client = genai.Client()
history = []  # this list is the memory


def ask(message):
    history.append({"type": "user_input", "content": [{"type": "text", "text": message}]})
    reply = client.interactions.create(
        model=MODEL,
        system_instruction=ROLE,
        input=history,
        store=False,
    )
    for step in reply.steps:  # keep the bot's answer in the memory too
        history.append(step.model_dump())
    return reply.output_text


if __name__ == "__main__":
    print("IT helpdesk bot. Type quit to stop.")
    while (message := input("You: ")).strip().lower() != "quit":
        if message.strip():
            print("Bot:", ask(message))
