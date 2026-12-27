[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 2 — See How ChatGPT Works: Tokens, Changing Answers and Context
**Time:** about 15 minutes · **Cost:** free · **Level:** beginner
▶️ **[Watch Lesson 02 on YouTube](https://youtu.be/f0W-eP3iHdE)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 1
Generative AI is the small circle inside AI. A Large Language Model (LLM) predicts the next word, and it can be confidently wrong.

## What you'll learn
| Idea | In one line |
|---|---|
| **Token** | A small piece of text: a word, part of a word, or a punctuation mark |
| **Changing answers** | The model picks from the likely tokens with some randomness, so wording changes |
| **Context window** | Everything the model can see at one time: instructions, files, earlier messages and its own reply |

## What you need
- A browser
- OpenAI's tokenizer page: https://platform.openai.com/tokenizer
- ChatGPT: https://chatgpt.com (a free account is fine)

---

## Test 1 — See the tokens (5 min)
1. Open https://platform.openai.com/tokenizer. Keep the first (newest) model tab selected.
2. Click inside the box and type:
   ```
   The server crashed because the connection pool was exhausted.
   ```
3. Scroll down. Read **Tokens** and **Characters**. Each colour block is one token.
4. Look at the full stop at the end. It has its own colour, so it is a token too.
5. Click **Token IDs**. These are the numbers the model works with.
6. Click **Text** to go back, then click **Clear**.
7. Type one word, in small letters:
   ```
   strawberry
   ```
8. Click **Clear** and paste the same server sentence in Hindi (or translate it into your own language):
   ```
   कनेक्शन पूल खत्म होने के कारण सर्वर क्रैश हो गया।
   ```

**My results (26 December 2026):**
| Text | Characters | Tokens |
|---|---|---|
| English sentence | 61 | 10 |
| `strawberry` | 10 | 3 (`st` + `raw` + `berry`) |
| Hindi sentence | 49 | 17 |

**What it teaches**
- The model gets pieces, not letters. That may be one reason AI can go wrong when counting letters. Researchers are still studying how much it matters ([paper 1](https://arxiv.org/abs/2505.14172), [paper 2](https://arxiv.org/abs/2508.02591)).
- API usage is normally priced per token, so longer text costs more, and the language can change the cost.
- Rule of thumb for English: 100 tokens ≈ 75 words. It is only an estimate.

---

## Test 2 — Same question, two times (4 min)
1. Go to https://chatgpt.com and open a **temporary chat** (icon at the top right).
2. At the top, choose **Unpersonalized**, so your saved memory does not affect the test. If you don't see this option, continue with the temporary chat.
3. Paste this and press Enter:
   ```
   Explain what a cloud server is, in one sentence, to a school student.
   ```
4. Copy the answer into Notepad.
5. Open a **new** temporary chat and ask exactly the same question.
6. Compare the two answers word by word.

**My results:**
> **First:** A cloud server is a powerful computer on the internet that stores data and runs **applications** so people can access them from anywhere.
>
> **Second:** A cloud server is a powerful computer on the internet that stores data and runs **programs** so people can access them **anytime**, from anywhere.

Your answers will be different from mine. If your two answers are identical, try a third time.

---

## Test 3 — What can it remember? (4 min)
1. Open a new temporary chat and send:
   ```
   My project code name is Blue Mango. Just reply OK.
   ```
2. **In the same chat**, ask:
   ```
   What is my project code name?
   ```
3. Open **another new** temporary chat and ask the same question again.

**My results:**
| Chat | Answer |
|---|---|
| Same chat | Blue Mango |
| New chat | I don't have your project code name in the context available to me. |

**Why:** in the first chat, your message is still inside the context window. In the new chat, it is not.

> Normal (non-temporary) chats may use ChatGPT's memory feature, so the result can be different there.

---

## Use it at work
1. Give the model only what it needs.
2. The first answer is only one version. Ask again, in a better way.
3. New topic, new chat. Include the important facts in your message.

## Homework
Take one paragraph from your own work, **remove anything confidential**, and check how many tokens it uses. Write the number in the video comments.

## Safety rule for the whole course
Never paste passwords, API keys, customer data or confidential company code into public AI tools.

## Learn more (official pages)
- [What are tokens and how to count them (OpenAI)](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [Temporary Chat FAQ (OpenAI)](https://help.openai.com/en/articles/8914046-temporary-chat-faq)
- [Context windows (Claude)](https://platform.claude.com/docs/en/build-with-claude/context-windows)

**Next · Lesson 3:** Why does AI misunderstand you? Prompting basics.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
