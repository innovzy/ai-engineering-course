[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 3 — Turn a Weak Prompt into a Strong One
**Time:** about 15 minutes · **Cost:** free · **Level:** beginner

▶️ **[Watch Lesson 03 on YouTube](https://youtu.be/7RW50t6EUa0)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 2
The model reads tokens, picks one token at a time from the likely ones, and works with what is inside its context window. If important facts are missing from your message, it may fill the gap with a guess.

## What you'll learn
| Part of a clear prompt | Question it answers |
|---|---|
| **1. Task** | What exactly do you want? Start with an action word: write, compare, explain |
| **2. Context** | Who will read it, and what are the facts? |
| **3. Format** | How should it look? A table, an email, three short lines |
| **4. Limits** | How long, which words to avoid, what it must not do |

You don't need all four every time. For a simple question, one clear line is enough.

## What you need
ChatGPT: https://chatgpt.com (a free account is fine). The outage below is a made-up example.

> For every step, open a **new temporary chat** (icon at the top right) and choose **Unpersonalized**, so old chats do not affect the test. If you don't see that option, continue with the temporary chat.

---

## Step 1 — The weak prompt (3 min)
1. Paste this and press Enter:
   ```
   Write an email about the server issue.
   ```
2. Read the answer. Who is writing? Is the problem open or solved?

**My real result (26 December 2026), in short:** the email said the server "is not functioning as expected" and asked someone else to "investigate the issue". In our example the problem is already fixed by our own team, so this email is wrong for us. The AI could not know that.

## Step 2 — Add the facts (3 min)
1. New temporary chat. Paste:
   ```
   Write an email about the server issue. Facts: our payment page was down today from 10:10 to 10:45 AM. The database had no free connections. We increased the connection limit, and added an alert. Payments are working now.
   ```
2. Check every line against the facts. Did the AI add anything?

**My real result:** the time and status were correct. But it added this line, which I never gave:
> We will continue monitoring the system to ensure stability and prevent recurrence.

That is a promise. Read every line before you send anything.

## Step 3 — The full prompt (4 min)
1. New temporary chat. Paste:
   ```
   Write an email to our business managers about today's server issue. Facts: our payment page was down today from 10:10 to 10:45 AM. The database had no free connections. We increased the connection limit, and added an alert. Payments are working now. Format: a subject line, then three short lines: what happened, what we did, current status. Limits: under 80 words, no technical words. Use only the facts I gave. If something is missing, do not guess.
   ```
2. Check it: is it short? Is anything invented? Are there still technical words?
3. **In the same chat**, improve it:
   ```
   Good. Now add the reason in simple words. Compare it with something from daily life.
   ```

**My real result:** short and clear, with no extra promise. But it still wrote "no free database connections", although I asked for no technical words. After the follow-up it wrote:
> …because all available connections were busy, like all checkout counters in a shop being occupied at once.

Don't start again. Ask, check, and improve in the same chat.

## Extra — Let the AI ask you (3 min)
New temporary chat:
```
I need to write an email about a server issue. Before you write, ask me the five most important questions.
```
**My real result:** it asked about the recipient, the issue, the impact, the current status, and the purpose and tone.

---

## Copy this template
```
Task: [write / compare / explain] ...
Reader: ...
Facts: ...
Format: ...
Limits: ... Use only the facts I gave. If something is missing, do not guess.
```

## Homework
Take one email or report from your work, **remove anything confidential**, and try a weak prompt and then a full prompt. Write in the video comments what changed.

## Good to know
- Your answers will be different from mine. That is normal (see Lesson 2).
- These habits reduce mistakes, they do not remove them. Always check important facts yourself.
- Remove customer names, passwords, keys and company secrets before you paste anything.

## Learn more (official pages)
- [Best practices for prompt engineering (OpenAI)](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api)
- [Prompt engineering overview (Claude)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
- [Reduce hallucinations (Claude)](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

**Next · Lesson 4:** Can AI follow a process? Examples, steps and JSON.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
