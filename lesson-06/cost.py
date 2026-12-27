"""How many tokens does the job use, and what would it cost?  Usage: python cost.py tickets.csv"""
import json
import sys
import time
from google import genai
from sort_tickets import MODEL, RULES, SCHEMA, read_tickets

# Paid price in US dollars for one million tokens. Check the official price page, prices can change.
PRICE_IN, PRICE_OUT = 0.30, 2.50
client = genai.Client()


def run(tickets):
    lines = "\n".join(json.dumps(ticket) for ticket in tickets)
    reply = client.interactions.create(model=MODEL, input=RULES + lines, store=False,
                                       response_format={"type": "text", "mime_type": "application/json", "schema": SCHEMA})
    return reply.usage.total_input_tokens, reply.usage.total_tokens - reply.usage.total_input_tokens


def report(name, parts):
    start, read, written = time.time(), 0, 0
    for part in parts:
        i, o = run(part)
        read, written = read + i, written + o
    cost = (read * PRICE_IN + written * PRICE_OUT) / 1_000_000
    print(f"{name}: {len(parts)} requests, {read} tokens read, {written} written, {time.time() - start:.0f} seconds, ${cost:.6f}")


tickets = read_tickets(sys.argv[1])
report("All in one request ", [tickets])
report("First 5, one by one", [[t] for t in tickets[:5]])
