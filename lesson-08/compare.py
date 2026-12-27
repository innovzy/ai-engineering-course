"""How close are two sentences?  Usage: python compare.py"""
from google import genai
from google.genai import types

client = genai.Client()
sentences = [
    "My laptop gets very hot",
    "The computer is burning my legs",
    "My laptop bag is very nice",
    "mera laptop bahut garam ho raha hai",
]
contents = [types.Content(parts=[types.Part(text=s)]) for s in sentences]
result = client.models.embed_content(model="gemini-embedding-2", contents=contents)
vectors = [e.values for e in result.embeddings]
print("Numbers for one sentence:", len(vectors[0]), "| first three:", [round(v, 3) for v in vectors[0][:3]])


def closeness(a, b):
    return sum(x * y for x, y in zip(a, b))


print("Compared with:", sentences[0])
for sentence, vector in zip(sentences[1:], vectors[1:]):
    print(f"{closeness(vectors[0], vector):.2f}  {sentence}")
