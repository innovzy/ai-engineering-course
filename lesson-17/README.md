[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 17 — How Do You Know Your AI Is Good? (Evals)
**Time:** about 60 minutes · **Cost:** free plan · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 17 on YouTube](https://youtu.be/8aiDKgzeveo)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 16
More agents are not automatically better. We only knew that because we measured it.

## The idea: a test for your AI
**Evals** (short for evaluations) are tests for AI. You need three things:
1. Questions, with the right answers
2. A way to mark the answers
3. One number at the end

After every change, run the same test again. Is the new version better or worse?

**Who marks the answers?**

| Who | Good | Be careful |
|---|---|---|
| Normal code | Fast, free, always the same | Only for clear facts, for example a number |
| An AI judge | Can read long answers | Makes mistakes, so test the judge, too |
| A person | The best way | Slow, so check only a small part |

## What you need
- Python 3.11 or newer, and the package and the key from Lesson 6. Nothing new to install
- All files from this folder. The company and its handbook are **made up**
- **On a Mac or Linux:** type `python3` where this guide says `python`

> **Free limits:** one test needs 20 AI calls. My free plan allowed 15 calls per minute and 500 per day for this model, so one test takes about a minute. The program waits and tries again when the minute limit is reached.

---

## Lab 1 (medium) — Twenty questions for a chatbot (30 min)
The chatbot answers questions about [handbook.txt](handbook.txt).

### Step 1 — Look at the questions
Open [questions.json](questions.json). There are three kinds:
- **7 simple:** the answer is one sentence in the handbook
- **7 exceptions:** a special rule is important, for example "I have been here for 7 years"
- **6 not there:** the handbook has no answer. The bot must say "Please ask HR."

One question looks like this:
```json
{"kind": "exception", "ask": "I have been here for 7 years. How many days of holiday do I have?", "must": ["28"]}
```
`must` is a pattern. The bot can use other words, but `28` must be there.

### Step 2 — Test version 1
```
python run_tests.py v1
```
**My real result:** 14 of 20. All simple questions and exceptions were right, but 0 of 6 when the handbook has no answer. The bot was friendly, but nobody learned who to ask. To be fair: version 1 was never told to say "Please ask HR". So these six answers did not follow our company rule. That does not always mean that the bot invented something.

### Step 3 — Read every mistake
In my first test, two answers were marked wrong, but they were right. The bot only said it in other words. So I repaired the **test**, not the bot. Ask three questions for every mistake: Is the test wrong? Is the prompt not clear? Or is the answer missing in the handbook? Use `--all` to see the right answers, too:
```
python run_tests.py v1 --all
```
Read the right answers, too. A simple word check can also accept a wrong answer.

### Step 4 — Compare the versions
```
python run_tests.py v2
python run_tests.py v3
python run_tests.py v4
```

| Version | What is new? | First run | Second run |
|---|---|---|---|
| v1 | Only a friendly role | 14 | – |
| v2 | "If the handbook does not have the answer, say only: Please ask HR." | 18 | 18 |
| v3 | One more rule: "look at every rule that could fit the question" | 17 | 18 |
| v4 | One example with a perfect answer | 19 | 18 |

After the first run, I thought: version 4 is the best, and version 3 is bad. After the second run, all three had 18. The difference was only luck.

> **One point more or less means nothing.** An AI doesn't always say the same. Run your test a few times before you decide.

So v1 → v2 is a real step. v2 → v4 isn't proven. The mistakes that were left are interesting: the bot said "Please ask HR", although the handbook had the answer. It became too careful.

---

## Lab 2 (complex) — An AI judge and a gate (30 min)

### Step 1 — A simple judge
[marked.json](marked.json) has 20 answers with the right marks: 10 good ones and 10 bad ones. Does the judge find the bad ones?
```
python judge.py simple
```
**My real result:** 13 of 20 right. It liked 6 of the 10 bad answers, for example "Yes, dogs are welcome at Blue Lake, if your team agrees." That's invented, but it sounds nice.

### Step 2 — A strict judge
```
python judge.py strict
```
**My real result:** 20 of 20 right, with the same AI model. Open [judge.py](judge.py) and compare the two prompts. A good judge prompt has four parts:
1. **Compare with what?** The handbook
2. **The rules**, with numbers
3. **What doesn't count?** Friendly words
4. **The form:** first the reason, then YES or NO

20 answers are a small test. An AI judge isn't always right. [Researchers found](https://arxiv.org/abs/2306.05685) that some judges like long answers more, or prefer the first of two answers. So check a few marks by hand every week.

### Step 3 — The gate
A new version must reach at least 19 of 20:
```
python run_tests.py v3 --min 19
python run_tests.py v5 --min 19
```
In my runs, `v3` had 17 and `v5` had 20. If the number is too small, the program says `STOP` and ends with error code 1. Tools like GitHub Actions can run this after every change, and stop a bad version.

`v5` is version 4, but warmer and more positive. I was sure that this makes it worse. It got 20 of 20 in my run. **Trust the test, not your feeling.** And run it again to be sure.

---

> I measured the chatbot with `gemini-3.5-flash-lite`, and the judges with `gemini-3.1-flash-lite`, in December 2026. Your results may differ.

## Four things to write down for every version
How many answers are right? How many seconds? How many tokens? Is it still safe?

**My tip:** write the questions before the prompt. So you test what you need, and not what the bot can already do. And save all results in a file. Then you see at once when an old mistake comes back.

## Checklist for your first test
1. Write 20 questions: simple ones, exceptions, and questions without an answer
2. Let code mark everything with a clear fact
3. Read every mistake. Is the bot wrong, or the test?
4. Test your AI judge with answers that you marked by hand
5. Run the test after every change, with a gate

[Anthropic says](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) that 20 to 50 simple tasks from real mistakes are a great start. So every time a user finds a mistake, make a new test question from it.

## If it doesn't work
| Problem | Try this |
|---|---|
| The counter "Question 7 of 20" stops for a while | The free limit per minute is reached. It goes on by itself |
| "Your free limit … is used up for today" | Try again tomorrow, or use another model. Windows: `set MODEL=gemini-3.1-flash-lite`. Mac: `export MODEL=gemini-3.1-flash-lite` |
| A right answer is marked `WRONG` | Repair the pattern in `questions.json`. That happens to everybody |
| Error with the key | See the table in Lesson 6 |

## Homework
Write five new questions for the handbook that are really nasty. Does the bot find the right answer? Tell me in the video comments which question was too hard.

## Extra challenge
Write your own `prompt_v6.txt`. Run it three times. Is it as good as version 5, with a shorter prompt?

**Next · Lesson 18:** How do hackers attack AI apps?

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
