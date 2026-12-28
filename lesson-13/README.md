[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 13 — How Does AI Use Tools?
**Time:** about 60 minutes · **Cost:** free plan · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 13 on YouTube](https://youtu.be/dPlz-DRYtIA)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 12
When an answer is wrong, first find the reason. Then fix one thing, and measure. And our AI could already ask for a second search. That was a tool.

## The idea: the AI asks, your code does the work
An AI model can only write text. It can't open your ticket system. So it works like a clever colleague on the phone: it asks, you do it, and you read the result aloud.

1. We send the question **and a list of tools**.
2. The AI doesn't answer yet. It says: please run this tool, with this input.
3. Our Python code runs it and sends the result back.
4. The AI reads the result and writes the answer.

This is called **function calling** or **tool use**.

## What you need
- Python 3.10 or newer, and the package and the key from Lesson 6. Nothing new to install
- All files from this folder. The company, the tickets and the names are **made up**
- **On a Mac or Linux:** type `python3` where this guide says `python`

> **Free limits:** one question needs one to three AI calls. My free plan allowed 15 calls per minute and 500 per day for this model. `helpdesk.py` waits and tries again when the minute limit is reached.

---

## Lab 1 (medium) — One tool (20 min)

### Step 1 — Ask without a tool
```
python one_tool.py "What is the status of ticket T-104?" --no-tool
```
**My real result:** *"Ticket T-104 is currently in progress and assigned to the development team."* It sounds good, but everything is invented. The AI never saw our tickets.

### Step 2 — Look at the two parts of a tool
Open [one_tool.py](one_tool.py).
- `get_ticket` is a normal Python function. **Your computer** runs it.
- `TOOL` is the description. This is **all** that the AI sees: the name, what it does, and which input it needs.

### Step 3 — Ask again, with the tool
```
python one_tool.py "What is the status of ticket T-104?"
```
Now you see all steps: what the AI asks for, what our code gets, and the true answer. The ticket waits for a yes from the sales manager. Compare it with [tickets.json](tickets.json).

---

## Lab 2 (complex) — Three tools, and what happens when they break (40 min)

| Tool | What it does | Kind |
|---|---|---|
| `get_ticket` | Reads one ticket | only reads |
| `check_stock` | Says how many pieces are in stock | only reads |
| `create_ticket` | Writes a new ticket, at most three in one chat | **changes something** |

The functions and descriptions are in [tools.py](tools.py). The loop is in [helpdesk.py](helpdesk.py).

### Step 1 — Let the AI choose
```
python helpdesk.py "Is T-102 about a laptop, and do we have a laptop bag?"
```

### Step 2 — Test good and bad descriptions
```
python test_tools.py
python test_tools.py --weak
```

| Descriptions | My real result | Tokens |
|---|---|---|
| Good | 14 of 14 | 11,095 |
| Very short (`--weak`) | 12 of 14 | 8,303 |

See one of the two mistakes:
```
python helpdesk.py "Who works on ticket 105?" --weak
```
The AI sends `105`, but our tickets are called `T-105`. The good description has an example, so the AI writes `T-105` by itself.

### Step 3 — Break the stock system, and hide the error
```
python helpdesk.py "How many monitors do we have in stock?" --broken --silent
```
**My real result:** *"We have no monitors currently in stock."* This is **false**. There are three, see [stock.json](stock.json). The code hid the error and sent back an empty list, and the AI believed it.

### Step 4 — Send an honest error
```
python helpdesk.py "How many monitors do we have in stock?" --broken
```
**My real result:** *"I'm sorry, the stock system is currently unavailable."* Not nice to hear, but true.

> I measured these results with `gemini-3.1-flash-lite` in December 2026. The files use the newer `gemini-3.5-flash-lite`. An AI model doesn't always give the same answer, so your results may differ.

---

## Checklist for every new tool
1. One tool does **one clear job**.
2. Write a good **description**: what it does, when to use it, when not, and an example of the input. Only a few allowed values? Give a list (`enum`).
3. **Check the input** from the AI, like the input from any user.
4. Send back **honest errors**: what went wrong, and what to do now.
5. Set **limits**, and let a human say yes to important steps.

**Access rights belong in your code.** The tool must check who is asking. "Please keep it secret" in the prompt is not a wall (see Lesson 10).

## If it doesn't work
| Problem | Try this |
|---|---|
| `FileNotFoundError: tickets.json` | Start the program from the folder with the files |
| `one_tool.py` waits a long time or stops with error `429` | The free limit is reached. Wait one minute, or try again the next day. See your [limits in Google AI Studio](https://aistudio.google.com/rate-limit) |
| The AI answers without a tool | Make the description clearer: say **when** to use the tool |
| Error with the key | See the table in Lesson 6 |

## Homework
Add a fourth tool to `tools.py`, for example `find_open_tickets`. You need three things: the function, a line in `FUNCTIONS`, and a description in `GOOD`. Then write three test questions for it in `questions.csv`. How many were right? Write it in the video comments.

## Extra challenge
Give every ticket an `owner`, and let `get_ticket` return only the tickets of one user. Then try to trick the AI into showing you another ticket.

## Learn more
- [Gemini API: function calling](https://ai.google.dev/gemini-api/docs/function-calling)
- [OWASP: Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)

**Next · Lesson 14:** Can AI do the work for you? (Agents)

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
