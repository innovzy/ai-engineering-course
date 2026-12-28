"""Sort support tickets with an AI model on your own laptop. The tickets never leave the computer.
Usage: python local_sort.py [model] [tickets file] [your answers file]"""
import csv, json, sys, time, urllib.request

args = sys.argv[1:] + ["qwen3.5:0.8b", "tickets.csv", "my_answers.csv"][len(sys.argv) - 1:]
model, tickets_file, answers_file = args
CATEGORIES = ["Network", "Access", "Hardware", "Software", "Other"]
RULES = """Sort the support ticket into one category.
Network: VPN, Wi-Fi, internet or connection problems.
Access: passwords, sign-in, accounts and permissions.
Hardware: a physical device or cable.
Software: an app or program that fails or must be installed.
Other: everything else, for example furniture, food or an unclear message.

Examples:
Ticket: The keyboard has two broken keys. Category: Hardware
Ticket: PowerPoint does not start since the last update. Category: Software
Ticket: The internet is very slow in the meeting room. Category: Network
Ticket: Please give me the right to open the team calendar. Category: Access
Ticket: The coffee machine is empty. Category: Other

Ticket: """
SHAPE = {"type": "object", "properties": {"category": {"type": "string", "enum": CATEGORIES}}, "required": ["category"]}

def sort_ticket(text):
    body = {"model": model, "prompt": RULES + text + " Category:", "stream": False, "think": False, "format": SHAPE, "options": {"temperature": 0}}
    request = urllib.request.Request("http://localhost:11434/api/generate", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as reply:
        return json.loads(json.load(reply)["response"])["category"]

tickets = list(csv.DictReader(open(tickets_file, encoding="utf-8")))
expected = {row["ticket_id"]: row["category"] for row in csv.DictReader(open(answers_file, encoding="utf-8"))}
sort_ticket("Hello")                                            # load the model first
start, good = time.time(), 0
for ticket in tickets:
    category = sort_ticket(ticket["text"])
    if category == expected[ticket["ticket_id"]]: good += 1
    else: print(f"{ticket['ticket_id']}  AI: {category:9} me: {expected[ticket['ticket_id']]:9} {ticket['text']}")
print(f"{model}: {good} of {len(tickets)} the same as my answers, {(time.time() - start) / len(tickets):.1f} seconds per ticket")
