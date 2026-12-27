"""Shows how the memory grows.  Usage: python memory_cost.py"""
from google import genai
from chatbot import MODEL, ROLE

client = genai.Client()
history = []
questions = ["My laptop is slow.", "I restarted it. It is still slow.", "It started after I installed a new program.",
             "How do I remove that program?", "It is removed. What should I check next?", "Thanks. How can I avoid this next time?"]

for number, question in enumerate(questions, 1):
    history.append({"type": "user_input", "content": [{"type": "text", "text": question}]})
    reply = client.interactions.create(model=MODEL, system_instruction=ROLE, input=history, store=False)
    for step in reply.steps:
        history.append(step.model_dump())
    print(f"Message {number}: the model read {reply.usage.total_input_tokens} tokens")
