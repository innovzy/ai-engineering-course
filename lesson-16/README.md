[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 16 — When Do You Need Many Agents?
**Time:** about 60 minutes · **Cost:** free plan · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 16 on YouTube](https://youtu.be/X4H6TaXh3z8)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 15
MCP is one plug between AI and your systems. So one agent can use many tools.

## The idea: the same AI, different roles
A team of agents sounds big, but it's the same AI model, asked many times. Each time, it gets a different role and sees only its own part. Our Python code brings the result from one to the next.

**A team can help in three cases** ([Anthropic, January 2026](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them)):
1. The parts are independent, so many agents can work at the same time.
2. One agent would have to read too much, and it mixes things up.
3. The jobs are very different, and need different rules or tools.

Their first advice: **start with one agent.**

## What you need
- Python 3.11 or newer, and the package and the key from Lesson 6. Nothing new to install
- All files from this folder, with the folders `offers` and `move`. All companies and people are **made up**
- **On a Mac or Linux:** type `python3` where this guide says `python`

> **Free limits:** the team needs up to 10 AI calls for one run. My free plan allowed 15 calls per minute and 500 per day for this model. The programs wait and try again when the minute limit is reached. The tests need many calls, so don't start all of them on one day.

---

## Lab 1 (medium) — A writer and a reviewer (25 min)
The card payments didn't work. The writer makes a short message for the customers from the notes in [notes.json](notes.json). The rules are strict: at most 35 words, no sentence with more than 8 words, and no names of people or servers.

### Step 1 — Watch one run
```
python review.py payment
```
You see the message of the writer, then the answer of the AI reviewer, and in the end an exact check with normal code. Try `login` and `mail`, too.

**My real result:** the reviewer wrote "OK. (25 words)". But there were 27. An AI is not good at counting.

### Step 2 — Compare four ways
Each test makes 21 messages.
```
python review.py test alone
python review.py test self
python review.py test reviewer
python review.py test code
```

| Way | Without a mistake | Tokens per message |
|---|---|---|
| Writer alone | 14 of 21 | 210 |
| The writer checks its own text | 16 of 21 | 788 |
| A second AI is the reviewer | 16 of 21 | 676 |
| Normal code is the reviewer | **21 of 21** | 351 |

Two honest notes: the code reviewer uses the same checklist as the final score, and the AI reviewer never saw that list, so the code has an advantage. And the check is free, but the extra rounds are not (351 tokens against 210).

**If code can check it, let code check it.** Use an AI reviewer for things that you can't count.

---

## Lab 2 (complex) — One agent against a team (35 min)

### Step 1 — Independent parts: eight offers
We need four facts from each offer in the folder `offers`. Careful, every offer also has an old price, an old delivery time and an old notice.
```
python team.py offers one
python team.py offers team
```

| 5 runs each | Right | AI calls | Tokens | Seconds |
|---|---|---|---|---|
| One agent | 32 of 32 | 2 | 3,720 | 7 |
| Team | 32 of 32 | 10 | 7,964 | 29 |

The same quality, for twice as many tokens.

### Step 2 — A connected job: the office move
In the folder `move`, five teams wrote their plans. No network without electricity, no servers without the network. When is everything ready?
```
python team.py move one
python team.py move team
python team.py move better
```
`better` is still one agent, with this addition to its rules: *"Before the JSON, write down every step and calculate it. Check every special rule in the files."*

| 15 runs each | Right (of 5) | Tokens |
|---|---|---|
| One agent | 3.1 | 1,995 |
| Team | 3.9 | 3,696 |
| **One agent, better prompt** | **4.4** | 1,842 |

### Step 3 — Run the test yourself
Five runs of each way. This needs about 55 AI calls for `move` and 70 for `offers`.
```
python team.py move test
```

> These are small tests. I measured Lab 1 with `gemini-3.1-flash-lite` and Lab 2 with `gemini-3.5-flash-lite` in December 2026. An AI model doesn't always do the same thing, so your results may differ.

### Step 4 — Learn from my mistake
In my first version, the reviewer had to send the corrected answer. It wrote "No mistakes were found. The answer is accurate." and forgot the answer itself. The result: 0 of 32. Look at the end of the function `team` in [team.py](team.py). Now the code keeps the answer of the writer, if the reviewer says OK. **Always test the handover between agents.**

---

## What big tests say
[Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) tested 180 setups of agents (January 2026; the [newest version of the paper](https://arxiv.org/abs/2512.08296) has 260):
- On a finance job with independent parts, a team with a leader was **81% better** than one agent.
- On jobs where every step needs the last one, all teams were **39 to 70% worse**.

## Three questions before you build a team
1. Can code do this step? Then use code.
2. Is one agent with a better prompt good enough? Then stop here.
3. Are the parts really independent? Then try a team, and measure it against the one agent.

## Checklist for a team of agents
1. Build one agent first, and measure it
2. Give every agent one clear job
3. Write down exactly what it gives to the next one
4. One place puts everything together, and checks it
5. Compare quality, time and tokens with the one agent

## If it doesn't work
| Problem | Try this |
|---|---|
| The program waits a long time | The free limit is reached. It tries again by itself |
| It stops with error `429` | The daily limit may be used up. Look at your [limits in Google AI Studio](https://aistudio.google.com/rate-limit) and try again the next day |
| `0 of 32 right` | Is the folder `offers` next to `team.py`? Do you have `offers_solution.json`? |
| Error with the key | See the table in Lesson 6 |

## Homework
Write three offers of your own, for something that you really want to buy. Put them in the folder `offers`, and write the right facts in `offers_solution.json`. Then run both, the one agent and the team. Which one is better, and how many tokens does it need? Write it in the video comments.

## Extra challenge
Give the better prompt to the writer of the team, too. Does the team now win on the connected job?

## Learn more
- [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Research paper: Why do multi-agent LLM systems fail?](https://arxiv.org/abs/2503.13657)

**Next · Lesson 17:** How do you know your AI is good? (Evals)

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
