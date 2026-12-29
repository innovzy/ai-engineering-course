"""Fine-tuning on your own laptop: a tiny open model learns from 400 old tickets.
Usage: python fine_tune.py            trains (about one minute) and saves the model in the folder my_model
       python fine_tune.py 100        only a test: trains with 100 old tickets, and saves nothing
Install first: pip install torch transformers"""
import json, os, random, sys, time
from pathlib import Path
os.environ["HF_HUB_VERBOSITY"] = "error"  # show only important messages
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer, logging

logging.set_verbosity_error()
logging.disable_progress_bar()

HERE = Path(__file__).parent
BASE = "google/bert_uncased_L-2_H-128_A-2"  # a very small open model from Google, about 17 MB
TEAMS = ["ACCOUNT", "DEVICE", "FINANCE", "NETWORK"]


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def predict(model, tok, texts):
    model.eval()
    with torch.no_grad():
        out = model(**tok(texts, padding=True, truncation=True, max_length=64, return_tensors="pt")).logits
    return [TEAMS[i] for i in out.argmax(1).tolist()]


def points(model, tok, rows):
    return sum(p == r["team"] for p, r in zip(predict(model, tok, [r["text"] for r in rows]), rows))


if __name__ == "__main__":
    random.seed(1)
    torch.manual_seed(1)
    old, new = load("old_tickets.json"), load("new_tickets.json")
    if len(sys.argv) > 1:
        old = random.sample(old, int(sys.argv[1]))
    tok = AutoTokenizer.from_pretrained(BASE)
    model = AutoModelForSequenceClassification.from_pretrained(BASE, num_labels=len(TEAMS))
    print(f"Before: {points(model, tok, new)} of {len(new)} new tickets right")
    learn = torch.optim.AdamW(model.parameters(), lr=5e-4)
    start = time.time()
    for turn in range(1, 9):  # it reads all old tickets eight times
        random.shuffle(old)
        model.train()
        for i in range(0, len(old), 16):
            rows = old[i:i + 16]
            batch = tok([r["text"] for r in rows], padding=True, truncation=True, max_length=64, return_tensors="pt")
            loss = model(**batch, labels=torch.tensor([TEAMS.index(r["team"]) for r in rows])).loss
            loss.backward()   # how must every number in the model change?
            learn.step()      # change it a little
            learn.zero_grad()
        print(f"Turn {turn}: mistake {loss.item():.3f}, old tickets right: {points(model, tok, old)} of {len(old)}")
    print(f"After: {points(model, tok, new)} of {len(new)} new tickets right, trained in {time.time() - start:.0f} seconds")
    if len(sys.argv) == 1:
        model.save_pretrained(HERE / "my_model")
        tok.save_pretrained(HERE / "my_model")
