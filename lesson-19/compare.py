"""The same job in five ways: which team must solve a new ticket?
Usage: python compare.py simple|rules|rag|local|tuned
  simple = short prompt         rules = prompt with our house rules    rag = with 5 similar old tickets
  local  = small free model on your laptop (Ollama, Lesson 9)          tuned = your own model from fine_tune.py"""
import json, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
TEAMS = ["ACCOUNT", "DEVICE", "FINANCE", "NETWORK"]
SIMPLE = "Which team must solve this helpdesk ticket: ACCOUNT, DEVICE, FINANCE or NETWORK? Answer with one word."
RULES = SIMPLE + """
Our house rules:
- ACCOUNT: passwords, logins, new colleagues, and everything about mail and Outlook
- DEVICE: laptops, screens, keyboards, headsets, chargers
- NETWORK: internet, VPN, and also all printers and scanners
- FINANCE: licences, and the apps for salary, travel, invoices and time sheets"""
OLD = json.loads((HERE / "old_tickets.json").read_text(encoding="utf-8"))


def words(text):
    return {w for w in re.findall(r"[a-z]+", text.lower()) if len(w) > 3}


def similar(text, k=5):
    """The search of RAG, in its simplest form: which old tickets share the most words?"""
    w = words(text)
    return sorted(OLD, key=lambda r: -len(w & words(r["text"])) / (1 + len(words(r["text"]))) )[:k]


def gemini(rules, text):
    from ai import ask
    return ask(rules, text).output_text


def ollama(rules, text):
    body = {"model": "qwen3.5:2b", "stream": False, "think": False, "options": {"temperature": 0},
            "messages": [{"role": "system", "content": rules}, {"role": "user", "content": text}]}
    call = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(call, timeout=120).read())["message"]["content"]


def solve(way, text):
    if way == "simple":
        answer = gemini(SIMPLE, text)
    elif way == "rules":
        answer = gemini(RULES, text)
    elif way == "rag":
        examples = "\n".join(f"{r['text']} -> {r['team']}" for r in similar(text))
        answer = gemini(SIMPLE + "\nThese old tickets are similar, with the right team:\n" + examples, text)
    else:
        answer = ollama(RULES, text)
    return next((t for t in TEAMS if t in answer.upper()), "?")


if __name__ == "__main__":
    way = sys.argv[1]
    new = json.loads((HERE / "new_tickets.json").read_text(encoding="utf-8"))
    if way == "tuned":
        from fine_tune import AutoModelForSequenceClassification, AutoTokenizer, predict
        tok, model = AutoTokenizer.from_pretrained(HERE / "my_model"), AutoModelForSequenceClassification.from_pretrained(HERE / "my_model")
        start = time.time()
        marks = predict(model, tok, [r["text"] for r in new])
        seconds = time.time() - start
    else:
        if way == "local":
            solve(way, "Hello")  # the first call loads the model
        start = time.time()
        with ThreadPoolExecutor(1 if way == "local" else 3) as pool:
            marks = list(pool.map(lambda r: solve(way, r["text"]), new))
        seconds = time.time() - start
    for row, mark in zip(new, marks):
        if mark != row["team"]:
            print(f"  {row['text'][:52]:52} {mark:8} right: {row['team']}")
    right = sum(m == r["team"] for m, r in zip(marks, new))
    tokens = "0 paid tokens"
    if way in ("simple", "rules", "rag"):
        from ai import used
        tokens, seconds = f"{used['tokens'] / len(new):.0f} tokens per ticket", max(0, seconds - used["waited"] / 3)
    print(f"{way}: {right} of {len(new)} right, {tokens}, {seconds:.1f} seconds")
