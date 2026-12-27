[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 4 — Turn a Messy Ticket into Clean JSON
**Time:** about 20 minutes · **Cost:** free · **Level:** beginner

▶️ **[Watch Lesson 04 on YouTube](https://youtu.be/Efe8kVxaLrQ)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 3
A clear prompt has a task, context, format and limits. Check every line, because AI can add things you never said.

## What you'll learn
| Tool | In one line |
|---|---|
| **Examples** | Show a sample input and the answer you want. A few examples in a prompt is called few-shot prompting |
| **Steps** | Write the process as numbered steps, like a checklist |
| **Structured output** | Ask for a fixed format, such as JSON, that a program can read |

**JSON in one minute**
```json
{
  "name": "Priya",
  "error_code": null
}
```
The name (called a **key**) is on the left, the value on the right. Text goes in double quotes. A comma goes between items. `null` means there is no value.

## What you need
- ChatGPT: https://chatgpt.com (a free account is fine)
- For Test 4 only: Python, free from https://www.python.org/downloads/ (on Windows, tick "Add python.exe to PATH" if the installer shows it)

Names and tickets are made up. For Tests 1 and 2, open a **new temporary chat** and choose **Unpersonalized**.

---

## Test 1 — A simple request (4 min)
1. Paste this and press Enter:
   ```
   Convert this ticket to JSON. Ticket: Hi, this is Priya from Finance. Since this morning I cannot open the invoice page. It shows error 500. We have month-end closing today, so please fix it fast.
   ```
2. Count the items. Copy the answer into Notepad.
3. Open another new temporary chat, send exactly the same message, and compare.

**My real results (26 December 2026):**
| | First time | Second time |
|---|---|---|
| Items | 11 | 10 |
| `category` | "Application Error" | missing |
| `priority` | "Critical" | "Critical" |
| `status` | "Open" | "Open" |

The ticket never said "Critical" or "Open". The AI decided it.

## Test 2 — Clear rules and one example (5 min)
New temporary chat. Paste the full prompt:
```
Convert the support ticket to JSON. Use exactly these keys: name, team, problem, error_code, priority. Priority must be low, medium or high. If a value is missing, use null. Do not guess. Return only the JSON. Example ticket: Hello, I am Ravi from HR. My laptop is slow since yesterday. Example JSON: {"name": "Ravi", "team": "HR", "problem": "Laptop is slow", "error_code": null, "priority": "low"}. Now convert this ticket: Hi, this is Priya from Finance. Since this morning I cannot open the invoice page. It shows error 500. We have month-end closing today, so please fix it fast.
```
**My real result** (also saved here as [ticket.json](ticket.json)):
```json
{
"name": "Priya",
"team": "Finance",
"problem": "Cannot open the invoice page since this morning",
"error_code": "500",
"priority": "high"
}
```

## Test 3 — Missing information (3 min)
**In the same chat**, send:
```
Now convert this ticket: The VPN disconnects every ten minutes.
```
**My real result:**
```json
{
"name": null,
"team": null,
"problem": "VPN disconnects every ten minutes",
"error_code": null,
"priority": "low"
}
```
It did not invent a person. But `"low"` is still a guess, because the ticket never said how urgent it is. Add a clear rule, for example:
```
Priority rules: high = many people cannot work or a deadline is today. medium = one person cannot work. low = the person can still work. If you cannot tell, use null.
```

## Test 4 — Check the format with a tool (5 min)
1. Copy the answer from Test 2 into Notepad.
2. **File → Save as**, choose **All files**, and name it `ticket.json`.
3. Open the folder in File Explorer, click the address bar, type `powershell` and press Enter.
4. Run:
   ```
   python -m json.tool ticket.json
   ```
   On Mac or Linux, use `python3`. If the data is printed neatly, the format is correct.
5. Now delete the comma after `"Priya"`, save, and run it again.

**My real error (Python 3.13):**
```
Expecting ',' delimiter: line 3 column 1 (char 18)
```
It points to line 3, because that is where Python noticed that the comma was missing. The wording can differ in other Python versions.

> Correct format does not mean correct facts. Check the values too.

---

## For developers
In real software, don't depend only on the prompt. The OpenAI API offers **Structured Outputs**, which keeps completed answers to the format you define. You still need to handle refusals, incomplete answers and wrong values. We start using an API in Lesson 6.

## Homework
Take one email or ticket from your work. **Change the names and remove anything confidential.** Turn it into five clean items. Write your five items in the video comments.

## Safety rule for the whole course
Never paste passwords, API keys, customer data or confidential company code into public AI tools.

## Learn more (official pages)
- [Best practices for prompt engineering (OpenAI)](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api)
- [Structured Outputs (OpenAI)](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Prompting best practices, with examples (Claude)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/multishot-prompting)

**Next · Lesson 5:** Can AI write your code? AI coding assistants.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
