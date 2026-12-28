"""Ask an AI model on your own laptop. Usage: python local_chat.py "Your question" [model]
Ollama must be running. No key and no internet are needed."""
import json, sys, urllib.request

def ask_local(prompt, model="qwen3.5:0.8b"):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "think": False, "options": {"temperature": 0}}).encode()
    request = urllib.request.Request("http://localhost:11434/api/generate", body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as reply:
        return json.load(reply)

if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "Explain in one sentence what a server is."
    result = ask_local(question, *sys.argv[2:3])
    seconds = result["eval_duration"] / 1e9                     # Ollama gives the time in nanoseconds
    print(result["response"])
    print(f"\n{result['eval_count']} tokens in {seconds:.1f} seconds = {result['eval_count'] / seconds:.0f} tokens per second")
