[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 19 — Train Your Own Small AI Model (Fine-Tuning)
**Time:** about 60 minutes · **Cost:** free · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 19 on YouTube](https://youtu.be/WKYnxkac9Vg)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 18
A rule in the prompt is a request. Normal code is a lock.

## The idea: note, folder or training
How does an AI learn the rules of your company?

| Way | Like a new colleague with … | Good for |
|---|---|---|
| **Prompt** | a short note on the desk | the first try, always |
| **RAG** (Lesson 10) | a folder to look things up | facts that change |
| **Fine-tuning** | a long training | one simple job, thousands of times |

Our job: every helpdesk ticket must go to the right team: `ACCOUNT`, `DEVICE`, `FINANCE` or `NETWORK`. The company has a strange rule: printers belong to `NETWORK`.

## What you need
- Python 3.11 or newer
- All files from this folder in one folder. All tickets are **made up**
- Two packages. This is a bigger download (a few hundred MB or more), so use your Wi-Fi at home:
```
python -m pip install torch transformers
```
- **On a Mac or Linux:** type `python3` where this guide says `python`

### Open the files in VS Code
1. On the [GitHub page](https://github.com/innovzy/ai-engineering-course), click on **Code**, and then on **Download ZIP**. Unpack it.
2. In VS Code, click on **File**, **Open Folder**, and choose the folder `lesson-19`. You see the files on the left.
3. Click on **Terminal**, **New Terminal**. Type all commands of this guide there.

> **In the video I type some lines live.** In your files they are already there, so all commands work at once. Do you want to type them, too? In `fine_tune.py`, delete the four lines from Step 3 first, and save with Ctrl+S (Mac: ⌘+S).

---

## Lab 1 (medium) — Train a small model (30 min)
No key, no costs. The model is from Google, it's open, and it has only about 17 MB. The program downloads it by itself.

### Step 1 — Look at the data
- [old_tickets.json](old_tickets.json): 400 old tickets with the right team, for the training
- [new_tickets.json](new_tickets.json): 40 new tickets, only for the exam. The model never sees them in the training

> **The most important rule:** never test a model with the examples from the training. If you know the questions before the exam, a good result means nothing.

### Step 2 — Start the training
```
python fine_tune.py
```
**My real result:**
```
Before: 11 of 40 new tickets right
Turn 1: mistake 1.181, old tickets right: 321 of 400
...
Turn 8: mistake 0.012, old tickets right: 400 of 400
After: 32 of 40 new tickets right, trained in 35 seconds
```
With four teams, you get about 10 of 40 if you only guess. So before the training, the model knew nothing. Your numbers can be a little different.

### Step 3 — Understand the four lines
Open [fine_tune.py](fine_tune.py). This is the heart of it:
```python
loss = model(**batch, labels=...).loss   # how wrong is the guess?
loss.backward()                          # how must every number in the model change?
learn.step()                             # change it a little
learn.zero_grad()                        # ready for the next 16 tickets
```

### Step 4 — Ask your own model
```
python ask_model.py "My printer is broken"
python ask_model.py "Something is wrong here"
```
You see how sure the model is. If it isn't sure enough, the program says: ask a person. But be careful: a model can also be very sure, and wrong.

### Step 5 — Read the mistakes
```
python compare.py tuned
```
You see the 8 wrong tickets. For example "The computer switches off by itself." The words "switches off" were never in the training. **Better examples** often help more than a bigger model.

---

## Lab 2 (complex) — Five ways for the same job (30 min)
```
python compare.py simple
python compare.py rules
python compare.py rag
python compare.py local
python compare.py tuned
```
- For the first three ways, you need the package and the key from Lesson 6. Each one needs 40 AI calls
- For `local`, you need Ollama from Lesson 9, and the model: `ollama pull qwen3.5:2b`

**My real result:**

| Way | Right (of 40) | Tokens per ticket | Seconds for 40 | Do the tickets leave the laptop? |
|---|---|---|---|---|
| 1. Big AI, short prompt | 33 | 35 | 107 | yes |
| 2. Big AI, with house rules | 40 | 102 | 79 | yes |
| 3. Big AI, with 5 similar old tickets (RAG) | 40 | 115 | 160 | yes |
| 4. Small model with Ollama | 40 | no costs | 190 | no |
| 5. Our own trained model | 32 | no costs | under 1 | no |

> The big AI was `gemini-3.1-flash-lite`, on the free plan, in December 2026. The files use `gemini-3.5-flash-lite` if you don't choose another model. The seconds of the big AI depend on how busy the service is: on another day, the newer model needed only 22 to 28 seconds. One or two points more or less can be luck (see Lesson 17).

---

## When is fine-tuning a good idea?
**Yes:** a simple job that comes thousands of times, many good examples, data that must stay in your house, or very fast answers.

**No:** your facts change often (take RAG), you only have 20 examples (put them into the prompt), or nobody has tested a good prompt before.

**News:** in December 2026, OpenAI closed its own fine-tuning service for new trainings ([source](https://platform.openai.com/docs/deprecations)). Open models on your own computer stay with you. For bigger open models, look at **LoRA**: it trains only a small part of the numbers, so it needs less memory.

## Your plan
1. Collect real examples, without private data
2. Keep some of them away, for the exam
3. Test a good prompt first
4. Train a small model, and compare
5. Look at the mistakes, and make better examples

## If it doesn't work
| Problem | Try this |
|---|---|
| `No module named torch` | Install the two packages again |
| The first start takes long | It loads the packages and the small model. The next start is faster |
| `my_model` is not found | Run `python fine_tune.py` first |
| `Connection refused` with `local` | Start Ollama first (see Lesson 9) |
| `No module named google` | Install the package from Lesson 6. You need it only for `simple`, `rules` and `rag` |

## Homework
Train with only 100 old tickets. The program saves nothing, it's only a test:
```
python fine_tune.py 100
```
Then train with all 400. How many points do you get? Write both numbers in the video comments. Are you surprised? Think about it: are 400 similar tickets really better than 100?

## Extra challenge
Write 20 new tickets like the 8 wrong ones, but not the same, and add them to `old_tickets.json`. Train again. Is it better?

**Next · Lesson 20:** Ready for real users

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
