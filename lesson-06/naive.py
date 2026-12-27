import sys
from google import genai

client = genai.Client()
tickets = open("tickets.csv", encoding="utf-8").read()

answer = client.interactions.create(
    model=sys.argv[1] if len(sys.argv) > 1 else "gemini-3.5-flash-lite",
    input="Sort these support tickets into categories:\n" + tickets,
)
print(answer.output_text)
