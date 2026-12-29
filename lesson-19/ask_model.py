"""Ask your own model. Usage: python ask_model.py "My printer is broken"    (first run fine_tune.py)"""
import sys
import torch
from fine_tune import HERE, TEAMS, AutoModelForSequenceClassification, AutoTokenizer

tok = AutoTokenizer.from_pretrained(HERE / "my_model")
model = AutoModelForSequenceClassification.from_pretrained(HERE / "my_model").eval()
with torch.no_grad():
    sure = model(**tok(sys.argv[1], truncation=True, max_length=64, return_tensors="pt")).logits.softmax(1)[0]
for team, part in sorted(zip(TEAMS, sure.tolist()), key=lambda x: -x[1]):
    print(f"{team:8} {part:4.0%} {'#' * round(part * 40)}")
print("->", TEAMS[sure.argmax()] if sure.max() > 0.8 else "not sure: ask a person")
