"""One agent against a team. The same job, the same files, the same AI model.
Usage: python team.py offers|move one|better|team
       python team.py offers|move test              5 runs of each
       better = one agent with better rules"""
import json, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import ai

HERE = Path(__file__).parent
JOBS = {
    "offers": """Compare the laptop offers for a new customer who signs a contract in January 2027 and rents standard laptops.
For every company: price (euros per laptop and month), delivery_days (normal delivery), warranty_months (laptop), notice_months.""",
    "move": """Plan the office move on Saturday. When is every part ready? Find these times, like "08:15":
electricity_ready, network_ready (after its test), servers_ready, phones_ready, move_ends.""",
}
SHAPE = {
    "offers": 'Your answer ends with this JSON: {"Company": {"price": 0, "delivery_days": 0, "warranty_months": 0, "notice_months": 0}, ...}. Use only the first word of the company name.',
    "move": 'Your answer ends with this JSON: {"electricity_ready": "", "network_ready": "", "servers_ready": "", "phones_ready": "", "move_ends": ""}',
}
READ = [{"type": "function", "name": "read_file", "description": "Reads one file.",
         "parameters": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}}]


def one_agent(job, files, more=""):
    """One agent with one tool. It decides what it reads."""
    history = [{"type": "user_input", "content": [{"type": "text", "text": f"{JOBS[job]}\nFiles: {', '.join(files)}\n{SHAPE[job]}"}]}]
    for _ in range(12):  # step limit
        reply = ai.ask("You are a careful assistant. Read all files that you need, then answer." + more, history, READ)
        history += [s.model_dump() for s in reply.steps]
        asked = [s for s in reply.steps if s.type == "function_call"]
        if not asked:
            return reply.output_text
        for s in asked:
            text = files.get(s.arguments.get("name"), "There is no such file.")
            history.append({"type": "function_result", "name": s.name, "call_id": s.id, "result": [{"type": "text", "text": text}]})
    return "{}"


def better_agent(job, files):
    """Still one agent. Only the rules are better."""
    return one_agent(job, files, " Before the JSON, write down every step and calculate it. Check every special rule in the files.")


def team(job, files):
    """One researcher per file (all at the same time), then a writer, then a reviewer."""
    def research(name):
        return f"{name}: " + ai.ask("You are a researcher. You get one file. Write short notes with every fact that helps the team with the job. Don't do the whole job.",
                                    f"Job of the team: {JOBS[job]}\n\nFile {name}:\n{files[name]}").output_text
    with ThreadPoolExecutor(len(files)) as pool:
        notes = "\n\n".join(pool.map(research, files))
    draft = ai.ask("You are the writer of the team. Use only the notes of the researchers.", f"{JOBS[job]}\n\nNotes:\n{notes}\n\n{SHAPE[job]}").output_text
    review = ai.ask("You are the reviewer of the team. Compare the answer with the notes. If all is right, answer only: OK. If not, list the mistakes.",
                    f"{JOBS[job]}\n\nNotes:\n{notes}\n\nAnswer of the writer:\n{draft}").output_text
    if review.strip().upper().startswith("OK"):
        return draft  # the program keeps the answer. My first reviewer said "no mistakes", and the answer was lost
    return ai.ask("You are the writer of the team. Correct your answer.",
                  f"{JOBS[job]}\n\nNotes:\n{notes}\n\nYour answer:\n{draft}\n\nThe reviewer says:\n{review}\n\n{SHAPE[job]}").output_text


def points(job, text):
    """Compares the answer with the solution. Normal code, no AI."""
    solution = json.loads((HERE / f"{job}_solution.json").read_text(encoding="utf-8"))
    try:
        answer = json.loads(text[text.index("{"):text.rindex("}") + 1])
    except ValueError:
        answer = {}
    if job == "move":
        checks = [(k, answer.get(k), v) for k, v in solution.items()]
    else:
        checks = [(f"{c} {k}", (answer.get(c) or {}).get(k), v) for c, facts in solution.items() for k, v in facts.items()]
    return sum(str(a) == str(v) for _, a, v in checks), len(checks), [f"{k}: {a}, right is {v}" for k, a, v in checks if str(a) != str(v)]


def run(job, who):
    files = {p.name: p.read_text(encoding="utf-8") for p in sorted((HERE / job).glob("*.txt"))}
    ai.reset()
    start = time.time()
    text = {"one": one_agent, "better": better_agent, "team": team}[who](job, files)
    right, of, wrong = points(job, text)
    return {"right": right, "of": of, "wrong": wrong, "seconds": round(time.time() - start - ai.used["waited"], 1), **ai.used}


def show(job, who, r):
    print(f"{job:7}{who:7}{r['right']:5} of {r['of']:.0f} right,{r['calls']:5} AI calls,{r['tokens']:7.0f} tokens,{r['seconds']:5} seconds", flush=True)


if __name__ == "__main__":
    job = sys.argv[1]
    if sys.argv[2:] == ["test"]:  # all three ways, 5 runs each
        for who in ("one", "better", "team"):
            runs = [run(job, who) for _ in range(5)]
            show(job, who, {k: round(sum(r[k] for r in runs) / 5, 1) for k in ("right", "of", "calls", "tokens", "seconds")})
    else:
        r = run(job, sys.argv[2])
        show(job, sys.argv[2], r)
        for w in r["wrong"]:
            print("  wrong:", w)
