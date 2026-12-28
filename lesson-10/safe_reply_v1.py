"""Hides private data, asks the AI for a reply, and puts the real values back.
Usage: python safe_reply_v1.py M01"""
import csv, re, sys
from google import genai
from mask import doubts, mask, restore

RULES = """You are a polite customer service assistant for an online shop.
Write a short reply to the customer, at most three sentences.
Labels like [NAME_1] stand for private data. Keep every label that you use exactly as it is.
Never invent a date, a price or a promise. Sign with: Customer Service."""

rows = {r["id"]: r["message"] for r in csv.DictReader(open("messages.csv", encoding="utf-8"))}
safe, table = mask(rows[sys.argv[1]])
print("GOES TO THE AI:", safe)

if doubts(safe):
    print("STOP. Check by hand:", ", ".join(doubts(safe)))
    sys.exit()
if input("Send it? (yes/no) ").strip().lower() != "yes":
    sys.exit("Not sent.")

client = genai.Client()
answer = client.interactions.create(
    model="gemini-3.5-flash-lite", system_instruction=RULES, input=safe, store=False).output_text
unknown = [label for label in re.findall(r"\[[A-Z]+_\d+\]", answer) if label not in table]
print("\nFROM THE AI:", answer)
print("\nFINAL REPLY:", restore(answer, table))
if unknown:
    print("Check by hand, unknown labels:", unknown)
