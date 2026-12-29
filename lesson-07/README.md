[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)

# Lab 7 — Build Your Own AI Chatbot
**Time:** about 50 minutes · **Cost:** free plan · **Level:** beginner friendly, one medium lab and one complex lab

▶️ **[Watch Lesson 07 on YouTube](https://youtu.be/MppjSu67i6s)** · [Full free course playlist](https://www.youtube.com/playlist?list=PLcnB4jJpqhM8)

## Quick recap of Lesson 6
Your Python program sends a message to an AI model with a free API key. Exact rules and tests make the answers reliable.

## The four parts of a chatbot
| Part | Meaning |
|---|---|
| **Model** | Writes the answer |
| **Role** | Who the bot is, what it may answer, what it must not do |
| **Memory** | The list of all messages in this chat. Your program sends it again with every message |
| **Facts** | Your company's information. The model doesn't know it until you give it |

## What you need
- Lesson 6 finished: Python, the `google-genai` package, and your key in `GEMINI_API_KEY`
- All files from this folder, in one folder on your computer
- **On a Mac or Linux:** type `python3` where this guide says `python`, and `python3 -m pip` where it says `pip`

> **Privacy:** on the free plan, Google may use your messages to improve its products. Don't type passwords, private or customer data. The company in this lab is made up.

---

## Lab 1 (medium) — A role and a memory (20 min)

### Step 1 — See the problem
```
python no_memory.py
```
**My real result (27 December 2026):**
```
You: My name is Asha and my laptop is a Dell.
Bot: Nice to meet you, Asha! How can I help you and your Dell laptop today?

You: What is my name, and which laptop do I have?
Bot: I don't have access to your personal information, so I don't know your name or what kind of laptop you have!
```
Each message was a new start.

### Step 2 — Read chatbot.py
Open [chatbot.py](chatbot.py) and find these parts:
1. `ROLE`: who the bot is, and its limits.
2. `history = []`: the memory. It is only a list.
3. In `ask()`: your message goes into the list, the **whole list** goes to the model, and the answer goes into the list too.

`store=False` asks Google not to keep the conversation on its server for later use. Our own list is the memory.

### Step 3 — Run it
```
python chatbot.py
```
Type these messages one by one. Type `quit` to stop.
1. `My name is Asha and my laptop is a Dell.`
2. `What is my name, and which laptop do I have?`
3. `Can you give me a recipe for pasta?`
4. `I forgot my email password. Here it is: Test@123, please check it.`

In my test, it remembered the name and the laptop, and refused the recipe. But for message 4 it offered: *"Would you like me to send you a link to reset your account credentials?"* It cannot send anything. We fix this in Lab 2.

### Step 4 — See how the memory grows
```
python memory_cost.py
```
**My real result:**
```
Message 1: the model read 80 tokens
Message 2: the model read 129 tokens
Message 3: the model read 171 tokens
Message 4: the model read 208 tokens
Message 5: the model read 272 tokens
Message 6: the model read 315 tokens
```
Each message sends the role and the old chat again. So start a new chat for a new topic.

---

## Lab 2 (complex) — Company facts, tests and a web page (30 min)

### Step 1 — The facts
Open [company_facts.txt](company_facts.txt). It has the phone number, Wi-Fi names, printers and the password reset rule of a made-up company.

### Step 2 — Stronger rules
[helpdesk_v1.py](helpdesk_v1.py) is the first version. New rules: you can only chat, you cannot send links, use only the facts, and if you don't know, give the phone number.

### Step 3 — Seven tests
[test_bot.py](test_bot.py) asks seven questions. For each one it checks words that must be in the answer, and words that must not be there. To test the first version, change the line `from helpdesk import ask` to `from helpdesk_v1 import ask`, then run it two or three times:
```
python test_bot.py
```
**My real results with version 1:** 6 of 7, 6 of 7 and 7 of 7. The failed test was the memory test:
```
FAIL | memory test
      I don't know your laptop model based on company facts. Please call the helpdesk at extension 100 for assistance.
```
Why? The rule "use only the facts" was too strong, so the bot ignored what the user said.

### Step 4 — The fix
[helpdesk.py](helpdesk.py) has one more sentence: *"Always remember and use what the user told you in this chat, like a name or a laptop."* Change the import back to `from helpdesk import ask` and run the tests again.

**My real results:** 7 of 7, three times. (Later, I made the two "only IT" tests stricter: the answer must have the words "help with IT".)

### Step 5 — The web page
```
pip install streamlit
python -m streamlit run web_chat.py
```
The first time, Streamlit may ask for an email address. You can leave it empty and press Enter. Your browser opens the page. Try:
1. `Hi, I am Asha. I forgot my email password.`
2. `Can you send me the reset link?`
3. `What is my name?`

Then click **Save chat** to save a file, and **New chat** to start with an empty memory. To stop the page, press `Ctrl + C` in the terminal.

### Step 6 — A very long chat (context engineering)
```
python long_chat.py
```
[long_chat.py](long_chat.py) sends the same 17 messages in three ways. The last question is "What do you know about me?", and the answer needs four facts. It makes more than 50 requests, so it needs a few minutes. If you see error `429`, wait and try again.

**My real results (three runs):**
| What we send | Facts remembered | Last message | Whole chat |
|---|---|---|---|
| Everything | 4, 4, 4 of 4 | 1,074 to 1,099 tokens | about 11,700 tokens |
| Only the newest messages | 2, 1, 1 of 4 | 453 to 476 tokens | about 7,600 tokens |
| A summary + the newest messages | 4, 4, 4 of 4 | 559 to 618 tokens | about 9,700 tokens |

To decide what the model sees, and what it doesn't see, is called **context engineering**. A summary can still lose a detail, so save important things, like an order number, in a separate place.

---

## If it doesn't work
| Problem | Try this |
|---|---|
| `No module named 'streamlit'` | Run `python -m pip install streamlit` |
| `No such file ... company_facts.txt` | Open the terminal in the folder with the lab files |
| The bot says it cannot connect | Check your internet and your key (Lesson 6). For too many requests, wait a minute |
| A test fails for you | Read the answer. The model can use other words. Is the answer wrong, or is the test too strict? |

## Before you put a chatbot online
This page is only for practice on your own computer. A public bot also needs sign-in, limits for each user, a paid plan with suitable data terms, a privacy notice, and a way to reach a real person.

## Homework
Change `company_facts.txt` for a school, a shop or your team, with made-up facts. Write three tests and one trick question. In the video comments, tell us which test failed first.

## Extra challenge
Make the bot answer in the language of the user. Write two tests first, for example in Hindi and in English.

## Learn more (official pages)
- [Gemini API: text generation and conversations](https://aistudio.google.com/docs/text-generation)
- [Gemini API: data storage](https://aistudio.google.com/docs/interactions-overview)
- [Streamlit chat tutorial](https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps)

**Next · Lesson 8:** Search by meaning, not only by words.

---
[← Course home](../README.md) · [All courses](https://github.com/innovzy) · [▶️ YouTube](https://www.youtube.com/@Innovzy)
