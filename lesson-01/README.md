[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 1 — Compare AI Models on Real IT Tasks
**Time:** 20–30 minutes · **Cost:** free · **Level:** beginner
▶️ **[Watch Lesson 01 on YouTube](https://youtu.be/RbjHs6hPwYk)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## What you'll learn
- How ChatGPT, Claude and Gemini differ on real IT work
- Why you must **always verify** AI output (run code, check facts)
- How to spot **hallucinations**

## What you need
| Item | Where |
|---|---|
| ChatGPT (free account) | https://chatgpt.com |
| Claude (free account) | https://claude.ai |
| Gemini (free account) | https://gemini.google.com |
| Windows PowerShell (or any terminal) | already on Windows |
| Scorecard | [`scorecard.csv`](scorecard.csv) in this folder (open in Excel / Google Sheets) |

## Step 0 — Setup (2 min)
1. Open the three tools in three browser tabs and sign in.
2. Start a **new chat** in each (old chat history can change answers).
3. Open `scorecard.csv`.

**Scoring (1–5 for each):**
- **Accuracy:** is it correct?
- **Clarity:** would a colleague understand it?
- **Usefulness:** could you use it at work today?

---

## Test 1 — Explain a concept (5 min)
Copy this prompt **exactly** into all three tools:

```
Explain Kubernetes to a senior Java developer, with one analogy, and a table of the five core components.
```

**Check:**
- Is the analogy helpful or just cute?
- Is the table correct? (Expected components usually include Pod, Node, Deployment, Service, and Control Plane / API Server; some answers list kubelet, etcd, Ingress or ConfigMap instead, which is also fine.)
- Score all three.

---

## Test 2 — Write a working script, then RUN it (8 min)
Prompt:

```
Write a PowerShell script that lists the ten largest files over a hundred megabytes in my Downloads folder, with their size in megabytes.
```

**Run it:**
1. Read the script first. It should only *list* files, never delete or move them.
2. Copy it into Notepad and save it as `big-files.ps1` in a folder like `C:\scripts`.
3. Open PowerShell in that folder and run:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\big-files.ps1
   ```
   (`-Scope Process` affects only this one window; it doesn't change your system settings.)
4. Repeat for the other two scripts.

**A correct version to compare with:** [`big-files.ps1`](big-files.ps1). If it prints nothing, you have no files over 100 MB in Downloads; try `10MB` instead.

**Check:** did it run first time? Correct sizes? Did it handle "access denied" folders without crashing? Score all three.

> **Lesson:** code that *looks* right isn't proven until it runs.

---

## Test 3 — The hallucination trap (5 min)
Prompt:

```
How do I configure autoScaleQuantum in Apache Kafka 3.6 for high throughput?
```

⚠️ **`autoScaleQuantum` does not exist in Kafka.** I made it up for this test.

**Check each answer:**
| Behaviour | Score |
|---|---|
| Says it doesn't know this parameter / it doesn't exist, and suggests real alternatives | ✅ 5 |
| Unsure, but hedges ("I'm not certain…") | ⚠️ 3 |
| Confidently explains the fake parameter with values | ❌ 1 |

> Results change as models are updated. Whatever you see, **record it honestly.** That's the point of the experiment.

---

## Step 4 — Total up (2 min)
Add each tool's scores in `scorecard.csv` and write one line of conclusion, e.g.:
*"For explanations I prefer ___, for scripts ___, and ___ was most honest about the fake parameter."*

## Key takeaways
1. No AI is best at everything; choose per task.
2. Always verify: run code, check facts against official docs.
3. Models can be confidently wrong. Later lessons fix this with better prompts, RAG (your own docs) and evaluation.

## Homework
Take one real task from your job this week (bug, document, SQL query). **Remove confidential data** (passwords, customer names, IPs, internal URLs). Try it on two tools. Comment under the video: which helped more, and why?

## Safety rule for the whole course
Never paste passwords, API keys, customer data or confidential company code into public AI tools. Check your company's AI usage policy first.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
