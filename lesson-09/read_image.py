"""Read a screenshot with an AI model on your own laptop.  Usage: python read_image.py error.png "Your question" [model]"""
import base64, json, sys, time, urllib.request

MODEL = sys.argv[3] if len(sys.argv) > 3 else "qwen3.5:2b"
image = base64.b64encode(open(sys.argv[1], "rb").read()).decode()
question = sys.argv[2] if len(sys.argv) > 2 else "Which error code is in this picture, and what is the problem? Answer in one sentence."
body = {"model": MODEL, "prompt": question, "images": [image], "stream": False, "think": False, "options": {"temperature": 0}}
request = urllib.request.Request("http://localhost:11434/api/generate", json.dumps(body).encode(), {"Content-Type": "application/json"})
start = time.time()
with urllib.request.urlopen(request, timeout=300) as reply:
    print(json.load(reply)["response"])
print(f"{time.time() - start:.0f} seconds")
