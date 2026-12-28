"""How many private items are hidden?  Usage: python test_mask.py messages.csv private_items.csv"""
import csv, re, sys
import mask, mask_patterns


def visible(item, safe_text):
    """True if any part of the item (4 letters or more) can still be read."""
    parts = [p for p in re.findall(r"\w+", item) if len(p) >= 4]
    return any(p in safe_text for p in parts)


files = sys.argv[1:] or ["messages.csv", "private_items.csv"]
messages = {r["id"]: r["message"] for r in csv.DictReader(open(files[0], encoding="utf-8"))}
items = list(csv.DictReader(open(files[1], encoding="utf-8")))
for name, tool in (("Version 1, patterns only", mask_patterns), ("Version 2, patterns + names", mask)):
    still_open = [i for i in items if visible(i["item"], tool.mask(messages[i["id"]])[0])]
    print(f"{name}: {len(items) - len(still_open)} of {len(items)} hidden")
    for i in still_open:
        note = "   (the check stops it)" if tool is mask and mask.doubts(mask.mask(messages[i["id"]])[0]) else ""
        print("   still visible:", i["id"], i["item"], note)
same = [m for m in messages.values() if mask.restore(*mask.mask(m)) == m]
print("Put back exactly the same:", len(same), "of", len(messages))
