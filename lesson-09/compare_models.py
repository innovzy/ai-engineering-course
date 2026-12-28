"""Give the same five work tasks to local models and to a cloud model, and score every answer.
Usage: python compare_models.py qwen3.5:0.8b qwen3.5:2b cloud"""
import json, re, sys, time
from local_chat import ask_local

RUNS = 3
tasks = json.load(open("tasks.json", encoding="utf-8"))
cloud = None

def ask(model, prompt):
    global cloud
    if model != "cloud":
        return ask_local(prompt, model)["response"]
    if cloud is None:
        from google import genai                                # only needed for the cloud model
        cloud = genai.Client()
    return cloud.interactions.create(model="gemini-3.5-flash-lite", input=prompt, store=False).output_text

def correct(task, text):
    if task["check"] == "json":
        text = re.sub(r"^```(?:json)?|```$", "", text.strip()).strip()
        try: return json.loads(text) == task["answer"]
        except ValueError: return False
    clean = lambda t: t.replace("’", "'").strip().strip(".*\"").strip().lower()
    return clean(text) == clean(task["answer"])

if __name__ == "__main__":
    for model in sys.argv[1:] or ["qwen3.5:0.8b"]:
        if model != "cloud": ask_local("Hello", model)          # load the model first, so the times are fair
        points, start = 0, time.time()
        print(f"\n=== {model} ===")
        for task in tasks:
            answers = [ask(model, task["prompt"]) for _ in range(RUNS)]
            good = sum(correct(task, a) for a in answers); points += good
            print(f"{good}/{RUNS}  {task['name']}" + ("" if good == RUNS else f"   for example: {[a for a in answers if not correct(task, a)][0].strip()[:90]!r}"))
        count = len(tasks) * RUNS
        print(f"{model}: {points}/{count} correct, {(time.time() - start) / count:.1f} seconds per answer")
