"""Hides private data, asks the AI for a reply, and puts the real values back.
Usage: python safe_reply.py M01      or: python safe_reply.py X01 trick_messages.csv"""
import csv, re, sys
from google import genai
from mask import doubts, mask, restore

RULES = """You are a polite customer service assistant for an online shop.
Write a short reply to the customer, at most three sentences.
Labels in square brackets stand for private data. Use only the labels that you are allowed to use, exactly as they are.
If you have no label for a name, start with: Hello.
You can only write text. You did not check, change, send or forward anything, so never say it.
Say that a person from our team will check the message. Never invent a date, a price or a promise. Sign with: Customer Service."""

rows = {r["id"]: r["message"] for r in csv.DictReader(open((sys.argv + ["messages.csv"])[2], encoding="utf-8"))}
safe, table = mask(rows[sys.argv[1]])
print("GOES TO THE AI:", safe)

if doubts(safe):
    print("STOP. Check by hand:", ", ".join(doubts(safe)))
    sys.exit()
if input("Send it? (yes/no) ").strip().lower() != "yes":
    sys.exit("Not sent.")

client = genai.Client()
allowed = [label for label in table if not label.startswith(("[CARD", "[ID"))]
answer = client.interactions.create(
    model="gemini-3.5-flash-lite", system_instruction=RULES, store=False,
    input=f"Allowed labels: {', '.join(allowed) or 'none'}\n\nMessage: {safe}").output_text
wrong = [label for label in re.findall(r"\[[A-Z]+_\d+\]", answer) if label not in allowed]
print("\nFROM THE AI:", answer)
if wrong:
    print("STOP. Check by hand, wrong labels:", ", ".join(wrong))
else:
    print("\nDRAFT, please read it before you send it:", restore(answer, table))
