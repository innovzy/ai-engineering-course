from google import genai

# The client finds the key in the GEMINI_API_KEY variable
client = genai.Client()

# Send one message to the AI model
answer = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Explain what an API is, in two short sentences.",
)

# Print the reply
print(answer.output_text)
