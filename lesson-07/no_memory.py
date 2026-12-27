from google import genai

client = genai.Client()
MODEL = "gemini-3.5-flash-lite"

for message in ["My name is Asha and my laptop is a Dell.", "What is my name, and which laptop do I have?"]:
    reply = client.interactions.create(model=MODEL, input=message, store=False)
    print("You:", message)
    print("Bot:", reply.output_text, "\n")
