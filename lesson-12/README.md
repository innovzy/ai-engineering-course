[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 12 — Why Does RAG Give Wrong Answers?
**Time:** about 60 minutes · **Cost:** free plan · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 12 on YouTube](https://youtu.be/WJ3PhyDopPg)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 11
RAG means: first **find** the right page, then **answer** from this page only. And bad reading gives wrong answers. Today the reading is good, and we still get wrong answers.

## The idea: first the reason, then the fix
When an answer is wrong, ask one question: **was the right page found?**

| Was the page found? | Where is the problem? | Examples |
|---|---|---|
| No | In the search | The pieces are bad, or the question needs two documents |
| Yes | In the answer | Two documents say different things, or an important part was cut off |

## What you need
- Python 3.11 or newer, and the package and the key from Lesson 6
- All files from this folder. In `documents` there are six PDFs of a **made-up** company: the four from Lesson 11, a phone list, and the **old** travel policy of 2025
- `pages_ai.json` already has the text of all pages, so you don't have to read the PDFs again. For your own PDFs, use `python read_docs.py --ai` (you need `pip install pypdf`)
- **On a Mac or Linux:** type `python3` where this guide says `python`

> **Free limits:** every question needs at least one AI call. My free plan allowed 15 calls per minute and 500 per day for this model. When the minute limit is reached, the program waits and tries again.

---

## Lab 1 (medium) — Find the reason (25 min)

### Step 1 — Test the first version
The first version cuts the text into blind pieces of 200 characters, like many simple examples on the internet.
```
python test_rag.py
```
For every wrong answer, the program prints the reason: `the right page was NOT found`, or `the page was there, but the answer is wrong`. It knows the right page, because [questions.csv](questions.csv) has it for every question.

### Step 2 — Look at three wrong answers
```
python rag.py "How many days do I have to send my travel costs?"
python rag.py "What may a phone for a manager cost?"
python rag.py "I need a tablet. What is the name and the extension of the person who approves it?"
```

| Question | Reason |
|---|---|
| Days for travel costs | The policies of 2025 **and** 2026 were found. Nobody told the AI which one is valid |
| Phone for a manager | The blind cut went through the table row. The word "Phone" is in one piece, and the price for managers is in the next one |
| Tablet | The answer needs two documents, and the search found only one |

---

## Lab 2 (complex) — Four fixes, each one measured (35 min)
**The most important rule:** change only one thing, then run the same test again.

```
python test_rag.py --pages
python test_rag.py --pages --valid
python test_rag.py --pages --valid --rerank
```

I measured all four versions with two models. The video shows the results of `gemini-3.1-flash-lite`. The lab files use the newer `gemini-3.5-flash-lite`, because Google plans to switch off the older one in May 2027.

| Version | gemini-3.1-flash-lite (video) | gemini-3.5-flash-lite | Tokens |
|---|---|---|---|
| First version, blind pieces | 10 of 20 | 6 of 20 | about 6,000 |
| Fix 1: whole pages with their title (`--pages`) | 16 of 20 | 12 of 20 | about 11,000 |
| Fix 2: only valid documents (`--valid`) | 19 of 20 | 19 of 20 | about 11,000 |
| Fix 3: reranking (`--rerank`) | 20 of 20 | 19 of 20 | about 33,000 |

- **Fix 1.** Our pages are short, so one page is one piece. For long pages, cut at the headings, and never inside a table row.
- **Fix 2.** [documents.csv](documents.csv) says which file is valid today. The program leaves out old files **before** the search.
- **Fix 3.** The search brings ten pages, and an AI model chooses the best three. It gave one more right answer with one model, and changed nothing with the other one. And it used three times as many tokens.

### Fix 4 — A second search (agentic RAG)
Some questions need two steps. The AI may write a new search when something is missing, but at most three searches.
```
python rag.py "Who is the manager of the team that owns the travel policy?" --pages --valid --agent
```
Then test the eight difficult questions (measured with `gemini-3.1-flash-lite`):
```
python test_rag.py questions_two_steps.csv --pages --valid
python test_rag.py questions_two_steps.csv --pages --valid --rerank
python test_rag.py questions_two_steps.csv --pages --valid --agent
```

| Version | My real result | Tokens |
|---|---|---|
| One search | 6 of 8 | 4,041 |
| Reranking | 8 of 8 | 13,234 |
| Second search | 8 of 8 | 7,172 |

### The honest test
I wrote six new questions **after** all the changes:
```
python test_rag.py questions_new.csv --pages --valid
python test_rag.py questions_new.csv --pages --valid --agent
```
**My real result:** 4 of 6 with one search, and 3 of 6 with the second search. So a high score on your old questions is not a promise for new ones.

> These are small tests, and an AI model doesn't always give the same answer. Don't trust the exact numbers. Trust the way of working, and measure with your own documents.

---

## Checklist: wrong answer, what now?
1. Can the program **read** the page?
2. Is the document still **valid**?
3. Did the search **find** the right page?
4. Does the question need **two steps**?
5. Only then: think about a bigger model or a better prompt.

## Who may see which document?
If your tool searches in salary files for everybody, everybody can ask for the salary of a colleague. Add one more column to `documents.csv`, for example `who_may_read`, and leave out these documents **before** the search. "Please keep it secret" in the prompt is not a wall (see Lesson 10).

## If it doesn't work
| Problem | Try this |
|---|---|
| The program waits a long time | The free limit is reached. The first run also makes the numbers for all pieces, and waits one minute after 90 texts |
| It stops with error `429` | The daily limit may be used up. Look at your [limits in Google AI Studio](https://aistudio.google.com/rate-limit) and try again the next day |
| You changed `pages_ai.json` or a title | Delete `numbers_small.json` and `numbers_pages.json`, then run again |
| `KeyError` with a file name | Add your new file to `documents.csv` |
| Error with the key | See the table in Lesson 6 |

## Homework
Write three new questions that break my program. Was the page missing, or was the answer wrong? Write it in the video comments.

## Extra challenge
Add the column `who_may_read` to `documents.csv`, and one line of code that uses it. Then test that a normal user can't get an answer from a secret document.

## Learn more
- [Anthropic: Contextual Retrieval (2024)](https://www.anthropic.com/engineering/contextual-retrieval)
- [Agentic RAG: a survey (2025)](https://arxiv.org/abs/2501.09136)
- [Gemini API: embeddings](https://aistudio.google.com/docs/embeddings)

**Next · Lesson 13:** How does AI use tools?

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
